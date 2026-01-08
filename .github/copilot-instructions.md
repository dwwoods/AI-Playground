# Multi-Agent Coding System - Global Instructions

## Overview

This workspace implements a multi-agent coding architecture designed for greenfield projects. The system uses specialized agents that collaborate through clear handoffs and structured communication protocols.

## Agent Hierarchy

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
│   (Backend)   │ │  (Frontend)   │ │   (Testing)   │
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

## Core Principles

### 1. Single Responsibility
Each agent focuses on its designated domain and does not overstep into other agents' responsibilities.

### 2. Structured Communication
Agents communicate through well-defined artifact formats (specifications, task tickets, code, reviews).

### 3. Iterative Refinement
Work flows through the hierarchy, with feedback loops enabling continuous improvement.

### 4. Context Preservation
Each agent maintains and passes relevant context to downstream agents.

### 5. Quality Gates
Work must meet defined criteria before progressing to the next stage.

## Workflow States

| State | Owner | Description |
|-------|-------|-------------|
| `PLANNING` | Strategic Planner | Architecture and design phase |
| `TASKING` | Project Manager | Breaking down into actionable tasks |
| `IMPLEMENTING` | Coding Agents | Active development |
| `REVIEWING` | Review Agent | Quality assurance and refactoring |
| `COMPLETE` | All | Task finished and validated |

## Artifact Standards

### Specification Documents
- Location: `/docs/specs/`
- Format: Markdown with structured sections
- Required: Goals, constraints, acceptance criteria

### Task Tickets
- Location: `/docs/tasks/`
- Format: Structured markdown with clear deliverables
- Required: Context, scope, dependencies, acceptance criteria

### Code Deliverables
- Follow project-specific coding standards
- Include inline documentation
- Accompanied by tests where applicable

### Review Reports
- Location: `/docs/reviews/`
- Format: Structured feedback with actionable items
- Required: Findings, recommendations, priority levels

## Usage

To invoke a specific agent, use the corresponding instruction file:

- `@strategic-planner.md` - For architecture and design decisions
- `@project-manager.md` - For task breakdown and coordination
- `@coding-agent.md` - For implementation work
- `@review-agent.md` - For code review and refactoring

> **Interaction policy:** Users provide directives only to the Strategic Planner (for new work) or the Project Manager (for schedule/clarifications). The planner is responsible for activating the PM, and the PM delegates to Coding/Review agents as needed.

## Best Practices

1. **Start with Strategy**: Always begin new features with the Strategic Planner
2. **Maintain Traceability**: Link tasks to specifications, code to tasks
3. **Incremental Delivery**: Prefer small, reviewable chunks over large changes
4. **Fail Fast**: Surface blockers and ambiguities early
5. **Document Decisions**: Record architectural decisions and their rationale
