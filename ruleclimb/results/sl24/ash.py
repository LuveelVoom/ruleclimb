# rough ash census: 16x16 d=0.5 soups, run G gens, split into clusters (gap<=2), canonicalise, count soups containing each
import sys, random, collections; import os; sys.path.insert(0,os.environ.get("CASIM_DIR",os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../../../casim")))
import casim as C, numpy as np

def clusters(cs):
    S=set(cs); out=[]
    while S:
        st=[S.pop()]; comp=list(st)
        while st:
            x,y=st.pop()
            for dx in range(-2,3):
                for dy in range(-2,3):
                    c=(x+dx,y+dy)
                    if c in S: S.remove(c); st.append(c); comp.append(c)
        out.append(comp)
    return out
rule=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 300; G=3000
random.seed(1); cnt=collections.Counter(); persoup=collections.Counter(); unsettled=0
for s in range(N):
    cells=[(x,y) for y in range(16) for x in range(16) if random.random()<0.5]
    p=C.Pattern.from_coords(cells,rule); p.step(G)
    q=p.copy(); q.step(120)
    seen=set()
    for comp in clusters([tuple(c) for c in p.coords()]):
        sub=C.Pattern.from_coords(comp,rule)
        pr=sub.period(300)
        if pr is None or pr.get('kind') not in ('still life','oscillator','spaceship'): unsettled+=1; continue
        k=(pr['kind'],pr['period'],sub.canonical(300).to_rle().splitlines()[-1])
        cnt[k]+=1; seen.add(k)
    for k in seen: persoup[k]+=1
print("rule",rule,"soups",N,"unclassified clusters",unsettled)
for k,v in cnt.most_common(8): print(v, persoup[k], k)
