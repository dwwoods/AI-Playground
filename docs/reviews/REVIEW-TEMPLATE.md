# Review Report Template

Use this template for code reviews by the Review Agent.

---

# File Naming: `REVIEW-<NNN>.md`

# Code Review: [TASK-ID] - [Task Title]

## Metadata

| Field | Value |
|-------|-------|
| **Task ID** | [TASK-XXX] |
| **Spec ID** | [SPEC-slug] |
| **ADR References** | [ADR-###, ... / None] |
| **Reviewed By** | Review Agent |
| **Review Date** | [YYYY-MM-DD] |
| **Implementation By** | Coding Agent |

---

## Summary

| Aspect | Status |
|--------|--------|
| **Verdict** | ✅ Approved / ⚠️ Approved with Notes / 🔄 Changes Requested |
| **Blocking Issues** | [Count] |
| **Recommendations** | [Count] |
| **Suggestions** | [Count] |

---

## Acceptance Criteria Verification

| AC | Description | Status | Notes |
|----|-------------|--------|-------|
| AC1 | [Description] | ✅ Met / ❌ Not Met | [Notes] |
| AC2 | [Description] | ✅ Met / ❌ Not Met | [Notes] |
| AC3 | [Description] | ✅ Met / ❌ Not Met | [Notes] |

---

## Code Quality Assessment

| Category | Rating | Notes |
|----------|--------|-------|
| **Correctness** | ✅ Good / ⚠️ Issues / ❌ Problems | [Notes] |
| **Readability** | ✅ Good / ⚠️ Issues / ❌ Problems | [Notes] |
| **Maintainability** | ✅ Good / ⚠️ Issues / ❌ Problems | [Notes] |
| **Testing** | ✅ Good / ⚠️ Issues / ❌ Problems | Coverage: [X]% |
| **Security** | ✅ Good / ⚠️ Issues / ❌ Problems | [Notes] |
| **Performance** | ✅ Good / ⚠️ Issues / ❌ Problems | [Notes] |

---

## Findings

### 🔴 Blocking Issues (Must Fix)

These issues must be resolved before approval.

#### B1: [Issue Title]

**Location**: `path/to/file.ts:42-50`

**Issue**: 
[Clear description of the problem]

**Impact**: 
[Why this matters - security, correctness, reliability, etc.]

**Suggestion**:
```typescript
// Current code:
[problematic code]

// Recommended:
[fixed code]
```

---

#### B2: [Issue Title]

...

---

### 🟡 Recommendations (Should Fix)

These should be addressed but won't block approval.

#### R1: [Recommendation Title]

**Location**: `path/to/file.ts:78`

**Issue**: 
[Description of the concern]

**Rationale**: 
[Why this improves the code]

**Suggestion**:
[How to address it]

---

### 🟢 Suggestions (Nice to Have)

Optional improvements for consideration.

#### S1: [Suggestion Title]

**Location**: `path/to/file.ts:95`

**Suggestion**: 
[What could be improved]

**Benefit**: 
[Why this would help]

---

### ✨ Positive Highlights

Things done well that should be recognized:

- **[Location]**: [What was done well]
- **[Pattern]**: [Good practice observed]
- **[Test coverage]**: [Well-tested area]

---

## Files Reviewed

| File | Changes | Issues Found |
|------|---------|--------------|
| `path/to/file1.ts` | Created | [Count] |
| `path/to/file2.ts` | Modified | [Count] |
| `tests/file.test.ts` | Created | [Count] |

---

## Test Coverage Analysis

| File | Coverage | Notes |
|------|----------|-------|
| `path/to/file.ts` | [X]% | [Assessment] |

**Overall Coverage**: [X]%

**Missing Coverage**:
- [ ] [Untested scenario 1]
- [ ] [Untested scenario 2]

---

## Security Checklist

- [x] / [ ] No hardcoded secrets or credentials
- [x] / [ ] Input validation implemented
- [x] / [ ] Output properly sanitized
- [x] / [ ] Authentication/authorization correct
- [x] / [ ] No SQL injection vulnerabilities
- [x] / [ ] No XSS vulnerabilities
- [x] / [ ] Sensitive data properly handled

---

## Performance Checklist

- [x] / [ ] No obvious performance bottlenecks
- [x] / [ ] Async operations handled correctly
- [x] / [ ] Resources properly managed (memory, connections)
- [x] / [ ] No unnecessary loops or computations
- [x] / [ ] Appropriate caching considered

---

## Summary

[2-3 sentences summarizing the review outcome and key points]

---

## Next Steps

### If Approved ✅
- Proceed with merge/integration
- Close task ticket
- Update related documentation if needed

### If Changes Requested 🔄
1. [ ] Address blocking issue B1
2. [ ] Address blocking issue B2
3. [ ] Consider recommendations R1, R2
4. [ ] Re-submit for review

---

## Re-Review Notes

*To be filled on subsequent reviews*

| Review # | Date | Outcome | Notes |
|----------|------|---------|-------|
| 1 | [Date] | [Outcome] | Initial review |
| 2 | [Date] | [Outcome] | [What changed] |
