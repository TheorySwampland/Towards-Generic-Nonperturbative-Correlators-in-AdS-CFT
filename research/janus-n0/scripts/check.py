"""Offline algebra and consistency checks for the non-supersymmetric Janus record."""
import csv
from fractions import Fraction as F
from math import comb, factorial as fac, prod
from pathlib import Path

from mpmath import mp

DATA = Path(__file__).resolve().parents[1] / "data"


def rows(filename):
    with (DATA / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def check(test, what):
    if not test:
        raise AssertionError(what)


def number(x):
    return mp.mpf(x.numerator) / x.denominator


def weak():
    values = rows("three-loop.csv")
    coeffs = [sum(F(r[col]) for r in values) for col in ("pi4", "zeta3", "pi2", "one")]
    check(coeffs == [F(112, 15), F(736, 3), F(188, 27), F(1460, 9)], "c3 weights")
    c3 = sum(number(c)*b for c, b in zip(coeffs, [mp.pi**4, mp.zeta(3), mp.pi**2, 1]))
    result = [0, 2, -4*mp.pi**2 - mp.mpf(122)/9, c3]
    print("c1 to c3:", [mp.nstr(v, 13) for v in result[1:]])
    return result


def aggregate():
    runs = rows("five-loop.csv")
    contours = [r for r in runs if r["method"] == "contour"]
    n = sum(int(r["batches"])*int(r["histories_per_batch_or_run"]) for r in contours)
    check(n == 215863296, "sample count")
    weights = [F(1, int(r["empirical_error"])**2) for r in contours]
    mean = sum(w*int(r["estimate"]) for r, w in zip(contours, weights))/sum(weights)
    err = mp.sqrt(1/number(sum(weights)))
    # The 9 December report used a second error estimate per row, absent from the table.
    check(round(mean) == 557769 and round(err) == 41612, "printed contour rows")
    primary = next(r for r in runs if r["method"] == "subtraction")
    check(485123 + 31907 == int(primary["estimate"]), "bulk plus boundary")
    print("Contour combination from printed data:", mp.nstr(number(mean), 9),
          "+/-", mp.nstr(err, 8))
    print("Historical 556564 +/- 41985 needs additional batch errors and is not reproduced.")


def moment(n):
    # [x^(2n)] J_k(2x)^2 times (2n+1)! from the thermal integral.
    def squared(k):
        return (-1)**(n-k)*sum(
            F(1, fac(j)*fac(j+k)*fac(n-k-j)*fac(n-j)) for j in range(n-k+1)
        ) if n >= k else F(0)
    return fac(2*n+1)*(squared(1)-squared(2))


def interpolate(nodes, x):
    return sum(y*prod(F(x-k, j-k) for k in nodes if k != j) for j, y in nodes.items())


def strong_checks():
    # Strong multipliers for X from Dorigoni, Green and Wen (5.27).
    expected = [12, -45, F(-4725, 32), F(-99225, 64)]
    for n, prefactor in enumerate(expected, 1):
        a = -4*mp.gamma(n-1.5)*mp.gamma(n+1.5)*fac(2*n)
        b = 2**(2*n-2)*mp.pi*fac(n-1)**2
        check(abs(a/b-number(F(prefactor))) < mp.mpf("1e-43"), "strong X")
    p = {3:F(-50,1001), 5:F(10310,46189), 7:F(41581318,7436429)}
    q = {6:F(28800,46189), 8:F(-160528640,7436429)}
    check(12*p[3] == F(-600,1001) and -45*p[5] == F(-463950,46189)
          and F(-4725,32)*p[7] == F(-14033694825,16997552), "P inputs")
    check(72*q[6] == F(2073600,46189) and -540*q[8] == F(86685465600,7436429),
          "Q inputs (historical)")
    check(F(-99225,64)*interpolate(p,9) == F(-846196285725,33995104)
          and 432*interpolate(q,9) == F(-105024107520,7436429), "v2 strong forecast")
    required = F(8466508800,1062347)/(-540)
    check(required == F(-15678720,1062347) and required != q[8], "v3 change")
    print("Q(8) from v2:", q[8], "| required by v3:", required)
    return p, q


def bessel(c, p, q):
    weights = [moment(k) for k in range(1, 6)]
    check(weights == [6, -150, 2940, -52920, 914760], "Bessel series")
    x = [mp.mpf(1)] + [-4*number(w)*mp.zeta(2*k+1) for k, w in enumerate(weights, 1)]
    v = []
    rho = []
    s = []
    for n in range(6):
        # (2-X)V=X^2 and (cosh(2 sqrt(lambda))-1)rho = 2 lambda.
        v.append(sum(x[i]*x[n-i] for i in range(n+1)) +
                 sum(x[i]*v[n-i] for i in range(1, n+1)))
        rho.append(F(n==0)-sum(F(2**(2*i+1),fac(2*i+2))*rho[n-i] for i in range(1,n+1)))
        s.append(number(interpolate(p,-2*n))*x[n] + number(interpolate(q,-2*n))*v[n]
                 + mp.mpf(n==0)/21)
    check(5*rho[5]/rho[4]*16 == F(-800,77), "five-loop slope")
    r = [number(rho[k])*(16*mp.pi**2)**k for k in range(6)]
    # Interpolate H by its first five values, setting c4=0 to isolate the intercept.
    h = {-2*n:(val-s[n])/r[n] for n,val in enumerate(c+[0])}
    intercept = s[5]+r[5]*interpolate(h,-10)
    slope = 5*r[5]/r[4]
    c4 = (520000-intercept)/slope
    print("Historical c5 intercept:", mp.nstr(intercept, 20))
    print("Required c4 from v2:", mp.nstr(c4, 15), "+/-", mp.nstr(abs(20000/slope), 8))
    check(abs(intercept+mp.mpf("14257962803.67169")) < mp.mpf("0.00001"), "v2 intercept")
    check(abs(c4+139051062)<1, "required c4 (v2)")


if __name__ == "__main__":
    with mp.workdps(60):
        aggregate()
        bessel(weak(), *strong_checks())
        print("PASS: algebra and archived summary arithmetic only. No graph integration.")
