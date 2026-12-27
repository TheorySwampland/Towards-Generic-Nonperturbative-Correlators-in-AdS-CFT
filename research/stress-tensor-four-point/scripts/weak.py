"""Evaluate H_sg and H^(1..4) at Euclidean cross ratios. Run from the project root."""
from pathlib import Path
from functools import lru_cache
import json, math
import mpmath as mp

ROOT=Path(__file__).resolve().parents[1]
def exact_rows():
    tables = json.loads((ROOT / 'data' / 'radial.json').read_text(encoding='utf-8'))
    assert [item['tag'] for item in tables] == ['', '3', '5', '33', '7']
    for item in tables:
        assert item['cutoff'] == 64
        for l, k, n, row in item['data']:
            assert n % 2 == 0 and len(row) == n//2+1
            yield l, k, n//2, item['tag'], tuple(reversed(row))


@lru_cache(None)
def series(dps,n):
    # Coefficient of T_h(cos(2 theta)) s^m log^k(16s). The two-loop
    # entries have the square of the box stripped. Restore it on evaluation.
    from collections import defaultdict
    table=defaultdict(lambda:mp.mpf(0))
    zetas={t:mp.zeta(int(t)) for t in '357'}
    with mp.workdps(dps):
        for l,k,m,t,row in exact_rows():
            if m>n: continue
            coeff=math.prod(zetas[u] for u in t)
            for h,b in enumerate(row):
                table[l,k,m,h]+=coeff*mp.mpf(b)*(2 if h else 1)
    return dict(table)


def radial(z,fold=True):
    u,v=abs(z)**2,abs(1-z)**2
    if min(u,v)<=0: raise ValueError('Coincident points')
    if fold:
        x,y,q=sorted([u,v,mp.mpf(1)])
        a,b=x/q,y/q
        real=(1+a-b)/2
        w=mp.mpc(real,abs(z.imag)/q)
    else:
        w=z
        q=mp.mpf(1)
    p=w/(1+mp.sqrt(1-w))**2
    if abs(p)>mp.mpf('0.268'): raise ValueError('Outside the uniform radial rectangle')
    return abs(p)**2,mp.re(p/p.conjugate()),abs(1+p)**4/q


def evaluate(z,n=32,fold=True):
    """The first entry is H_sg, the rest are the coefficients in a=λ/(16π²)."""
    assert 0<=n<=32
    u,v=abs(z)**2,abs(1-z)**2
    s,x,factor=radial(z,fold)
    T=[1,x]
    for _ in range(2,n+1):
        T.append(2*x*T[-1]-T[-2])
    log=mp.log(16*s)
    terms=[mp.mpf(0)]*5
    for (l,k,m,h),c in series(mp.mp.dps,n).items():
        terms[l]+=c*s**m*T[h]*log**k
    terms[2]+=(2+(24+4*x)*s+2*s*s)*terms[1]**2/4
    return [(-1 if l==0 else (-1)**l)*b*factor/(u*v) for l,b in enumerate(terms)]
