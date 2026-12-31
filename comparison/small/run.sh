#!/bin/sh
# Runs every small task in every language. The answers must match within a task.
cd "$(dirname "$0")" || exit 1
for task in filter total rank; do
  for file in "$task"/*; do
    case $file in
      *.sh) run=sh ;; *.py) run=python3 ;; *.rb) run=ruby ;; *.mjs) run=node ;; *) continue ;;
    esac
    printf '%s: %s\n' "$file" "$($run "$file" | paste -sd, -)"
  done
done
