"""Project contact polynomials with exact arithmetic. Python 3.10+, no packages.

See README.md for conventions. The source polynomials are from Alday and
Hansen, arXiv:2306.12786, Eq. (5.14), v2 and v3. Every value in this
script is rational after stripping the indicated zeta factors.
"""
from fractions import Fraction as Q
from functools import cache
from math import comb, factorial, prod


def rising(x, n):
    return prod((x + k for k in range(n)), start=Q(1))


def harmonic(n):
    return sum((Q(1, k) for k in range(1, n + 1)), Q(0))


def expand(fn, degree):
    """Newton differences on the grid (0,-1,...), in the rising basis."""
    values = {(i, j): fn(-Q(i), -Q(j)) for i in range(degree + 1)
              for j in range(degree + 1 - i)}
    for m in range(degree + 1):
        for n in range(degree + 1 - m):
            c = sum((-1)**(i+j) * comb(m, i) * comb(n, j) * values[i, j]
                    for i in range(m+1) for j in range(n+1))
            if c:
                yield m, n, Q(c) / (factorial(m) * factorial(n))


@cache
def barnes(i, j, d):
    return factorial(i+j) * rising(d, i) * rising(d, j) / rising(3*d-1, i+j+1)


@cache
def psi_barnes(i, j):
    # Differentiate the beta convolution, then undo the digamma shift.
    if i == 0:
        raise ValueError("digamma insertion requires a factor of h1")
    multiplier = 2*harmonic(i) + harmonic(i+j) + 1 - 2*harmonic(i+j+2)
    value = multiplier * barnes(i, j, 1)
    for k in range(1, i):
        def quotient(x, _y):
            return prod(x+t for t in range(i) if t != k)
        value -= sum(c*barnes(m, j, 1) for m, _, c in expand(quotient, i-1))
    return value


@cache
def janus0(i, j):
    # Both beta functions have half-integer arguments. Divide out pi.
    def gamma_half(n):
        return Q(factorial(2*n), 4**n * factorial(n))

    def beta_product(t, k):
        # p = t + 1/2, q = 4+i+j
        q = 4+i+j
        a, b = 3+i+k-t, 3+j+k-t
        return (Q(factorial(q-1), 1) / rising(Q(t)+Q(1, 2), q)
                * gamma_half(a)*gamma_half(b) / factorial(a+b))
    return (Q(5*factorial(3)*factorial(3+i+j), 768)
            * (3*beta_product(2, 0) - beta_product(3, 0)
               - 6*beta_product(3, 1) - 21*beta_product(4, 2)))


def project(polynomial, degree):
    def p(h, k):
        s, t = Q(2, 3)-2*h, Q(2, 3)-2*k
        u = -s-t
        return polynomial(s*s+t*t+u*u, s*t*u)

    def total(fn, bound, moment):
        return sum((c*moment(i, j) for i, j, c in expand(fn, bound)), Q(0))

    def H(x, y):
        return x*y*(1-x-y)

    def plain(i, j):
        return barnes(i, j, 1)

    j1 = -total(lambda x, y: H(x, y)**2*p(x, y), degree+6,
                lambda i, j: barnes(i, j, Q(1, 2))) / 4
    j0 = total(lambda x, y: p(x-1, y-1), degree, janus0)
    i2 = -total(lambda x, y: H(x, y)*p(x, y), degree+3, plain) / 2
    basic = total(lambda x, y: (1-x-y)*(2*x+2*y-1)*p(x, y), degree+2, plain)
    psi = total(lambda x, y: (x-y)*x*y*p(x, y), degree+3, psi_barnes)
    return j1, j0, i2, -48*(basic/2-psi)


# Columns: order, total degree in s_i, P(sigma2,sigma3), J1, J0.
TESTS = [
    ("3", 0, lambda x, y: 120, Q(-216, 1001), Q(-600, 1001)),
    ("5", 2, lambda x, y: 210*(3*x+7), Q(-270, 221), Q(-463950, 46189)),
    ("6", 3, lambda x, y: Q(140, 3)*(108*y-99*x-320),
     Q(414720, 46189), Q(2073600, 46189)),
    ("7", 4, lambda x, y: Q(35, 16)*(2592*x*x-77328*y+73638*x+178909),
     Q(-74657295, 739024), Q(-14033694825, 16997552)),
    ("8-v2", 5, lambda x, y: 10*(11340*x*y-25893*x*x+529200*y-473529*x-928448),
     Q(4023475200, 7436429), Q(86685465600, 7436429)),
    ("8-v3", 5, lambda x, y: 70*(1620*x*y-2619*x*x+66960*y-53247*x-111424),
     Q(55987200, 62491), Q(8466508800, 1062347)),
]


def main():
    print("Power   J1   J0   I2   I4")
    for tag, degree, polynomial, j1, j0 in TESTS:
        values = project(polynomial, degree)
        print(tag, *values)
        if values[:2] != (j1, j0):
            raise AssertionError((tag, values))
        if tag.startswith("8") and values[2:] != (0, 4320):
            raise AssertionError("localization check failed")
    diff = project(lambda x, y: y-Q(2, 3)*x-Q(416, 189), 3)
    print("Null direction", *diff)
    if diff[0] != Q(2208, 2263261) or diff[2:] != (0, 0):
        raise AssertionError("null direction check failed")
    print("PASS: both Janus projections, v2/v3 comparison and null direction")


if __name__ == "__main__":
    main()
