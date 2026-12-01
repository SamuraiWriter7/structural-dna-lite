from __future__ import annotations

import argparse
import json
import re
import sys

from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    from jsonschema import Draft202012Validator
except ImportError:
    print(
        "[ERROR] Missing dependency: jsonschema\n"
        "Install with: python -m pip install jsonschema==4.23.0",
        file=sys.stderr,
    )
    raise SystemExit(2)


# ============================================================
# Structural DNA Lite (SDNA) v0.1
# Reference Validator
# ============================================================

ROOT = Path(__file__).resolve().parents[1]

SCHEMA_PATH = ROOT / "schemas" / "structure.schema.json"

VALID_EXAMPLE = ROOT / "examples" / "structure.json"
INVALID_EXAMPLE = ROOT / "examples" / "invalid-structure.json"

SCHEMA_ID = "structural-dna/0.1"
PROTOCOL_VERSION = "0.1"

EXIT_SUCCESS = 0
EXIT_FAILURE = 1
EXIT_ERROR = 2

IDENTIFIER_PATTERN = re.compile(
    r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?"
)

VERSION_PATTERN = re.compile(
    r"(0|[1-9][0-9]*)\."
    r"(0|[1-9][0-9]*)\."
    r"(0|[1-9][0-9]*)"
)

EXPECTED_NEGATIVE_RULES = frozenset(
    {
        "SDNA-010",
        "SDNA-012",
        "SDNA-013",
        "SDNA-014",
        "SDNA-015",
    }
)


# ============================================================
# Exceptions and Result Models
# ============================================================

class DuplicateKeyError(ValueError):
    """Raised when a JSON object contains duplicate keys."""


class NonStandardJSONError(ValueError):
    """Raised when a non-standard JSON constant is detected."""


class OperationalError(Exception):
    """Raised when validation cannot be performed."""


@dataclass(frozen=True)
class Diagnostic:
    rule: str
    path: str
    message: str


@dataclass(frozen=True)
class ValidationResult:
    document: Path
    stage: str
    diagnostics: tuple[Diagnostic, ...]

    @property
    def passed(self) -> bool:
        return not self.diagnostics

    @property
    def rules(self) -> set[str]:
        return {
            diagnostic.rule
            for diagnostic in self.diagnostics
        }


# ============================================================
# Utility Functions
# ============================================================

def format_path(parts: Any) -> str:
    """Convert a sequence of path elements into a readable path."""

    result = "$"

    for part in parts:
        if isinstance(part, int):
            result += f"[{part}]"
        elif isinstance(part, str) and part.isidentifier():
            result += f".{part}"
        else:
            result += "[" + json.dumps(
                part,
                ensure_ascii=True,
            ) + "]"

    return result


def is_non_empty_string(value: Any) -> bool:
    """Check the normative non-whitespace string requirement."""

    return (
        isinstance(value, str)
        and bool(value.strip())
    )


def is_valid_identifier(value: Any) -> bool:
    """Validate the complete identifier string."""

    return (
        isinstance(value, str)
        and IDENTIFIER_PATTERN.fullmatch(value) is not None
    )


def is_valid_version(value: Any) -> bool:
    """Validate the complete numeric version string."""

    return (
        isinstance(value, str)
        and VERSION_PATTERN.fullmatch(value) is not None
    )


def reject_duplicate_keys(
    pairs: list[tuple[str, Any]],
) -> dict[str, Any]:
    """Reject duplicate JSON member names at every object level."""

    result: dict[str, Any] = {}

    for key, value in pairs:
        if key in result:
            raise DuplicateKeyError(
                f"Duplicate JSON member name: {key!r}"
            )

        result[key] = value

    return result


def reject_non_standard_constant(value: str) -> Any:
    """Reject NaN, Infinity, and -Infinity."""

    raise NonStandardJSONError(
        f"Non-standard JSON constant: {value}"
    )


# ============================================================
# Stage 1: Strict JSON Parsing
# ============================================================

def read_json(path: Path) -> Any:
    """Read a UTF-8 JSON document using strict parsing."""

    try:
        content = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise OperationalError(
            f"Unable to read {path}: {exc}"
        ) from exc

    return json.loads(
        content,
        object_pairs_hook=reject_duplicate_keys,
        parse_constant=reject_non_standard_constant,
    )


def parse_document(
    path: Path,
) -> tuple[Any, list[Diagnostic]]:
    """Parse an SDNA document and classify parsing failures."""

    try:
        document = read_json(path)

    except DuplicateKeyError as exc:
        return None, [
            Diagnostic(
                "SDNA-003",
                "$",
                str(exc),
            )
        ]

    except (
        UnicodeError,
        json.JSONDecodeError,
        NonStandardJSONError,
    ) as exc:
        return None, [
            Diagnostic(
                "SDNA-001",
                "$",
                f"Invalid UTF-8 JSON document: {exc}",
            )
        ]

    if not isinstance(document, dict):
        return None, [
            Diagnostic(
                "SDNA-002",
                "$",
                "Top-level JSON value must be an object.",
            )
        ]

    return document, []


# ============================================================
# Stage 2: JSON Schema Validation
# ============================================================

def load_schema() -> Draft202012Validator:
    """Load and validate the local reference schema."""

    try:
        schema = read_json(SCHEMA_PATH)

        Draft202012Validator.check_schema(schema)

        return Draft202012Validator(schema)

    except Exception as exc:
        raise OperationalError(
            f"Unable to load reference schema: {exc}"
        ) from exc


def classify_schema_error(error: Any) -> str:
    """Map JSON Schema errors to SDNA diagnostic identifiers."""

    parts = list(error.absolute_path)

    first = parts[0] if parts else None

    if error.validator == "additionalProperties":
        return "SDNA-006"

    if error.validator == "required":
        return "SDNA-005"

    if not parts and error.validator == "type":
        return "SDNA-002"

    if first == "schema":
        return "SDNA-004"

    if first in {"structure_id", "version"}:
        return "SDNA-007"

    if first in {"title", "purpose"}:
        return "SDNA-008"

    if first == "components":
        return "SDNA-009"

    if first == "connections":
        return "SDNA-011"

    if first == "boundaries":
        return "SDNA-015"

    if first == "principles":
        return "SDNA-016"

    return "SDNA-005"


def validate_schema(
    document: dict[str, Any],
    validator: Draft202012Validator,
) -> list[Diagnostic]:
    """Validate metadata format, required fields, and data types."""

    diagnostics: list[Diagnostic] = []

    errors = sorted(
        validator.iter_errors(document),
        key=lambda error: (
            format_path(error.absolute_path),
            str(error.validator),
            error.message,
        ),
    )

    for error in errors:
        diagnostics.append(
            Diagnostic(
                classify_schema_error(error),
                format_path(error.absolute_path),
                error.message,
            )
        )

    return diagnostics


# ============================================================
# Stage 3: Semantic Validation
# ============================================================

def validate_semantics(
    document: dict[str, Any],
) -> list[Diagnostic]:
    """
    Validate local structural consistency.

    This function assumes successful JSON Schema validation.
    """

    diagnostics: list[Diagnostic] = []

    # --------------------------------------------------------
    # SDNA-007: Structure Identifier and Version
    # --------------------------------------------------------

    if not is_valid_identifier(document["structure_id"]):
        diagnostics.append(
            Diagnostic(
                "SDNA-007",
                "$.structure_id",
                "Invalid structure identifier.",
            )
        )

    if not is_valid_version(document["version"]):
        diagnostics.append(
            Diagnostic(
                "SDNA-007",
                "$.version",
                "Invalid structure version.",
            )
        )

    # --------------------------------------------------------
    # SDNA-008: Title and Purpose
    # --------------------------------------------------------

    for field in ("title", "purpose"):
        if not is_non_empty_string(document[field]):
            diagnostics.append(
                Diagnostic(
                    "SDNA-008",
                    f"$.{field}",
                    f"{field} must not be empty or whitespace-only.",
                )
            )

    # --------------------------------------------------------
    # SDNA-009 / SDNA-010: Components
    # --------------------------------------------------------

    component_ids: set[str] = set()

    for index, component in enumerate(
        document["components"]
    ):
        component_id = component["id"]
        role = component["role"]

        path = f"$.components[{index}]"

        if not is_valid_identifier(component_id):
            diagnostics.append(
                Diagnostic(
                    "SDNA-009",
                    f"{path}.id",
                    "Invalid component identifier.",
                )
            )

        if not is_non_empty_string(role):
            diagnostics.append(
                Diagnostic(
                    "SDNA-009",
                    f"{path}.role",
                    "Component role must not be empty.",
                )
            )

        if component_id in component_ids:
            diagnostics.append(
                Diagnostic(
                    "SDNA-010",
                    f"{path}.id",
                    "Duplicate component identifier: "
                    f"{component_id}",
                )
            )
        else:
            component_ids.add(component_id)

    # --------------------------------------------------------
    # SDNA-011 / SDNA-012 / SDNA-013 / SDNA-014:
    # Directed Connections
    # --------------------------------------------------------

    seen_connections: set[
        tuple[str, str, str]
    ] = set()

    for index, connection in enumerate(
        document["connections"]
    ):
        source = connection["source"]
        target = connection["target"]
        connection_type = connection["type"]

        path = f"$.connections[{index}]"

        if not is_valid_identifier(source):
            diagnostics.append(
                Diagnostic(
                    "SDNA-011",
                    f"{path}.source",
                    "Invalid source identifier.",
                )
            )

        if not is_valid_identifier(target):
            diagnostics.append(
                Diagnostic(
                    "SDNA-011",
                    f"{path}.target",
                    "Invalid target identifier.",
                )
            )

        if not is_non_empty_string(connection_type):
            diagnostics.append(
                Diagnostic(
                    "SDNA-011",
                    f"{path}.type",
                    "Connection type must not be empty.",
                )
            )

        if source not in component_ids:
            diagnostics.append(
                Diagnostic(
                    "SDNA-012",
                    f"{path}.source",
                    f"Undefined component identifier: {source}",
                )
            )

        if target not in component_ids:
            diagnostics.append(
                Diagnostic(
                    "SDNA-012",
                    f"{path}.target",
                    f"Undefined component identifier: {target}",
                )
            )

        if source == target:
            diagnostics.append(
                Diagnostic(
                    "SDNA-013",
                    path,
                    "Direct self-connection is not permitted.",
                )
            )

        triple = (
            source,
            target,
            connection_type,
        )

        if triple in seen_connections:
            diagnostics.append(
                Diagnostic(
                    "SDNA-014",
                    path,
                    "Duplicate connection triple: "
                    f"{source} -> {target} "
                    f"({connection_type})",
                )
            )
        else:
            seen_connections.add(triple)

    # Multi-component cycles are intentionally permitted.
    # No acyclic-graph requirement is applied.

    # --------------------------------------------------------
    # SDNA-015: Boundaries
    # --------------------------------------------------------

    for index, boundary in enumerate(
        document["boundaries"]
    ):
        component_id = boundary["component"]
        constraint = boundary["constraint"]

        path = f"$.boundaries[{index}]"

        if not is_valid_identifier(component_id):
            diagnostics.append(
                Diagnostic(
                    "SDNA-015",
                    f"{path}.component",
                    "Invalid boundary component identifier.",
                )
            )

        if component_id not in component_ids:
            diagnostics.append(
                Diagnostic(
                    "SDNA-015",
                    f"{path}.component",
                    "Undefined boundary component: "
                    f"{component_id}",
                )
            )

        if not is_non_empty_string(constraint):
            diagnostics.append(
                Diagnostic(
                    "SDNA-015",
                    f"{path}.constraint",
                    "Boundary constraint must not be empty.",
                )
            )

    # Identical boundary entries are permitted in v0.1.
    # Natural-language constraint conflicts are not evaluated.

    # --------------------------------------------------------
    # SDNA-016: Design Principles
    # --------------------------------------------------------

    seen_principles: set[str] = set()

    for index, principle in enumerate(
        document["principles"]
    ):
        path = f"$.principles[{index}]"

        if not is_non_empty_string(principle):
            diagnostics.append(
                Diagnostic(
                    "SDNA-016",
                    path,
                    "Design principle must not be empty.",
                )
            )

        if principle in seen_principles:
            diagnostics.append(
                Diagnostic(
                    "SDNA-016",
                    path,
                    "Duplicate design principle.",
                )
            )
        else:
            seen_principles.add(principle)

    return diagnostics


# ============================================================
# Validation Pipeline
# ============================================================

def validate_document(
    path: Path,
    validator: Draft202012Validator,
) -> ValidationResult:
    """Execute the complete SDNA validation pipeline."""

    # Stage 1: Strict JSON Parsing

    document, diagnostics = parse_document(path)

    if diagnostics:
        return ValidationResult(
            path,
            "parsing",
            tuple(diagnostics),
        )

    # Stage 2: JSON Schema Validation

    diagnostics = validate_schema(
        document,
        validator,
    )

    if diagnostics:
        return ValidationResult(
            path,
            "schema",
            tuple(diagnostics),
        )

    # Stage 3: Semantic Validation

    diagnostics = validate_semantics(document)

    return ValidationResult(
        path,
        "semantic",
        tuple(diagnostics),
    )


# ============================================================
# Reporting
# ============================================================

def print_header() -> None:
    print("=" * 60)
    print("Structural DNA Lite (SDNA) Validator")
    print(f"Protocol version: {PROTOCOL_VERSION}")
    print(f"Schema identifier: {SCHEMA_ID}")
    print("=" * 60)


def print_result(result: ValidationResult) -> None:
    status = "PASS" if result.passed else "FAIL"

    print(f"[{status}] {result.document.name}")

    if not result.passed:
        print(f"  Stage: {result.stage}")

    for diagnostic in result.diagnostics:
        print(
            f"  [{diagnostic.rule}] "
            f"{diagnostic.path}:"
        )
        print(f"    {diagnostic.message}")

    print()


def print_final_result(passed: bool) -> None:
    print("-" * 60)
    print(
        "RESULT: PASS"
        if passed
        else "RESULT: FAIL"
    )


# ============================================================
# Single Document Mode
# ============================================================

def run_single(
    path: Path,
    validator: Draft202012Validator,
) -> int:
    result = validate_document(
        path,
        validator,
    )

    print_result(result)

    print_final_result(result.passed)

    if result.passed:
        return EXIT_SUCCESS

    return EXIT_FAILURE


# ============================================================
# Reference Example Suite Mode
# ============================================================

def run_example_suite(
    validator: Draft202012Validator,
) -> int:
    """Verify both acceptance and intentional rejection."""

    print("Mode: Reference Example Suite")
    print()

    positive = validate_document(
        VALID_EXAMPLE,
        validator,
    )

    print_result(positive)

    negative = validate_document(
        INVALID_EXAMPLE,
        validator,
    )

    print_result(negative)

    # Positive fixture must conform.

    positive_ok = positive.passed

    # Negative fixture must reach semantic validation
    # and produce every intended diagnostic.

    negative_rejected = not negative.passed

    semantic_stage_ok = (
        negative.stage == "semantic"
    )

    missing_rules = (
        EXPECTED_NEGATIVE_RULES
        - negative.rules
    )

    unexpected_rules = (
        negative.rules
        - EXPECTED_NEGATIVE_RULES
    )

    negative_ok = (
        negative_rejected
        and semantic_stage_ok
        and not missing_rules
        and not unexpected_rules
    )

    print("Test Expectations")
    print("-" * 60)

    print(
        "Positive example: "
        + ("SATISFIED" if positive_ok else "MISMATCH")
    )

    print(
        "Negative example: "
        + ("SATISFIED" if negative_ok else "MISMATCH")
    )

    print(
        "Negative semantic stage: "
        + ("CONFIRMED" if semantic_stage_ok else "NOT REACHED")
    )

    print()
    print("Expected Negative Rules")

    for rule in sorted(EXPECTED_NEGATIVE_RULES):
        status = (
            "FOUND"
            if rule in negative.rules
            else "MISSING"
        )

        print(f"  {rule}: {status}")

    if missing_rules:
        print()
        print(
            "Missing rules: "
            + ", ".join(sorted(missing_rules))
        )

    if unexpected_rules:
        print()
        print(
            "Unexpected rules: "
            + ", ".join(sorted(unexpected_rules))
        )

    satisfied = int(positive_ok) + int(negative_ok)
    mismatches = 2 - satisfied

    suite_passed = (
        positive_ok
        and negative_ok
    )

    print()
    print("-" * 60)
    print("Examples tested: 2")
    print(f"Expectations satisfied: {satisfied}")
    print(f"Expectation mismatches: {mismatches}")

    print_final_result(suite_passed)

    if suite_passed:
        return EXIT_SUCCESS

    return EXIT_FAILURE


# ============================================================
# Command-Line Interface
# ============================================================

def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Structural DNA Lite v0.1 "
            "reference validator"
        ),
    )

    parser.add_argument(
        "document",
        nargs="?",
        type=Path,
        help=(
            "Path to an SDNA JSON document. "
            "If omitted, run the reference example suite."
        ),
    )

    args = parser.parse_args()

    print_header()

    try:
        validator = load_schema()

        if args.document is not None:
            return run_single(
                args.document,
                validator,
            )

        return run_example_suite(validator)

    except OperationalError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        print("RESULT: ERROR", file=sys.stderr)

        return EXIT_ERROR

    except Exception as exc:
        print(
            "[ERROR] Unexpected validator failure: "
            f"{type(exc).__name__}: {exc}",
            file=sys.stderr,
        )
        print("RESULT: ERROR", file=sys.stderr)

        return EXIT_ERROR


if __name__ == "__main__":
    raise SystemExit(main())
