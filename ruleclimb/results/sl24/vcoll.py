import sys,re; import os; sys.path.insert(0,os.environ.get("CASIM_DIR",os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../../../casim")))
import casim as C
exec(open('ash.py').read().split('random.seed')[0].split('import casim as C, numpy as np')[1])  # clusters()
txt=open(sys.argv[1]).read()
SLT="5bo$3b2ob2o$2bo5bo$bo7bo$bo7bo$o9bo$bo7bo$bo7bo$2bo5bo$3b2ob2o$5bo!"
for blk in re.findall(r"(# .*\n)(x = [^\n]*\n(?:[^#x][^\n]*\n)*)",txt):
    r=re.search(r'rule = (\S+)',blk[1]).group(1); slk=C.parse_rle('x=11,y=11,rule=%s\n%s'%(r,SLT)).canonical(10).to_rle().splitlines()[-1]
    p=C.parse_rle(blk[1]); p0=p.population; p.step(600)
    res=[]
    for comp in clusters([tuple(c) for c in p.coords()]):
        q=C.Pattern.from_coords(comp,p.rule if hasattr(p,'rule') else None) if False else C.Pattern.from_coords(comp,re.search(r"rule = (\S+)",blk[1]).group(1))
        pr=q.period(100); res.append((pr['kind'],pr['period'],pr['dx'],pr['dy'], q.canonical(100).to_rle().splitlines()[-1]==slk if pr['kind']=='still life' else ''))
    print(blk[0].strip(), '->', res)
