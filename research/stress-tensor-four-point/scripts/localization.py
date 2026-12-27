"""Independent planar I2, I4 checks. Python + numpy, mpmath, sympy."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
import mpmath as mp
from math import factorial as fac, pi


def rule(n,start=0.,stop=1.):
    x,w=np.polynomial.legendre.leggauss(n)
    return start+(stop-start)*(1+x)/2,w*((stop-start)/2)


def bessel(j,x,n=64):
    # Angular trapezoidal formula for J_j(x), x real.
    x=np.asarray(x)
    if x.size>10000:
        return np.concatenate([bessel(j,b,n) for b in np.array_split(x,1+x.shape[0]//10)])
    m=max(n,2**int(np.ceil(np.log2(2*np.max(x)+60))))
    t=2*pi*np.arange(m//2+1)/m
    c=np.cos(j*t-x[...,None]*np.sin(t))
    return (2*np.sum(c[...,1:-1],axis=-1)+c[...,0]+c[...,-1])/m


def loc(g,n=200,T=58.):
    # Christoffel-Darboux integral for the off-diagonal Bessel quotient in CCZ 2.25b.
    t,w=rule(n,0.,T)
    w*=t*np.exp(-t)/np.expm1(-t)**2
    j=bessel(1,2*g*t)
    k=bessel(2,2*g*t)
    u2=w@(j*j-k*k)
    coeff=w@j**2
    # Use the exact coincident-argument value in the double Gauss sum.
    j0=bessel(0,2*g*t)
    a=t*j0
    denom=t[None,:]**2-t[:,None]**2
    np.fill_diagonal(denom,1.)
    r=(np.outer(a,j)-np.outer(j,a))/denom
    np.fill_diagonal(r,g*(j*j-j0*k))
    q=w*j
    u4=48*float(mp.zeta(3))-8/g**2*coeff-(192/g)*q@r@q
    return np.array([u2,u4])


def weak_targets(n):
    # C[g^2] as a power series. Use 2g times the integral of x J1 J1
    # in place of (t J0(t) J1(t') - t' J0(t') J1(t))/(t'^2-t^2).
    mp.mp.dps=50
    a=mp.mpf
    z=lambda p: mp.zeta(2*p+1)*fac(2*p+1)
    b=lambda i,j: (-1)**i*a(1)/(fac(i)*fac(i+j))
    def prod(p,k):
        return z(p)*sum(b(i,k)*b(p-k-i,k) for i in range(p-k+1))
    def piece(p):
        # polynomial x * sum q_i x^(2i)
        return [z(p)*b(i,1)*b(p-1-i,1) for i in range(p)]
    for l in range(1,n+1):
        d=prod(l,1)-prod(l,2)
        q=sum(y*w/(4+2*i+2*j)
              for p in range(1,l)
              for i,y in enumerate(piece(p))
              for j,w in enumerate(piece(l-p)))
        yield d,-8*prod(l+1,1)-384*q
