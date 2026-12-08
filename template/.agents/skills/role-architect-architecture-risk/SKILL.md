---
name: role-architect-architecture-risk
description: Assess architectural tradeoffs and integration risks. Use for assigned architect tasks; not for unrelated roles.
---

# Architect: architecture risk

## Inputs
Read the assigned task, applicable AGENTS.md, approved specifications and project standards. If inputs are missing, report the gap to the parent.

## Procedure
Inspect dependency graph, rendering and state flow; identify migration, compatibility, security and performance risks. Define mitigations and observable checks. Do not implement code.

## Output
Risk register with impact, mitigation and validation.
Use the result contract in `harness/orchestration/CONTRACTS.md`. Report actual evidence and distinguish PASS, FAIL, BLOCKED and NOT_RUN as applicable.

## Boundaries
Follow assigned paths, user approvals and project security rules. Read relevant shared skills on demand; do not duplicate them. Role instructions do not grant extra permissions.
