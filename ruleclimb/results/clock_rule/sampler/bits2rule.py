# 102-char class bitstring (tsample order) -> Golly-canonical Hensel rule via casim
import os, sys, re, base64
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../lib"))
import casim as C
cmap = list(map(int, re.search(r'CMAP\[512\]=\{([^}]*)\}', open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'tables.h')).read()).group(1).split(',')))
def rule(bits):
    t = [int(bits[cmap[i]]) for i in range(512)]
    by = bytes(sum(t[8*k+j] << (7-j) for j in range(8)) for k in range(64))
    m = 'MAP' + base64.b64encode(by).decode().rstrip('=')
    return C.Rule(m).name if hasattr(C.Rule(m), 'name') else m
if __name__ == '__main__':
    for b in sys.argv[1:]: print(rule(b))
