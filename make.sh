#!/bin/sh
# ore makes itself. The new one has to make itself again without a difference, and pass every test, before it takes the place of the old one.
# What takes long, to break all that is new on purpose, is done by GitHub after a push (see .github/workflows/check.yml).
set -e
cd "$(dirname "$0")"
new=$(mktemp -d)
bin/ore --make src rt "$new/ore"
"$new/ore" --make src rt "$new/again"
"$new/again" --make src rt "$new/third"
cmp "$new/again" "$new/third"
# the ore that is known to work looks at the new one
bin/ore --check "$new/again"
# once more with hardly any memory, so that everything moves all the time
bin/ore --narrow "$new/again"
# a new case that could never fail ends this here
"$new/again" --break cases
mv "$new/again" bin/ore
# what the next ./make.sh compares with
bin/ore --keep
echo "ore is new"
