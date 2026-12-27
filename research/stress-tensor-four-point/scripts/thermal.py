"""Fourier evaluation of the Bessel rule using one scalar thermal integral.
The thermal integral determines the basis functions used by the finite approximation.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from functools import lru_cache
import mpmath as mp
import numpy as np
from math import pi,log
from localization import rule


@lru_cache(None)
def tail(split,terms):
    c=-1.5
    out=[0.]
    with mp.workdps(38):
        for j in range(1,terms+1):
            out.append(c*float(mp.zeta(2*j+1,split+1)))
            c*=-(j+1.5)/(j+1.)
    return out


def L(s2,split=20,terms=24):
    # s2=s^2. The log and the Bessel K terms are evaluated by a direct
    # subtracted sum below s=7. Above this threshold only the log is needed.
    a=np.asarray(s2)
    b=a<49
    x=a[b]
    f=np.empty_like(a,dtype=float)
    f[~b]=(-.5*np.log(a[~b])+(log(2)-np.euler_gamma-1))
    d=np.polynomial.polynomial.polyval(x,tail(split,terms))
    for i in range(split,0,-1):
        # (1+u)^(-3/2)-1 with a removable cancellation at zero.
        u=x/(i*i)
        r=np.sqrt(1+u)
        d-=u*(1+r+r*r)/((1+r)*(1+u)*r*i)
    f[b]=d
    return f


@lru_cache(None)
def nodes(n):
    x,w=rule(n)
    angle=pi*x*x
    c=np.cos(angle)
    y=np.sin(angle/2)**2
    return angle,c,y,w*2*x


def corner(g,count,n):
    """Subtract the known logarithmic harmonic before integrating.
    This version avoids subtracting the large constants at high g.
    """
    x,w=rule(n)
    def corr(s2):
        return L(s2)+.5*np.log(s2)-log(2)+np.euler_gamma+1
    def row(gg,m):
        a=2*np.arcsin(np.minimum(1.,7/(4*gg)))
        th=a*x**2
        y=corr((4*gg*np.sin(th/2))**2)*(a*2*x*w/pi)
        # The subtracted logarithm gives exactly 1/(2j) at j>0.
        return np.sum(-2*np.sin((m+.5)*th)*np.sin(th/2)*y,axis=-1)
    a=2*np.arcsin(7/(4*g))
    th=a*x**4
    u=corr((4*g*np.sin(th/2))**2)
    T=.5+np.dot(u*np.cos(th),a*4*x**3*w/pi)
    b=row(g,np.arange(1,count+1)[:,None])
    h=7/(2*g)
    dr=(h*x**4)[:,None]
    r=1-dr
    z=2*np.arcsin(np.minimum(1.,np.sqrt((h-dr)*(h+dr)/(4*r))))
    th=z*x**4
    diff=corr(4*g*g*(dr*dr+4*r*np.sin(th/2)**2))
    dh=np.sum(diff*np.cos(th)*(z*4*x**3*w/pi),axis=1)
    D=T/(16*g*g)+3*(w*4*h*x**3*r[:,0])@(dh*(r[:,0]+dh))-b[0]
    t,W=rule(n,0.,22.)
    d=row(g*np.exp(-.5*t[:,None]),1)
    e={k:float((t*W*np.exp(-(k/2)*t))@d) for k in (6,8)}
    return list(map(float,b)),float(D),e


@lru_cache(None)
def values(g,count=9,n=84):
    assert g>0 and count>=1
    if g>=4:return corner(g,count,n)
    theta,c,r2,W=nodes(n)
    # J_n(z)^2 from the nth angular harmonic of J_0(2 z sin(theta/2)).
    k=np.arange(1,count+2)
    H=np.cos(k[:,None]*theta)@(W*L(16*g*g*r2))
    b=1./(2*k[:-1]*(k[:-1]+1))+np.diff(H)
    x,w=rule(n)
    r=1.-x*x
    M=L(4*g*g*((x**4)[:,None]+4*r[:,None]*r2))
    h=M@(c*W)
    D=H[0]/(16*g*g)+3*(2*x*w*r)@(h*h)-3/16-b[0]
    x,w=rule(n,0.,18.)
    F=L(16*g*g*np.exp(-x[:,None])*r2)
    d=.25-F@((c-np.cos(2*theta))*W)
    e={k:float((x*w*np.exp(-(k/2)*x))@d) for k in (6,8)}
    return list(map(float,b)),float(D),e
