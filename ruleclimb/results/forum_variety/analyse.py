import json, re, math, collections, numpy as np, sys
import os; sys.path.insert(0,os.environ.get("CASIM_DIR",os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../../../casim"))); import casim as C
rng=np.random.default_rng(1)
T=json.load(open("threads_adj.json"))
F={}
for line in open(sys.argv[1] if len(sys.argv)>1 else "feats.tsv"):
    r,s=line.rstrip("\n").split("\t",1)
    m=re.search(r"variety ([\d.]+) \[ships ([\d.]+) \((\d+)\), oscillators ([\d.]+) \((\d+)\), shapes ([\d.]+), still lifes ([\d.]+), soup ([\d.]+), catalysts ([\d.]+), signals ([\d.]+), 1D CA ([\d.]+), replicators ([\d.]+)\] \{collisions ([\d.]+) \((\d+) outcomes\), lifespan ([\d.]+) \(median (\d+) gens\), ash ([\d.]+) \((\d+) species\)\}.*?bad=([\d.]+) cost=([\d.]+)M",s)
    if not m: print("unparsed",r,s[:80]); continue
    v=list(map(float,m.groups()))
    names=["variety","ships","n_ship_vel","osc","n_osc_per","shapes","stills","soupbeh","catalysts","signals","ca1d","replic","coll","n_coll","lifespan","median_gens","ash","n_species","bad","cost"]
    d=dict(zip(names,v)); tb=C.Rule(r).table
    d["totalistic"]=float(C.is_totalistic(tb)); d["explosive"]=float(d["bad"]>0.5)
    d["log_cost"]=math.log(d["cost"]+1e-3); d["log_median_gens"]=math.log1p(d["median_gens"]); d["log_n_coll"]=math.log1p(d["n_coll"])
    for k in ("replic","n_ship_vel","n_osc_per","n_coll","median_gens","cost","n_species"): d.pop(k)
    F[r]=d
R=[t for t in T if t.get('rule') in F]
for t in R: t.update(F[t['rule']]); t['dist_life']=t['Dist_From_Life']; t['ntrans']=t['Total_Transitions']
feats=[k for k in F[next(iter(F))]]+['dist_life','ntrans']
y=np.array([t['adj'] for t in R]); X=np.array([[t[k] for k in feats] for t in R],float)
auth=[t['Author'] for t in R]
print(len(R),"threads,",len(F),"rules,",len(set(auth)),"authors")
def rank(a): return np.argsort(np.argsort(a,kind='stable'),kind='stable').astype(float)
def spear(a,b):
    ra,rb=rank(a),rank(b); ra-=ra.mean(); rb-=rb.mean(); d=math.sqrt((ra*ra).sum()*(rb*rb).sum()); return (ra*rb).sum()/d if d>0 else 0
res=[]
for j,k in enumerate(feats):
    rho=spear(X[:,j],y); perm=np.array([spear(X[:,j],rng.permutation(y)) for _ in range(2000)])
    p=(1+(np.abs(perm)>=abs(rho)).sum())/2001; res.append((k,rho,p))
ps=np.array([r[2] for r in res]); o=np.argsort(ps); q=np.empty_like(ps); m=len(ps); prev=1
for i in range(m-1,-1,-1): prev=min(prev,ps[o[i]]*m/(i+1)); q[o[i]]=prev
print("\nfeature            spearman  perm_p   BH_q   (year-adjusted log replies)")
for (k,rho,p),qq in sorted(zip(res,q),key=lambda z:z[0][2]): print("%-18s %7.3f  %6.4f  %6.3f"%(k,rho,p,qq))
# grouped-by-author CV ridge
def cvr2(X,y,groups,lam=10,folds=10,seed=0):
    g=sorted(set(groups)); r=np.random.default_rng(seed); r.shuffle(g); fid={a:i%folds for i,a in enumerate(g)}; f=np.array([fid[a] for a in groups])
    pred=np.zeros_like(y)
    for k in range(folds):
        tr,te=f!=k,f==k; mu,sd=X[tr].mean(0),X[tr].std(0)+1e-9; Xt=(X[tr]-mu)/sd; ym=y[tr].mean()
        w=np.linalg.solve(Xt.T@Xt+lam*np.eye(X.shape[1]),Xt.T@(y[tr]-ym)); pred[te]=ym+((X[te]-mu)/sd)@w
    return 1-((y-pred)**2).sum()/((y-y.mean())**2).sum()
for lam in (10,100,1000):
    real=np.mean([cvr2(X,y,auth,lam,seed=s) for s in range(5)])
    null=[cvr2(X,rng.permutation(y),auth,lam,seed=0) for _ in range(100)]
    print("ridge lam=%d: CV R2 (folds by author) %.3f; shuffled-y 95th pct %.3f"%(lam,real,np.percentile(null,95)))
# author effect: permutation test of between-author R2
def authR2(y,a):
    g=collections.defaultdict(list); [g[x].append(v) for x,v in zip(a,y)]; w=sum(((np.array(v)-np.mean(v))**2).sum() for v in g.values()); return 1-w/((y-y.mean())**2).sum()
ar=authR2(y,auth); nul=[authR2(rng.permutation(y),auth) for _ in range(500)]
print("author R2 %.3f vs shuffled mean %.3f (95th %.3f)"%(ar,np.mean(nul),np.percentile(nul,95)))
# within-author (demeaned among authors with >=2 rule threads)
g=collections.defaultdict(list); [g[a].append(i) for i,a in enumerate(auth)]
idx=[i for a,ii in g.items() if len(ii)>=2 for i in ii]
yd=y.copy(); Xd=X.copy()
for a,ii in g.items():
    if len(ii)>=2: yd[ii]-=y[ii].mean(); Xd[ii]-=X[ii].mean(0)
print("\nwithin-author (%d threads, %d authors with >=2): top features"%(len(idx),sum(1 for ii in g.values() if len(ii)>=2)))
wr=[]
for j,k in enumerate(feats):
    rho=spear(Xd[idx,j],yd[idx]); perm=np.array([spear(Xd[idx,j],rng.permutation(yd[idx])) for _ in range(1000)]); p=(1+(np.abs(perm)>=abs(rho)).sum())/1001; wr.append((p,k,rho))
for p,k,rho in sorted(wr)[:8]: print("%-18s %7.3f  p=%.4f"%(k,rho,p))
