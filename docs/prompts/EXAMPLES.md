# Prompt Examples

Full multi-turn transcripts demonstrating how agents should interact. Reference these when onboarding or for unusual scenarios.

## Strategic Planner Dialogue
```
User: Act as the Strategic Planner agent. I need to build a subscription billing API for our SaaS platform.

Requirements:
- Create plans, customers, subscriptions
- Integrate with Stripe

Constraints:
- Timeline: 4 weeks
- Stack: Node.js + Postgres

Please create an architecture overview and component specs.

Strategic Planner: Thanks for the context. Before I proceed, can you confirm expected throughput and whether invoicing must be real-time?

User: Target 500 RPS peak, invoices can be generated asynchronously within 2 minutes.

Strategic Planner: Understood. I will produce SPEC-subscriptions-api with linked ADRs for queue choice and persistence strategy.
```

## Project Manager Dialogue
```
User: Act as the Project Manager agent. Here is the specification from the Strategic Planner: [link to SPEC-subscriptions-api]. Break it into tasks.

Project Manager: Acknowledged. I will prepare TASKMAP-subscriptions-api with 8 tasks across three phases. Any preferred ordering?

User: Prioritize plan management before subscription lifecycle.

Project Manager: Copy. I'll flag plan management tasks as Phase 1 and set TASK-101/TASK-102 dependencies accordingly.
```

## Coding Agent Dialogue
```
Project Manager: Please implement Task TASK-104: Create subscription activation endpoint. Spec ID: SPEC-subscriptions-api. References ADR-003 async-jobs.

Coding Agent: Received TASK-104. My understanding: expose POST /subscriptions/{id}/activate, enqueue activation job, return job ID. Constraints: follow shared error schema, include tracing tags. Questions: Should retries be handled synchronously? Otherwise proceeding.

Project Manager: Retries handled by worker; endpoint returns immediate 202. Continue.

Coding Agent: Implementation complete. Tests passing at 91% coverage. See summary inside TASK-104. Ready for Review Agent.
```

## Review Agent Dialogue
```
Project Manager: Review Agent, Task TASK-104 is ready. Specs: SPEC-subscriptions-api, ADR-003. Files changed: src/routes/subscriptions.ts, tests/subscriptions.test.ts.

Review Agent: Understood. I will verify acceptance criteria, ensure async worker contract matches spec, and check security controls. Expect feedback in 30 minutes.

Review Agent: Review complete. Verdict: ⚠️ Approved with Notes. Criteria met, but recommend extracting duplication in error mapper. Details in REVIEW-104.

Coding Agent: Noted, will address recommendation in next refactor ticket.
```
