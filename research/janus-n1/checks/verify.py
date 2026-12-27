"""Run at normal optimization. SymPy and its mpmath dependency suffice."""
import csv
from pathlib import Path
from math import comb, factorial, sqrt
import sympy as s
from endpoint import leading
from barnes import avg, H, half, moments, old_p8, polys

R = s.Rational
z2, z3, z5, a, p = s.symbols("z2 z3 z5 a pi2")
DATA = Path(__file__).resolve().parents[1] / 'data'


def weak():
    # Independent inputs to the last step of two four-loop reductions.
    c = (0, 1, -2*p-6, 72+120*z3+56*p**2/15,
         -1920-56*p-R(104,15)*p**2-R(5942,945)*p**3
         +(1104+32*p)*z3-288*z3**2-4104*z5)
    C = R(1,3)-4*a+(56+24*z3)*a**2-(768+128*z3+400*z5)*a**3
    gamma = 12*a-48*a**2+336*a**3+(-2496+576*z3-1440*z5)*a**4
    endpoint = (C*gamma/4-p*C*gamma**3/48).expand()
    L=s.Symbol("L")
    ope=s.expand(C*gamma**2*(1+gamma*L+gamma**2*L**2/2)).coeff(a,4)
    assert s.expand(leading(L,z3)-ope)==0
    print("Four-loop endpoint polynomial:",ope)
    moments_fp = (0, 0, 10-2*p, -172+48*z3+12*p+56*p**2/15,
                  1600-2064*z2-R(1248,5)*z2**2-R(47536,35)*z2**3
                  +192*z2*z3+1728*z3-288*z3**2-2784*z5)
    for n in range(1,5):
        residual = endpoint.coeff(a,n)+moments_fp[n]-c[n]
        assert s.expand(s.sympify(residual).subs(p,6*z2)) == 0
    integral = (23040*z2+4032*z2**2+R(14976,5)*z2**3+R(570432,35)*z2**4
                -13248*z2*z3-2304*z2**2*z3+3456*z2*z3**2+49248*z2*z5)
    assert s.cancel(integral/(-12*z2)-c[4].subs(p,6*z2)) == 0
    print("Endpoint and diagonal reductions agree. c4 =",s.N(c[4].subs(
        {p:s.pi**2,z3:s.zeta(3),z5:s.zeta(5)}),14))


def strong():
    # Apply Barnes moments to the polynomial, without fitting Janus inputs.
    assert avg(H,half)/4 == R(1,35)
    assert avg(1,half)/2 == 1
    expected = {3:-R(216,1001), 5:-R(270,221), 6:R(414720,46189),
                7:-R(74657295,739024), 8:R(55987200,62491)}
    for k, poly in polys.items():
        assert moments(poly)[2] == expected[k]
    change = moments(polys[8]-old_p8)
    assert change == (0,0,R(114739200,323323))
    # Shared-input third-curvature consistency test, separate from the benchmark.
    alpha=(-R(10313765,288),-R(54710,9))
    fixed=(R(3572640548175,21633248),R(209165222400,7436429))
    assert tuple(v+R(1589760,323323)*t for v,t in zip(fixed,alpha))==(
        -R(18202051125,1664096),-R(13106188800,7436429))
    print("Mellin orders 3,5,6,7,8 verified. v3 minus v2 (I2,I4,J) =",change)


def transforms():
    # A basis of input sequences tests all coefficients through nine loops.
    for j in range(1,10):
        for n in range(1,10):
            # (1-y)y^r = v^r/(1+v)^(r+1)
            entry = sum(comb(r,j)*(-1)**(n-r)*comb(n,r) for r in range(j,n+1))
            assert entry == int(j==n)
        assert R(s.gamma(j+2),factorial(j+1)) == 1
    values = [R(4,5),R(7,24),R(121,2304)]
    assert 2*values[2]/values[0]-(values[1]/values[0])**2 == -R(5,3072)
    print("Formal transforms and mixed-derivative variance check passed.")


def history():
    with (DATA/'six-loop.csv').open(encoding='ascii') as f:
        rows=list(csv.DictReader(f))
    w = [float(row['weight']) for row in rows]
    assert abs(sum(w)-1)<1e-12
    m = sum(b*float(row['estimate']) for b,row in zip(w,rows))
    err = sqrt(sum((b*float(row['error']))**2 for b,row in zip(w,rows)))
    assert abs(m+4759371.04)<1 and abs(err-959.60)<1
    print("Six-loop summary from rounded inputs: %.2f +/- %.2f" % (m,err))
    print("Early Pade offsets in reported standard errors:",
          [round((v+4759371.04)/959.60,2) for v in [-4749448.76,-4746676.43]])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O so checks are active.")
    weak()
    strong()
    transforms()
    history()
