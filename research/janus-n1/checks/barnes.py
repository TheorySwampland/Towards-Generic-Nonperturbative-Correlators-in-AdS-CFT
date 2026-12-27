"""Barnes moments. The derivation and conventions are in work/strong.md."""
from functools import lru_cache
from itertools import product
import sympy as s
from sympy.functions.combinatorial.numbers import stirling

h = h1,h2,h3 = s.symbols('h1 h2 h3')
v = tuple(s.Rational(2,3)-2*k for k in h)
s2 = sum(k*k for k in v)
s3 = s.prod(v)
H = s.prod(h)
half = s.Rational(1,2)

@lru_cache(None)
def rising(indices, d):
    """Moment of prod_i (h_i)_{m_i} against prod Gamma(h_i)Gamma(d-h_i).
    The measure is divided by Gamma(d)^3 to simplify output.
    """
    n = sum(indices)
    return s.factorial(n)*s.prod(s.rf(d,k) for k in indices)/s.rf(3*d-1,n+1)

@lru_cache(None)
def convert(m):
    return [(i, (-1)**(m-i)*stirling(m,i,kind=2))
            for i in range(m+1) if m==0 or i>0]

@lru_cache(None)
def mono(ns, d):
    return sum(s.prod(pair[1] for pair in terms)*
               rising(tuple(pair[0] for pair in terms),d)
               for terms in product(*(convert(n) for n in ns)))

@lru_cache(None)
def rising_harmonic(indices):
    """Insert H_(-h_1)+H_(h_1).  The caller includes a factor h_1."""
    m = indices[0]
    assert m>0
    n = sum(indices)
    harmonic = s.harmonic
    derivative = 2*harmonic(m)+harmonic(n)+1-2*harmonic(n+2)
    correction = 0
    for k in range(1,m):
        poly = s.Poly(s.prod(h1+j for j in range(m) if j!=k),h1)
        for (p,), c in poly.terms():
            correction += c*sum(a*rising((i,)+indices[1:],1) for i,a in convert(p))
    return derivative*rising(indices,1)-correction

@lru_cache(None)
def mono_harmonic(ns):
    return sum(s.prod(pair[1] for pair in terms)*
               rising_harmonic(tuple(pair[0] for pair in terms))
               for terms in product(*(convert(n) for n in ns)))

def avg(p,d=1,harmonic=False):
    polys = s.Poly(p,*h).terms()
    return sum((c*(mono_harmonic(ns) if harmonic else mono(ns,d)) for ns,c in polys if c),s.S.Zero)

def i2(p):
    return -avg(H*p)/2

def i4(p):
    return -48*(avg(h3*(1-2*h3)*p)/2 - avg((h1-h2)*h1*h2*p,harmonic=True))

def janus(p):
    return -avg(H*H*p,half)/4

def moments(p):
    return tuple(fn(p) for fn in (i2,i4,janus))

# Alday-Hansen 2306.12786v3 (5.14), corrected 17 December 2026.
# The previous expression is retained for explicit regression tests.
old_p8 = 10*(11340*s2*s3-25893*s2**2+529200*s3-473529*s2-928448)
polys = {
    3:120,
    5:210*(3*s2+7),
    6:s.Rational(140,3)*(108*s3-99*s2-320),
    7:s.Rational(35,16)*(2592*s2**2-77328*s3+73638*s2+178909),
    8:70*(1620*s2*s3-2619*s2**2+66960*s3-53247*s2-111424),
}

