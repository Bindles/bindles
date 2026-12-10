#!/usr/bin/env bash
# Score every public project. 100 points, nine checks.
REPOS="bindles/iron bindles/ironauth bindles/zeta bindles/contributions bindles/codefield
bindlez/fuel bindlez/codefield-learning bindlez/doubloon bindlez/knuth-eye bindlez/bdo-vision
bindlez/keyless bindlez/fairycodex bindlez/bridgebooking bindlez/aos-build-lab
bindlez/bdo-companion bindlez/zeta-1.0.0 bindlez/bindlez.github.io"

echo "| Project | README 10 | Run 5 | Demo link 5 | Live site 25 | Description 10 | Topics 10 | License 10 | Tests 15 | CI 10 | Score |"
echo "|---|---|---|---|---|---|---|---|---|---|---|"

for R in $REPOS; do
  M=$(gh api "repos/$R" --jq '"\(.description//"")|\(.topics|length)|\(.license.spdx_id//"none")|\(.default_branch)"' 2>/dev/null)
  DESC=${M%%|*}; REST=${M#*|}; TOPICS=${REST%%|*}; REST=${REST#*|}; LIC=${REST%%|*}
  RD=$(gh api "repos/$R/readme" --jq .content 2>/dev/null | base64 -d 2>/dev/null)
  [ -n "$RD" ] && RD_OK=1 || RD_OK=0
  printf '%s' "$RD" | grep -q '```' && RUN=1 || RUN=0
  printf '%s' "$RD" | grep -qE '!\[|github\.io|freebuff\.site' && DEMO=1 || DEMO=0
  if gh api "repos/$R/pages" >/dev/null 2>&1; then SITE=1; else SITE=0; fi
  [ -n "$DESC" ] && D=1 || D=0
  [ "$TOPICS" -ge 3 ] 2>/dev/null && T=1 || T=0
  [ "$LIC" != "none" ] && L=1 || L=0
  if gh api "repos/$R/contents" --jq '.[].name' 2>/dev/null | grep -qiE '^(tests?|spec)$' || printf '%s' "$RD" | grep -qiE 'test'; then TE=1; else TE=0; fi
  WF=$(gh api "repos/$R/contents/.github/workflows" --jq 'if type=="array" then length else 0 end' 2>/dev/null); [ "${WF:-0}" -gt 0 ] 2>/dev/null && CI=1 || CI=0

  S=$(( RD_OK*10 + RUN*5 + DEMO*5 + SITE*25 + D*10 + T*10 + L*10 + TE*15 + CI*10 ))
  mark() { [ "$1" -eq 1 ] && echo "yes" || echo "no"; }
  echo "| $R | $(mark $RD_OK) | $(mark $RUN) | $(mark $DEMO) | $(mark $SITE) | $(mark $D) | $(mark $T) | $(mark $L) | $(mark $TE) | $(mark $CI) | **$S** |"
done
