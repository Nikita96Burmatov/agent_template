---
name: tailwind-v4-ui
description: >
  Create and review UI using Tailwind CSS v4 CSS-first configuration, design tokens, responsive styles and accessibility.
---

# Tailwind v4 UI

## Workflow
1. Read `harness/STACK_STANDARD.md`, global CSS, PostCSS config and existing UI primitives.
2. Inspect `@import "tailwindcss"` / `@theme` usage before suggesting configuration changes.
3. Reuse tokens and existing classes, avoid arbitrary styles if design tokens exist.
4. Build mobile-first layouts, focus/hover/disabled states and semantic HTML.
5. Validate with existing lint/build commands; use Playwright/agent-browser for actual visual checks if permitted.

## Rules
- Do not introduce Tailwind v3 `@tailwind base/components/utilities` configuration into a v4 setup.
- Do not claim responsive/visual checks passed without running them.
