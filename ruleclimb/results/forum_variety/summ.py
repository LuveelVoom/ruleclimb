import sys,re,collections
t=open(sys.argv[1]).read().split("\n")
print("census:",t[0][:90])
sh=collections.Counter(); osc=collections.Counter()
for l in t:
    m=re.match(r"# (NEW BEHAVIOUR|new shape) (.*?), (\d+) cells, (\d+) in 1000 soups \(census\)",l)
    if m:
        (sh if "ship" in m.group(2) else osc)[m.group(2)]+=int(m.group(4))
print(" ships (soups):",dict(sh.most_common(8)))
print(" osc (soups):",dict(osc.most_common(8)))
for l in t:
    if l.startswith("# NEW SOUP BEHAVIOUR"): print(" soup:",l[21:120])
lib=[l.strip() for l in t if l.startswith("  ship") or l.startswith("  still")]
print(" library:", "; ".join(lib[:6]))
cat=collections.Counter(); lanes=collections.Counter()
for l in t:
    m=re.match(r"# (?:NEW )?catalyst: (.*?): (.*?) \+ still life \((\d+) cells\) -> (.*?), (\d+) setups",l)
    if m:
        kind=m.group(1); kind=re.sub(r"\(\d+ cells\)","",kind); k=(kind.split(" (")[0] if kind.startswith(("eater","pass","catalysed")) else kind, re.sub(r" \(\d+ cells\)","",m.group(2)))
        cat[k]+=1; lanes[k]+=int(m.group(5))
print(" catalyst kinds (#SL catalysts, total lanes):")
for k,v in cat.most_common(12): print("   ",v,lanes[k],k)
for l in t:
    if re.match(r"# (NEW )?(signal|fuse|1D CA|wick)",l): print(" wick:",l[:120])
