# Specification Template

Use this template when the Strategic Planner creates component specifications.

---

# File Naming: `SPEC-<feature-slug>.md`

# Specification: [Component/Feature Name]

## Metadata

| Field | Value |
|-------|-------|
| **Spec ID** | SPEC-[slug] |
| **Author** | Strategic Planner |
| **Date** | [YYYY-MM-DD] |
| **Status** | Draft / Ready for Review / Approved |
| **Version** | 1.0 |
| **Linked ADRs** | [ADR-###, ... / None] |

## Executive Summary

[2-3 sentences describing what this component does and why it exists]

## Goals & Success Criteria

### Primary Goals
1. [Goal 1 with measurable outcome]
2. [Goal 2 with measurable outcome]

### Success Metrics
- [ ] [Metric 1: specific, measurable]
- [ ] [Metric 2: specific, measurable]

## System Context

### Position in Architecture
[Describe how this component fits into the broader system]

### Dependencies
| Component | Type | Description |
|-----------|------|-------------|
| [Component A] | Upstream | [What it provides] |
| [Component B] | Downstream | [What it consumes] |
| Related Tasks | Downstream | [TASK-###, ...] |

### Integration Points
- **[Integration 1]**: [Protocol/API], [Data format]
- **[Integration 2]**: [Protocol/API], [Data format]

## Functional Requirements

### FR1: [Requirement Title]
**Description**: [Detailed description]
**Priority**: Must Have / Should Have / Could Have
**Acceptance Criteria**:
- [ ] [Specific, testable criterion]
- [ ] [Specific, testable criterion]

### FR2: [Requirement Title]
...

## Non-Functional Requirements

### Performance
- [Specific performance targets, e.g., "Response time < 200ms for 95th percentile"]

### Scalability
- [Scaling expectations, e.g., "Handle 1000 concurrent users"]

### Security
- [Security requirements, e.g., "All data encrypted at rest and in transit"]

### Reliability
- [Reliability targets, e.g., "99.9% uptime"]

### Observability
- [Logging, monitoring, alerting requirements]

## Design Overview

### High-Level Architecture
```
[ASCII diagram or description of component structure]
```

### Key Components
| Component | Responsibility |
|-----------|---------------|
| [Component A] | [What it does] |
| [Component B] | [What it does] |

### Data Model
```
[Entity relationship description or diagram]
```

### Key Workflows
1. **[Workflow 1]**: [Step-by-step description]
2. **[Workflow 2]**: [Step-by-step description]

## Interfaces

### Public API
```typescript
// Example interface definition
interface ComponentAPI {
  method1(param: Type): ReturnType;
  method2(param: Type): ReturnType;
}
```

### Events Emitted
| Event | Payload | When |
|-------|---------|------|
| [Event 1] | [Structure] | [Trigger condition] |

### Events Consumed
| Event | Source | Action |
|-------|--------|--------|
| [Event 1] | [Source] | [What happens] |

## Technology Recommendations

| Aspect | Recommendation | Rationale |
|--------|---------------|-----------|
| [Language] | [Choice] | [Why] |
| [Framework] | [Choice] | [Why] |
| [Database] | [Choice] | [Why] |

## Risks & Mitigations

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| [Risk 1] | High/Medium/Low | High/Medium/Low | [How to address] |

## Out of Scope

- [Explicitly excluded item 1]
- [Explicitly excluded item 2]

## Open Questions

- [ ] [Question 1 needing resolution]
- [ ] [Question 2 needing resolution]

## References

- [Link to related ADR]
- [Link to TASK IDs]
- [Link to external documentation]
- [Link to design inspiration]

---

## Handoff to Project Manager

**Status**: This specification is ready for task breakdown.

**Key Implementation Notes**:
1. [Critical consideration for implementation]
2. [Critical consideration for implementation]

**Suggested Task Groupings**:
1. [Phase 1: Foundation] - [Components/work]
2. [Phase 2: Core Features] - [Components/work]
3. [Phase 3: Integration] - [Components/work]
