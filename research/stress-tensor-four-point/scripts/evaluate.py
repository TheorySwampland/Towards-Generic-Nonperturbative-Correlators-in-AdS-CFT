"""Finite Bessel approximation at separated Euclidean points (see work/model.md)."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import argparse
import mpmath as mp
from bessel_rule import Fit, geometry, locrows
import contacts
import thermal
import weak


def value(fit, g, n):
    if not g:
        return mp.mpf(0)
    if g < mp.mpf(".04"):
        # Avoid catastrophic cancellation at weak coupling.
        return mp.fsum((d * fit.ratio(j) + fit.B * D) * (-16*g*g)**j
                       for j, (d, D) in enumerate(locrows(16)) if j)
    b, d, e = thermal.values(float(g), fit.count, n)
    return (fit.sg + mp.fdot(fit.coeff, b) + fit.B*d +
            mp.fsum(fit.e[i] * e[i] for i in fit.e))


@mp.workdps(55)
def fit_at(U, V):
    z = geometry(U, V)
    sg, terms = contacts.contact(z)
    weak_data = weak.evaluate(z)
    assert abs(weak_data[0] - sg) < mp.mpf("1e-20") * max(1, abs(sg))
    return Fit((sg, [-sg] + [weak_data[j]/(-16)**j for j in range(1,5)], terms))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--uv", nargs=2, required=True, metavar=("U", "V"))
    parser.add_argument("--g", nargs="+", required=True, help="sqrt(lambda)/(4 pi)")
    args = parser.parse_args()
    mp.mp.dps = 55
    U, V = map(mp.mpf, args.uv)
    gs = list(map(mp.mpf, args.g))
    if not (mp.isfinite(U) and mp.isfinite(V) and min(U,V)>0 and
            4*U >= (1+U-V)**2 - mp.mpf("1e-45")):
        parser.error("Use Euclidean cross ratios at separated points.")
    if any(not mp.isfinite(g) or g < 0 for g in gs):
        parser.error("Use finite nonnegative g.")
    fit = fit_at(U,V)
    print("h5, h6, h7 in powers of -16a:", *(mp.nstr(fit.predict(k),13) for k in range(5,8)))
    print("g    H_[4]    change under quadrature refinement")
    for g in gs:
        H = value(fit,g,104)
        change = abs(H-value(fit,g,140)) if g>=mp.mpf(".04") else None
        print(mp.nstr(g,8),mp.nstr(H,12),mp.nstr(change,4) if change is not None else "series")


if __name__ == "__main__":
    main()
