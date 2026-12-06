import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../lib"))
import casim as C
# 512-index, MAP order: bit (8 - (3*r + c)) for row r, col c (NW=256 ... SE=1)
def grid(i): return [[(i >> (8 - (3*r + c))) & 1 for c in range(3)] for r in range(3)]
def idx(g): return sum(g[r][c] << (8 - (3*r + c)) for r in range(3) for c in range(3))
def syms(g):
    out = []; h = g
    for _ in range(4):
        h = [list(x) for x in zip(*h[::-1])]           # rotate
        out.append(h); out.append([row[::-1] for row in h])  # and mirror
    return out
cls = {}; cmap = []
for i in range(512):
    k = min(idx(s) for s in syms(grid(i)))
    cls.setdefault(k, len(cls)); cmap.append(cls[k])
assert len(cls) == 102
life = C.Rule("B3/S23").table
# forced: every neighbourhood seen (bbox+1) while clock runs 2 gens and glider 4 gens in Life
import numpy as np
forced = {}
for rle, gens in [('2bo$obo$bobo$bo!', 2)]:
    p = C.parse_rle(f"x=0,y=0,rule=B3/S23\n{rle}")
    for g in range(gens):
        cs = set(p.coords()); xs = [x for x, _ in cs]; ys = [y for _, y in cs]
        for y in range(min(ys)-1, max(ys)+2):
            for x in range(min(xs)-1, max(xs)+2):
                n = idx([[1 if (x+dx, y+dy) in cs else 0 for dx in (-1, 0, 1)] for dy in (-1, 0, 1)])
                forced[cmap[n]] = int(life[n])
        p.step(1)
forced[cmap[0]] = 0
print(f"// {len(forced)} forced classes", file=sys.stderr)
with open('tables.h', 'w') as f:
    f.write('static const int CMAP[512]={' + ','.join(map(str, cmap)) + '};\n')
    fv = [forced.get(c, -1) for c in range(102)]
    f.write('static const int FORCED[102]={' + ','.join(map(str, fv)) + '};\n')
    # class representative index for rule-string output via casim later
    rep = [cmap.index(c) for c in range(102)]
    f.write('static const int REP[102]={' + ','.join(map(str, rep)) + '};\n')
