#!/bin/bash
# commit.sh B  (message on stdin): one commit for batch B, then fetch, merge and push
set -e
B=$1
cd /home/user/Compiler
S=handoff/2026-12-06-merge/step5
P="chain chain-inbox research expert kit $S/lead-commit.sh $S/out-$B $S/final-$B.jsonl $S/waiting-V.tsv $S/twins-V.tsv $S/TRANCHE-2.md"
for f in $S/lead-$B.jsonl $S/deferred-$B.jsonl; do [ -e $f ] && P="$P $f"; done
git add -A $P
: "${CLAUDE_SESSION_URL:?set CLAUDE_SESSION_URL to the session link}"
MSG=$(cat)
git commit -q -F - <<EOF
$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: $CLAUDE_SESSION_URL
EOF
git fetch -q origin ccr-5756739d-dxf694
git merge -q --no-edit origin/ccr-5756739d-dxf694
for i in 1 2 3 4; do git push -q -u origin ccr-5756739d-dxf694 && break || sleep $((2**i)); done
git log --oneline -1
