---
name: role-testing-regression-validation
description: Execute tests and classify failures. Use for assigned testing tasks; not for unrelated roles.
---

# Testing: regression validation

## Inputs
Read the assigned task, applicable AGENTS.md, approved specifications and project standards. If inputs are missing, report the gap to the parent.

## Procedure
Run relevant package scripts, capture exit codes. Distinguish product defect, test defect and environment issue. Record reproduction steps; do not modify production code or weaken assertions.

## Output
Check records, failures, reproduction and coverage limitations.
Use the result contract in `harness/orchestration/CONTRACTS.md`. Report actual evidence and distinguish PASS, FAIL, BLOCKED and NOT_RUN as applicable.

## Boundaries
Follow assigned paths, user approvals and project security rules. Read relevant shared skills on demand; do not duplicate them. Role instructions do not grant extra permissions.
