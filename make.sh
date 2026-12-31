#!/bin/sh
# ore makes itself. The new one has to make itself again without a difference, and pass every test, before it takes the place of the old one.
set -e
cd "$(dirname "$0")"
new=$(mktemp -d)
bin/ore --make src rt "$new/ore"
"$new/ore" --make src rt "$new/again"
"$new/again" --make src rt "$new/third"
cmp "$new/again" "$new/third"
python3 tests/run.py "$new/again"
mv "$new/again" bin/ore
echo "ore is new"
