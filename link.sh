#!/bin/sh
# Links every skill in this repo into the folders coding agents read, so they
# always use this working copy. Run it again after adding or renaming a skill.
#
# ~/.claude/skills  Claude Code
# ~/.agents/skills  Codex, Cursor, OpenCode, Gemini CLI, GitHub Copilot
set -eu

repo=$(cd "$(dirname "$0")" && pwd -P)
failed=0

for dir in "$HOME/.claude/skills" "$HOME/.agents/skills"; do
  mkdir -p "$dir"

  # Drop links to skills that were renamed or removed from this repo.
  for link in "$dir"/*; do
    [ -L "$link" ] || continue
    case $(readlink "$link") in
      "$repo"/*) [ -e "$link" ] || { rm "$link"; echo "removed $link"; } ;;
    esac
  done

  for file in "$repo"/*/SKILL.md; do
    [ -e "$file" ] || continue
    skill=$(dirname "$file")
    link="$dir/$(basename "$skill")"
    if [ -L "$link" ] && [ "$(readlink "$link")" = "$skill" ]; then
      echo "ok      $link"
    elif [ -e "$link" ] || [ -L "$link" ]; then
      echo "skipped $link: something else is there, move it and run again" >&2
      failed=1
    else
      ln -s "$skill" "$link"
      echo "linked  $link"
    fi
  done
done

exit $failed
