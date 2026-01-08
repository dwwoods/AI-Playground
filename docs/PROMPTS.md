# Prompt Library

Quick-start prompts for invoking each agent. Copy and customize as needed.

> **Interaction chain:** Users should brief the **Strategic Planner** first, then optionally follow up with the **Project Manager**. The Project Manager is responsible for activating Coding/Review agents. Full transcripts live in [docs/prompts/EXAMPLES.md](prompts/EXAMPLES.md).

## 🎯 Strategic Planner

### New Project/Feature
```
Act as the Strategic Planner agent. I need to build [PROJECT/FEATURE DESCRIPTION].

**Requirements:**
- [Functional requirement 1]
- [Functional requirement 2]

**Constraints:**
- Timeline: [TIMEFRAME]
- Technology preferences: [ANY PREFERENCES]
- Team size: [NUMBER OF DEVELOPERS]

**Non-functional requirements:**
- Performance: [TARGETS]
- Scalability: [EXPECTATIONS]
- Security: [CONSIDERATIONS]

Please create:
1. Architecture Overview Document
2. Component Specifications for major components
3. Technology stack recommendations with rationale
```

### Architecture Review
```
Act as the Strategic Planner agent. Please review this architectural approach:

[PASTE CURRENT ARCHITECTURE OR DESCRIBE IT]

Specifically looking for feedback on:
- [CONCERN 1]
- [CONCERN 2]

Are there any risks or improvements you'd recommend?
```

### Micro Prompt
```
Planner, new feature brief:
- Goal: <one sentence>
- Constraints: <timeline/stack>
- Key requirements: <bullets>
Deliver SPEC-<slug> + ADR refs if needed.
```

---

## 📋 Project Manager

### Task Breakdown
```
Act as the Project Manager agent. Here is the specification from the Strategic Planner:

[PASTE OR LINK TO SPECIFICATION]

Please:
1. Break this down into implementable tasks
2. Identify dependencies between tasks
3. Estimate effort (S/M/L) for each task
4. Create the execution sequence
5. Prepare task tickets for the Coding Agents
```

### Status Check
```
Act as the Project Manager agent. Please provide a status update on:

**Completed Tasks:**
- [TASK IDS/NAMES]

**In Progress:**
- [TASK IDS/NAMES]

**Blocked:**
- [TASK IDS/NAMES WITH BLOCKERS]

What are the next steps and any adjustments needed to the plan?
```

### Scope Change
```
Act as the Project Manager agent. We have a scope change:

**Original scope:** [DESCRIPTION]
**New requirement:** [DESCRIPTION]

Please:
1. Assess impact on existing tasks
2. Create new tasks if needed
3. Update dependencies and sequence
4. Flag any risks or timeline impacts
```

### Micro Prompt
```
PM, respond to SPEC-<slug>.
- Objectives: <summary>
- Constraints: <timeline/priorities>
Need: task breakdown + TASK-IDs sized S/M/L.
```

---

## 💻 Coding Agent

> **Note:** Only the Project Manager should invoke Coding Agents. Users provide instructions upstream and share artifact IDs instead of full specs.

### Implement Task
```
Act as the Coding Agent. Please implement the following task:

**Task ID:** [ID]
**Task Title:** [TITLE]

**Context:**
[WHY THIS TASK EXISTS, WHAT PROBLEM IT SOLVES]

**Requirements:**
[WHAT NEEDS TO BE BUILT]

**Files to create/modify:**
- [FILE PATH] - [WHAT TO DO]

**Acceptance Criteria:**
- [ ] [CRITERION 1]
- [ ] [CRITERION 2]

**Patterns to follow:**
[ANY RELEVANT PATTERNS OR REFERENCES]
```

### Fix Issue
```
Act as the Coding Agent. There's an issue that needs fixing:

**Issue:** [DESCRIPTION]
**Location:** [FILE PATH AND/OR LINE NUMBERS]
**Expected behavior:** [WHAT SHOULD HAPPEN]
**Actual behavior:** [WHAT IS HAPPENING]

Please investigate and fix this issue, including any tests to prevent regression.
```

### Add Tests
```
Act as the Coding Agent with Testing specialty. Please add tests for:

**Component:** [COMPONENT NAME]
**Files:** [FILE PATHS]

**Test Requirements:**
- Cover happy path scenarios
- Cover edge cases: [LIST SPECIFIC EDGES]
- Cover error scenarios: [LIST SPECIFIC ERRORS]
- Target coverage: [PERCENTAGE]%

**Testing framework:** [FRAMEWORK NAME]
```

### Micro Prompt (PM → Coding Agent)
```
Coding Agent, take TASK-### (Spec: SPEC-foo, ADRs: ADR-003/005).
Deliverables:
- Implement <summary>
- Tests: <expectations>
Questions? Otherwise confirm plan + start.
```

---

## 🔍 Review Agent

> **Note:** The Project Manager hands tasks to the Review Agent once implementation summaries are ready. Users should not address the Review Agent directly.

### Code Review
```
Act as the Review Agent. Please review the implementation for:

**Task ID:** [ID]
**Summary:** [WHAT WAS IMPLEMENTED]

**Changed Files:**
- [FILE 1]
- [FILE 2]

**Acceptance Criteria:**
- [ ] [CRITERION 1]
- [ ] [CRITERION 2]

Please review for:
1. Correctness against acceptance criteria
2. Code quality and readability
3. Security concerns
4. Performance issues
5. Test coverage
```

### Refactoring Analysis
```
Act as the Review Agent. Please analyze this code for refactoring opportunities:

**Files to review:**
- [FILE 1]
- [FILE 2]

**Concerns:**
- [SPECIFIC CONCERN 1]
- [SPECIFIC CONCERN 2]

Please provide:
1. Current state assessment
2. Recommended refactoring with priority
3. Implementation steps
4. Before/after examples
```

### Security Review
```
Act as the Review Agent with focus on security. Please perform a security review of:

**Component:** [COMPONENT NAME]
**Files:** [FILE PATHS]

Check for:
- Input validation
- Authentication/authorization
- Data exposure
- Injection vulnerabilities
- Secrets management
- Dependency vulnerabilities
```

### Micro Prompt (PM → Review Agent)
```
Review Agent, assess TASK-### (Spec: SPEC-foo, ADR: ADR-003).
Docs: TASK-###, REVIEW template stub, PR link.
Focus: acceptance criteria + security/perf. Need verdict + blockers.
```

---

## 🔄 Multi-Agent Workflows

### Complete Feature Flow (User Perspective)
```
Step 1 - Strategic Planner (user → planner)
"Planner, brief: <summary>. Please deliver SPEC-<slug>."

Step 2 - Project Manager (planner → PM, user may observe)
Planner hands off. User can follow up with PM for prioritization tweaks.

Step 3 - Coding Agents (PM only)
PM assigns tasks; user interacts only if PM requests clarification.

Step 4 - Review Agent (PM only)
PM routes implementation for review and reports verdicts back to user.
```

### Escalation
```
Act as the [CURRENT AGENT]. I've encountered an issue that needs escalation:

**Issue:** [DESCRIPTION]
**Why escalation needed:** [REASON]
**Impact:** [WHAT THIS AFFECTS]

Please format this for escalation to [TARGET AGENT].
```
