"""Reconstruct the frozen forecast. Audit rational subtractions and batch means."""
from pathlib import Path
from fractions import Fraction as F
import csv
from statistics import mean
from math import comb, sqrt
import mpmath as m

ROOT = Path(__file__).resolve().parents[1]


def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def check_graph():
    # The integrals precede the conversion from the subtracted harmonic D to O_2.
    weights = rows("data/shift5_weight_six.tsv")
    for reg in ("1", "3"):
        subset = [r for r in weights if r["regulator"] == reg]
        for col, expected in zip(("pole", "log_U", "constant"), (0,F(860,9),F(36778,27))):
            assert sum(F(r[col]) for r in subset[:3]) == F(subset[3][col]) == expected
    subs = {r["period"]: F(r["D5_minus_spin2_constant"]) for r in rows("data/shift5_ope.tsv")
            if r["log_U"] == "0"}
    D = {"9":0, "35":-640, "7":F(144046,9), "33":F(36778,27)}
    physical = [D[k]-subs[k] for k in D]
    assert physical == [-10080, F(-16000,7), F(-552278,63), F(2343850,1323)]
    z3,z5,z7,z9 = map(m.zeta, (3,5,7,9))
    total = sum(m.mpf(v.numerator)/v.denominator * t
                for v,t in zip(physical, (z9,z3*z5,z7,z3**2)))
    assert abs(total + m.mpf("19228.89182759")) < m.mpf("1e-8")
    print("Spin 2: four terms sum to",m.nstr(total,16),"+ unknown remainder")
    # The prediction uses the four-loop square. The test uses a five-loop harmonic.
    prediction = -48*F(1372,275)
    measured = -F(27776,25)-F(35,22)*physical[1]-F(13824,5)
    assert prediction == measured == -F(65856,275)
    print("Spin 4: coefficient of a^5 zeta(3) zeta(5) =", measured)


def check_numbers():
    frozen = rows("predictions/2026-12-20-1739-bessel.tsv")
    assert len(frozen)==6
    for tag,nb in [("50",16), ("54",6)]:
        batch = rows("data/mc"+tag+".tsv")
        assert len(batch)==nb
        worst = 0
        for i,record in enumerate(frozen):
            expected = float(record["h5"])
            avg = mean(float(r[f"h{i}"]) for r in batch)
            se = sqrt(sum(float(r[f"cov{i}{i}"]) for r in batch))/nb
            dev = avg/expected-1
            print(f'{tag}, U={record["U"]}, V={record["V"]}: {avg:.8g} (SE {se:.3g}), {100*dev:+.4f}%')
            worst = max(worst, abs(dev))
        assert worst < .005
    angles = {(r["n"],r["m"]):r for r in rows("predictions/2026-12-20-exchange7.tsv")}
    for key in ("B7","E7"):
        ratio = float(angles["4","1"][key])/float(angles["4","0"][key])
        print(f"{key} ratio = {ratio:.8f}, deviation from central value {100*(ratio/3.817472-1):+.4f}%")
        assert (abs(ratio/3.817472-1)<.005) == (key=="E7")


def forecast():
    """Interpolate L = log C(s). See work/spin-two.md for the inputs."""
    z3,z5,z7,z9 = map(m.zeta, (3,5,7,9))
    r = lambda p,q: m.mpf(p)/q
    weak = [r(1,35), -r(205,441), 20*z3/7+r(76393,9261),
            -21040*z3/1323-1000*z5/21-r(242613655,1750329),
            1000*z3**2/21+15976465*z3/83349+795070*z5/1323+700*z7+r(1930033531879,882165816)]
    half = [0, r(25,3), -r(925,27), r(241325,972),
            57250*z3/81-12500*z5/9-r(8045275,4374),
            m.mpf("54523.275581216785472011644125002912447172016033705669026554")/2]
    strong = [0, 8*z3-r(5,4), r(753,64)-50*z3-24*z5,
              96*z3**2+433*z3/2+384*z5+90*z7-r(65507,768),
              -1542*z3**2-1248*z3*z5-13771*z3/16-13407*z5/4-13155*z7/4-1190*z9/3+r(5604177,8192)]

    def poly(coeff,x):
        return m.polyval(coeff[::-1],x)

    def factor(a):
        h = poly(half,a)
        x = 3+h
        return (12*x*m.gamma(x-1)**2*m.gamma(x+2)**2*(x+3)**2 /
                (768*m.gamma(2*x-3)*m.gamma(2*x+3)*m.sinc(m.pi*h)**2))

    def left(s):
        a = s/(4*(1-s)**2)
        return m.log(poly(weak,a)/factor(a))

    def right(t):
        return poly(strong, t/(2*m.pi*m.sqrt(1-t)))

    lo,hi = m.taylor(left,0,4),m.taylor(right,0,4)
    # Normalization Q(0)=1. Rows encode [s^k] and [t^k], t=1-s.
    matrix, rhs = [], []
    for col,series in enumerate((lo,hi)):
        def coeff(j,k):
            return int(j==k) if col==0 else (-1)**k*comb(j,k)
        for k in range(5):
            num = [coeff(j,k) for j in range(5)]
            den = [-sum(series[i]*coeff(j,k-i) for i in range(k+1)) for j in range(1,6)]
            matrix.append(num+den)
            rhs.append(series[k])
    sol = list(m.lu_solve(matrix,rhs))
    p,q = sol[:5],[m.mpf(1)]+sol[5:]
    assert min(sum(q[i]*comb(k,i)/comb(5,i) for i in range(k+1)) for k in range(6)) > 0
    def L(s):
        return poly(p,s)/poly(q,s)
    def L_a(a):
        t = m.sqrt(1+16*a)
        return L((t-1)/(t+1))
    def O(a):
        return m.exp(L_a(a))*factor(a)

    out = m.taylor(O,0,5)
    assert max(abs(x-y) for x,y in zip(out,weak)) < m.mpf("1e-40")
    targets = [out[5],m.taylor(L_a,0,5)[5],m.taylor(lambda a:m.exp(L_a(a)),0,5)[5],m.taylor(L,0,5)[5]]
    for name,val,ref in zip(("O2","log C","C","log C in s"),targets,
                           ("-65633.97434169004","27136.89422149428","77673.64257144987","-0.1681812943573783")):
        assert abs(val-m.mpf(ref))<m.mpf("1e-9")
        print(f"{name} forecast:",m.nstr(val,17))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O for the checks.")
    m.mp.dps=64
    forecast()
    check_graph()
    check_numbers()
    print("PASS: reconstruction and consistency only. Full spin-two test is open.")
