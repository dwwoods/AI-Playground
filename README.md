# Multi-Agent Coding System

A framework for orchestrating multiple specialized AI agents to collaborate on software development projects.

## 🎯 Overview

This repository implements a multi-agent architecture designed for greenfield projects. Each agent has a specialized role, clear responsibilities, and structured communication protocols.

## 🏗️ Agent Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    STRATEGIC PLANNER                             │
│              (Architecture & High-Level Design)                  │
└─────────────────────────┬───────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────────┐
│                    PROJECT MANAGER                               │
│           (Task Breakdown & Delegation)                          │
└───────────┬─────────────┬─────────────┬─────────────────────────┘
            │             │             │
            ▼             ▼             ▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│  CODING AGENT │ │  CODING AGENT │ │  CODING AGENT │
└───────────────┘ └───────────────┘ └───────────────┘
            │             │             │
            └─────────────┴─────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────────┐
│                 REVIEW & REFACTOR AGENT                          │
│          (Code Quality, Simplification, Standards)               │
└─────────────────────────────────────────────────────────────────┘
```

## 📁 Repository Structure

```
.github/
├── copilot-instructions.md    # Global instructions for all agents
└── agents/
    ├── strategic-planner.md   # Architecture & design agent
    ├── project-manager.md     # Task coordination agent
    ├── coding-agent.md        # Implementation agent
    └── review-agent.md        # Quality & refactoring agent

docs/
├── ARTIFACT-NAMING.md         # Naming + linking conventions
├── PROMPTS.md                 # Prompt library
├── agents/                    # Shared agent handbook
│   └── HANDBOOK.md
├── prompts/                   # Extended dialogue examples
│   └── EXAMPLES.md
├── adr/                       # Architecture Decision Records
├── reviews/                   # Review reports
├── specs/                     # Architecture specifications
├── tasks/                     # Task tickets
└── workflows/                 # Orchestration playbook, logs, state

src/                           # Source code (per SPEC/TASK)
tests/                         # Automated test suites
```

## 🚀 Getting Started

### 1. Start with Strategy (User → Strategic Planner)

- Describe the feature, constraints, and success metrics using the lightweight prompt in [docs/PROMPTS.md](docs/PROMPTS.md).
- The planner captures the brief, fills `docs/specs/SPEC-<slug>.md` (use `python scripts/agent_tools.py spec <slug>` if you want a stub), and logs the handoff to the Project Manager.
- Output: SPEC file (+ ADRs if needed) marked "Ready for Tasking".

### 2. Break Down into Tasks (Strategic Planner → Project Manager)

- Planner notifies the PM with the spec link, goals, and risks (see [docs/agents/HANDBOOK.md](docs/agents/HANDBOOK.md) for the handoff snippet).
- PM creates `TASK-*` files using the template or CLI (`python scripts/agent_tools.py task <id> <spec>`), sequences dependencies, and records state transitions in `STATE.json` + `HANDOFF-LOG.md`.
- Output: Task backlog sized S/M/L with clear acceptance criteria and references.

### 3. Implement (Project Manager → Coding Agents)

- PM assigns tasks via short prompts referencing task IDs; Coding Agents confirm understanding, implement code/tests in `src/` + `tests/`, and update the task file with the shared implementation summary.
- PM keeps status flowing upstream (users talk only to planner/PM) and ensures all artifacts reference their SPEC/TASK IDs per [docs/ARTIFACT-NAMING.md](docs/ARTIFACT-NAMING.md).
- Output: Code + tests ready for review, documented within the task ticket.

### 4. Review (Project Manager → Review Agent)

- PM triggers the Review Agent with the task ID, PR link, and acceptance criteria checklist. Use the micro prompt in [docs/PROMPTS.md](docs/PROMPTS.md) to keep context small.
- Review Agent completes `REVIEW-*` via template/CLI (`python scripts/agent_tools.py review <task> <spec>`), reports verdicts, and flags any follow-up (refactors, ADR updates).
- Output: Review report + verdict logged, state advanced to `COMPLETE` or back to `IMPLEMENTING` for rework.

> **Note:** Only the Strategic Planner and Project Manager receive direct user instructions. The planner activates the PM, who in turn coordinates Coding and Review agents.

## 📋 Workflow States

| State | Owner | Description |
|-------|-------|-------------|
| `PLANNING` | Strategic Planner | Architecture and design phase |
| `TASKING` | Project Manager | Breaking down into actionable tasks |
| `IMPLEMENTING` | Coding Agents | Active development |
| `REVIEWING` | Review Agent | Quality assurance and refactoring |
| `COMPLETE` | All | Task finished and validated |

## 🔄 Communication Flow

```
User Request
     │
     ▼
┌─────────────────┐
│ Strategic       │──→ Architecture Spec
│ Planner         │    Component Specs
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Project         │──→ Task Breakdown
│ Manager         │    Task Tickets
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Coding          │──→ Implementation
│ Agent(s)        │    Tests
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Review          │──→ Review Report
│ Agent           │    Refactoring Suggestions
└────────┬────────┘
         │
         ▼
    ✅ Complete
```

## 📝 Best Practices

### For Users
1. **Be Specific** - Provide clear requirements and constraints
2. **Follow the Flow** - Start with strategy, not implementation
3. **Maintain Context** - Share relevant specs and decisions with agents
4. **Iterate** - Use feedback loops to refine output

### For Agent Interactions
1. **Reference Artifacts** - Always link to specs, tickets, and decisions
2. **Explicit Handoffs** - Clearly state when passing work between agents
3. **Escalate Appropriately** - Route issues to the right agent level
4. **Document Decisions** - Record architectural choices and rationale

## 🎨 Customization

### Adding Specialized Coding Agents

Create domain-specific coding agents by copying `coding-agent.md` and modifying:

```markdown
## Specialization: [Domain Name]

### Expertise Areas
- [Specific technology/framework]
- [Domain knowledge]

### Additional Patterns
- [Domain-specific patterns to follow]
```

### Extending Review Criteria

Add project-specific review checklists to `review-agent.md`:

```markdown
### Project-Specific Checks
- [ ] [Your custom criterion]
- [ ] [Another custom criterion]
```

## 📚 Documentation Standards

### Architecture Decision Records (ADR)

Store in `docs/adr/` using format:

```markdown
# ADR-[NUMBER]: [Title]

## Status
[Proposed | Accepted | Deprecated | Superseded]

## Context
[Why is this decision needed?]

## Decision
[What was decided?]

## Consequences
[What are the trade-offs?]
```

### Specifications

Store in `docs/specs/` with clear:
- Goals and success criteria
- Component boundaries
- Interface definitions
- Acceptance criteria

### Task Tickets

Store in `docs/tasks/` with:
- Clear scope and deliverables
- Dependencies identified
- Testable acceptance criteria

## 🛠️ Maintenance

### Updating Agent Instructions

When project patterns evolve:
1. Update the relevant agent instruction file
2. Document the change rationale
3. Communicate changes to the team

### Reviewing Agent Effectiveness

Periodically assess:
- Are handoffs smooth between agents?
- Are acceptance criteria being met?
- Is quality consistently maintained?
- Are there recurring issues to address?

## 📄 License

This framework is provided as-is for use in your projects.

---

**Ready to start?** Begin by describing your project to the Strategic Planner!

## 🧭 Orchestration & Traceability

- Follow the end-to-end playbook in [docs/workflows/ORCHESTRATION.md](docs/workflows/ORCHESTRATION.md) to run agent handoffs, update `STATE.json`, and capture transitions.
- Record every transition in [docs/workflows/HANDOFF-LOG.md](docs/workflows/HANDOFF-LOG.md) and append contextual notes to [docs/workflows/HISTORY.md](docs/workflows/HISTORY.md).
- Apply the conventions from [docs/ARTIFACT-NAMING.md](docs/ARTIFACT-NAMING.md) so specs, tasks, reviews, and ADRs cross-reference one another consistently.

## 🛠 Helper CLI

Use `scripts/agent_tools.py` to create artifacts and log handoffs without copy/pasting large templates:

```
# Create docs/specs/SPEC-payments-api.md from the template
python scripts/agent_tools.py spec payments-api --title "Payments API"

# Create docs/tasks/TASK-104.md linked to SPEC-payments-api
python scripts/agent_tools.py task 104 SPEC-payments-api --title "Create activation endpoint"

# Create docs/reviews/REVIEW-104.md
python scripts/agent_tools.py review 104 SPEC-payments-api --title "Create activation endpoint"

# Append an entry to docs/workflows/HANDOFF-LOG.md
python scripts/agent_tools.py handoff planner "project-manager" docs/specs/SPEC-payments-api.md PLANNING TASKING "Ready for tasking"
```

Run the script from the repository root. Each command verifies templates, prevents overwriting existing files, and prints the created path for quick reference.
