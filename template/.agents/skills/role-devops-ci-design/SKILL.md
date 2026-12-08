---
name: role-devops-ci-design
description: Design or update CI pipelines for frontend quality gates. Use for assigned devops tasks; not for unrelated roles.
---

# Devops: ci design

## Inputs
Read the assigned task, applicable AGENTS.md, approved specifications and project standards. If inputs are missing, report the gap to the parent.

## Procedure
Inspect existing CI and runner conventions. Separate install, lint, typecheck, tests and build; use appropriate cache keys and artifacts. Keep secrets out of logs; no deploy without approval.

## Output
CI changes, gate mapping and validation evidence.
Use the result contract in `harness/orchestration/CONTRACTS.md`. Report actual evidence and distinguish PASS, FAIL, BLOCKED and NOT_RUN as applicable.

## Boundaries
Follow assigned paths, user approvals and project security rules. Read relevant shared skills on demand; do not duplicate them. Role instructions do not grant extra permissions.
