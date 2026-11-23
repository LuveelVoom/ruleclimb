# Clock rule search (2026-11-23)

Goal: an INT rule whose soups make many clocks (`2bo$obo$bobo$bo!`, p2), with a common ship, lifelike
soups, catalysts (p2 catalysts are fine), still lifes, and no common small phoenixes.

## Rules

| rule | clock/soup | ship/soup | phoenix/soup | catalytic reactions | soup cost / median life | notes |
|---|---|---|---|---|---|---|
| `B2i3-cqry4acikrt5cek6-ek7e8/S2cei3-n4-aejq5akn6-ik8` | 0.86 | c/3 1.0 | 0 | 39–42 | 0.9M / ~320 gens | main rule, `clock_rule_collection.rle`; 70 ash species; tub reflects the c/3 ship 180° |
| `B2i3-cqry4aikrt5ckr6can7e8/S2cei3-n4-eajq5akn6can8` | 0.59 | c/3 0.77 | 0 | 77 | 0.32M / ~216 | `avoid` climb seed 1, `catalysis_variant_rare.rle`; c/6 ship `3o$obo$b2o!` (0.24/soup), 90° reflector (4c/19 + 3-cell p2), c/5→c/3 and 4c/19→c/6 converters |
| `B2i3-cqry4aikrt5ck6can7e8/S2cei3-n4-eajq5eakn6can8` | 1.11 | c/3 0.69 | 0 | 64 | 0.37M / ~218 | `avoid` climb seed 2; c/6 ship; tub reflector |
| `B2e3aijn4artyz5ejkq6ai7c/S2ce3-ekq4-aejy5ary6ck7c` | 1.0 | c/3 1.3–1.5 | ~7 | 1 (11 with p2 catalysts) | 1.1M / ~250 | first rule; R- and P-pentomino → clock; ash is 12 species, mostly phoenixes |

Ships in the main rule: c/3 diagonal `2o$b2o$2bo!`, 4c/19 diagonal `3o$3bo$bo2bo$3bo!`, c/3 orthogonal
`2bo$2o$2o$4o!`, c/5 diagonal `4b2o$3b2o$3bo$b2o$2o$o!`. Oscillators from C1 + symmetric soup scans:
p4 p5 p6 p8 p10 p12 p18 p44 p101 (p101 28 cells, common in D8 soups).

## Facts found

- The T-tetromino cannot become a single clock (its mirror axis runs through a cell column; a clock
  cannot sit on it), and 0 of 2M random rules with the clock forced made any clock from it.
  In the main rule the T-tetromino becomes the 5-cell p2 `2bo$3o$2bo!`.
- With the clock p2, S1c = 0 is forced, so B2e = 1 ⇔ the 2-cell diagonal phoenix `bo$o!` exists.
  All high-clock rules from the first sample used B2e; the phoenix-free rules have B2e = 0.
- The Z-tetromino p2 `b2o$2o!` is completely determined by the c/3 ship's transitions: it cannot be
  removed while that ship exists, only made rarer.
- EPE `-t` matches the target only in the orientation given (translation allowed). Z-tetromino →
  clock: 0 solutions, exhaustive within an 8×8 box and 20 gens (35 s). L, R and J5 seeds did not finish in 120 s.

## Method

1. `sampler/tsample.c`: random isotropic rules with the clock forced p2; a seed must settle into
   clocks (2M rules per seed in seconds). `tscore.c` scores candidates on 13 seeds + 300 5×5 soups.
2. rulesearch `census` on the top 300 → start rules.
3. rulesearch `vary` with the options added for this search (`probe_oscs`, `vary_catalysis`,
   `vary_phoenix`, `vary_still_rate`, `avoid`, `vary_rate`, `vary_infeasible`); configs in `configs/`.

## Rejected attempts (with numbers)

- `climb` from B3/S23 on clock + glider rate: 0.003 clocks/soup after 400 iterations; the climb went to
  rules whose soups die at once (cost 0.07M vs Life 2.4M). No gradient from zero clocks.
- T-tetromino → ≥ 3 clocks with the glider forced: 0 in 200k rules; with only the clock forced: 0 in 2M.
- `vary` from the first rule with R/P → clock frozen (config 1): no mutant beat the start in 300 iterations.
- Config 2 with the default infeasibility penalty 10: the climb gave up B2e, clocks fell to 0.05–0.07/soup
  while variety went 42 → 78. With `vary_infeasible 1000`: stuck at the start (phoenix ~7/soup), 500 iterations.
- Forcing S1c = 1 to turn the 2-cell phoenix into a block: impossible, the clock needs S1c = 0.
- Config 3 (`vary_rate clock 6` from a phoenix-free, clock-poor rule): clocks stayed ~0.065/soup in 600 iterations.
- B2e-free start rules from the sample: phoenix 0 but 0.3–0.37 clocks/soup and short soups (cost 0.14–0.22M);
  config 4 seed 2 turned one of them into the main rule (seed 1 only reached 0.36 clocks/soup).
- Config 5 (`avoid` the three common small p2s): their rate 4.8 → 2.9–3.2/soup, but soups got shorter
  (median ~320 → ~217 gens, cost 0.9M → 0.32–0.37M).

## Open

- The p5 p6 p8 p12 p18 p44 oscillators passed only a connected-envelope check, not a strict pseudo test.
- The 19-cell c/6 output of the 4c/19→c/6 converter (ship + tagalong?) was not split.
- Pre-existing rulesearch quirk: D8 censuses report "p202" (and some "p101") objects whose logged RLE is p2;
  probably the `active_osc` whole-soup check logging a different state from the one measured. Not traced.
- Next ideas: more seeds of config 5 with `vary_lifespan` raised; avoid-penalty runs from the main rule
  with a soup-cost floor.
