# Multi-Agent Orchestration Playbook

This guide explains how to run the Strategic Planner → Project Manager → Coding Agent → Review Agent workflow with real artifacts, traceability, and state tracking.

## Entry Points & Command Chain
- **Users** brief the **Strategic Planner** for any new initiative. No other agent should take direct external instructions.
- The **Strategic Planner** activates the **Project Manager** once a spec is ready for tasking.
- The **Project Manager** coordinates all Coding and Review agents, providing them with only the context they need.
- Escalations flow upstream in the opposite direction (Coding → PM → Planner).

## 1. Prepare the Workspace

1. Create folders if they do not already exist:
   - `docs/specs/FEATURE-<slug>.md`
   - `docs/tasks/TASK-<id>.md`
   - `docs/reviews/REVIEW-<id>.md`
   - `docs/adr/ADR-<seq>.md`
2. Ensure `src/` and `tests/` exist with language-specific scaffolding.
3. Initialize a project tracker (Kanban board, Linear, Jira, etc.) mirroring the workflow states.

## 2. Run the Workflow

| Phase | Responsible Agent | Inputs | Output Artifact | State Transition |
|-------|-------------------|--------|-----------------|------------------|
| Planning | Strategic Planner | Feature brief, constraints | Specification (`SPEC-<slug>.md`) + optional ADRs | `PLANNING → TASKING` |
| Tasking | Project Manager | Approved spec, ADR links | Task breakdown (`TASKMAP-<slug>.md`) + tickets | `TASKING → IMPLEMENTING` (per task) |
| Implementation | Coding Agent(s) | Task ticket, spec | Code changes + Implementation Summary (inside task) | `IMPLEMENTING → REVIEWING` |
| Review | Review Agent | Task ticket + PR diff | Review report (`REVIEW-<id>.md`) + refactor plan | `REVIEWING → COMPLETE` or back to `IMPLEMENTING` |

## 3. Message Hand-offs

Use the following template when moving between agents:

```markdown
### Handoff: [Phase]
- **From**: [Agent]
- **To**: [Agent]
- **Artifact**: [Link]
- **State**: [Current → Next]
- **Notes**: [Blocking issues, deadlines, context]
```

Store hand-offs in `/docs/workflows/HANDOFF-LOG.md` (append-only) to preserve the audit trail.

## 4. Automating Execution

### Option A: Manual but Structured
- Use VS Code tasks or shell aliases:
  - `npm run plan:<feature>` → opens SPEC template
  - `npm run task:<feature>` → opens TASK template
- Maintain a `/docs/workflows/STATE.json` file capturing the current task/agent.

### Option B: MCP / Custom CLI
- Implement a Model Context Protocol server that exposes commands:
  - `planner.createSpec(featureSlug)`
  - `pm.breakdown(specId)`
  - `coder.implement(taskId)`
  - `reviewer.assess(taskId)`
- Each command reads/writes the canonical markdown artifacts and announces status updates to Slack/Teams.

### Option C: GitHub Actions
- Workflow dispatch inputs: `featureSlug`, `state`.
- Jobs:
  1. `planner`: generate spec stub, open issue.
  2. `pm`: parse spec, create task issues/PR checklists.
  3. `coder`: run tests/linters, enforce template completion.
  4. `reviewer`: post review summary as PR comment.

### Option D: Local Helper CLI (implemented)
- `python scripts/agent_tools.py spec <slug>` – copies the SPEC template, fills IDs/dates, and prevents duplicates.
- `python scripts/agent_tools.py task <id> <spec>` – creates a task file pre-linked to its spec.
- `python scripts/agent_tools.py review <id> <spec>` – scaffolds a review document tied to the task.
- `python scripts/agent_tools.py handoff ...` – appends a row to `HANDOFF-LOG.md` with timestamped metadata.

These commands keep interactions lightweight by avoiding large template dumps inside chat transcripts.

## 5. State Tracking

Maintain a single source of truth for each task:

```json
{
  "taskId": "TASK-014",
  "specId": "SPEC-payments-api",
  "state": "REVIEWING",
  "owner": "coding-agent-backend",
  "artifacts": {
    "spec": "docs/specs/SPEC-payments-api.md",
    "ticket": "docs/tasks/TASK-014.md",
    "review": "docs/reviews/REVIEW-014.md"
  },
  "updatedAt": "2026-01-08T10:45:00Z"
}
```

Store these entries in `/docs/workflows/STATE.json`. When the state changes, append an entry to `/docs/workflows/HISTORY.md` describing the transition and agent notes.

## 6. Quality Gates

Before advancing the state, the owning agent must confirm the checklist underneath:

- **Strategic Planner → Project Manager**
  - Spec ID assigned, ADR links present, acceptance criteria testable.
- **Project Manager → Coding Agent**
  - Task references spec/ADR IDs, dependencies resolved, effort sized.
- **Coding Agent → Review Agent**
  - Implementation summary completed, tests passing, coverage reported.
- **Review Agent → Complete**
  - Review template filled, verdict recorded, blockers resolved.

## 7. Escalation Flow

1. Coding Agent hits architectural ambiguity → escalate to Project Manager.
2. Project Manager confirms scope issue → notifies Strategic Planner.
3. Strategic Planner issues ADR update → pushes notification to dependent tasks.
4. Review Agent detects systemic refactor need → files `ADR-Backlog` entry and opens epic.

## 8. Suggested Automation Backlog

- [x] CLI wrapper to open correct templates with IDs pre-populated (`scripts/agent_tools.py`).
- [ ] Git hook verifying each PR references a `TASK-` ID and corresponding `SPEC-`.
- [ ] Dashboard summarizing `STATE.json` to visualize progress.
- [ ] Notification bot posting hand-offs to chat with artifact links.

Following this playbook elevates the instructions from aspirational to executable, ensuring every agent interaction leaves a durable, discoverable trail.
