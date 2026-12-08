"""
CSD polynomials of the path graphs P_n (scope of the study: 2 <= n <= 20).

P_n has vertices v_1, ..., v_n and edges e_k = v_k v_(k+1).  In a central
star decomposition (CSD), every edge is given to one of its two endpoints
(edge-assignment correspondence): e_k goes to its left endpoint v_k or to its right endpoint
v_(k+1).  The centers of the CSD are the vertices that receive at least one
edge.

For each n the program
  1. goes through every way of giving each edge to one of its endpoints
     and counts the centers of the resulting CSD,
  2. computes the coefficients C(n, 2j+1) of x^(n-j-1) from the formula,
  3. compares the two polynomials, and
  4. reports the multiplicity of x = 0 as a root (the lowest power with a
     nonzero coefficient).
The functions accept any n >= 2; the study reports results for
2 <= n <= 20 only.
"""
from itertools import product
from math import comb


def csd_coefficients(n):
    """Structural count: a[i] = number of CSDs of P_n with i centers."""
    a = [0] * (n + 1)                   # a[0], a[1], ..., a[n]
    endpoints = [(k, k + 1) for k in range(1, n)]   # e_k = v_k v_(k+1)
    for receivers in product(*endpoints):   # one endpoint for every edge
        centers = set(receivers)            # vertices that receive an edge
        a[len(centers)] += 1
    return a


def formula_coefficients(n):
    """Formula: C(n, 2j+1) is the coefficient of x^(n-j-1)."""
    b = [0] * (n + 1)
    for j in range((n - 1) // 2 + 1):
        b[n - j - 1] = comb(n, 2 * j + 1)
    return b


def multiplicity_of_zero(a):
    """Multiplicity of x = 0: the lowest power i with a[i] != 0."""
    return next(i for i in range(1, len(a)) if a[i] != 0)


def polynomial_text(a):
    terms = []
    for i in range(1, len(a)):
        if a[i]:
            c = "" if a[i] == 1 else f"{a[i]:,}"
            terms.append(f"{c}x" if i == 1 else f"{c}x^{i}")
    return " + ".join(terms)


if __name__ == "__main__":
    total = 0
    print(f"{'n':>3} {'CSDs':>9}  {'agree':>5}  {'mult(0)':>7}  "
          f"{'floor(n/2)':>10}  polynomial")
    for n in range(2, 21):
        a = csd_coefficients(n)
        b = formula_coefficients(n)
        m = multiplicity_of_zero(a)
        total += sum(a)
        agree = "yes" if a == b else "NO"
        print(f"{n:>3} {sum(a):>9,}  {agree:>5}  {m:>7}  {n // 2:>10}  "
              f"{polynomial_text(a)}")
    print(f"Total central star decompositions listed: {total:,}")
