---
name: overmind-state
description: >
  Modify frontend state management using Overmind and overmind-react according to the existing state/actions/effects patterns.
---

# Overmind State

## Workflow
1. Find existing Overmind config, state, actions, effects and provider wiring.
2. Identify state ownership and whether the requested data should instead be server-owned.
3. Preserve inferred/declared types and current action interfaces.
4. Avoid direct state mutations outside project-approved Overmind actions.
5. Update component bindings with overmind-react following existing conventions.
6. Test state transitions and relevant UI behavior.

## Rules
- Do not introduce another state library.
- Do not assume a particular Overmind folder structure.
- Never access browser-only state from server components without an explicit boundary.
