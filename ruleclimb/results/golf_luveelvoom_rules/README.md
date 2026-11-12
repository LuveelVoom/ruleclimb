# Golfing LuveelVoom's rules (2026-11-11)

Starting rules: the rules posted with patterns in the "LuveelVoom's Rules" thread (pages 1–2), scored with
`feat.cfg` (`scores.tsv`). Three picked; each golfed twice (`vary 250`, seeds 1–3 and 11–13) with its two most
common soup ships as exact constraints (`golf*.cfg`). Final scores (`sc_*.txt`) and probe summaries (`pv_*.txt`)
use the current scoring incl. `vary_signal 8`, `vary_wick 0.2`; the golfs themselves ran with signal 4 / wick 1.
`set.txt` maps the short names (o = original, g = golfed) to rules.

| from | golfed rule | notable (per 1000 soups) |
|---|---|---|
| B34cejkny5k/S2-i34ejqz7e | B2i3-kq4ikjqywz5ikjqr6k/S2-i34ijqwz5ny6i7e8 | c/23 diagonal `b2o$o2bo$bobo!` (72), p16 `3o$2bo$2bo!` (430), p10, c/6d, c/4o; median soup 335 gens |
| B34cejkny5k/S2-i34ejqz7e | B2i34ceknjy5kr/S2-i34ejqz7e (+B2i, +B5r) | all four ships commoner; c/34 diagonal `b3o$o2bo$o2bo$3bo$b2o!` (4); reusable c signal (`signal.rle`) |
| B2e3-k4a/S23r4a8 | B2e3-ceq4cnqywz5e6ean8/S23ry4ceajrt5-ciny6-an8 | c/5 diagonal `b2o$o$obo!` (1489); bad soups 6.5% → 3% |
| B2e3-k4a/S23r4a8 | B2e3-ckqy4ajq5c6n7c/S2-n3cery4kjqy5akjry6-ea7e8 | p56 `o$o2bo$b2o!` (102), p116 (66), p7 (302), 3c/14 diagonal (16) |

Bubbles IV (B3ai4-z5-n7e/S2-a3-e4n) golfs gained a c/3 orthogonal ship or a common p5 but lost the common
24-cell still life and p16. Not golfed: B2in3aeinq4ainr/S23-jy4cqt (its c/3 tech is engineered; soups are confined).

The signal in `signal.rle` leaves the wick intact behind it; a second identical defect 30 gens later travels the
same way (checked on the probe's 82×82 setup).
