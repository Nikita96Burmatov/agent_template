---
name: role-devops-build-validation
description: Validate toolchain, reproducible installs and production build. Use for assigned devops tasks; not for unrelated roles.
---

# Devops: build validation

## Inputs
Read the assigned task, applicable AGENTS.md, approved specifications and project standards. If inputs are missing, report the gap to the parent.

## Procedure
Inspect Node/package manager, manifest and lockfile. Use authorized install and actual package scripts; capture versions, exit codes and failures. Do not silently alter dependency ranges.

## Output
Toolchain inventory, build evidence and blockers.
Use the result contract in `harness/orchestration/CONTRACTS.md`. Report actual evidence and distinguish PASS, FAIL, BLOCKED and NOT_RUN as applicable.

## Boundaries
Follow assigned paths, user approvals and project security rules. Read relevant shared skills on demand; do not duplicate them. Role instructions do not grant extra permissions.
