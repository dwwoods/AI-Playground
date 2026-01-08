# Task Ticket Template

Use this template for task tickets created by the Project Manager.

---

# File Naming: `TASK-<NNN>.md`

# Task: [TASK-ID] - [Task Title]

## Quick Reference

| Field | Value |
|-------|-------|
| **ID** | [TASK-XXX] |
| **Spec ID** | [SPEC-slug] |
| **ADR References** | [ADR-###, ... / None] |
| **Type** | Feature / Bug / Refactor / Test / Docs |
| **Priority** | P0 (Critical) / P1 (High) / P2 (Medium) / P3 (Low) |
| **Effort** | S (< 2h) / M (2-4h) / L (4-8h) |
| **Status** | ⬜ Not Started / 🔄 In Progress / 🔍 In Review / ✅ Complete |
| **Assigned To** | [Agent / Specialty] |

## Source & References

- **Specification**: [Link to spec]
- **Related ADRs**: [ADR links]
- **Parent Epic**: [Link if applicable]
- **Related Tasks**: [Task IDs]

## Dependencies

| Dependency | Status | Notes |
|------------|--------|-------|
| [TASK-XXX] | ✅ Complete / ⬜ Pending | [How it relates] |

**Can start**: [Yes / Blocked by TASK-XXX]

---

## Context

[Full context explaining WHY this task exists. The implementing agent should understand the purpose without needing to ask clarifying questions.]

## Requirements

[Clear statement of WHAT needs to be built or done.]

## Scope Boundaries

### In Scope
- [Item 1]
- [Item 2]
- [Item 3]

### Out of Scope
- [Item 1] *(handled by [TASK-XXX])*
- [Item 2] *(future work)*

---

## Technical Guidance

### Patterns to Follow
- [Pattern 1 with reference]
- [Pattern 2 with reference]

### Conventions
- [Naming convention]
- [File structure convention]

### References
- [Link to similar implementation]
- [Link to documentation]

---

## Files to Touch

| File | Action | Notes |
|------|--------|-------|
| `src/path/to/file.ts` | Create | New component |
| `src/other/file.ts` | Modify | Add import, update function |
| `tests/path/file.test.ts` | Create | Unit tests |

---

## Acceptance Criteria

All criteria must be met for this task to be considered complete.

- [ ] **AC1**: [Specific, testable criterion]
- [ ] **AC2**: [Specific, testable criterion]
- [ ] **AC3**: [Specific, testable criterion]
- [ ] **AC4**: Tests pass with adequate coverage
- [ ] **AC5**: No linting errors

---

## Test Cases

### Happy Path
| Scenario | Input | Expected Output |
|----------|-------|-----------------|
| [Scenario 1] | [Input] | [Output] |

### Edge Cases
| Scenario | Input | Expected Output |
|----------|-------|-----------------|
| [Edge case 1] | [Input] | [Output] |

### Error Cases
| Scenario | Input | Expected Error |
|----------|-------|----------------|
| [Error case 1] | [Input] | [Error type/message] |

---

## Implementation Notes

[Any additional hints, warnings, or considerations for the implementing agent.]

**Gotchas**:
- [Potential pitfall 1]
- [Potential pitfall 2]

---

## Handoff Instructions

### When Complete
1. Mark all acceptance criteria as checked
2. Update status to 🔍 In Review
3. Complete the Implementation Summary below
4. Submit for Review Agent assessment

### Implementation Summary (to be filled by Coding Agent)

```markdown
## Implementation Complete

**Summary**: [What was implemented]

**Changes Made**:
| File | Change |
|------|--------|
| ... | ... |

**Deviations from Ticket**: [Any differences]

**Notes for Reviewer**: [Any context needed]
```

---

## Review Notes (to be filled by Review Agent)

```markdown
## Review Complete

**Verdict**: ✅ Approved / 🔄 Changes Requested
**Blocking Issues**: [Count]
**Recommendations**: [Count]

[Link to full review report]
```
