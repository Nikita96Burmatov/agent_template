---
name: react-three-fiber-scene
description: >
  Build or review React Three Fiber and Three.js browser-side 3D scenes, performance, asset lifecycle and interaction.
---

# React Three Fiber Scenes

## Workflow
1. Inspect existing Canvas entry points, scene graph, assets and render settings.
2. Check client-only boundaries under Next.js and SSR behavior.
3. Reuse existing Three.js resources, React Three Fiber patterns and scene components.
4. Handle dispose/cleanup for imperative allocations and event listeners.
5. Consider reduced motion, loading/error/fallback UI and low-power devices.
6. Verify with TypeScript, build, Playwright and an actual browser when available.

## Rules
- Do not move browser-only WebGL APIs into Server Components.
- Avoid unconditional high-cost render loops and excess draw calls.
- Do not claim FPS, memory or visual results without measurement.
