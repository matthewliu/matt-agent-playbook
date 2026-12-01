#!/usr/bin/env bash
# Copy the shared files from this repo's main branch into the public repo
# checkout, validate them, and open a pull request on the public repo.
#
# Usage: sync-public.sh [--local] <public-repo-checkout>
#   --local  Stop after validation. Leave the sync branch in the public
#            checkout for review. Do not commit, push, or open a pull request.
#
# The script copies only SYNC_PATHS. It never copies docs/work, README.md,
# AGENTS.md, CLAUDE.md, LICENSE, or .gitignore, because the public repo keeps
# its own versions of those files and docs/work holds private research.
# It also never copies the engineering-preferences skill or its generated
# rule. The private version describes Matthew himself. A friend who installs
# the public skills must not tell their agents that they are Matthew.
# It never merges. A person reviews and merges the public pull request.

set -euo pipefail
unset CDPATH

SYNC_PATHS=(skills rules scripts docs/guides .github)
# Paths inside SYNC_PATHS that the public repo keeps as its own versions.
# A leading slash anchors the pattern at the top of each synced path.
# rsync --delete does not remove excluded files from the public checkout.
KEEP_PUBLIC=(/engineering-preferences/ /engineering-preferences.md /company-denylist.local .DS_Store)
DENYLIST="scripts/company-denylist.local"

usage() {
  sed -n '2,16p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'
}

die() {
  echo "sync-public: $*" >&2
  exit 1
}

local_only=0
public=""
while [ $# -gt 0 ]; do
  case "$1" in
    --local) local_only=1 ;;
    -h|--help) usage; exit 0 ;;
    -*) usage >&2; die "unknown option: $1" ;;
    *) [ -z "$public" ] || die "give one public checkout"; public="$1" ;;
  esac
  shift
done
[ -n "$public" ] || { usage >&2; exit 2; }

PRIVATE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PUBLIC="$(cd "$public" && pwd)" || die "no such folder: $public"
[ "$PRIVATE" != "$PUBLIC" ] || die "the public checkout is this repo"
git -C "$PUBLIC" rev-parse --is-inside-work-tree >/dev/null 2>&1 || die "$PUBLIC is not a git checkout"

# 1. The source must be exactly origin/main, with no local edits.
git -C "$PRIVATE" fetch -q origin main
src_sha="$(git -C "$PRIVATE" rev-parse HEAD)"
[ "$src_sha" = "$(git -C "$PRIVATE" rev-parse origin/main)" ] \
  || die "this checkout is not at origin/main. Sync only from main."
[ -z "$(git -C "$PRIVATE" status --porcelain -- "${SYNC_PATHS[@]}")" ] \
  || die "this checkout has local edits in the synced paths"
short="$(git -C "$PRIVATE" rev-parse --short HEAD)"

# 2. Start a fresh branch from the public main.
[ -z "$(git -C "$PUBLIC" status --porcelain)" ] || die "the public checkout has local edits"
git -C "$PUBLIC" fetch -q origin main
branch="sync/private-main-$short"
if git -C "$PUBLIC" rev-parse --verify -q "refs/heads/$branch" >/dev/null; then
  die "branch $branch already exists in the public checkout"
fi
git -C "$PUBLIC" switch -q -c "$branch" origin/main

# 3. Copy the synced paths. --delete removes files that main no longer has.
for path in "${SYNC_PATHS[@]}"; do
  [ -e "$PRIVATE/$path" ] || die "missing in private main: $path"
  mkdir -p "$PUBLIC/$path"
  rsync -a --delete "${KEEP_PUBLIC[@]/#/--exclude=}" "$PRIVATE/$path/" "$PUBLIC/$path/"
done

if [ -z "$(git -C "$PUBLIC" status --porcelain)" ]; then
  git -C "$PUBLIC" switch -q -
  git -C "$PUBLIC" branch -q -D "$branch"
  echo "sync-public: already in sync with private main $short"
  exit 0
fi

# 4. Privacy checks on the files that changed.
changed="$(git -C "$PUBLIC" status --porcelain | cut -c4-)"
if printf '%s\n' "$changed" | grep -q '^docs/work'; then
  die "a docs/work path reached the public checkout"
fi
email="$(git -C "$PRIVATE" config user.email || true)"
if [ -n "$email" ] && grep -rIqF -- "$email" "${SYNC_PATHS[@]/#/$PUBLIC/}"; then
  die "your git email appears in the synced files"
fi

# 5. Run the public repo's validation with the private company denylist.
copied_denylist=0
if [ -f "$PRIVATE/$DENYLIST" ] && [ ! -e "$PUBLIC/$DENYLIST" ]; then
  cp "$PRIVATE/$DENYLIST" "$PUBLIC/$DENYLIST"
  copied_denylist=1
fi
cleanup() {
  if [ "$copied_denylist" = 1 ]; then rm -f "$PUBLIC/$DENYLIST"; fi
}
trap cleanup EXIT
(cd "$PUBLIC" && bash scripts/validate.sh) || die "validation failed. Fix it in the private repo first."
if [ "$copied_denylist" = 0 ]; then
  echo "sync-public: note: no $DENYLIST. The company name check did not run." >&2
fi

git -C "$PUBLIC" add -A -- "${SYNC_PATHS[@]}"
git -C "$PUBLIC" diff --cached --stat

if [ "$local_only" = 1 ]; then
  echo "sync-public: validated. Branch $branch is left in $PUBLIC for review."
  exit 0
fi

# 6. Commit, push, and open a pull request. Do not merge.
git -C "$PUBLIC" commit -q -m "sync: shared files from private main $short"
git -C "$PUBLIC" push -q -u origin "$branch"
body="$(mktemp)"
{
  echo "## Executive summary"
  echo
  echo "Copies the shared skills, rules, scripts, runbook, and CI files from the private repo's main branch at \`$short\`."
  echo
  echo "## Scope"
  echo
  echo "Included: \`${SYNC_PATHS[*]}\`."
  echo
  echo "Excluded: \`docs/work\`, \`README.md\`, \`AGENTS.md\`, \`CLAUDE.md\`, \`LICENSE\`, \`.gitignore\`, and the \`engineering-preferences\` skill and rule. The public repo keeps its own versions."
  echo
  echo "## Validation"
  echo
  echo "- \`bash scripts/validate.sh\` passed on the synced files."
  echo "- No \`docs/work\` path and no committer email are in the synced files."
  [ "$copied_denylist" = 1 ] || echo "- The company name check did not run. No local denylist was present."
  echo
  echo "## Changed files"
  echo
  git -C "$PUBLIC" diff --name-status HEAD~1 HEAD | sed 's/^/- /'
  echo
  echo "## Human next steps"
  echo
  echo "1. Read the diff for private names or details."
  echo "2. Approve the merge."
} > "$body"
(cd "$PUBLIC" && gh pr create --base main --head "$branch" \
  --title "Sync shared files from private main $short" --body-file "$body")
rm -f "$body"
