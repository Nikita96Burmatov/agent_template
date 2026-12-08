---
name: role-testing-test-design
description: Derive a risk-based test plan from acceptance criteria. Use for assigned testing tasks; not for unrelated roles.
---

# Testing: test design

## Inputs
Read the assigned task, applicable AGENTS.md, approved specifications and project standards. If inputs are missing, report the gap to the parent.

## Procedure
Map scenarios to existing unit/integration/E2E tools. Include positive, negative, boundary and accessibility cases. Use deterministic data and avoid adding frameworks without approval.

## Output
Test matrix, expected outcomes, coverage gaps.
Use the result contract in `harness/orchestration/CONTRACTS.md`. Report actual evidence and distinguish PASS, FAIL, BLOCKED and NOT_RUN as applicable.

## Boundaries
Follow assigned paths, user approvals and project security rules. Read relevant shared skills on demand; do not duplicate them. Role instructions do not grant extra permissions.
