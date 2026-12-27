"""Independent exact verifier of F9 positivity on Euclidean points.
Run from any directory with Python 3.10+, without a numeric optimizer."""
import sys
from pathlib import Path
from itertools import permutations, combinations
from functools import lru_cache
from collections import Counter
import time
here=Path(__file__).resolve().parent
def refine(g):
    N=len(g);z=range(N)
    c=[0]*N
    while True:
        signatures=[(c[i],tuple(sorted((v,c[j]) for j,v in enumerate(row) if v))) for i,row in enumerate(g)]
        tag={k:i for i,k in enumerate(sorted(set(signatures)))}
        nc=[tag[x] for x in signatures]
        if nc==c:break
        c=nc
    return tuple(tuple(i for i,x in enumerate(c) if x==j) for j in range(len(tag)))
def canonical(g):
    """All permutations yielding a canonical representative by refinement
    and individualization. Rows are compared lexicographically on previously
    individualized vertices. On a tie, all surviving permutations are kept.
    """
    n=len(g)
    bins=refine(g)
    partial=[((),bins)]
    best=[]
    for i in range(n):
        nex=[];lo=None
        for prefix,bs in partial:
            for u in bs[0]:
                r=g[u]
                bins2=[];row=[]
                for b in bs:
                    if len(b)==1:
                        if b[0]!=u:row.append(r[b[0]]);bins2.append(b)
                    else:
                        sub={}
                        for v in b:
                            if v!=u:sub.setdefault(r[v],[]).append(v)
                        for key in sorted(sub):
                            group=tuple(sub[key])
                            row.extend([key]*len(group));bins2.append(group)
                if lo is None or row<lo:
                    nex=[];lo=row
                if row==lo:nex.append((prefix+(u,),bins2))
        partial=nex;best.extend(lo)
    return tuple(best),[pi for pi,bs in partial]

N=9
edge={(i,j):1<<(3*(i*(i-1)//2+j))for i in range(N)for j in range(i)}
edge.update({(j,i):v for (i,j),v in edge.copy().items()})
def encoded(h):
    assert len(h)==36 and set(h)<=set('01234')
    return sum(int(c)<<(3*i) for i,c in enumerate(h))
@lru_cache(64000)
def orbit(t):
    g=[[0]*9 for _ in range(9)]
    for i in range(9):
        for j in range(i):
            g[i][j]=g[j][i]=t&7
            t>>=3
    assert not t and all(sum(z)==4 for z in g)
    return canonical(g)[0]

@lru_cache(None)
def minor(I,J):
    q=Counter()
    for p in permutations(J):
        if set(zip(I,p))<=edge.keys():
            sign=(-1)**sum(b<a for a,b in combinations(p,2))
            q[sum(edge[i,j]for i,j in zip(I,p))]+=sign
    return tuple(q.items())

def pairs(e):
    if not e:yield 0
    else:
        for j,y in enumerate(e[1:],1):
            for m in pairs(e[1:j]+e[j+1:]):
                yield m+edge[e[0],y]

@lru_cache(None)
def rows(d,k,r):
    S=range(d)
    assert 0<=r<d<=9 and 0<=k<=d and (d-k)%2==0
    R=sorted((i for i in combinations(S,k)if r in i),key=lambda i:sum(1<<b for b in i))
    return [(i,m)for i in R for m in pairs(tuple(j for j in S if j not in i))]

def terms(t):
    code,h,*args=t.split()
    H=encoded(h)
    assert code=="G"
    d,k,r,c,*z=map(int,args)
    assert c>0 and k in (3,5)
    v=rows(d,k,r)
    assert len(v)==len(z)
    for i,(I,x)in enumerate(v):
        if not z[i]:continue
        for j,(J,y)in enumerate(v[:i+1]):
            if not z[j]:continue
            w=z[i]*z[j]*(1 if i==j else 2)
            for m,n in minor(I,J):
                yield H+x+y+m,n*w*c


# Five-loop numerator exponents in Eden et al. ordering, with
# 168 times the sign divided by the automorphism order.
seeds = [('010020000011001001111101110011101000', -84), ('010020000011001002011100210011101000', 42), ('020010000001101110011000310011101000', 42), ('010020000010011002110011011021001000', 28), ('020020000010011001110110010101101100', -21), ('010040000000101100011101010110101100', 6), ('010000001111010110110011011011110000', 14)]

def check():
    start=time.monotonic()
    first,*rest=(here.parent/'data'/'nine_wedge.txt').read_text(encoding='ascii').splitlines()
    den,gain=map(int,first.split())
    assert 4*gain>den>0 and len(rest)==390
    C=Counter()
    for h,w in seeds:
        C[orbit(encoded(h))]+=den*w-gain*max(0,-w)//21
    count=Counter()
    for j,t in enumerate(rest,1):
        count[t[0]]+=1
        g=Counter()
        for a,n in terms(t):g[a]+=n
        for a,n in g.items():
            if n:C[orbit(a)]-=n
        if j%100==0:print(j,'rows',len(C),'orbits',round(time.monotonic()-start,2),'seconds',flush=True)
    assert not any(C.values()) and len(C)==391
    print(count,'exact identity verified',len(C),'orbits',orbit.cache_info(),flush=True)
    print('gain greater than 1/4',round(time.monotonic()-start,2),'seconds')
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions to check the certificate")
    check()
