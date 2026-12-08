---
name: repository-analysis
description: Analyze an existing repository and document its real architecture, dependencies, quality gates and development conventions. Use during project onboarding or before major changes.
---

# Repository analysis

1. Inspect the root tree, Git status, README, manifests, lockfiles and configs.
2. Identify actual framework/runtime, routes, features, components, state, APIs, CSS, testing, lint and CI.
3. Read existing AGENTS.md, Skills and OpenSpec before suggesting changes.
4. Fill `harness/PROJECT_PROFILE.md` with verified findings and file references; mark unknowns clearly.
5. Recommend small, non-destructive Harness improvements; do not restructure source files.
6. Report supported verification commands; do not invent scripts.
