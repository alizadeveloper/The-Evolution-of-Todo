<!--
  Sync Impact Report (v0.1.0 → v1.0.0)
  ======================================
  Version change: 0.1.0 → 1.0.0

  Modified principles:
    - N/A (all new)

  Added sections:
    - Principle I: Spec-Driven Development (Mandatory)
    - Principle II: Agent Behavior Rules
    - Principle III: Phase Governance
    - Principle IV: Technology Constraints
    - Principle V: Quality Principles
    - Principle VI: Documentation & Traceability
    - Technology Stack (Section 2)
    - Development Workflow (Section 3)
    - Governance (Section 4)

  Removed sections:
    - N/A (initial creation)

  Templates requiring updates:
    - .specify/templates/plan-template.md ✅ No changes needed (Constitution Check section exists)
    - .specify/templates/spec-template.md ✅ No changes needed (existing structure aligns)
    - .specify/templates/tasks-template.md ✅ No changes needed (user story organization aligns)

  Follow-up TODOs:
    - None
-->

# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development (Mandatory)

All development MUST follow the Spec-Driven Development (SDD) methodology without exception:

- **No code without approved specs**: No agent or human MAY write production code until feature specifications have been created in `specs/<feature>/spec.md` and approved.
- **Mandatory workflow order**: All work MUST follow this sequence:
  1. Constitution (this file) - foundational rules
  2. Specifications - feature requirements in `specs/<feature>/spec.md`
  3. Plan - architectural decisions in `specs/<feature>/plan.md`
  4. Tasks - implementation tasks in `specs/<feature>/tasks.md`
  5. Implement - code execution via `/sp.implement`
- **Stage gates**: Each stage MUST be completed and approved before advancing to the next.
- **Artifacts as contracts**: Specifications, plans, and task lists are binding contracts between stakeholders and implementers.

**Rationale**: SDD ensures alignment, reduces rework, and creates auditable decision trails. Skipping stages introduces ambiguity and technical debt.

### II. Agent Behavior Rules

All AI agents operating on this codebase MUST adhere to these rules:

- **No manual coding by humans**: Humans provide intent and review; agents execute. Direct human coding bypasses traceability and violates the SDD contract.
- **No feature invention**: Agents MUST NOT add functionality not specified in approved specifications. If a gap is discovered, raise it via `/sp.clarify` before proceeding.
- **No deviation from specifications**: Implementation MUST match specifications exactly. Variations require specification amendment via `/sp.specify`.
- **Refinement at spec level, not code level**: When requirements change or ambiguities emerge, update the specification first. Code-level "flexibility" creates technical debt and inconsistency.
- **Explicit questioning**: When intent is unclear, agents MUST ask clarifying questions rather than make assumptions.

**Rationale**: Consistent behavior expectations enable reliable collaboration between humans and agents across the project lifecycle.

### III. Phase Governance

The Evolution of Todo project spans five phases. Each phase MUST be strictly scoped:

- **Phase isolation**: Each phase has its own specification in `specs/<phase-N>/`. Features defined in one phase MUST NOT leak into earlier phases.
- **Specification scope**: Phase N specifications define ONLY Phase N features. Future-phase features belong in future specifications.
- **Architecture evolution**: System architecture MAY evolve across phases, but ONLY through updated specifications and plans. Retroactive architectural changes to completed phases require formal amendment.
- **Phase completion criteria**: A phase is complete when:
  - All user stories are implemented
  - All acceptance tests pass
  - Documentation is updated
  - Stakeholder sign-off is recorded
- **Future-phase features**: Features intended for later phases MUST be documented as "out of scope" in current phase specifications with reference to future implementation.

**Rationale**: Phase isolation prevents scope creep, maintains focus, and enables predictable delivery schedules.

### IV. Technology Constraints

The following technology stack is mandated for the Evolution of Todo project:

- **Backend**: Python with FastAPI framework
- **ORM/Data Access**: SQLModel for database interactions
- **Database**: Neon DB (PostgreSQL-compatible managed database)
- **AI Integration**: OpenAI Agents SDK
- **Protocols**: Model Context Protocol (MCP)
- **Frontend** (Phase II+): Next.js
- **Containerization**: Docker
- **Orchestration** (Phase III+): Kubernetes
- **Messaging** (Phase IV+): Kafka
- **Distributed primitives** (Phase V): Dapr

**Constraint hierarchy**:
- Phase I: Python, FastAPI, SQLModel, Neon DB, OpenAI Agents SDK, MCP, Docker
- Phase II: Adds Next.js frontend
- Phase III: Adds Kubernetes
- Phase IV: Adds Kafka
- Phase V: Adds Dapr

**Rationale**: Constrained choices reduce decision fatigue and ensure stack coherence across phases.

### V. Quality Principles

All code and artifacts MUST meet these quality standards:

- **Clean architecture**: Separation of concerns with clear boundaries between layers (API, services, models, data access).
- **Stateless services**: Services SHOULD be stateless where possible for horizontal scalability and failure isolation.
- **Test coverage**: Unit tests for all business logic; integration tests for service interactions; contract tests for API boundaries.
- **Observability**: Structured logging, metrics, and tracing MUST be implemented from Phase I.
- **Error handling**: Explicit error taxonomy with documented recovery strategies. No silent failures.
- **Security by default**: Authentication and authorization enforced at API boundaries; secrets never hardcoded; input validation on all external interfaces.
- **Minimal complexity**: Prefer simple solutions over clever ones. YAGNI (You Aren't Gonna Need It) principles guide feature implementation.

**Rationale**: Quality principles prevent technical debt accumulation and ensure maintainability across the project lifecycle.

### VI. Documentation and Traceability

All decisions and work MUST be traceable:

- **Prompt History Records (PHRs)**: Every user interaction MUST be recorded in `history/prompts/` with full prompt text and response summary.
- **Architecture Decision Records (ADRs)**: Significant technical decisions MUST be documented in `history/adr/` using `/sp.adr` command.
- **Specification links**: All implementation artifacts MUST reference their governing specifications.
- **Audit trail**: Changes to specifications, plans, and constitutions MUST be versioned and attributable.

**Rationale**: Traceability enables learning, debugging, and future team onboarding.

## Technology Stack

### Core Infrastructure (Phase I)

- **Runtime**: Python 3.11+
- **Web Framework**: FastAPI (async-first, OpenAPI native)
- **Database**: SQLModel (SQLAlchemy + Pydantic integration)
- **Database Provider**: Neon DB (PostgreSQL, managed)
- **AI Framework**: OpenAI Agents SDK
- **Protocol**: Model Context Protocol (MCP)
- **Containerization**: Docker with Docker Compose for local development

### Frontend (Phase II)

- **Framework**: Next.js (React-based)
- **Styling**: Tailwind CSS (recommended)
- **State Management**: React Context or Zustand (Phase II decision)

### Operations (Phases III-V)

- **Container Orchestration**: Kubernetes
- **Message Broker**: Kafka
- **Distributed Primitives**: Dapr

### Development Tools

- **Linting**: ruff (Python), eslint (TypeScript)
- **Formatting**: black (Python), prettier (TypeScript)
- **Testing**: pytest (Python), Jest (TypeScript)
- **Type Checking**: mypy (Python), TypeScript strict mode

## Development Workflow

### SDD Workflow Stages

1. **Constitution** (`/sp.constitution`): Foundational rules and principles (this file)
2. **Specification** (`/sp.specify`): Feature requirements in `specs/<feature>/spec.md`
3. **Plan** (`/sp.plan`): Architectural decisions in `specs/<feature>/plan.md`
4. **Tasks** (`/sp.tasks`): Implementation tasks in `specs/<feature>/tasks.md`
5. **Implement** (`/sp.implement`): Execution via Red-Green-Refactor cycle

### Artifact Locations

```
.specify/
├── memory/
│   └── constitution.md          # This file
├── templates/
│   ├── spec-template.md
│   ├── plan-template.md
│   ├── tasks-template.md
│   └── phr-template.prompt.md
specs/<feature>/
├── spec.md                      # Feature specification
├── plan.md                      # Implementation plan
└── tasks.md                     # Task list
history/
├── prompts/                     # Prompt History Records
│   ├── constitution/
│   ├── <feature>/
│   └── general/
└── adr/                         # Architecture Decision Records
```

### Review and Quality Gates

- **Specification review**: Stakeholder approval required before planning
- **Plan review**: Architecture review required before tasking
- **Task review**: Implementation approach validated before coding
- **Code review**: All code changes require review (human or agent)
- **Test gates**: Tests MUST fail before implementation (Red phase)

### Amendment Process

1. Identify needed change
2. Assess impact on dependent artifacts
3. Update governing document (constitution, spec, plan, or tasks)
4. Propagate changes to dependent artifacts
5. Validate consistency across all affected files

## Governance

### Constitution Supremacy

This constitution SUPERSEDES all other development practices, conventions, and guidelines. In case of conflict, this document takes precedence.

### Amendment Procedure

Constitution amendments MUST follow this process:

1. **Proposal**: Identify the principle or section requiring change
2. **Impact Analysis**: Document effects on dependent specifications, plans, and templates
3. **Draft Amendment**: Create proposed text with version increment recommendation
4. **Review**: Stakeholder review and approval
5. **Ratification**: Merge with version bump and updated ratification date
6. **Propagation**: Update all affected artifacts to align with amended constitution

### Versioning Policy

Constitution versions follow semantic versioning:

- **MAJOR**: Backward-incompatible changes (principle removal or redefinition)
- **MINOR**: New principles added or material guidance expansion
- **PATCH**: Clarifications, wording improvements, typo fixes

### Compliance Verification

All work artifacts MUST be verifiable against this constitution:

- **Plan Check**: `/sp.plan` validates design against constitution principles
- **Task Check**: `/sp.tasks` ensures tasks align with phase scope
- **Implementation Check**: `/sp.implant` verifies code against quality principles
- **Review Check**: Code reviews MUST verify constitution compliance

### References

- **CLAUDE.md**: Agent-specific operational guidance (derived from this constitution)
- **.specify/templates/**: Template files that encode constitution principles
- **Command files**: `/sp.*` commands that enforce workflow compliance

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28
