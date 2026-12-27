"""Angular continuation by rational interpolation of Mellin moments.
v=lambda/pi^2. d=1/4-I2. B_n=1/(2n(n+1))-integral(J_n^2-J_{n+1}^2).
For a fixed weak order N use N+5 Bessel functions, plus two double poles.
"""
from functools import lru_cache
from math import factorial
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import mpmath as mp
import numpy as np
import strong,localization as lc
import sympy as sp

odd=(3,5,7,9)
even=(6,8)
P={**strong.P,9:strong.ninth()}


def basis(n,z):
    return mp.rf(1-z,n-1)/mp.rf(3+z,n-1)


def even_scale(k):
    p=k//2
    assert p in (3,4)
    return mp.factorial(p-1)*mp.pi**k*mp.mpf(16 if p==3 else 64)/(189 if p==3 else 3375)


@lru_cache(None)
def locrows(n):
    # Weak d,Dloc moments in powers (-v)^j.
    old=mp.mp.dps
    w=[(mp.mpf('.25'),(24*(2*mp.zeta(3)-1))/128-mp.mpf('.25'))]
    for j,(a,b) in enumerate(lc.weak_targets(n),1):
        mp.mp.dps=old
        w.append((-a/(-16)**j,(a-b/128)/(-16)**j))
    mp.mp.dps=old
    return w


@lru_cache(None)
def project(k):
    a,b,_=strong.projections(P[k])
    def ev(q):
        return mp.mpf(str(q.subs({p:sp.zeta(n) for p,n in
                                   [(strong.z3,3),(strong.z5,5),(strong.z7,7),(strong.z9,9)]}).evalf(45)))
    return ev(-a),ev(a-b/128)


def geometry(U,V):
    U,V=mp.mpf(U),mp.mpf(V)
    x=(1+U-V)/2
    assert U>0 and V>0 and U-x*x>=-mp.mpf('1e-25')
    return mp.mpc(x,mp.sqrt(max(0,U-x*x)))


class Fit:
    def __init__(self,data,N=4,order=9,projected=True):
        sg,weak,strong=data
        self.N=N
        self.sg=sg
        self.B=mp.mpf(0)
        if projected:
            self.B=(strong[5]-strong[3]*project(5)[0]/project(3)[0])/project(5)[1]
        self.e={k:(strong[k]-self.B*project(k)[1])/even_scale(k)
                for k in even if k<=order}
        def ratio(j):
            d,D=locrows(N)[j] if j>=0 else project(int(-2*j))
            h=weak[j] if j>=0 else strong[int(-2*j)]
            return (h-self.B*D)/d
        nodes=list(range(N+1))+[-mp.mpf(k)/2 for k in odd if k<=order]
        self.nodes=nodes
        self.count=len(nodes)
        mat=mp.matrix([[basis(n,j) for n in range(1,self.count+1)] for j in nodes])
        rhs=mp.matrix([ratio(j)-self.double(j) for j in nodes])
        self.coeff=list(mp.lu_solve(mat,rhs))
        for j in nodes:assert abs(self.ratio(j)-ratio(j))<mp.mpf('1e-29')*max(1,abs(ratio(j)))

    def double(self,j):
        return sum(c/(j+k//2)**2 for k,c in self.e.items())

    def ratio(self,j):
        return self.double(j)+sum(basis(n,j)*c for n,c in enumerate(self.coeff,1))

    def predict(self,j):
        d,D=locrows(j)[j]
        return self.B*D+self.ratio(j)*d
