#!/bin/bash
# usage: feats.sh OUT.tsv [RULES.txt] [key=value ...]   resumable; one `vary 0` score line per rule
# Scoring versions in this folder: feats.tsv = v1 (old scoring), feats2 = v2, feats3 = v3 (all rules), feats4 = v4 (v3 top 150).
# v1 overrides: vary_recur=0 vary_coll_clean=0 vary_cat_velocity=0 vary_confined=1 vary_common_ship=0 vary_cat_cap=0
#               vary_bad=0 vary_fuse_c=1 active_osc=0 vary_soup_pres=0 probe_min=0     (v4 = current defaults)
cd "$(dirname "$0")"; R="$(cd ../.. && pwd)/rulesearch"
OUT=${1:?OUT.tsv}; RULES=${2:-rules.txt}; shift; [ $# -gt 0 ] && shift
touch "$OUT"
while read -r r; do grep -qF "$r	" "$OUT" && continue
  out=$(OMP_NUM_THREADS=${OMP_NUM_THREADS:-14} "$R" feat.cfg vary 0 rule="$r" "$@" 2>&1 | grep -E "^start|bad=" | head -2 | tr '\n' ' ')
  printf '%s\t%s\n' "$r" "$out" >> "$OUT"
done < "$RULES"
echo DONE $(wc -l < "$OUT")
