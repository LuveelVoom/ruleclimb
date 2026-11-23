import sys
sys.path.insert(0, "/Users/leo/Desktop/Life tools/Vibecoded life tools/casim")
import casim as C
p = C.parse_rle("x=0,y=0,rule=B3/S23\n2bo$obo$bobo$bo!")
masks = set()
for ph in range(2):
    cs = p.coords()
    for t in range(8):
        pts = []
        for x, y in cs:
            for _ in range(t % 4): x, y = -y, x
            if t >= 4: x = -x
            pts.append((x, y))
        mx = min(x for x, _ in pts); my = min(y for _, y in pts)
        masks.add(sum(1 << ((y-my)*4 + (x-mx)) for x, y in pts))
    p.step(1)
open('tables.h','a').write('static const int NCLK=%d; static const unsigned CLK[]={%s};\n' % (len(masks), ','.join(map(str, sorted(masks)))))
