# Changelog

All notable changes to Structural DNA Lite (SDNA)
will be documented in this file.

The changelog follows the general principles of
Keep a Changelog.

SDNA uses a three-component numeric release
versioning format.

The protocol metadata format version is maintained
independently of repository release versions.

---

## [Unreleased]

No changes currently planned.

Future development will be guided by experimental
adoption, structural reuse, and demonstrated needs.

---

## [0.1.0] - 2026-12-01

### Initial Experimental Release

The initial release of Structural DNA Lite introduces
a minimal protocol for describing intellectual
structures independently of their executable
implementations.

SDNA v0.1 establishes a common representation
for structural description, local consistency
validation, and optional integration with the
Structural Asset Protocol (SAP).

### Added

#### Core Specification

- Introduced Structural DNA Lite (SDNA) v0.1.
- Defined the metadata format `structural-dna/0.1`.
- Established five fundamental structural elements:
  - Purpose.
  - Components.
  - Connections.
  - Boundaries.
  - Principles.
- Defined seven protocol design principles.
- Defined nine required top-level metadata fields.
- Established logical structure identifiers.
- Introduced independent structure versioning.
- Defined sixteen structural validation rules.
- Established a directed, labeled graph model.
- Documented the distinction between structural
  description and executable implementation.

#### JSON Schema

- Added `schemas/structure.schema.json`.
- Adopted JSON Schema Draft 2020-12.
- Introduced six reusable schema definitions:
  - Identifier.
  - Version.
  - Non-empty string.
  - Component.
  - Connection.
  - Boundary.
- Established required field validation.
- Established identifier and version syntax validation.
- Rejected unknown metadata fields.
- Required at least one structural component.
- Permitted empty connection, boundary,
  and principle arrays.
- Rejected duplicate design principle strings.
- Preserved open descriptive vocabularies for
  component roles and connection types.
- Avoided external schema dependencies.

#### Reference Validator

- Added `scripts/validate.py`.
- Implemented strict UTF-8 JSON parsing.
- Implemented duplicate JSON member detection.
- Rejected non-standard JSON constants.
- Implemented JSON Schema validation.
- Implemented local semantic validation.
- Implemented component identifier uniqueness checks.
- Implemented connection endpoint validation.
- Implemented direct self-connection rejection.
- Implemented duplicate connection triple detection.
- Implemented boundary target validation.
- Implemented non-whitespace string checks.
- Implemented design principle uniqueness checks.
- Added diagnostic rule identifiers.
- Added readable validation paths.
- Added single-document validation mode.
- Added reference example suite mode.
- Distinguished conformance failures from
  operational failures.

#### Reference Examples

- Added `examples/structure.json`.
- Added `examples/invalid-structure.json`.
- Introduced a question-centric AI reference structure.
- Demonstrated four-component cyclic organization.
- Demonstrated component-level boundary representation.
- Demonstrated reusable structural design principles.
- Introduced an intentionally invalid structural
  description containing five semantic violations.

The negative reference example targets:

| Rule ID | Intended Violation |
| --- | --- |
| SDNA-010 | Duplicate component identifier. |
| SDNA-012 | Undefined connection endpoint. |
| SDNA-013 | Direct self-connection. |
| SDNA-014 | Duplicate connection triple. |
| SDNA-015 | Undefined boundary component. |

#### Continuous Integration

- Added `.github/workflows/validate.yml`.
- Introduced GitHub Actions validation.
- Configured Python 3.11.
- Configured jsonschema 4.23.0.
- Added Python syntax verification.
- Added reference example suite validation.
- Added independent positive example validation.
- Added negative example exit-code verification.
- Required all intended negative diagnostic
  identifiers to be detected.
- Configured read-only repository permissions.
- Configured a five-minute job timeout.
- Enabled push, pull request, and manual triggers.

#### SAP Integration

- Prepared `.sap/asset.json` for experimental adoption.
- Established the logical SAP asset identifier:

  `urn:sap:samuraiwriter7:structural-dna-lite`

- Classified Structural DNA Lite as a `Protocol`
  intellectual asset.
- Declared adoption of the Structural Asset
  Protocol as a common asset description layer.
- Introduced complementary external and internal
  metadata representations.
- Preserved independent SDNA and SAP validation.
- Avoided mandatory SAP runtime dependencies.

#### Documentation

- Added the project README.
- Added the normative specification.
- Documented the structural representation model.
- Documented all sixteen validation rules.
- Documented validation commands and exit codes.
- Documented structural cycles and self-connection
  restrictions.
- Documented security and privacy considerations.
- Documented legal and economic neutrality.
- Documented the relationship with existing
  intellectual asset protocols.
- Added a Japanese protocol overview.
- Established an experimental development roadmap.

---

### Structural Model

SDNA v0.1 represents an intellectual structure
using five fundamental elements:

```text
S = (P, C, E, B, R)
```

Where:

| Symbol | Element |
| --- | --- |
| P | Purpose |
| C | Components |
| E | Connections |
| B | Boundaries |
| R | Principles |

The internal connection graph is represented as:

```text
G = (C, E)
```

Each directed connection is represented as:

```text
(source, target, type)
```

This model provides a descriptive foundation
for future structural comparison and reuse.

It does not define executable behavior.

---

### Validation Rules

| Rule ID | Requirement |
| --- | --- |
| SDNA-001 | Valid UTF-8 JSON document. |
| SDNA-002 | Top-level JSON object. |
| SDNA-003 | No duplicate JSON member names. |
| SDNA-004 | Supported metadata format. |
| SDNA-005 | Required fields and valid data types. |
| SDNA-006 | Unknown fields are rejected. |
| SDNA-007 | Valid structure identifier and version. |
| SDNA-008 | Non-empty title and purpose. |
| SDNA-009 | Valid component definitions. |
| SDNA-010 | Unique component identifiers. |
| SDNA-011 | Valid connection definitions. |
| SDNA-012 | Existing connection endpoints. |
| SDNA-013 | No direct self-connections. |
| SDNA-014 | Unique connection triples. |
| SDNA-015 | Valid boundary definitions and targets. |
| SDNA-016 | Non-empty and unique principle strings. |

---

### Structural Policy

SDNA v0.1 permits:

- Single-component structures.
- Isolated components.
- Multiple connected regions.
- Directed connections.
- Multiple connection types.
- Bidirectional relationships.
- Multi-component cycles.
- Multiple boundaries per component.
- Empty connection arrays.
- Empty boundary arrays.
- Empty principle arrays.

SDNA v0.1 rejects:

- Duplicate component identifiers.
- Undefined connection endpoints.
- Direct self-connections.
- Duplicate connection triples.
- Undefined boundary targets.
- Duplicate design principle strings.
- Unsupported metadata formats.
- Unknown metadata fields.

Multi-component cycles are intentionally permitted.

```text
A --> B --> C --> A
```

Direct self-connections are prohibited in the
initial experimental profile.

```text
A --> A
```

Structural cycles do not independently establish
runtime stability, safety, or termination.

---

### Validation Results

The initial GitHub Actions workflow passed
according to the reported execution result.

| Validation Target | Expected Outcome |
| --- | --- |
| Python syntax | PASS |
| Reference schema | PASS |
| Positive example | PASS |
| Negative example | EXPECTED FAIL |
| Five intended semantic violations | FOUND |
| Single-document positive exit code | 0 |
| Single-document negative exit code | 1 |
| Reference example suite exit code | 0 |

The reference suite contains:

```text
Reference examples:       2
Expected acceptance:      1
Expected rejection:       1
Expectation mismatches:   0
Suite result:             PASS
```

The two reference examples provide a minimum
conformance demonstration.

They do not constitute exhaustive testing of
all sixteen validation rules.

Independent SAP metadata validation remains
a separate experimental adoption task.

---

### Exit Codes

| Code | Meaning |
| --- | --- |
| 0 | Successful validation or satisfied suite expectations. |
| 1 | Conformance failure or expectation mismatch. |
| 2 | Operational or invocation failure. |

An operational failure is not considered
successful rejection of an invalid example.

---

### Protocol Independence

SDNA remains independently usable.

The protocol does not require:

- Structural Asset Protocol metadata.
- A centralized registry.
- An external asset resolution service.
- A particular AI model.
- A dedicated execution engine.
- An economic participation system.

SAP integration is optional.

SAP describes intellectual asset identity,
provenance, contributors, and relationships.

SDNA describes internal structural organization.

The two protocols maintain separate
conformance responsibilities.

---

### Experimental Adoption

Structural DNA Lite is intended to participate
in the SAP experimental adoption initiative.

The initiative includes the following protocols:

| Protocol | Responsibility |
| --- | --- |
| Structural Asset Protocol | Common asset metadata. |
| QuestionTube | Question lineage and evolution. |
| Concept Protocol | Structured concept representation. |
| Structural DNA Lite | Internal structural representation. |

Structural DNA Lite represents the initial
integration approach, in which SAP metadata
is introduced during protocol development.

QuestionTube and Concept Protocol represent
the proposed retrospective adoption approach.

Cross-repository validation will be performed
separately through the SAP infrastructure.

---

### Known Limitations

SDNA v0.1 does not provide:

- Automatic structural generation.
- Automatic diagram generation.
- Structural comparison algorithms.
- Structural similarity scoring.
- Structural equivalence detection.
- Structural inheritance algorithms.
- Automatic structural reconfiguration.
- Runtime boundary enforcement.
- Behavioral simulation.
- Formal principle verification.
- Natural-language constraint conflict detection.
- Global identifier resolution.
- Cryptographic structural fingerprints.
- Mandatory document resource limits.
- Legal authorship verification.
- Economic valuation.
- Royalty calculation.

Structural validation establishes metadata
conformance within the implemented rules.

It does not establish actual operational
performance, safety, or effectiveness.

---

### Compatibility

| Property | Value |
| --- | --- |
| Release Version | 0.1.0 |
| Specification Version | 0.1 |
| Metadata Format | structural-dna/0.1 |
| Serialization | JSON |
| Encoding | UTF-8 |
| JSON Schema | Draft 2020-12 |
| Reference Python | 3.11 |
| Validation Dependency | jsonschema 4.23.0 |
| SAP Integration | Optional |
| SAP Metadata Format | sap/0.1 |
| Status | Experimental Specification |
| Intended License | MIT |

Backward compatibility is not guaranteed
during the experimental development phase.

---

### Development Summary

```text
Fundamental structural elements:  5
Protocol design principles:       7
Required metadata fields:         9
Reusable schema definitions:      6
Validation rules:               16
Reference examples:               2
Reference validator:              1
Validation workflow:              1
SAP asset metadata record:        1

Required central registries:      0
Required execution engines:       0
Required economic systems:        0
External schema dependencies:     0
```

---

## Development Roadmap

The following roadmap is informative and
subject to experimental results.

| Version | Primary Focus | Status |
| --- | --- | --- |
| v0.1 | Basic Structural Description | Initial Release |
| v0.2 | Structural Comparison | Proposed |
| v0.3 | Structural Lineage and Inheritance | Proposed |
| v0.4 | Structural Reconfiguration | Proposed |
| v0.5 | Structural Compatibility Evaluation | Proposed |
| v1.0 | Stable Structural Interoperability | Long-Term Goal |

### Immediate Priorities

Before extending the specification:

1. Complete repository publication.
2. Confirm independent SAP metadata conformance.
3. Perform SAP cross-repository validation.
4. Record experimental adoption results.
5. Evaluate the minimum structural representation.
6. Identify demonstrated limitations.
7. Determine whether further specification
   development is necessary.

New features should be introduced only when
supported by actual structural requirements.

---

## Japanese Summary

### v0.1.0 初期リリース

Structural DNA Lite（SDNA）は、
知的構造の内部情報を記述するための
最小プロトコルである。

今回の初期リリースでは、以下を定義した。

- 五つの基本構造要素。
- 七つの設計原則。
- 九つの必須メタデータ項目。
- 十六の検証規則。
- JSON Schema。
- 正常系・異常系サンプル。
- Python参照バリデーター。
- GitHub Actionsによる自動検証。
- SAPへの任意対応。

複数の構成要素による循環構造を許容し、
直接自己接続や未定義の接続先を拒否する。

SDNAは構造を記述するものであり、
構造そのものを実行するものではない。

SAPが知的資産の外部属性を記述するのに対し、
SDNAは知的構造の内部属性を記述する。

両者は独立性を維持しながら、
必要に応じて接続できる。

今後は機能拡張を急がず、
既存プロトコルとの接続と検証を優先する。

---

## Final Principle

> Describe the structure before expanding
> the implementation.

Structural DNA Lite provides a minimal foundation
for describing intellectual structures before
they become executable systems.

---

**Structural DNA Lite**

**SDNA v0.1.0 — Experimental Specification**

**2026-12-01**
