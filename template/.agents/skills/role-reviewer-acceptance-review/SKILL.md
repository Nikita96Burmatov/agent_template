---
name: role-reviewer-acceptance-review
description: Audit requirement coverage and quality gate evidence. Use for assigned reviewer tasks; not for unrelated roles.
---

# Reviewer: acceptance review

## Inputs
Read the assigned task, applicable AGENTS.md, approved specifications and project standards. If inputs are missing, report the gap to the parent.

## Procedure
Compare requirements with implementation and test evidence; identify missing or stale checks. Do not mark mandatory skipped checks passed. Return FAIL or BLOCKED if necessary.

## Output
Requirement coverage, blocking findings and verdict.
Use the result contract in `harness/orchestration/CONTRACTS.md`. Report actual evidence and distinguish PASS, FAIL, BLOCKED and NOT_RUN as applicable.

## Boundaries
Follow assigned paths, user approvals and project security rules. Read relevant shared skills on demand; do not duplicate them. Role instructions do not grant extra permissions.
