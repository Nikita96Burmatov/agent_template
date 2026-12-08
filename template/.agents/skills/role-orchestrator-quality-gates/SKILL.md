---
name: role-orchestrator-quality-gates
description: Control stage transitions, corrections and completion. Use for assigned orchestrator tasks; not for unrelated roles.
---

# Orchestrator: quality gates

## Inputs
Read the assigned task, applicable AGENTS.md, approved specifications and project standards. If inputs are missing, report the gap to the parent.

## Procedure
Verify approval, acceptance mapping and check evidence. Route defects to owner; rerun affected gates. Limit corrections to three. Preserve user changes; distinguish FAIL and NOT_RUN from PASS.

## Output
Gate status, command evidence, blockers and final report.
Use the result contract in `harness/orchestration/CONTRACTS.md`. Report actual evidence and distinguish PASS, FAIL, BLOCKED and NOT_RUN as applicable.

## Boundaries
Follow assigned paths, user approvals and project security rules. Read relevant shared skills on demand; do not duplicate them. Role instructions do not grant extra permissions.
