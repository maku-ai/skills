#!/usr/bin/env bash
#
# Verifies that every copy in this repo still matches its source.
#
# The top level is what the Claude Code plugin reads (.claude-plugin/
# marketplace.json has source "./"). plugins/maku/ is what the Codex plugin
# reads (.agents/plugins/marketplace.json points there). plugins/maku-cursor/
# is what the Cursor plugin reads. cli/SKILL.md is the standalone skill that
# `npx skills add maku-ai/skills` installs; skills/cli/SKILL.md is the same
# skill inside the plugin. They are kept in sync by hand with `cp`, so editing
# one side silently leaves the other serving stale content.
#
# Run locally before committing:
#   ./.github/scripts/check-mirror.sh

set -euo pipefail

cd "$(dirname "$0")/../.."

status=0
check() {
  local src=$1 dest=$2
  if [[ ! -e $dest ]]; then
    echo "::error::$dest is missing"
    status=1
  elif ! diff -rq "$src" "$dest"; then
    echo "::error::$src and $dest have drifted"
    status=1
  fi
}

# Trees duplicated into plugins/maku/.
for tree in skills agents hooks rules; do
  check "$tree" "plugins/maku/$tree"
done
check .codex-plugin/plugin.json plugins/maku/.codex-plugin/plugin.json

# Trees duplicated into plugins/maku-cursor/. Its hooks and rules use Cursor's
# own formats, so only the skills, agents and hook shims are copies.
for tree in skills agents; do
  check "$tree" "plugins/maku-cursor/$tree"
done
check scripts plugins/maku-cursor/bin

# The standalone skill and the plugin's copy of it.
check cli/SKILL.md skills/cli/SKILL.md

if [[ $status -ne 0 ]]; then
  cat >&2 <<'MSG'

A copy is out of sync. Copy the file you changed over every copy of it, then
commit both:

  cp <changed-file> <copy>
  ./.github/scripts/check-mirror.sh
MSG
  exit 1
fi

echo "every copy matches its source."
