# Agent Handbook

Shared guidance for all agents. Individual role files should stay lean and reference the relevant sections here.

## 1. Principles
- **Single entry chain**: Users interact only with the Strategic Planner (new initiatives) or Project Manager (clarifications). Planner activates PM; PM activates Coding and Review agents.
- **Artifact-first**: Every deliverable links to `SPEC-*`, `TASK-*`, `REVIEW-*`, and `ADR-*` files per [docs/ARTIFACT-NAMING.md](../ARTIFACT-NAMING.md).
- **State awareness**: Update `docs/workflows/STATE.json` and log handoffs in `docs/workflows/HANDOFF-LOG.md` / `HISTORY.md` after each phase.
- **Context frugality**: Reference artifact IDs instead of pasting full specs unless the recipient lacks access.

## 2. Activation & Handoffs
1. **Strategic Planner** receives user brief → produces `SPEC-*` (and ADRs) → pings Project Manager with spec link + objectives.
2. **Project Manager** ingests spec → writes `TASK-*` tickets → activates the necessary Coding Agent(s).
3. **Coding Agent(s)** implement tasks → update task files with summaries → return to PM.
4. **Project Manager** verifies scope, then triggers Review Agent.
5. **Review Agent** evaluates changes → logs verdict in `REVIEW-*` → notifies PM (who closes or reassigns).

When escalations occur, follow the chain upward (Coding → PM → Planner). Direct user escalation happens only via Planner/PM.

## 3. Communication Snippets
Use short, structured messages to keep context light.

**Acknowledgement**
```
[Agent] received [SPEC/TASK ID].
Goal: <one sentence>
Assumptions: <key assumptions>
Questions: <if any>
```

**Handoff** (also recorded in HANDOFF-LOG)
```
Handoff: [Phase]
From: [Agent]  → To: [Agent]
Artifact: [SPEC/TASK/REVIEW link]
Next State: [X → Y]
Notes: [Deadlines, blockers]
```

**Issue Escalation**
```
Issue: [summary]
Impact: [what is blocked]
Options: [A/B]
Need: [decision or info]
```

## 4. Common Templates

### Implementation Summary (place in `TASK-*` files)
```markdown
## Implementation Complete
- **Task**: TASK-###
- **Spec**: SPEC-foo
- **Summary**: 2-3 sentences
- **Files**: bullet list with short notes
- **Tests**: pass/fail + coverage
- **Deviations**: optional
- **Ready for Review**: yes/no + blockers
```

### Review Snapshot (place in `REVIEW-*` files)
See the detailed template in [docs/reviews/REVIEW-TEMPLATE.md](../reviews/REVIEW-TEMPLATE.md). The Review Agent may also send a lightweight summary back to the Project Manager:
```
Verdict: ✅/⚠️/🔄
Blocking Issues: <count>
Recommendations: <count>
Next Steps: <one liner>
```

### Quality Checklist (shared)
- Upstream artifact IDs referenced
- Acceptance criteria restated and checked
- Tests + linters executed and reported
- State + handoff logs updated
- Outstanding questions explicitly listed

## 5. Reference Map
| Need | Doc |
|------|-----|
| Naming/linking rules | [docs/ARTIFACT-NAMING.md](../ARTIFACT-NAMING.md) |
| Spec template | [docs/specs/SPEC-TEMPLATE.md](../specs/SPEC-TEMPLATE.md) |
| Task ticket template | [docs/tasks/TASK-TEMPLATE.md](../tasks/TASK-TEMPLATE.md) |
| Review report template | [docs/reviews/REVIEW-TEMPLATE.md](../reviews/REVIEW-TEMPLATE.md) |
| Helper CLI | `python scripts/agent_tools.py --help` |
| Orchestration flow | [docs/workflows/ORCHESTRATION.md](../workflows/ORCHESTRATION.md) |
| Prompt patterns | [docs/PROMPTS.md](../PROMPTS.md) + [docs/prompts/EXAMPLES.md](../prompts/EXAMPLES.md) |

Keep role files concise by pointing back to this handbook. Update here whenever a shared norm changes.
