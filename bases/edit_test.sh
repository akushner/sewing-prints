#!/bin/bash
# Change one parameter at a time in a saved design and report whether every feature still builds.
#   ./edit_test.sh out/singer_66/singer_66_base.sc rim_height=75mm end_wall=20mm seat_drop=4mm
# The design file is not changed.
design=$1; shift
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$here/build"
for one in "$@"; do
  n=${one%%=*}; v=${one#*=}
  printf '{"commands":[{"command":"parameters.change","params":{"name":"%s","expression":"%s"}}]}' "$n" "$v" > "$here/build/edit_test.json"
  r=$(solidcraft-cli run "$here/build/edit_test.json" --in "$design" --quiet 2>&1 | sed -n 2p | cut -c1-150)
  echo "  $one -> ${r:-ok}"
done
