# Structural DNA Lite Specification

## SDNA v0.1

| Property | Value |
| --- | --- |
| Protocol | Structural DNA Lite |
| Abbreviation | SDNA |
| Specification Version | 0.1 |
| Target Release | 0.1.0 |
| Schema Identifier | structural-dna/0.1 |
| Status | Experimental |
| Encoding | UTF-8 |
| Serialization | JSON |
| SAP Integration | Optional |
| License | MIT |

---

## 1. Abstract

Structural DNA Lite (SDNA) defines a minimal,
machine-readable format for describing the internal
organization of intellectual structures.

An intellectual structure may exist independently
of its executable implementation.

SDNA represents structures through five fundamental
elements:

- Purpose
- Components
- Connections
- Boundaries
- Principles

These elements provide a common foundation for
describing, sharing, examining, and potentially
reusing intellectual structures.

SDNA v0.1 is limited to structural description
and local conformance validation.

It does not define structural execution,
automatic optimization, or runtime enforcement.

The term "DNA" is used as an engineering metaphor
for reusable structural information.

No biological equivalence is implied.

---

## 2. Normative Language

The following terms define normative requirements.

| Term | Meaning |
| --- | --- |
| MUST | Mandatory requirement. |
| MUST NOT | Mandatory prohibition. |
| SHOULD | Recommended requirement. |
| SHOULD NOT | Recommended avoidance. |
| MAY | Optional behavior. |

Examples and explanatory diagrams are informative
unless explicitly identified as normative.

---

## 3. Scope

### 3.1 Included

SDNA v0.1 defines:

1. Structural metadata representation.
2. Logical structure identification.
3. Structure versioning.
4. Purpose representation.
5. Component representation.
6. Directed connection representation.
7. Boundary representation.
8. Design principle representation.
9. Local structural consistency validation.
10. Optional SAP metadata integration.

### 3.2 Excluded

SDNA v0.1 does not define:

- Central structural registration.
- Global identifier resolution.
- Automatic structural discovery.
- Automatic code generation.
- Automatic diagram generation.
- Structural execution engines.
- AI agent orchestration.
- Runtime boundary enforcement.
- Behavioral simulation.
- Formal logical verification.
- Automatic structural optimization.
- Structural equivalence determination.
- Structural mutation algorithms.
- Structural inheritance algorithms.
- Cryptographic structural fingerprints.
- Intellectual property verification.
- Economic valuation.
- Royalty calculation.

These functions MAY be provided by future versions
or independent complementary protocols.

---

## 4. Design Principles

### 4.1 Minimalism

SDNA SHOULD describe only the essential information
required to represent an intellectual structure.

Unnecessary implementation details SHOULD be
maintained separately.

### 4.2 Independence

A structural description MUST NOT require
an executable implementation.

SDNA MUST remain independent of particular AI models,
programming languages, and execution environments.

### 4.3 Interoperability

Structural metadata MUST use a documented,
machine-readable representation.

### 4.4 Boundary Awareness

SDNA MUST support explicit descriptions of
component-level constraints.

A declared boundary MUST NOT be interpreted
as proof of operational enforcement.

### 4.5 Reusability

Structural descriptions SHOULD be maintained
in a form suitable for examination, sharing,
and potential reuse.

Structural reuse MUST remain subject to
applicable licensing conditions.

### 4.6 Non-Intrusiveness

SDNA SHOULD be introduced without unnecessary
modifications to existing implementations.

### 4.7 Verifiability

SDNA MUST distinguish structural conformance
from actual behavioral compliance.

Successful structural validation MUST NOT
be interpreted as a guarantee of operational
safety or effectiveness.

---

## 5. Structural Model

SDNA represents an intellectual structure
using the following abstract model:

```text
S = (P, C, E, B, R)
```

Where:

| Symbol | Element | Description |
| --- | --- | --- |
| P | Purpose | Intended objective of the structure. |
| C | Components | Identifiable structural elements. |
| E | Connections | Directed relationships between components. |
| B | Boundaries | Constraints associated with components. |
| R | Principles | Declared structural design commitments. |

The connection model may be represented as
a directed, labeled graph.

```text
G = (C, E)
```

Each connection is represented by:

```text
e = (source, target, type)
```

Both source and target MUST identify
components belonging to C.

Each boundary is represented by:

```text
b = (component, constraint)
```

The boundary component MUST belong to C.

This model describes structural organization.

It does not define execution order,
state transitions, or behavioral semantics.

The five-element representation is a practical
minimum model rather than a universal theory
of intellectual structures.

---

## 6. Serialization

SDNA metadata MUST be serialized as JSON.

Documents MUST:

- Use UTF-8 encoding.
- Contain exactly one top-level JSON object.
- Contain no duplicate JSON member names.
- Use standard JSON values.
- Conform to the SDNA v0.1 JSON Schema.
- Satisfy all applicable semantic requirements.

Documents MUST NOT contain:

- JSON comments.
- Trailing commas.
- NaN values.
- Positive or negative Infinity values.
- Undefined values.

JSON object member ordering has no semantic meaning.

Array ordering has no normative semantic meaning
in SDNA v0.1.

An implementation MUST NOT infer execution order
solely from array ordering.

---

## 7. Top-Level Metadata Structure

Each SDNA document MUST describe exactly
one logical intellectual structure.

The following nine top-level fields are required.

| Field | Type | Required |
| --- | --- | --- |
| schema | string | Yes |
| structure_id | string | Yes |
| version | string | Yes |
| title | string | Yes |
| purpose | string | Yes |
| components | array | Yes |
| connections | array | Yes |
| boundaries | array | Yes |
| principles | array | Yes |

The `components` array MUST contain
at least one component.

The following arrays MAY be empty:

- connections
- boundaries
- principles

Unknown top-level fields MUST be rejected.

Unknown fields within defined nested objects
MUST also be rejected.

Additional domain-specific information MAY
be stored in separate documents.

---

## 8. Schema Identification

The `schema` field identifies the
structural metadata format.

For SDNA v0.1, its value MUST be:

```json
{
  "schema": "structural-dna/0.1"
}
```

Validators MUST reject unsupported schema identifiers.

The metadata format version is independent
of the structure version.

For example:

```json
{
  "schema": "structural-dna/0.1",
  "version": "2.0.0"
}
```

This combination is valid.

The structure may evolve independently
of the SDNA metadata format.

The application-level `schema` field is not
a replacement for the JSON Schema dialect
declaration.

---

## 9. Structure Identity

### 9.1 Identifier Format

The `structure_id` field MUST contain
a non-empty logical structure identifier.

SDNA v0.1 identifiers MUST:

- Contain lowercase ASCII letters,
  digits, or hyphens.
- Begin with a lowercase ASCII letter or digit.
- End with a lowercase ASCII letter or digit.
- Contain at least one character.

The entire identifier MUST match
the following pattern:

```regex
^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$
```

Validators MUST reject whitespace,
line breaks, and characters outside
the permitted syntax.

### 9.2 Valid Identifiers

```text
question-centric-ai
adaptive-reasoning
boundary-formation
wind-reasoning-model
structure-001
a
```

### 9.3 Invalid Identifiers

```text
Question-Centric-AI
question_centric_ai
-question
question-
question centric ai
structure/001
```

### 9.4 Identity Persistence

A structure identifier SHOULD remain stable
across ordinary revisions of the same
logical structure.

An independently developed structure SHOULD
receive a distinct identifier within the
relevant publication context.

SDNA does not define an automated method
for determining whether two structures
represent the same logical entity.

### 9.5 Identity Limitations

SDNA structure identifiers do not establish:

- Global uniqueness.
- Legal ownership.
- Authorship.
- Structural equivalence.
- Cryptographic content identity.

Global intellectual asset identity MAY be
described separately using SAP.

---

## 10. Structure Versioning

The `version` field MUST contain a restricted
three-component numeric version string.

```text
MAJOR.MINOR.PATCH
```

Each component MUST be a non-negative
decimal integer.

Leading zeroes MUST NOT be used unless
the component is exactly zero.

The entire version string MUST match:

```regex
^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$
```

### 10.1 Valid Versions

```text
0.1.0
1.0.0
2.3.4
0.0.1
```

### 10.2 Invalid Versions

```text
v0.1.0
1.0
01.2.3
1.0.0-beta
1.0.0+build
latest
```

SDNA uses a restricted numeric version
format rather than full Semantic Versioning.

SDNA v0.1 does not impose domain-specific
compatibility semantics on version changes.

The combination of `structure_id` and `version`
is not a cryptographic content identifier.

---

## 11. Descriptive Metadata

### 11.1 Title

The `title` field MUST contain
a non-empty string.

It SHOULD provide a concise,
human-readable structure name.

Example:

```json
{
  "title": "Question-Centric AI"
}
```

### 11.2 Purpose

The `purpose` field MUST contain
a non-empty string.

It SHOULD describe why the structure exists
or what objective it is intended to support.

Example:

```json
{
  "purpose": "Support human-defined questions within explicit reasoning boundaries."
}
```

A purpose declaration does not establish
that the objective is achievable,
desirable, or successfully implemented.

### 11.3 Non-Empty Strings

Every field defined as a non-empty string
MUST contain at least one non-whitespace
character.

Whitespace-only strings MUST be rejected.

For reference validation, whitespace is
determined using Python's Unicode-aware
string whitespace semantics.

### 11.4 Language

SDNA does not require a particular
natural language for descriptive fields.

Unicode text MAY be used.

Example:

```json
{
  "title": "問い中心AI",
  "purpose": "人間が定義した問いを明示的な境界内で支援する。"
}
```

Structured multilingual objects are
outside the scope of SDNA v0.1.

---

## 12. Components

The `components` field MUST contain
an array of component objects.

The array MUST contain at least one component.

A component represents an identifiable
element within the current structure.

Components MAY represent:

- Human participants.
- AI agents.
- Controllers.
- Evaluation layers.
- Functional modules.
- Abstract processing stages.
- Information stores.
- Organizational units.

SDNA does not require components to
correspond to executable software objects.

### 12.1 Component Object

Each component object MUST contain:

| Field | Type | Required |
| --- | --- | --- |
| id | string | Yes |
| role | string | Yes |

Unknown component fields MUST be rejected.

Example:

```json
{
  "id": "reasoner",
  "role": "reasoning_execution"
}
```

### 12.2 Component Identifier

The `id` field MUST follow the same
identifier syntax defined in Section 9.1.

Component identifiers are local to
the current structural document.

They MUST be unique within that document.

Example:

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

### 12.3 Component Role

The `role` field MUST contain
a non-empty descriptive string.

Roles MAY use natural language
or domain-specific descriptive labels.

SDNA v0.1 does not define a
mandatory controlled role vocabulary.

Illustrative roles include:

```text
intent_definition
boundary_management
reasoning_execution
result_evaluation
information_storage
resource_allocation
```

Different components MAY have the same role.

Role equality does not establish
functional equivalence.

### 12.4 Duplicate Component Identifiers

Two component objects MUST NOT
have the same identifier.

The following example is invalid:

```json
{
  "components": [
    {
      "id": "agent-a",
      "role": "reasoning_execution"
    },
    {
      "id": "agent-a",
      "role": "result_evaluation"
    }
  ]
}
```

Different role values do not make
duplicate component identifiers distinct.

---

## 13. Connections

The `connections` field MUST contain
an array of directed connection objects.

The array MAY be empty.

Connections describe relationships
between structural components.

They do not automatically execute
operations or transfer information.

### 13.1 Connection Object

Each connection object MUST contain:

| Field | Type | Required |
| --- | --- | --- |
| source | string | Yes |
| target | string | Yes |
| type | string | Yes |

Unknown connection fields MUST be rejected.

Example:

```json
{
  "source": "human",
  "target": "controller",
  "type": "directs"
}
```

### 13.2 Connection Direction

Every connection is directed
from source to target.

```text
Source
   |
   | type
   v
Target
```

The reverse connection is not
automatically implied.

Bidirectional relationships MUST be
represented by two directed connections.

Example:

```json
{
  "connections": [
    {
      "source": "agent-a",
      "target": "agent-b",
      "type": "provides"
    },
    {
      "source": "agent-b",
      "target": "agent-a",
      "type": "feedback"
    }
  ]
}
```

### 13.3 Connection Endpoints

The `source` and `target` fields MUST
follow the component identifier syntax.

Both identifiers MUST reference
components defined in the current document.

External component references are
outside the scope of SDNA v0.1.

The following example is invalid
if `unknown-agent` is not defined
in the components array:

```json
{
  "source": "human",
  "target": "unknown-agent",
  "type": "directs"
}
```

### 13.4 Connection Type

The `type` field MUST contain
a non-empty descriptive string.

SDNA v0.1 uses an open descriptive
connection vocabulary.

Illustrative values include:

| Type | Intended Meaning |
| --- | --- |
| directs | Provides direction or intent. |
| constrains | Applies a constraint. |
| provides | Supplies information or results. |
| reports | Returns information or observations. |
| evaluates | Performs evaluation. |
| coordinates | Coordinates another component. |
| transfers | Transfers information or resources. |
| feedback | Provides feedback. |

These values are illustrative.

Other non-empty descriptive labels MAY be used.

SDNA validators MUST NOT reject a connection
solely because its type is absent from
this illustrative vocabulary.

### 13.5 Direct Self-Connections

A component MUST NOT connect directly
to itself in SDNA v0.1.

The following example is invalid:

```json
{
  "source": "reasoner",
  "target": "reasoner",
  "type": "feedback"
}
```

This prohibition applies regardless
of the connection type.

It is a deliberate restriction of the
minimal v0.1 conformance profile.

It does not imply that self-loops are
invalid in all structural models.

### 13.6 Duplicate Connections

A connection is locally identified by
the following triple:

```text
(source, target, type)
```

The same triple MUST NOT appear
more than once in a structural document.

The following example is invalid:

```json
{
  "connections": [
    {
      "source": "agent-a",
      "target": "agent-b",
      "type": "provides"
    },
    {
      "source": "agent-a",
      "target": "agent-b",
      "type": "provides"
    }
  ]
}
```

Multiple connection types between
the same two components MAY exist.

Example:

```json
{
  "connections": [
    {
      "source": "agent-a",
      "target": "agent-b",
      "type": "provides"
    },
    {
      "source": "agent-a",
      "target": "agent-b",
      "type": "coordinates"
    }
  ]
}
```

Connection type comparison is case-sensitive.

SDNA v0.1 does not perform semantic
normalization of connection labels.

### 13.7 Connection Limitations

A connection does not independently establish:

- Actual information flow.
- Execution order.
- Runtime dependency.
- Permission delegation.
- Communication reliability.
- Causal effectiveness.

These properties require additional
domain-specific definitions or
implementation-level verification.

---

## 14. Cyclic Structures

SDNA v0.1 permits cycles involving
two or more distinct components.

Examples:

```text
A --> B --> A
```

```text
A --> B --> C --> A
```

```text
Human
  |
  v
Controller
  |
  v
Reasoner
  |
  v
Evaluator
  |
  v
Human
```

Cyclic structures may represent:

- Feedback mechanisms.
- Iterative reasoning.
- Resource circulation.
- Human-AI collaboration.
- Evaluation and revision loops.
- Knowledge development cycles.

Validators MUST NOT reject an otherwise
conforming document solely because
its connection graph contains a cycle.

Direct self-connections remain prohibited.

SDNA v0.1 does not require detection of:

- Infinite execution.
- Deadlocks.
- Livelocks.
- Unstable feedback.
- Non-terminating reasoning.
- Resource exhaustion.

Structural cycles and execution cycles
are distinct concepts.

A structurally valid cycle does not
guarantee safe or terminating behavior.

---

## 15. Boundaries

The `boundaries` field MUST contain
an array of boundary objects.

The array MAY be empty.

A boundary describes a constraint
associated with a component.

### 15.1 Boundary Object

Each boundary object MUST contain:

| Field | Type | Required |
| --- | --- | --- |
| component | string | Yes |
| constraint | string | Yes |

Unknown boundary fields MUST be rejected.

Example:

```json
{
  "component": "reasoner",
  "constraint": "Must remain within human-defined reasoning limits."
}
```

### 15.2 Boundary Component

The `component` field MUST follow
the component identifier syntax.

It MUST reference a component
defined in the current document.

A boundary targeting an undefined
component MUST be rejected.

### 15.3 Constraint Description

The `constraint` field MUST contain
a non-empty descriptive string.

Boundary descriptions MAY express:

- Authority restrictions.
- Permission limits.
- Resource budgets.
- Information access restrictions.
- Termination conditions.
- Operational constraints.
- Human approval requirements.

Example:

```json
{
  "boundaries": [
    {
      "component": "reasoner",
      "constraint": "Must not expand its own authority."
    },
    {
      "component": "reasoner",
      "constraint": "Must terminate when the reasoning budget is exhausted."
    }
  ]
}
```

A component MAY have multiple boundaries.

SDNA v0.1 does not require boundary
descriptions to use executable logic.

### 15.4 Empty Boundary Arrays

The following representation is valid:

```json
{
  "boundaries": []
}
```

An empty boundaries array means that
no boundaries have been recorded
in the current document.

It MUST NOT be interpreted as proof
that the structure is unrestricted,
safe, or free from external constraints.

### 15.5 Boundary Consistency

SDNA v0.1 does not perform semantic
conflict detection between natural-language
constraint descriptions.

Identical boundary entries MAY be accepted,
although publishers SHOULD avoid
unnecessary duplication.

The protocol does not automatically
resolve conflicting boundaries.

### 15.6 Boundary Enforcement

SDNA describes boundaries.

It does not enforce them.

```text
Boundary Declaration
        |
        v
Structural Metadata
        |
        v
External Implementation
        |
        v
Runtime Enforcement
```

Actual enforcement remains the responsibility
of the relevant implementation.

A valid boundary description MUST NOT
be interpreted as proof of compliance.

---

## 16. Design Principles

The `principles` field MUST contain
an array of non-empty strings.

The array MAY be empty.

Design principles represent declared
structural commitments that SHOULD
be preserved during implementation
or revision.

Example:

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

### 16.1 Principle Uniqueness

Exact duplicate principle strings
MUST be rejected.

Example of an invalid array:

```json
{
  "principles": [
    "Human-defined intent",
    "Human-defined intent"
  ]
}
```

Comparison is case-sensitive.

SDNA v0.1 does not require semantic
normalization, trimming, or logical
equivalence detection.

Publishers SHOULD avoid semantically
redundant principles.

### 16.2 Empty Principle Arrays

An empty principles array means that
no design principles have been
recorded in the document.

It does not imply the absence of
design commitments in the actual system.

### 16.3 Principle Limitations

SDNA does not automatically establish:

- Logical consistency between principles.
- Satisfaction of principles.
- Relative principle priority.
- Compatibility between principles
  and boundary descriptions.
- Actual implementation compliance.

Formal principle verification is
outside the scope of v0.1.

---

## 17. Minimal Structural Document

The following example demonstrates
a minimal conforming structural record.

```json
{
  "schema": "structural-dna/0.1",
  "structure_id": "minimal-structure",
  "version": "0.1.0",
  "title": "Minimal Structure",
  "purpose": "Demonstrate the minimum SDNA representation.",
  "components": [
    {
      "id": "component-a",
      "role": "primary_component"
    }
  ],
  "connections": [],
  "boundaries": [],
  "principles": []
}
```

A structure does not require multiple
components or connections to conform.

SDNA v0.1 MUST support this minimum
representation.

The example demonstrates syntactic
and structural minimality.

It does not imply practical usefulness.

---

## 18. Complete Structural Example

The following example represents
a hypothetical question-centric
AI architecture.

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

The example contains:

```text
Components:   4
Connections:  4
Boundaries:   1
Principles:   4
```

Its connection graph contains
a multi-component cycle.

The example is illustrative.

It does not represent an actual
completed AI implementation or
an experimentally verified system.

---

## 19. Relationship with SAP

Structural DNA Lite is designed
to complement the Structural Asset
Protocol (SAP).

SAP describes intellectual asset metadata.

SDNA describes internal structural organization.

| Responsibility | SAP | SDNA |
| --- | --- | --- |
| Logical asset identity | Yes | No |
| Creator attribution | Yes | No |
| Contributor attribution | Yes | No |
| Asset provenance | Yes | No |
| Cross-asset relationships | Yes | No |
| Local structure identity | No | Yes |
| Structural purpose | No | Yes |
| Internal components | No | Yes |
| Internal connections | No | Yes |
| Structural boundaries | No | Yes |
| Design principles | No | Yes |

The two protocols MUST remain independently
usable within their respective scopes.

SDNA conformance MUST NOT require
SAP metadata.

SAP integration MAY be introduced
as a separate descriptive layer.

---

## 20. Dual-Layer Representation

A repository MAY maintain both
SAP and SDNA metadata.

Example:

```text
repository/
├── .sap/
│   └── asset.json
└── examples/
    └── structure.json
```

The SAP record describes a logical
intellectual asset.

The SDNA record describes the internal
organization of an intellectual structure.

These records do not necessarily
describe the same logical entity.

For example:

```text
SAP Asset
Structural DNA Lite Protocol

SDNA Structure
Question-Centric AI Example
```

The repository itself may be classified
as a `Protocol` asset under SAP while
containing one or more SDNA examples.

SDNA v0.1 does not require the SAP
asset identifier to match the SDNA
structure identifier.

A formal mapping between individual
SAP and SDNA records is outside
the scope of v0.1.

---

## 21. SAP Experimental Adoption

The reference SDNA repository is intended
to participate in the SAP experimental
adoption initiative.

Proposed SAP metadata path:

```text
.sap/asset.json
```

Proposed SAP asset identity:

```text
urn:sap:samuraiwriter7:structural-dna-lite
```

Proposed asset classification:

```text
Protocol
```

The repository MAY declare adoption
of SAP using:

```json
{
  "type": "adopts",
  "target": "urn:sap:samuraiwriter7:structural-asset-protocol",
  "status": "declared"
}
```

This relationship describes adoption
of SAP as a metadata layer.

It does not establish a mandatory
runtime dependency.

The SAP metadata record MUST conform
to the applicable SAP specification
if SAP conformance is claimed.

The SDNA reference validator does not
validate SAP asset metadata.

SAP metadata SHOULD be validated
using an independent SAP validator.

---

## 22. Structural Representation and Graph Model

An SDNA connection graph is a directed,
labeled graph.

The graph MAY contain:

- Isolated components.
- Multiple connected regions.
- Multiple incoming connections.
- Multiple outgoing connections.
- Multiple connection types.
- Cycles involving distinct components.

The graph MUST NOT contain:

- Undefined connection endpoints.
- Direct self-connections.
- Duplicate connection triples.

Global graph connectivity is not required.

The graph may therefore represent
independent or partially connected
structural elements.

SDNA v0.1 does not determine whether
isolated components are intentional,
unnecessary, or incomplete.

Such judgments remain outside
local conformance validation.

---

## 23. Local Validation Model

SDNA uses strict JSON parsing followed
by two primary validation stages.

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

### 23.1 Strict JSON Parsing

The parser MUST verify:

- UTF-8 decoding.
- Standard JSON syntax.
- Absence of duplicate member names.
- Absence of non-standard JSON constants.

File access failures MUST be distinguished
from document conformance failures.

### 23.2 Schema Validation

The reference JSON Schema MUST describe:

- Required top-level fields.
- Accepted data types.
- Supported schema identifier.
- Structure identifier syntax.
- Version syntax.
- Non-empty title and purpose.
- Component object structure.
- Minimum component count.
- Component identifier syntax.
- Component role representation.
- Connection object structure.
- Connection endpoint syntax.
- Connection type representation.
- Boundary object structure.
- Boundary component syntax.
- Non-empty constraint descriptions.
- Principle array representation.
- Unknown field restrictions.

The reference schema SHOULD use
JSON Schema Draft 2020-12.

Schema location:

```text
schemas/structure.schema.json
```

### 23.3 Semantic Validation

Semantic validation MUST enforce:

- Component identifier uniqueness.
- Existence of connection sources.
- Existence of connection targets.
- Direct self-connection prohibition.
- Connection triple uniqueness.
- Existence of boundary components.
- Non-empty descriptive strings.
- Principle uniqueness.
- Complete identifier and version
  matching where necessary.

Semantic validation SHOULD be performed
after successful schema validation.

The validator MUST enforce all applicable
normative requirements regardless of
which validation stage performs the check.

### 23.4 Offline Validation

Local structural validation MUST NOT
require network access.

Validators MUST NOT automatically
retrieve external references.

The reference schema SHOULD avoid
external schema dependencies.

Dependency installation may occur
before local validation begins.

---

## 24. Validation Rules Registry

The following rule identifiers provide
a common diagnostic reference.

| Rule ID | Requirement |
| --- | --- |
| SDNA-001 | Document is valid UTF-8 JSON. |
| SDNA-002 | Top-level value is a JSON object. |
| SDNA-003 | Duplicate JSON member names are rejected. |
| SDNA-004 | Metadata format is supported. |
| SDNA-005 | Required fields and data types are valid. |
| SDNA-006 | Unknown fields are rejected. |
| SDNA-007 | Structure identifier and version are valid. |
| SDNA-008 | Title and purpose are non-empty. |
| SDNA-009 | Component definitions are valid and at least one component exists. |
| SDNA-010 | Component identifiers are unique. |
| SDNA-011 | Connection definitions are valid. |
| SDNA-012 | Connection source and target components exist. |
| SDNA-013 | Direct self-connections are rejected. |
| SDNA-014 | Duplicate connection triples are rejected. |
| SDNA-015 | Boundary definitions are valid and boundary components exist. |
| SDNA-016 | Design principles are non-empty and unique. |

Rule identifiers SHOULD be included
in reference validator diagnostics.

A particular diagnostic serialization
format is not required.

A single violation MAY be associated
with more than one relevant rule.

---

## 25. Reference Validator

The reference validator is located at:

```text
scripts/validate.py
```

It SHOULD support two execution modes.

### 25.1 Reference Example Suite Mode

```bash
python scripts/validate.py
```

This mode validates the reference
positive and negative examples.

The suite MUST succeed only when
all test expectations are satisfied.

### 25.2 Single Structure Validation Mode

```bash
python scripts/validate.py examples/structure.json
```

This mode validates the specified
SDNA document independently.

The document MAY be located outside
the reference repository.

### 25.3 Diagnostics

The validator SHOULD report:

- Document name.
- Conformance result.
- Relevant validation rule identifiers.
- Locations of detected violations.
- Human-readable diagnostic messages.

Example:

```text
[FAIL] invalid-structure.json
  [SDNA-012] $.connections[0].target:
    Undefined component identifier.
```

A validator SHOULD collect multiple
independent violations when doing so
is structurally safe.

---

## 26. Conformance Results

A structural document MUST satisfy
all applicable normative requirements
to be considered conforming.

The reference validator SHOULD report:

```text
PASS
FAIL
```

### 26.1 PASS

PASS indicates that the document
satisfies the implemented SDNA
conformance rules.

PASS does not establish structural
effectiveness or implementation compliance.

### 26.2 FAIL

FAIL indicates that one or more
conformance requirements were not met.

The validator SHOULD identify
the relevant violations.

### 26.3 Operational Failure

Operational failures include:

- Missing input file.
- Unreadable input file.
- Missing reference schema.
- Invalid reference schema.
- Missing validator dependency.
- Internal validator error.

Operational failure MUST NOT be
treated as successful validation.

An intentionally invalid test fixture
MUST NOT be counted as successfully
rejected solely because an operational
failure occurred.

---

## 27. Reference Example Suite

The reference repository defines
one positive example and one
intentionally invalid example.

| File | Expected Result |
| --- | --- |
| examples/structure.json | PASS |
| examples/invalid-structure.json | FAIL |

### 27.1 Positive Example

The positive example MUST:

- Contain all required metadata fields.
- Define valid components.
- Define valid directed connections.
- Include valid boundary descriptions.
- Include valid design principles.
- Include a multi-component cycle.

The cycle MUST NOT cause rejection.

### 27.2 Negative Example

The negative example MUST be
a readable JSON document containing
intentional conformance violations.

The reference negative example
SHOULD pass structural schema validation
while violating the following semantic rules:

| Rule ID | Intended Violation |
| --- | --- |
| SDNA-010 | Duplicate component identifier. |
| SDNA-012 | Undefined connection endpoint. |
| SDNA-013 | Direct self-connection. |
| SDNA-014 | Duplicate connection triple. |
| SDNA-015 | Undefined boundary component. |

The duplicate component entries SHOULD
use different role values so that
identifier duplication is distinct
from complete object duplication.

The reference schema SHOULD leave
connection triple uniqueness to
semantic validation.

This allows the negative example
to reach the semantic validation stage.

### 27.3 Test Expectations

The reference validator MUST accept
the positive example.

The reference validator MUST reject
the negative example.

The reference suite SHOULD confirm
the intended negative rule violations.

An unrelated schema violation alone
SHOULD NOT satisfy the negative
fixture expectation.

### 27.4 Coverage Limitations

The two reference examples constitute
a minimal conformance demonstration.

They do not exhaustively test
all sixteen validation rules.

Additional targeted tests MAY be
introduced in future revisions.

---

## 28. Exit Status

The reference validator MUST use
the following exit codes.

| Code | Meaning |
| --- | --- |
| 0 | Validation or expected suite execution succeeded. |
| 1 | Conformance failure or test expectation mismatch. |
| 2 | Operational or invocation failure. |

### 28.1 Single Document Mode

```text
Conforming document:      0
Non-conforming document:  1
Operational failure:      2
```

### 28.2 Example Suite Mode

```text
All expectations satisfied:  0
Expectation mismatch:        1
Operational failure:         2
```

The expected rejection of the
negative example is a successful
suite-level test outcome.

---

## 29. Continuous Integration

The reference repository SHOULD
provide automated validation.

Recommended workflow location:

```text
.github/workflows/validate.yml
```

The workflow SHOULD:

1. Check out the repository.
2. Configure a supported Python environment.
3. Install the required dependencies.
4. Check Python syntax.
5. Execute the reference example suite.
6. Report the validation result.

The workflow SHOULD execute:

```bash
python scripts/validate.py
```

CI MUST fail when:

- The positive example is rejected.
- The negative example is accepted.
- A required example is missing.
- The reference schema cannot be loaded.
- An operational validator error occurs.

The SDNA workflow MAY be supplemented
by separate SAP metadata validation.

SAP validation MUST NOT replace
SDNA structural validation.

Successful CI does not establish
runtime safety or actual system behavior.

---

## 30. Structural Reuse

SDNA is intended to provide a foundation
for future structural reuse.

A structural description MAY be
referenced or adapted for different
intellectual domains.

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

Similar structural patterns may
appear in:

- Scientific research.
- Engineering.
- AI reasoning.
- Education.
- Organizational decision-making.

However, structural resemblance
does not establish semantic equivalence.

SDNA v0.1 does not implement:

- Structural matching.
- Similarity scoring.
- Automatic structural composition.
- Structural transformation.
- Automated compatibility evaluation.

These capabilities remain potential
future development areas.

---

## 31. Security Considerations

SDNA metadata MUST be treated
as untrusted input.

Potential risks include:

- False structural descriptions.
- Misleading boundary declarations.
- Fabricated design commitments.
- Malformed JSON documents.
- Excessively large metadata documents.
- Malicious content in descriptive strings.
- Misinterpretation of connections
  as executable instructions.

Implementations SHOULD apply
reasonable resource limits.

Validators MUST NOT execute
commands or code contained in
metadata strings.

Connection labels and component roles
MUST be treated as descriptive data
during local validation.

Boundary and principle strings
MUST NOT be automatically interpreted
as trusted runtime instructions.

SDNA conformance MUST NOT be
interpreted as security certification.

---

## 32. Privacy Considerations

Structural metadata may be stored
in publicly accessible repositories.

Publishers SHOULD avoid including:

- Passwords.
- Authentication credentials.
- Sensitive personal identifiers.
- Confidential architectural details.
- Restricted operational information.
- Private resource configurations.

Publishers SHOULD consider the persistence
of information stored in version
control systems.

SDNA v0.1 does not provide:

- Confidentiality enforcement.
- Access control mechanisms.
- Consent management.
- Personal information deletion procedures.

These responsibilities remain outside
the structural description protocol.

---

## 33. Legal and Economic Neutrality

SDNA describes intellectual structures.

It does not independently establish:

- Legal authorship.
- Copyright ownership.
- Patent rights.
- Licensing permissions.
- Economic value.
- Compensation entitlement.

Structural similarity does not
establish legal derivation.

A structural description does not
automatically grant permission to
reuse its intellectual content.

Applicable licenses and legal conditions
remain independent of SDNA conformance.

SDNA MUST NOT require participation
in an economic system.

Optional economic systems MAY use
SDNA metadata without becoming
part of the SDNA protocol.

---

## 34. Extensibility

SDNA v0.1 uses a closed metadata structure.

Unknown fields MUST be rejected.

This approach supports predictable
validation during the experimental phase.

The connection type and component
role vocabularies remain open.

Future versions MAY introduce:

- Structured component attributes.
- Typed connection properties.
- Explicit input and output interfaces.
- Structured boundary conditions.
- Conditional relationships.
- Structural comparison metadata.
- Structural lineage.
- Structural transformation rules.
- Extension containers.
- Formal SAP-to-SDNA mappings.

Such additions MUST be introduced
through explicit specification revisions.

Existing SDNA v0.1 documents SHOULD NOT
be silently reinterpreted using
incompatible future rules.

---

## 35. Protocol Versioning

SDNA format versions and structure
versions are independent.

Example:

```text
Protocol Format: structural-dna/0.1
Structure ID:    question-centric-ai
Structure Version: 2.1.0
```

A validator supporting only SDNA v0.1
MUST reject unsupported format identifiers.

Future implementations MAY support
multiple SDNA format versions.

Migration procedures are outside
the scope of v0.1.

---

## 36. Development Roadmap

The following roadmap is informative
and subject to experimental results.

| Version | Primary Focus |
| --- | --- |
| v0.1 | Basic Structural Description |
| v0.2 | Structural Comparison |
| v0.3 | Structural Lineage and Inheritance |
| v0.4 | Structural Reconfiguration |
| v0.5 | Structural Compatibility Evaluation |
| v1.0 | Stable Structural Interoperability |

### v0.1 — Basic Structural Description

- Five fundamental structural elements.
- Local structure identity.
- Structure versioning.
- Directed connections.
- Component-level boundaries.
- Design principle representation.
- JSON Schema validation.
- Local semantic validation.
- Optional SAP integration.

### v0.2 — Structural Comparison

Potential capabilities:

- Component-level differences.
- Connection-level differences.
- Boundary-level differences.
- Structural revision comparison.

### v0.3 — Structural Lineage and Inheritance

Potential capabilities:

- Structural derivation descriptions.
- Parent structure references.
- Inherited structural elements.
- Structural lineage tracking.

### v0.4 — Structural Reconfiguration

Potential capabilities:

- Component replacement descriptions.
- Connection reconfiguration.
- Structural transformation records.

### v0.5 — Structural Compatibility Evaluation

Potential capabilities:

- Interface compatibility.
- Boundary compatibility.
- Structural composition assessment.

### v1.0 — Stable Structural Interoperability

Potential capabilities:

- Stable structural interfaces.
- Documented compatibility mappings.
- Mature conformance testing.
- Cross-protocol interoperability guidance.

Future development SHOULD be guided
by demonstrated requirements rather
than unnecessary feature expansion.

---

## 37. Minimum Conformance Profile

An SDNA metadata producer is conforming
when its published SDNA documents satisfy
all applicable normative requirements.

An SDNA validator is conforming when it:

1. Performs strict JSON parsing.
2. Enforces the defined metadata structure.
3. Enforces identifier and version requirements.
4. Enforces component identifier uniqueness.
5. Validates connection endpoints.
6. Rejects direct self-connections.
7. Rejects duplicate connection triples.
8. Validates boundary component references.
9. Enforces principle string requirements.
10. Permits otherwise valid multi-component cycles.
11. Does not require network access.
12. Does not require SAP integration.
13. Distinguishes structural conformance
    from operational compliance.

The formal specification takes precedence
for protocol interpretation.

If the reference schema or validator
conflicts with this specification,
the conflict SHOULD be reported
and corrected.

---

## 38. Specification Summary

SDNA v0.1 defines:

```text
1 Metadata Format
5 Fundamental Structural Elements
7 Design Principles
9 Required Metadata Fields
16 Validation Rules
2 Reference Examples

0 Required Central Registries
0 Required Runtime Environments
0 Required Economic Systems
0 Required External Asset Resolutions
```

The protocol remains intentionally
limited to structural representation
and local conformance validation.

---

## 39. Final Principle

> Intellectual structures can be described,
> examined, shared, and reused independently
> of their executable implementations.

A question provides direction.

A concept provides meaning.

A structure provides organization.

A protocol provides operational order.

An implementation provides functionality.

Validation provides new knowledge.

Structural DNA Lite describes the
organization of intellectual structures.

Structural Asset Protocol describes
the identity and lineage of
intellectual assets.

Both protocols remain independently usable.

Together, they provide complementary
descriptive foundations for knowledge
sharing and structural reuse.

SDNA does not execute structures.

SDNA does not enforce boundaries.

SDNA does not certify intellectual value.

SDNA provides a minimal representation
through which structures can be described
before their implementations are expanded.

---

**End of Specification**

**Structural DNA Lite — SDNA v0.1**

**Experimental Specification**
