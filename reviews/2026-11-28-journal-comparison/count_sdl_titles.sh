#!/usr/bin/env bash
# Counts, for each candidate journal, the articles published from 2020-01-01
# to 2026-11-28 whose titles name a self-driving lab or autonomous
# experimentation, or Bayesian optimization. It is a rough, like-for-like
# measure of how often each journal publishes this kind of work.
#
# Method: one Crossref search per journal (ISSN filter, journal articles
# only, a fixed keyword query, up to 1000 hits), then a regular expression
# on the titles of the hits. Titles only, so papers that say "self-driving
# lab" only in the abstract are missed in every journal alike. Repeated
# titles count once: Wiley registers cover art under its own DOI with the
# article's title, and RSC "Commit" notes repeat the title they comment on.
#
# Usage: bash count_sdl_titles.sh > sdl-title-counts.csv
# Needs curl and jq. Writes the raw hits to $OUT (default /tmp/jcount).
set -euo pipefail

OUT=${OUT:-/tmp/jcount}
mkdir -p "$OUT"
FROM=2020-01-01
UNTIL=2026-11-28
QUERY="self-driving laboratory autonomous experimentation closed-loop Bayesian optimization robotic platform"
# Matches "self-driving lab", "Self-Driven ... synthesis", "autonomous
# experimentation" and similar; the dot allows the Unicode hyphens some
# publishers use in titles. "Closed-loop" alone is left out because IEEE
# control journals use it for feedback control.
SDL_RE='self.?driv(ing|en) (lab|laborator|fluidic|manufactur|physical|experiment|platform|chem|material)|self.?driv(ing|en) .*(synthesis|laborator)|autonomous (lab|experiment|discovery|research|robotic experiment|nanocrystal|material|chem|synthes)|(sdl|sdls)\b'
BO_RE='bayesian optimi[sz]ation'

echo "journal,issn,articles_${FROM}_to_${UNTIL},search_hits,sdl_titles,bo_titles"
while IFS=: read -r name issn; do
  total=$(curl -s -m 60 --retry 4 --retry-delay 5 --retry-all-errors -G \
    "https://api.crossref.org/works" \
    --data-urlencode "filter=issn:${issn},from-pub-date:${FROM},until-pub-date:${UNTIL},type:journal-article" \
    --data-urlencode "rows=0" | jq -r '.message["total-results"]')
  curl -s -m 120 --retry 4 --retry-delay 5 --retry-all-errors -G \
    "https://api.crossref.org/works" \
    --data-urlencode "filter=issn:${issn},from-pub-date:${FROM},until-pub-date:${UNTIL},type:journal-article" \
    --data-urlencode "query.bibliographic=${QUERY}" \
    --data-urlencode "rows=1000" \
    --data-urlencode "select=DOI,title,published" \
    -o "${OUT}/${issn}.json"
  hits=$(jq '.message.items | length' "${OUT}/${issn}.json")
  sdl=$(jq --arg re "$SDL_RE" '[.message.items[] | select((.title[0] // "") | test($re; "i")) | .title[0] | ascii_downcase | gsub("^commit: "; "")] | unique | length' "${OUT}/${issn}.json")
  bo=$(jq --arg re "$BO_RE" '[.message.items[] | select((.title[0] // "") | test($re; "i")) | .title[0] | ascii_downcase | gsub("^commit: "; "")] | unique | length' "${OUT}/${issn}.json")
  echo "\"${name}\",${issn},${total},${hits},${sdl},${bo}"
done <<'EOF'
Digital Discovery:2635-098X
Advanced Intelligent Systems:2640-4567
npj Computational Materials:2057-3960
npj Advanced Manufacturing:3004-8621
npj Robotics:2731-4278
IEEE Transactions on Automation Science and Engineering:1545-5955
IEEE/ASME Transactions on Mechatronics:1083-4435
Device:2666-9986
Journal of Mechanical Design:1050-0472
EOF
