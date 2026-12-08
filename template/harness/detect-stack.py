#!/usr/bin/env python3
"""Detect evidenced frontend stack from a local repo; never execute project code."""
import argparse, json, pathlib, sys
p=argparse.ArgumentParser(); p.add_argument('project'); p.add_argument('--write-profile',action='store_true'); args=p.parse_args()
root=pathlib.Path(args.project).expanduser().resolve()
if not root.is_dir(): sys.exit('ERROR: project directory missing')
pkg=root/'package.json'
if not pkg.exists(): sys.exit('ERROR: package.json missing; unable to determine npm frontend stack. Inspect the repository manually.')
try: info=json.loads(pkg.read_text(encoding='utf-8'))
except (json.JSONDecodeError,UnicodeError) as e: sys.exit(f'ERROR: invalid package.json: {e}')
deps={**info.get('dependencies',{}),**info.get('devDependencies',{})}
if not isinstance(deps,dict): sys.exit('ERROR: dependencies are not an object')
checks={
 'Frameworks': ['next','react','react-dom','vue','nuxt','@angular/core','svelte','@sveltejs/kit','astro','remix','@remix-run/react','react-router','@tanstack/react-router'],
 'Build tools': ['vite','webpack','turbopack','parcel','@rspack/core'],
 'Languages': ['typescript','@types/react'],
 'Styling': ['tailwindcss','@tailwindcss/postcss','sass','styled-components','@emotion/react','postcss','bootstrap'],
 'State': ['zustand','@reduxjs/toolkit','redux','jotai','mobx','pinia'],
 'Data and forms': ['@tanstack/react-query','swr','axios','react-hook-form','zod','@trpc/client'],
 'Tests': ['vitest','jest','@playwright/test','playwright','cypress','@testing-library/react'],
 'Lint and formatting': ['eslint','prettier','biome','@biomejs/biome'],
}
lines=['# Project stack report (generated from package.json)','',f'Source: `{pkg}`','', '> NOTE: dependencies and manifest scripts indicate installed tooling, not necessarily actual usage. Validate against source and config files.','']
for title,names in checks.items():
 found=[f'`{n}` ({deps[n]})' for n in names if n in deps]
 lines += [f'## {title}',', '.join(found) if found else 'Not evidenced in package.json.','']
lines+=['## Package scripts']
scripts=info.get('scripts',{})
if isinstance(scripts,dict) and scripts:
 for name,cmd in scripts.items(): lines.append(f'- `{name}`: `{str(cmd).replace(chr(96),chr(39))}`')
else: lines.append('No scripts defined.')
lines+=['','## Supporting evidence']
for filename in ['package-lock.json','pnpm-lock.yaml','yarn.lock','bun.lock','bun.lockb','next.config.js','next.config.mjs','next.config.ts','vite.config.ts','vite.config.js','astro.config.mjs','tsconfig.json','tailwind.config.js','tailwind.config.ts','playwright.config.ts','vitest.config.ts','eslint.config.mjs','biome.json']:
 if (root/filename).is_file(): lines.append('- `'+filename+'`')
lines+=['','## Manual verification required','- Review source imports, routes, UI patterns, CSS tokens and actual tooling.','- Verify Node/package-manager versions and available commands.','- Review .env handling, CI, browser setup and existing AGENTS/OpenSpec instructions.','- Never infer framework solely from the installed Skills.','']
result='\n'.join(lines)
print(result)
if args.write_profile:
 target=root/'harness'/'PROJECT_PROFILE.md'
 if target.exists(): sys.exit(f'NOT WRITTEN: {target} already exists; review stdout and merge manually.')
 target.parent.mkdir(parents=True,exist_ok=True)
 target.write_text(result,encoding='utf-8')
 print(f'WROTE {target}')
