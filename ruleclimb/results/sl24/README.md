# 24-cell still life space (2026-11-11)

Space (2^55 rules): required B3ai4acejqrw5ae/S2ceikn3ciy4n, optional B2ikn3nr4ikntyz5cijknqry6aeikn7ce /
S01ce2a3aejknqr4akqrtyz5ceijknq6aeik. The seed `bo$obo$bo!` becomes the 24-cell still life
`5bo$3b2ob2o$2bo5bo$bo7bo$bo7bo$o9bo$bo7bo$bo7bo$2bo5bo$3b2ob2o$5bo!` in every rule of it.
`sl24.cfg` adds the 5-cell c/4 diagonal "boat ship" `b2o$obo$bo!` as a constraint (2^43 rules left);
`rule` must be a rule where it flies, since constraints are evolved under the reference rule.

## SL rate (`climb`, max_bad 0.02, max_cost 1.5)
| rule | SL / soup | bad | cost |
|---|---|---|---|
| B3ai4-iytz5-ir6kn7/S2-a3-q4nqry5eik6aik (climb4) | 1.58 (1.54 on fresh soups) | 2.0% (2.7% fresh) | 1.36M |
| B2i3ai4-yt5-jr6akn7e/S2-a3-q4nz5ek6eik (climb3) | 1.36 | 1.4% | 0.92M |

The SL is the most common still life / oscillator in both (`ash500_*.txt`, `ash.py`); the most common ship
outnumbers it.

## Collisions (`coll_weight 1`, mixed with the SL rate)
Ship + the 24-cell SL → exactly that SL (any place/orientation) + any ships.
| rule | count mode | collisions | SL / soup |
|---|---|---|---|
| B2n3ain4-iknt5-knjq6akn/S2-a3-q4nqz5eknj6i | distinct | 8 outcomes (16 lanes) | 0.76 |
| B3ain4-knytz5ceaiq6aik7e/S2-a3-q4nqz5nj6ik | lanes | 18 lanes (4 outcomes) | 1.02 |

`colls_*_best.rle`: one setup per distinct outcome (`rulesearch CFG coll RULE`); all re-checked with casim
(`vcoll.py`). The distinct rule has eaters, pass-throughs, reflections and a 1 → 5 ship splitter.
