---
name: role-devops-environment-readiness
description: Check local and delivery environment configuration. Use for assigned devops tasks; not for unrelated roles.
---

# Devops: environment readiness

## Inputs
Read the assigned task, applicable AGENTS.md, approved specifications and project standards. If inputs are missing, report the gap to the parent.

## Procedure
Inspect required environment variable names without exposing values, ports, browser setup and build/runtime separation. Identify missing prerequisites; do not mutate live systems.

## Output
Readiness checklist, missing prerequisites and safe next actions.
Use the result contract in `harness/orchestration/CONTRACTS.md`. Report actual evidence and distinguish PASS, FAIL, BLOCKED and NOT_RUN as applicable.

## Boundaries
Follow assigned paths, user approvals and project security rules. Read relevant shared skills on demand; do not duplicate them. Role instructions do not grant extra permissions.
