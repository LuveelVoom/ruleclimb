# Forum rules: replies and the variety score (2026-11-11)

Input: ConwayLife.com "Other Cellular Automata" thread listing (1,971 threads, snapshot 2026-10-24) with the
Hensel rule parsed from each title. `threads.json` is the extract (`extract.py`, from the source spreadsheet,
which is not included). Used: 2-state decoded rules, no Generations (76 threads), no B0 (24; rulesearch forces
B0 off) → 583 threads, 564 distinct rules (`rules.txt`).

## Replies vs rule behaviour
`outcome.py` adjusts log(1+replies) by creation year (mean over all OCA threads that year; year explains only
2.7% of the variance). `analyse.py SCORES.tsv` correlates the `vary` components with it (Spearman, permutation
p, BH-corrected), fits a ridge regression cross-validated by author, and tests the author effect.

- Single components correlate weakly but significantly (ρ 0.12–0.18 for catalysts, ash diversity, soup lifespan,
  collisions, ships); within one author's threads: more still lifes / ash species / longer soups → more replies,
  explosive rules → fewer.
- All components together explain ~2% of reply variance on unseen authors (CV R² 0.021 vs 0.004 shuffled).
  Author explains ~6% beyond chance. Too weak to use as an objective.
- The total variety score correlates 0.15 (v1) → 0.18 (v2) with adjusted replies.

## Scoring revisions (`feats*.tsv`, one `vary 0` line per rule; `feats.sh` reproduces them)
| file | scoring | change |
|---|---|---|
| feats.tsv | v1 | original |
| feats2.tsv | v2 | `vary_recur 2`, `vary_coll_clean 3`, `vary_cat_velocity 1`, `vary_confined 0.2` |
| feats3.tsv | v3 | + `vary_common_ship 1`, `vary_cat_cap 15`, `vary_fuse_c 0`, `vary_bad 2`, `active_osc 1` |
| feats4.tsv | v4 | + `vary_soup_pres 1`, `probe_min 0.005` (v3 top 150 only) |

What each fixed, with the rule that showed it:
- One-off oscillators: B3458/S568 had 17 periods, every shape seen once (random geometry) → 102.6 to 3.0.
- Collision outcomes counted debris piles: Savanna[h] had 4,675 distinct single-object outcomes.
- Catalyst kinds per ship shape: one c/2 ship family with ~12 tagalong variants made dozens of "converters"
  (B3aeij4w5k7e/S2-i3-a4aiq5ir, 163.7 in v1).
- Confined rules (B45678/S1234, B45678/S123567) topped v2 briefly.
- Movero VIII's "persistent active regions" (54/1000 soups) are p68 oscillators whose parts lie > 2 cells apart.
- Score noise between soup sets (`noise.tsv` → `noise2.tsv`, `noisestat.py`): catalysts 36%, soup behaviours 20%,
  ships 18%, oscillators 13% of the variance; rare library objects and one-soup puffers were the main causes.
  Remaining noise ±1.2–2.8 at 1000 soups: ranks within ~5 points are ties.

v4 top 5: Savanna[h] `B2e3aeiy4ce5i6c7e/S2-n3-a4artz5aeny6cn`, Calthrops
`B2n3ainy4aijqyz5einy6aci7e/S23-ajkq4cjkrwy5jk6-en7c`, `B2ce3ai/S1c24-i567e`, Movero VIII
`B2-a5k6n7c/S12-i3ij4k5j8`, `B2ce3-ir4a5y/S2-c3-y`. All have several soup-common ships, mostly oblique.
Rules known for engineered patterns (LeapLife, tlife, Day & Night) score mid or low: soups do not show what
makes them interesting.

`top_progress.txt`: running top rule during the v2/v3 rescoring. `summ.py`: summary of a `probe` output.
