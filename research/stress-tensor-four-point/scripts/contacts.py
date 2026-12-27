"""Contact functions by triangular differentiation of the one-loop box.
Uses neither Mellin quadrature nor weak-series data. Works also on the regular line.
"""
from math import factorial
from collections import defaultdict
from functools import lru_cache
import mpmath as m
import sympy as sy
import strong
from sympy.functions.combinatorial.numbers import stirling


def fold(z):
    # Use the smallest two squared distances divided by the largest.
    a,b,c=sorted([abs(z)**2,abs(1-z)**2,m.mpf(1)])
    return m.mpc((1+(a-b)/c)/2,abs(z.imag)/c),c


def jet(z,degree=12):
    """Taylor coefficients in the increments (dU/U,dV/V)."""
    U,V=abs(z)**2,abs(1-z)**2
    assert U*V>0
    lu,lv=m.log(U),m.log(V)
    delta={(0,0):-4*z.imag**2,(1,0):2*U*(U-1-V),(0,1):2*V*(V-1-U),
           (2,0):U*U,(1,1):-2*U*V,(0,2):V*V}
    def rhs(i,j,flip):
        # (1-U'-V') log(V')/(1+x) + 2U log(U').
        A,B,a,b=(V,U,lv,lu) if flip else (U,V,lu,lv)
        def log(k,x):
            return x if k==0 else m.mpf((-1)**(k+1))/k if k>0 else m.mpf(0)
        s=(-1)**i
        return s*((1-B-(A if i==0 else 0))*log(j,b)-B*log(j-1,b))+(2*A*log(i,a) if j==0 else 0)
    f={}
    def residue(i,j,flip=False):
        val=rhs(i,j,flip)
        for (a,b),c in delta.items():
            if flip:a,b=b,a
            if a>i+1 or b>j:continue
            p=(i+1-a,j-b)
            if flip:p=p[::-1]
            val-=c*(i+1-m.mpf(a)/2)*f.get(p,0)
        return val
    if z.imag:
        f[0,0]=(2*m.im(m.polylog(2,z))+lu*m.arg(1-z))/z.imag
        for n in range(1,degree+1):
            f[0,n]=residue(n-1,0,True)/(n*delta[0,0])
            for i in range(1,n+1):
                f[i,n-i]=residue(i-1,n-i)/(i*delta[0,0])
    else:
        # With Delta(0)=0, solve from the highest x-degree down. There is
        # no division by the Gram determinant on the diagonal.
        for n in range(degree+1):
            for i in range(n,-1,-1):
                f[i,n-i]=residue(i,n-i)/((i+m.mpf('.5'))*delta[1,0])
    return f


@lru_cache(None)
def rows():
    x,y=sy.symbols('a b')
    h=(x,y,1-x-y)
    s=[sy.Rational(2,3)-2*t for t in h]
    X=sum(t**2 for t in s)
    Y=sy.prod(s)
    D=sy.prod(h)
    R={}
    for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(3,0),(0,2),(-1,0)]:
        p=D**2*X**i*Y**j if i>=0 else -D
        row=defaultdict(int)
        for (a,b),coef in sy.Poly(p,x,y).terms():
            for l in range(a+1):
                u=stirling(a,l,kind=2)*factorial(l)
                if not u:continue
                for k in range(b+1):
                    row[l,k]+=(-1)**(a+b)*coef*u*stirling(b,k,kind=2)*factorial(k)
        R[i,j]={k:(int(q.p),int(q.q)) for k,q in row.items() if q}
    return R


def shapes(z):
    z=m.mpc(z)
    prec=m.mp.dps
    dist=min(abs(z)**2,abs(1-z)**2,m.mpf(1))/max(abs(z)**2,abs(1-z)**2,m.mpf(1))
    if not dist:raise ValueError('coincident points')
    y=abs(z.imag)/max(abs(z)**2,abs(1-z)**2,m.mpf(1))
    lost=0 if not y else max(0,-int(25*m.log10(y)))
    extra=35+lost+max(0,-int(5*m.log10(dist)))
    with m.workdps(prec+extra):
        t,r=fold(z)
        f=jet(t)
        norm=1/(r**4*abs(t)**2*abs(1-t)**2)
        result={key:norm*m.fsum(f[c]*a/b for c,(a,b) in row.items()) for key,row in rows().items()}
    return {k:+v for k,v in result.items()}


@lru_cache(None)
def poly():
    return {i:sy.Poly(p,strong.X,strong.Y).terms() for i,p in {**strong.P,9:strong.ninth()}.items() if p!=0}


@lru_cache(None)
def constants(dps):
    return {i:[(k,m.mpf(str(c.subs({p:sy.zeta(j) for p,j in [(strong.z3,3),(strong.z5,5),
          (strong.z7,7),(strong.z9,9)]}).evalf(dps+8)))) for k,c in terms] for i,terms in poly().items()}


def contact(z):
    a=shapes(z)
    return a[-1,0],{i:m.fsum(x*a[k] for k,x in row) for i,row in constants(m.mp.dps).items()}
