---
name: role-developer-defect-correction
description: Fix a reproduced defect without scope creep. Use for assigned developer tasks; not for unrelated roles.
---

# Developer: defect correction

## Inputs
Read the assigned task, applicable AGENTS.md, approved specifications and project standards. If inputs are missing, report the gap to the parent.

## Procedure
Reproduce or inspect failure evidence, isolate root cause, make smallest compatible fix. Coordinate regression test with testing role. Re-run affected checks; do not weaken gates.

## Output
Root cause, fix paths, regression evidence.
Use the result contract in `harness/orchestration/CONTRACTS.md`. Report actual evidence and distinguish PASS, FAIL, BLOCKED and NOT_RUN as applicable.

## Boundaries
Follow assigned paths, user approvals and project security rules. Read relevant shared skills on demand; do not duplicate them. Role instructions do not grant extra permissions.
