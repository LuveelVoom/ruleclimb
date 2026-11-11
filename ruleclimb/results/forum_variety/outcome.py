import json, math, collections, numpy as np
T=[t for t in json.load(open("threads.json")) if t['Age_Days']>=90]
for t in T: t['ly']=math.log1p(t['Replies'])
yr=collections.defaultdict(list)
for t in T: yr[t['Created_Year']].append(t['ly'])
ym={y:np.mean(v) for y,v in yr.items()}
print("year: n, mean log1p(replies), median replies (all OCA threads)")
for y in sorted(yr): print(y,len(yr[y]),round(ym[y],2), int(np.median([math.expm1(v) for v in yr[y]])))
for t in T: t['adj']=t['ly']-ym[t['Created_Year']]
R=[t for t in T if t['rule']]
def r2(groups,key):
    v=np.array([t[key] for t in groups]); tot=((v-v.mean())**2).sum()
    g=collections.defaultdict(list); [g[t['Author']].append(t[key]) for t in groups]
    within=sum(((np.array(x)-np.mean(x))**2).sum() for x in g.values())
    return 1-within/tot, len(g)
ly=np.array([t['ly'] for t in R]); ad=np.array([t['adj'] for t in R])
print("rule threads",len(R),"var log1p",ly.var().round(3),"after year adj",ad.var().round(3), "-> year explains",round(1-ad.var()/ly.var(),3))
print("author share of remaining variance (rule threads): %.3f over %d authors"%r2(R,'adj'))
# rule threads vs non-rule threads
print("mean adj: rule-title threads %.3f, other %.3f"%(np.mean([t['adj'] for t in R]),np.mean([t['adj'] for t in T if not t['rule']])))
json.dump(T,open("threads_adj.json","w"))
