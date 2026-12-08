#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SOURCE="$ROOT/template"
if [[ $# -lt 1 || $# -gt 4 ]]; then
  echo "Usage: $0 /path/to/project [--apply] [--skills-only] [--create]" >&2
  exit 2
fi
TARGET="$1"
shift
APPLY=0
SKILLS_ONLY=0
CREATE=0
for arg in "$@"; do
  case "$arg" in
    --apply) APPLY=1 ;;
    --skills-only) SKILLS_ONLY=1 ;;
    --create) CREATE=1 ;;
    *) echo "Unknown argument: $arg" >&2; exit 2 ;;
  esac
done
if [[ ! -d "$TARGET" ]]; then
  if [[ $CREATE -eq 1 && $APPLY -eq 1 ]]; then mkdir -p "$TARGET"; elif [[ $CREATE -eq 1 ]]; then echo "WOULD CREATE: $TARGET"; else echo "Project directory does not exist: $TARGET" >&2; exit 1; fi
fi
if [[ -d "$TARGET" ]] && [[ "$(cd "$TARGET" && pwd -P)" == "$(cd "$SOURCE" && pwd -P)" ]]; then
  echo "Refusing to install into source template" >&2
  exit 1
fi
echo "Target: $TARGET"
echo "Mode: $([[ $APPLY -eq 1 ]] && echo 'copy missing files' || echo 'dry run')"
count=0; skipped=0
while IFS= read -r -d '' src; do
  rel="${src#"$SOURCE"/}"
  if [[ $SKILLS_ONLY -eq 1 && "$rel" != .agents/skills/* ]]; then continue; fi
  dest="$TARGET/$rel"
  parent="$(dirname "$dest")"
  while [[ "$parent" != "$TARGET" && "$parent" != "." && "$parent" != "/" ]]; do
    if [[ -L "$parent" ]]; then echo "Refusing symlink parent: $parent" >&2; exit 1; fi
    parent="$(dirname "$parent")"
  done
  if [[ -e "$dest" || -L "$dest" ]]; then
    echo "SKIP existing: $rel"
    skipped=$((skipped+1))
  elif [[ $APPLY -eq 1 ]]; then
    mkdir -p "$(dirname "$dest")"
    cp -p "$src" "$dest"
    echo "ADD: $rel"
    count=$((count+1))
  else
    echo "WOULD ADD: $rel"
    count=$((count+1))
  fi
done < <(find "$SOURCE" -type f -print0)
echo "Files $([[ $APPLY -eq 1 ]] && echo added || echo 'to add'): $count; skipped existing: $skipped"
echo "Next: open harness/prompts/INIT_PROJECT.md in the target project."
