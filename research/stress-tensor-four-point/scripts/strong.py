"""Portably regenerate the contact data. Positive arguments are spacetime ratios.
The Mellin variables s_i below are centered as in Alday-Hansen v3.
"""
from math import factorial
from functools import lru_cache
import sympy as sp
import mpmath as mp
import numpy as np

R=sp.Rational
h1,h2,h3=H=sp.symbols('h1 h2 h3')
s=tuple(R(2,3)-2*q for q in H)
D=h1*h2*h3
X,Y=sp.symbols('sigma2 sigma3')
subs={X:sum(t*t for t in s),Y:sp.prod(s)}
y=sp.Symbol('y')
z3,z5,z7,z9=sp.symbols('z3 z5 z7 z9')
P={1:sp.S.Zero,2:sp.S.Zero,3:120*z3,4:sp.S.Zero,
   5:210*(3*X+7)*z5,
   6:R(140,3)*(108*Y-99*X-320)*z3**2,
   7:R(35,16)*(2592*X**2-77328*Y+73638*X+178909)*z7,
   8:70*(1620*Y*X-2619*X**2+66960*Y-53247*X-111424)*z3*z5}


@lru_cache(None)
def weight(n,d):
    """Action of (-t d/dt)^n on 1/(1+t)^d and on that times log(y(1-y))."""
    if n==0: return sp.S.One,sp.S.Zero
    f,g=weight(n-1,d)
    def e(a): return y*(d*a-(1-y)*a.diff(y))
    return sp.expand(e(f)),sp.expand(e(g)+(2*y-1)*f)


@lru_cache(None)
def beta(j,d):
    return sp.factorial(j)/sp.rf(3*d-1,j+1)


@lru_cache(None)
def avg_mono(i,j,k,d,log=False):
    a,b=weight(i,d)
    q=weight(j,d)[0]*weight(k,d)[0]
    def integral(poly,with_log=False):
        v=sp.S.Zero
        for (m,),c in sp.Poly(poly,y).terms():
            r=beta(m,d)
            if with_log:
                r*=sp.harmonic(m)+sp.harmonic(1)-2*sp.harmonic(m+2)
            v+=r*c
        return v
    if log:
        assert d==1 and i>0
        return integral(q*a,True)+integral(q*(b+weight(i-1,d)[0]))
    return integral(q*a)


def avg(p,d=sp.S.One,log=False):
    return sum((c*avg_mono(*exp,d,log) for exp,c in sp.Poly(p,*H).terms() if c),sp.S.Zero)


@lru_cache(None)
def projections(p):
    p=sp.sympify(p).subs(subs)
    i2=-avg(p*D)/2
    i4=-24*avg(p*h3*(1-2*h3))+48*avg(p*(h1-h2)*h1*h2,log=True)
    j=-avg(D**2*p,R(1,2))/4
    return sp.Matrix([i2,i4,j])


def ws(a,b):
    return R(factorial(2*a+3*b+5),8**(a+b))*X**a*Y**b


def ninth():
    # Flat, first, second and third curvature respectively. Input list in the notes.
    top=ws(3,0)*z9+ws(0,2)*(z9+2*z3**3)/3
    top-=ws(1,1)*(R(8965,72)*z9+R(190,9)*z3**3)
    top+=ws(2,0)*(R(343123,216)*z9+R(5458,27)*z3**3)
    top-=ws(0,1)*(R(10313765,288)*z9+R(54710,9)*z3**3)
    loc=sp.Matrix([R(99225,256)*z9,33075*z9])
    v=sp.Matrix.hstack(projections(1),projections(X))[:2,:].inv()*(loc-projections(top)[:2,:])
    return sp.expand(top+v[0]+v[1]*X)
