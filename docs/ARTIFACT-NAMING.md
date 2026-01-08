# Artifact Naming & Linking Guide

Consistent naming keeps specifications, tasks, reviews, and ADRs traceable across agents.

## Naming Conventions

| Artifact | Pattern | Example | Notes |
|----------|---------|---------|-------|
| Specification | `SPEC-<feature-slug>.md` | `SPEC-payment-intents.md` | Use kebab-case slug describing the feature. One spec per major feature or subsystem. |
| Task Breakdown Map | `TASKMAP-<feature-slug>.md` | `TASKMAP-payment-intents.md` | Optional consolidated breakdown produced by Project Manager. |
| Task Ticket | `TASK-<NNN>.md` | `TASK-014.md` | Increment numeric IDs; align with tracker IDs if using Jira/Linear. |
| Review Report | `REVIEW-<NNN>.md` | `REVIEW-014.md` | Match the task ID reviewed. |
| ADR | `ADR-<NNN>-<short-title>.md` | `ADR-003-storage-choice.md` | Use sequential numbering across the repo. |
| Workflow Log | `HANDOFF-LOG.md`, `HISTORY.md`, `STATE.json` | – | Append-only ledger of state transitions. |

## Metadata & Cross-Links

Each template now includes dedicated fields for linking artifacts. Follow these rules:

1. **Spec → ADRs**: Every specification must list related ADR IDs (even if "None") in its metadata table.
2. **Tasks → Specs/ADRs**: The Quick Reference section must include `Spec ID` and `ADR References`. Tasks without upstream context should be rejected.
3. **Reviews → Tasks**: Review templates must reference the Task ID, Spec ID, and any ADRs touched.
4. **Commits/PRs**: Title format `TASK-<NNN>: <description>` to keep VCS history aligned.
5. **Tests**: Mention Task or Spec IDs in top-level `describe` blocks when practical.

## Artifact Lifecycle

```
SPEC (Strategic Planner)
   ↓ references ADR(s)
TASK (Project Manager)
   ↓ references SPEC(s) & ADR(s)
CODE + TESTS (Coding Agent)
   ↓ references TASK ID in commits/PRs
REVIEW (Review Agent)
   ↓ references TASK ID & SPEC
ADR (Strategic Planner) ↔ can be created/updated if new decisions emerge
```

## Linking Checklist

- [ ] Spec file name follows `SPEC-` convention
- [ ] Task file name follows `TASK-` convention and cites spec/ADR IDs
- [ ] Review file name mirrors task ID and cites spec/ADR IDs
- [ ] ADR file names are sequential and unique
- [ ] Workflow log entries include artifact links

Consistent naming makes the orchestration workflow measurable and automatable. Update this guide whenever new artifact types are introduced.
