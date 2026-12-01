# Structural DNA Lite (SDNA)

A lightweight protocol for describing reusable intellectual
structures through purposes, components, connections,
boundaries, and design principles.

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![Status](https://img.shields.io/badge/status-experimental-orange)
![License](https://img.shields.io/badge/license-MIT-green)

---

## 1. Overview

Structural DNA Lite (SDNA) is a minimal protocol for
representing the internal organization of intellectual
structures in a human-readable and machine-readable format.

An intellectual structure may exist independently of
its software implementation.

Architectures, reasoning models, governance frameworks,
operational systems, and conceptual structures can
be described before they become executable code.

SDNA provides a common representation for describing:

- Why a structure exists.
- What components constitute the structure.
- How those components are connected.
- What boundaries constrain their behavior.
- What principles should be preserved.

SDNA is a descriptive protocol rather than an
execution framework.

It does not require a particular AI model, programming
language, runtime environment, or centralized registry.

---

## 2. Core Proposition

> Intellectual structures can be described, examined,
> shared, and reused independently of their implementation.

A structure is not merely a collection of components.

Its identity also depends on the relationships,
boundaries, purposes, and principles that organize
those components.

Structural DNA Lite provides a minimal common
representation of these structural characteristics.

The term "DNA" is used as an engineering metaphor.

SDNA does not attempt to reproduce biological DNA
or establish biological equivalence.

---

## 3. Design Principles

| Principle | Description |
| --- | --- |
| Minimalism | Describe only the essential structural information. |
| Independence | Structures can be described without executable implementations. |
| Interoperability | Use a documented representation readable by humans and machines. |
| Boundary Awareness | Make structural constraints explicit. |
| Reusability | Enable structural descriptions to be referenced and reused. |
| Non-Intrusiveness | Avoid unnecessary changes to existing systems. |
| Verifiability | Distinguish structural consistency from actual behavioral compliance. |

SDNA prioritizes structural clarity over
unnecessary specification complexity.

---

## 4. Structural Model

Structural DNA Lite represents an intellectual
structure using five fundamental elements.

```text
S = (P, C, E, B, R)
```

| Symbol | Element | Meaning |
| --- | --- | --- |
| P | Purpose | Why the structure exists. |
| C | Components | What constitutes the structure. |
| E | Connections | How components are connected. |
| B | Boundaries | What constrains the components. |
| R | Principles | What design principles should be preserved. |

This representation is an abstract descriptive model.

It does not imply that all intellectual structures
can be completely reduced to five elements.

The objective of SDNA v0.1 is to provide a practical
minimum representation.

---

## 5. Five Fundamental Elements

### 5.1 Purpose

Purpose describes the intended objective of a structure.

Examples:

- Support human-defined questions.
- Allocate reasoning resources efficiently.
- Preserve human decision authority.
- Coordinate independent AI agents.
- Evaluate intellectual assets.

Purpose establishes the direction of a structure.

```json
{
  "purpose": "Support human-defined questions within explicit reasoning boundaries."
}
```

Purpose is descriptive.

SDNA does not automatically determine whether
the stated purpose is achievable or desirable.

---

### 5.2 Components

Components represent identifiable elements
within a structure.

A component may represent:

- A human participant.
- An AI agent.
- A controller.
- An evaluation layer.
- A functional module.
- An abstract processing stage.

Each component has a local identifier and a role.

```json
{
  "components": [
    {
      "id": "human",
      "role": "intent_definition"
    },
    {
      "id": "reasoner",
      "role": "reasoning_execution"
    }
  ]
}
```

Component identifiers are local to the current
structural description.

They do not establish globally unique identities.

---

### 5.3 Connections

Connections describe directed relationships
between components.

```json
{
  "connections": [
    {
      "source": "human",
      "target": "reasoner",
      "type": "directs"
    }
  ]
}
```

A connection consists of:

- A source component.
- A target component.
- A descriptive relationship type.

SDNA v0.1 uses descriptive connection types
rather than a centralized controlled vocabulary.

Illustrative connection types include:

| Connection Type | Meaning |
| --- | --- |
| directs | Provides direction or intent. |
| constrains | Applies a constraint. |
| provides | Supplies information or results. |
| reports | Returns information or observations. |
| evaluates | Performs evaluation. |
| coordinates | Coordinates another component. |
| transfers | Transfers information or resources. |
| feedback | Provides feedback. |

These examples are informative rather than
an exhaustive list of permitted values.

SDNA does not automatically execute connections.

---

### 5.4 Boundaries

Boundaries describe constraints associated
with structural components.

```json
{
  "boundaries": [
    {
      "component": "reasoner",
      "constraint": "Must remain within human-defined limits."
    }
  ]
}
```

A boundary may describe:

- Permission limits.
- Resource limits.
- Operational constraints.
- Decision authority.
- Termination conditions.
- Information access restrictions.

SDNA records these constraints without
automatically enforcing them.

A declared boundary is not proof that an
implementation complies with that boundary.

---

### 5.5 Principles

Principles describe design commitments
that should be preserved.

```json
{
  "principles": [
    "Human-defined intent",
    "Minimum sufficient reasoning",
    "Explicit boundary management",
    "Controlled termination"
  ]
}
```

Principles may guide:

- Structural design.
- Implementation.
- Evaluation.
- Future revisions.
- Structural reuse.

SDNA v0.1 represents principles as
human-readable strings.

Formal logical verification of principles
is outside the scope of this version.

---

## 6. Structural Representation

The following diagram illustrates a simple
question-centric AI architecture.

```text
          Human
            |
            | directs
            v
       Controller
            |
            | constrains
            v
        Reasoner
            |
            | provides
            v
        Evaluator
            |
            | reports
            v
          Human
```

The structure contains four components.

The final connection returns information
to the human participant.

This example illustrates a feedback cycle.

SDNA does not require structures to be
linear or acyclic.

---

## 7. Complete Structural Example

File:

```text
examples/structure.json
```

```json
{
  "schema": "structural-dna/0.1",
  "structure_id": "question-centric-ai",
  "version": "0.1.0",
  "title": "Question-Centric AI",
  "purpose": "Support human-defined questions within explicit reasoning boundaries.",
  "components": [
    {
      "id": "human",
      "role": "intent_definition"
    },
    {
      "id": "controller",
      "role": "boundary_management"
    },
    {
      "id": "reasoner",
      "role": "reasoning_execution"
    },
    {
      "id": "evaluator",
      "role": "result_evaluation"
    }
  ],
  "connections": [
    {
      "source": "human",
      "target": "controller",
      "type": "directs"
    },
    {
      "source": "controller",
      "target": "reasoner",
      "type": "constrains"
    },
    {
      "source": "reasoner",
      "target": "evaluator",
      "type": "provides"
    },
    {
      "source": "evaluator",
      "target": "human",
      "type": "reports"
    }
  ],
  "boundaries": [
    {
      "component": "reasoner",
      "constraint": "Must remain within human-defined limits."
    }
  ],
  "principles": [
    "Human-defined intent",
    "Minimum sufficient reasoning",
    "Explicit boundary management",
    "Controlled termination"
  ]
}
```

This example is an illustrative structural description.

It does not represent a completed or independently
validated AI implementation.

---

## 8. Metadata Fields

SDNA v0.1 defines nine top-level metadata fields.

| Field | Type | Description |
| --- | --- | --- |
| schema | string | Structural DNA metadata format. |
| structure_id | string | Logical structure identifier. |
| version | string | Structure version. |
| title | string | Human-readable structure name. |
| purpose | string | Intended structural objective. |
| components | array | Structural components. |
| connections | array | Directed component relationships. |
| boundaries | array | Component-level constraints. |
| principles | array | Structural design principles. |

All nine fields are required in the proposed
SDNA v0.1 metadata format.

The components array must contain at least
one component.

The connections, boundaries, and principles
arrays may be empty.

An empty boundaries array means that no boundaries
have been recorded in the document.

It does not establish that the actual structure
has no constraints.

The formal specification and JSON Schema
define the normative requirements.

---

## 9. Structural Identity

Each structural description contains a
logical structure identifier.

Example:

```json
{
  "structure_id": "question-centric-ai",
  "version": "0.1.0"
}
```

The structure identifier and structure version
are recorded separately.

The schema version is also independent
of the structure version.

```text
Metadata Format: structural-dna/0.1
Structure ID:    question-centric-ai
Structure Version: 0.1.0
```

SDNA v0.1 does not guarantee global
identifier uniqueness.

A structure identifier is not a cryptographic
fingerprint or proof of structural equivalence.

Global intellectual asset identity may be
described separately using SAP.

---

## 10. Structural Boundaries

Structural DNA Lite distinguishes between
describing a boundary and enforcing a boundary.

```text
Boundary Description
        |
        v
Structural Metadata
        |
        v
External Implementation
        |
        v
Behavioral Enforcement
```

SDNA is responsible for structural description.

An implementation is responsible for enforcing
its operational constraints.

For example, a structure may declare that
an AI agent cannot modify its own authority.

SDNA can record this design constraint.

It cannot independently guarantee that an
actual AI agent obeys the constraint.

Structural conformance is not equivalent
to operational safety.

---

## 11. Cyclic Structures

Many intellectual structures contain
feedback loops and recurring processes.

Examples include:

- Human-AI collaborative reasoning.
- Iterative hypothesis evaluation.
- Feedback control systems.
- Cyclic knowledge development.
- Resource governance loops.

SDNA v0.1 permits cycles involving
multiple components.

Example:

```text
A --> B --> C --> A
```

However, direct self-connections are
excluded from the minimal v0.1 profile.

Invalid example:

```text
A --> A
```

This restriction simplifies the initial
validation model.

Structures requiring explicit self-loops
may be considered in future versions.

A valid multi-component cycle does not
guarantee operational stability or termination.

---

## 12. Relationship with SAP

Structural DNA Lite is designed to complement
the Structural Asset Protocol (SAP).

SAP describes intellectual asset metadata.

SDNA describes internal structural organization.

| Responsibility | SAP | SDNA |
| --- | --- | --- |
| Intellectual asset identification | Yes | No |
| Creator attribution | Yes | No |
| Contributor attribution | Yes | No |
| Asset provenance | Yes | No |
| Cross-asset relationships | Yes | No |
| Structural purpose | No | Yes |
| Internal components | No | Yes |
| Internal connections | No | Yes |
| Structural boundaries | No | Yes |
| Design principles | No | Yes |

SDNA maintains local structure identifiers.

SAP provides a separate logical asset identity.

These two identifier systems serve
different purposes.

---

## 13. Dual-Layer Representation

An intellectual structure may be described
through two complementary metadata layers.

```text
Intellectual Asset
        |
        +-- SAP Metadata
        |   |
        |   +-- Asset identity
        |   +-- Creator
        |   +-- Contributors
        |   +-- Provenance
        |   +-- Asset relationships
        |
        +-- Structural DNA
            |
            +-- Purpose
            +-- Components
            +-- Connections
            +-- Boundaries
            +-- Principles
```

Recommended repository arrangement:

```text
repository/
├── .sap/
│   └── asset.json
└── examples/
    └── structure.json
```

The SAP record describes the repository's
primary intellectual asset.

The SDNA record describes an intellectual
structure contained in the repository.

These records do not necessarily describe
the same logical entity.

For example, a repository may be classified
as a Protocol in SAP while containing
multiple illustrative structural descriptions.

SDNA does not require SAP for standalone
structural conformance.

SAP integration is optional.

---

## 14. Relationship with Existing Protocols

SDNA is intended to coexist with specialized
intellectual asset protocols.

| Protocol | Intended Responsibility |
| --- | --- |
| QuestionTube | Question representation and lineage. |
| Concept Protocol | Structured concept representation. |
| Structural DNA Lite | Internal structural representation. |
| SAP | Common intellectual asset metadata. |
| RZIP | Reasoning asset compression and reuse. |
| Concept Dependency Protocol | Cross-asset dependency analysis. |
| Royalty OS | Optional economic value redistribution. |

The proposed architecture is:

```text
QuestionTube      Concept Protocol      Structural DNA Lite
     |                    |                      |
     +--------------------+----------------------+
                          |
              Structural Asset Protocol
                          |
                    Git / GitHub / OSS
```

This diagram represents optional metadata integration.

It does not establish mandatory runtime dependencies.

Each protocol retains its own scope
and independent operation.

Formal compatibility mappings have not
yet been established.

---

## 15. SAP Experimental Adoption

This repository is intended to participate in
the SAP experimental adoption initiative.

Recommended SAP metadata location:

```text
.sap/asset.json
```

Proposed SAP asset identity:

```text
urn:sap:samuraiwriter7:structural-dna-lite
```

Proposed SAP asset classification:

```text
Protocol
```

The SAP record may declare adoption of
the Structural Asset Protocol.

```json
{
  "type": "adopts",
  "target": "urn:sap:samuraiwriter7:structural-asset-protocol",
  "status": "declared"
}
```

The adoption relationship describes the
use of SAP as a metadata layer.

It does not imply that SDNA requires SAP
for ordinary structural validation.

The complete SAP asset record will be
maintained separately.

Experimental adoption will compare:

- Retrofitting SAP into existing repositories.
- Introducing SAP during the creation of a new repository.
- Preserving protocol independence.
- Minimizing metadata duplication.

---

## 16. Validation Model

SDNA v0.1 uses two main validation stages
after strict JSON parsing.

```text
Structural Document
        |
        v
Strict JSON Parsing
        |
        v
Schema Validation
        |
        v
Semantic Validation
        |
        v
Conformance Result
```

### 16.1 Schema Validation

Schema validation checks:

- Required metadata fields.
- Supported metadata format.
- Accepted data types.
- Identifier syntax.
- Version syntax.
- Component object structure.
- Connection object structure.
- Boundary object structure.
- Non-empty descriptive strings.
- Unknown field restrictions.

The reference schema is intended to use
JSON Schema Draft 2020-12.

### 16.2 Semantic Validation

Semantic validation checks:

- Component identifier uniqueness.
- Connection source existence.
- Connection target existence.
- Direct self-connection rejection.
- Duplicate connection detection.
- Boundary component existence.
- Duplicate principle detection.

Multi-component cycles are permitted.

### 16.3 Validation Boundaries

Successful validation does not establish:

- Actual system behavior.
- Operational safety.
- Reasoning quality.
- Boundary enforcement.
- Structural effectiveness.
- Legal ownership.
- Economic value.

SDNA validates the consistency of structural
descriptions rather than the behavior
of their implementations.

---

## 17. Validation Rules

The proposed v0.1 validation registry
contains sixteen rules.

| Rule ID | Requirement |
| --- | --- |
| SDNA-001 | Valid UTF-8 JSON document. |
| SDNA-002 | Top-level JSON object. |
| SDNA-003 | Duplicate JSON member names are rejected. |
| SDNA-004 | Supported metadata format. |
| SDNA-005 | Required fields and valid data types. |
| SDNA-006 | Unknown fields are rejected. |
| SDNA-007 | Valid structure identifier and version. |
| SDNA-008 | Non-empty title and purpose. |
| SDNA-009 | Valid component definitions and at least one component. |
| SDNA-010 | Unique component identifiers. |
| SDNA-011 | Valid connection definitions. |
| SDNA-012 | Existing connection source and target components. |
| SDNA-013 | Direct self-connections are rejected. |
| SDNA-014 | Duplicate connection triples are rejected. |
| SDNA-015 | Valid boundary definitions and existing boundary targets. |
| SDNA-016 | Non-empty and unique design principle strings. |

A connection is locally identified by:

```text
(source, target, type)
```

Multiple connection types between the
same two components are permitted.

The formal specification will define
the normative interpretation of these rules.

---

## 18. Repository Structure

```text
structural-dna-lite/
├── README.md
├── LICENSE
├── .sap/
│   └── asset.json
├── specs/
│   └── sdna-v0.1.md
├── schemas/
│   └── structure.schema.json
├── examples/
│   ├── structure.json
│   └── invalid-structure.json
├── scripts/
│   └── validate.py
├── .github/
│   └── workflows/
│       └── validate.yml
└── CHANGELOG.md
```

| Path | Responsibility |
| --- | --- |
| `.sap/` | SAP intellectual asset metadata. |
| `specs/` | Normative Structural DNA specification. |
| `schemas/` | Machine-readable structural requirements. |
| `examples/` | Positive and negative conformance examples. |
| `scripts/` | Reference validation utilities. |
| `.github/workflows/` | Automated validation workflows. |
| `CHANGELOG.md` | Version and development history. |

The repository intentionally avoids
dedicated databases, servers, registries,
and execution engines.

---

## 19. Quick Start

The following commands describe the intended
reference validator interface.

Once the schema and validator are available,
install the validation dependency:

```bash
python -m pip install jsonschema==4.23.0
```

Run the reference example suite:

```bash
python scripts/validate.py
```

Validate an individual structural document:

```bash
python scripts/validate.py examples/structure.json
```

Validate an intentionally invalid document:

```bash
python scripts/validate.py examples/invalid-structure.json
```

Expected single-document exit codes:

| Code | Meaning |
| --- | --- |
| 0 | Structural conformance validation succeeded. |
| 1 | Structural conformance validation failed. |
| 2 | Operational or invocation failure. |

In example suite mode, the expected rejection
of an invalid document is a successful
test outcome.

The validation commands and results will
be confirmed after implementation.

---

## 20. Reference Example Suite

SDNA v0.1 introduces two reference examples.

| File | Expected Result |
| --- | --- |
| examples/structure.json | PASS |
| examples/invalid-structure.json | FAIL |

The positive example describes a question-centric
AI structure containing a feedback cycle.

The negative example is intended to demonstrate
structural consistency violations.

Potential negative test conditions include:

- Duplicate component identifiers.
- Undefined connection targets.
- Direct self-connections.
- Duplicate connection triples.
- Undefined boundary targets.
- Duplicate design principles.

The two reference examples provide a minimal
conformance demonstration.

They do not constitute exhaustive testing
of all validation rules.

---

## 21. Continuous Integration

The planned GitHub Actions workflow
will perform:

1. Repository checkout.
2. Python environment setup.
3. Validation dependency installation.
4. Python syntax validation.
5. Reference example validation.
6. Test expectation reporting.

Workflow location:

```text
.github/workflows/validate.yml
```

The initial workflow will validate
SDNA structural descriptions.

SAP metadata conformance may be checked
separately using the SAP reference validator.

The two validation responsibilities
remain independent.

---

## 22. Security and Privacy

Structural metadata must be treated
as untrusted input.

SDNA records may contain inaccurate
or misleading structural descriptions.

Implementations should not execute
commands contained in metadata strings.

Local structural validation should not
require network access.

Publishers should avoid including:

- Authentication credentials.
- Private operational details.
- Sensitive personal information.
- Confidential system boundaries.
- Restricted internal architecture information.

SDNA conformance does not establish
security certification or actual
operational compliance.

---

## 23. Non-Goals

SDNA v0.1 intentionally excludes:

- Central structural registries.
- Global identifier resolution.
- Automatic code generation.
- Automatic diagram generation.
- Structural execution engines.
- AI agent orchestration.
- Runtime boundary enforcement.
- Formal logical verification.
- Behavioral simulation.
- Automatic structural optimization.
- Structural equivalence determination.
- Structural mutation.
- Structural inheritance algorithms.
- Cryptographic structural fingerprints.
- Economic valuation.
- Royalty calculation.

These functions may be explored by
future versions or independent protocols.

SDNA remains a minimal structural
description layer.

---

## 24. Proposed Roadmap

| Version | Focus |
| --- | --- |
| v0.1 | Basic Structural Description |
| v0.2 | Structural Comparison |
| v0.3 | Structural Lineage and Inheritance |
| v0.4 | Structural Reconfiguration |
| v0.5 | Structural Compatibility Evaluation |
| v1.0 | Stable Structural Interoperability |

### v0.1 — Basic Structural Description

- Purpose representation.
- Component representation.
- Directed connections.
- Explicit boundaries.
- Design principles.
- JSON Schema.
- Local semantic validation.
- Optional SAP integration.

### Future Directions

Potential future capabilities include:

- Comparing two structural descriptions.
- Identifying component-level differences.
- Comparing connection topologies.
- Tracking structural revisions.
- Describing structural derivations.
- Evaluating structural compatibility.

Future development will be guided by
experimental results and demonstrated needs.

Feature expansion is not an objective
by itself.

---

## 25. Structural Reuse

One long-term objective of SDNA is to
support structural reuse.

A reusable structure may be applied
to different intellectual domains.

For example:

```text
Observation
     |
     v
Hypothesis
     |
     v
Evaluation
     |
     v
Revision
```

This abstract structure may appear in:

- Scientific research.
- AI reasoning.
- Engineering design.
- Organizational decision-making.
- Educational activities.

The subject matter may differ while
some structural characteristics remain similar.

However, structural similarity does not
automatically establish semantic equivalence
or equal effectiveness.

SDNA v0.1 provides descriptive foundations
for future structural comparison.

It does not implement automated
similarity evaluation.

---

## 26. Specification Status

| Property | Value |
| --- | --- |
| Protocol | Structural DNA Lite |
| Abbreviation | SDNA |
| Target Release | v0.1.0 |
| Metadata Format | structural-dna/0.1 |
| Serialization | JSON |
| Development Stage | Experimental Specification |
| Central Registry | Not Required |
| SAP Integration | Optional |
| Runtime Execution | Outside Scope |
| License | MIT |

SDNA v0.1 is an experimental specification
under development.

The README provides an architectural overview.

The formal specification and JSON Schema
will define the normative requirements.

Backward compatibility is not guaranteed
during the experimental development phase.

---

## 27. Contributing

Contributions are welcome in areas such as:

- Structural vocabulary.
- Metadata representation.
- Schema design.
- Boundary representation.
- Structural consistency validation.
- Example structural descriptions.
- Documentation.
- SAP interoperability.
- Experimental adoption.

Contributions do not need to involve
software implementation.

Questions, structural proposals, reviews,
and validation results are recognized
as intellectual contributions.

The primary objective is to improve
structural clarity without unnecessarily
increasing complexity.

---

## 28. License

This project is intended to be released
under the MIT License.

See [LICENSE](LICENSE) for details
once the license file is included.

The protocol license does not automatically
determine the licensing conditions of
structures described using SDNA.

Each described structure remains subject
to its applicable licensing conditions.

---

## 29. Japanese Overview

### Structural DNA Lite（SDNA）とは

Structural DNA Liteは、知的構造を構成する
基本情報を、人間とAIが共通形式で読み取れるように
記述するための軽量プロトコルである。

知的構造は、コードとして実装される以前から
存在する。

アーキテクチャ、推論モデル、制御構造、
知識循環モデルなどは、実装とは独立して
記述することができる。

SDNA v0.1では、知的構造を五つの基本要素で
表現する。

- Purpose：目的
- Components：構成要素
- Connections：接続関係
- Boundaries：境界
- Principles：設計原則

### SAPとの役割分担

Structural Asset Protocol（SAP）は、
知的資産の識別・来歴・貢献・資産間関係を
記述する共通基盤である。

Structural DNA Liteは、その知的資産に
含まれる内部構造を記述する。

SAPが資産の外部属性を記述するなら、
SDNAは構造の内部属性を記述する。

両者は独立したプロトコルであり、
必要に応じて接続することができる。

### v0.1の設計範囲

SDNA v0.1では、構造記述とローカル整合性検証に
対象を限定する。

構造の自動生成、組み換え、実行、最適化、
動作保証などは対象外とする。

また、複数の構成要素による循環構造を許容する。

構造を記述することと、
構造が実際に機能することは異なる。

この境界を維持することで、
最小限の構造記述基盤としての独立性を保つ。

---

## 30. Final Statement

A question provides direction.

A concept provides meaning.

A structure provides organization.

A protocol provides operational order.

An implementation provides functionality.

Validation provides new knowledge.

```text
QuestionTube
Describes the evolution of questions.

Concept Protocol
Describes reusable concepts.

Structural DNA Lite
Describes intellectual structures.

Structural Asset Protocol
Describes intellectual asset identity and lineage.
```

Knowledge can be shared not only through
documents and executable code, but also
through reusable structural descriptions.

> Describe the structure before expanding
> the implementation.

---

**Structural DNA Lite**

**SDNA v0.1.0 — Experimental Specification**
