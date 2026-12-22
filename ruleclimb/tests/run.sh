#!/bin/sh
# Known-answer test, a few seconds: sh tests/run.sh [BINARY] [--update]
# Runs short searches (fixed seeds, 1 and all threads) and compares the output with tests/expected.txt.
cd "$(dirname "$0")/.." || exit 1
ROOT=$PWD; BIN=./rulesearch; UP=0
for a in "$@"; do case $a in --update) UP=1 ;; *) BIN=$a ;; esac; done
BIN=$(cd "$(dirname "$BIN")" && pwd)/$(basename "$BIN")
[ -x "$BIN" ] || { echo "build it first: make"; exit 1; }
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
cp tests/*.cfg examples/diag_ship_explore.cfg "$T"; cd "$T" || exit 1
SHIP=B2ce3akqy4ejytw5cknq6ak8/S12in3ajq4ejywz5cajqr6-an7e8
run() { echo "== $*"; "$BIN" "$@" log=none archive=none best=best.txt 2>&1 | grep -v '^time '; }
all() {
    run life.cfg check
    run life.cfg census B3/S23 400
    run life.cfg census B36/S23 200
    run life.cfg ash B3/S23 200 8
    run map.cfg check
    run map.cfg census "$(sed -n 's/^rule //p' map.cfg)" 200
    run diag_ship_explore.cfg check
    run diag_ship_explore.cfg census $SHIP 300
    run diag_ship_explore.cfg climb 6 soups=300
    run life.cfg census B03/S23 50
}
all > got.txt
if [ $UP = 1 ]; then cp got.txt "$ROOT/tests/expected.txt"; echo "updated"; exit 0; fi
fail=0
diff "$ROOT/tests/expected.txt" got.txt > d.txt || { fail=1; echo "DIFFERENT from tests/expected.txt:"; head -40 d.txt; }
OMP_NUM_THREADS=1 all > got1.txt
cmp -s got.txt got1.txt || { fail=1; echo "output depends on the thread count"; }
[ $fail = 0 ] && echo "all match"
exit $fail
