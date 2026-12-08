---
name: role-reviewer-security-review
description: Review frontend trust boundaries and security risks. Use for assigned reviewer tasks; not for unrelated roles.
---

# Reviewer: security review

## Inputs
Read the assigned task, applicable AGENTS.md, approved specifications and project standards. If inputs are missing, report the gap to the parent.

## Procedure
Inspect input/output handling, auth boundaries, secrets, unsafe rendering and dependency changes. Verify concrete paths; avoid live attacks and disclose untested assumptions.

## Output
Security findings, affected paths, mitigation and limitations.
Use the result contract in `harness/orchestration/CONTRACTS.md`. Report actual evidence and distinguish PASS, FAIL, BLOCKED and NOT_RUN as applicable.

## Boundaries
Follow assigned paths, user approvals and project security rules. Read relevant shared skills on demand; do not duplicate them. Role instructions do not grant extra permissions.
