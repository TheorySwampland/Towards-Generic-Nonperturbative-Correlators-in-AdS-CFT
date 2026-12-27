"""Extract the order z^0 polynomial from the four-loop log-derivative table."""
import json
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sympy as sp


@lru_cache(None)
def hpl(word,n):
    """Return ascending powers of log z at z^n in an HPL based at zero."""
    if not word:
        return (F(int(n==0)),)
    letter,tail=word[0],word[1:]
    if n==0:
        if letter!='0':
            return (F(0),)
        return (F(0),)+tuple(c/(k+1) for k,c in enumerate(hpl(tail,0)))
    out=[F(0)]*(len(word)+1)
    poles={'m':F(-1),'t':F(2),'h':F(1,2)}
    for j in ([n] if letter=='0' else range(n)):
        fac=1 if letter in '01' else -poles[letter]**(j-n)
        for k,c in enumerate(hpl(tail,j)):
            out[k]+=fac*c
    for k in reversed(range(len(out))):
        out[k]=(out[k]-((k+1)*out[k+1] if k+1<len(out) else 0))/n
    return tuple(out)


def leading(logz,zeta3):
    rows=json.loads((Path(__file__).resolve().parents[1]/'data'/'phi4.json').read_text())['4']
    assert len(rows)==76
    total=0
    for tag,w,p,q in rows:
        assert tag in ('','3')
        poles=len(p)-len(q)
        # Polynomial division in 1/z. The proper part is O(z).
        p=list(map(F,p))
        for n in reversed(range(poles+1)):
            factor=p.pop()/q[-1]
            for j,c in enumerate(q[:-1]):
                p[n+j]-=factor*c
            total+=(zeta3 if tag else 1)*factor*sum(
                c*logz**k for k,c in enumerate(hpl(w,n)))
    return sp.expand(total)
