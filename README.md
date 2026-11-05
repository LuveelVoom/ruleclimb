# ruleclimb

Rule-space search tools for range-1 Moore rules (Life-like, INT, MAP).

| Folder | What it is |
|---|---|
| [`ruleclimb/`](ruleclimb) | `rulesearch`: constrained rule search. Patterns must evolve exactly as in a reference rule; within that, hill-climb to make target objects soup-common, or explore for new ships, oscillators, puffers/guns, catalysts, signals and fuses. `make`, then see its README. Results in `ruleclimb/results/`. |
| [`randrule/`](randrule) | Random INT rule generator, optionally limited to part of rule space (exclude, include, within, contains). `python3 randrule/randrule.py --help`. Results in `randrule/results/`. |

Both moved here from [LuveelVoom/life-misc](https://github.com/LuveelVoom/life-misc) with their history.
