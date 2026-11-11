import re,collections,statistics as st,sys
names=["total","ships","osc","shapes","stills","soup","cat","sig","ca","rep","coll","life","ash"]
D=collections.defaultdict(list)
for l in open(sys.argv[1]):
    r,s,t=l.rstrip().split("\t",2)
    D[r].append([float(x) for x in re.findall(r"(?:variety|ships|oscillators|shapes|still lifes|soup|catalysts|signals|1D CA|replicators|collisions|lifespan|ash) ([\d.]+)",t)])
print("%-24s %6s %6s %6s %6s %6s"%("rule","mean","sd","cat sd","soup sd","ship sd"))
for r,vs in D.items():
    c=list(zip(*vs)); print("%-24s %6.1f %6.1f %6.1f %6.1f %6.1f"%(r[:24],st.mean(c[0]),st.pstdev(c[0]),st.pstdev(c[6]),st.pstdev(c[5]),st.pstdev(c[1])))
