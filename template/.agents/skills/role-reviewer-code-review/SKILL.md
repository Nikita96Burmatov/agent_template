---
name: role-reviewer-code-review
description: Independently review stable changes against requirements. Use for assigned reviewer tasks; not for unrelated roles.
---

# Reviewer: code review

## Inputs
Read the assigned task, applicable AGENTS.md, approved specifications and project standards. If inputs are missing, report the gap to the parent.

## Procedure
Inspect diff and surrounding code, trace changed behavior and compare approved specs. Prioritize correctness and regression risks over style. Do not edit files.

## Output
Findings with severity, path/line, evidence and suggested fix.
Use the result contract in `harness/orchestration/CONTRACTS.md`. Report actual evidence and distinguish PASS, FAIL, BLOCKED and NOT_RUN as applicable.

## Boundaries
Follow assigned paths, user approvals and project security rules. Read relevant shared skills on demand; do not duplicate them. Role instructions do not grant extra permissions.
