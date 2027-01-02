#!/bin/sh
# Brings the lessons, recordings and pictures of Yusr into Sharh. Nothing is generated again: a recording is found by
# the key of its Arabic text, which is the same in both apps. Code, look, names and settings of Sharh are not touched.
# Usage, from the root of the repository:  sh sharh-mobile/tools/from-yusr.sh [branch or commit of Yusr]
set -e
Y=${1:-origin/claude/project-thread-nmtpqe}
T=$(mktemp -d)
git archive "$Y" arabiyya-mobile/content-src arabiyya-mobile/public/audio arabiyya-mobile/public/img arabiyya-mobile/tools/illustrate \
  arabiyya-mobile/tools/tts arabiyya-mobile/tools/lint3.py arabiyya-mobile/tools/known3.txt | tar x -C "$T"
S=$T/arabiyya-mobile
rm -rf "$S/content-src/pages"            # scans of the book never go into Sharh
rm -f "$S/tools/illustrate/art.py"       # signs with the name of the app
rm -f "$S/tools/tts/tts.py" "$S/tools/tts/b1u02.json" "$S/tools/tts/b1u02-16.json" "$S/tools/tts/b2.json"  # project number, name
cp -R "$S/." sharh-mobile/
rm -rf "$T"
(cd sharh-mobile && DRAFTS=1 python3 content-src/build.py && python3 tools/spelling.py && python3 tools/faces.py && python3 tools/tts/manifest.py)
echo "from $(git rev-parse --short "$Y")" > sharh-mobile/content-src/FROM-YUSR
git status --short sharh-mobile | cut -c1-2 | sort | uniq -c
