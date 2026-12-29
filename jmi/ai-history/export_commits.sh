#!/usr/bin/env bash
# Export every commit on every branch of the repository, with its AI trailers
# and whether it is in the history of main, of the manuscript branch (PR #76)
# or of the JMI branch (PR #150), to data/commits.tsv. The build reads that
# file, so it does not need the mirror.
#
# Usage: bash jmi/ai-history/export_commits.sh /tmp/mirror jmi/ai-history/data/commits.tsv
# where /tmp/mirror is a blobless clone (commits and trees only):
#   git clone --filter=blob:none --no-checkout \
#     https://github.com/vertical-cloud-lab/tensegrity-optimization /tmp/mirror
set -euo pipefail
mirror="$1"
out="$2"
tmp="$(mktemp -d)"
git -C "$mirror" fetch --quiet origin '+refs/heads/*:refs/remotes/origin/*' || true
git -C "$mirror" rev-list origin/main > "$tmp/main"
git -C "$mirror" rev-list origin/copilot/vertical-cloud-labtensegrity-optimization > "$tmp/ms"
git -C "$mirror" rev-list origin/claude/jmi-submission-20261229 > "$tmp/jmi"
{
  printf 'sha\tauthor_date\tauthor\tcommitter\tsubject\tcoauthor_names\ton_main\ton_manuscript\ton_jmi\n'
  git -C "$mirror" log --remotes --format='%H%x1f%aI%x1f%an%x1f%cn%x1f%s%x1f%(trailers:key=Co-authored-by,valueonly,separator=%x3b)%x1e' \
    | python3 -I -c '
import re, sys
main = set(open(sys.argv[1]).read().split())
ms = set(open(sys.argv[2]).read().split())
jmi = set(open(sys.argv[3]).read().split())
seen = set()
for rec in sys.stdin.read().split("\x1e"):
    rec = rec.strip("\n")
    if not rec:
        continue
    sha, date, author, committer, subject, co = rec.split("\x1f")
    if sha in seen:
        continue
    seen.add(sha)
    clean = lambda s: s.replace("\t", " ").replace("\n", " ")
    # names only: drop the e-mail address of each co-author trailer
    co = ";".join(re.sub(r"\s*<[^>]*>", "", c).strip() for c in co.split(";") if c.strip())
    print("\t".join([sha, date, clean(author), clean(committer), clean(subject), clean(co),
                     str(int(sha in main)), str(int(sha in ms)), str(int(sha in jmi))]))
' "$tmp/main" "$tmp/ms" "$tmp/jmi"
} > "$out"
rm -rf "$tmp"
nb=$(git -C "$mirror" branch -r --format='%(refname:short)' | grep -v -c -E '^origin$|/HEAD$')
printf '{"branches": %s, "exported": "%s"}\n' "$nb" "$(date -u +%Y-%m-%d)" > "$(dirname "$out")/commits-meta.json"
echo "$(($(wc -l < "$out") - 1)) commits on $nb branches written to $out"
