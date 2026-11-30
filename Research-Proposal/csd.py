from itertools import product
from math import comb

def csd_coefficients(n):
    a = [0] * (n + 1)
    endpoints = [(k, k + 1) for k in range(1, n)]
    for receivers in product(*endpoints):
        a[len(set(receivers))] += 1
    return a

def formula_coefficients(n):
    b = [0] * (n + 1)
    for j in range((n - 1) // 2 + 1):
        b[n - j - 1] = comb(n, 2*j + 1)
    return b

def multiplicity_of_zero(a):
    return next(i for i in range(1, len(a)) if a[i])

def polynomial_text(a):
    terms = []
    for i in range(1, len(a)):
        if a[i]:
            c = "" if a[i] == 1 else f"{a[i]:,}"
            terms.append(f"{c}x" if i == 1 else f"{c}x^{i}")
    return " + ".join(terms)

if __name__ == "__main__":
    total = 0
    for n in range(2, 21):
        a = csd_coefficients(n)
        b = formula_coefficients(n)
        m = multiplicity_of_zero(a)
        total += sum(a)
        print(n, sum(a), a == b, m, n // 2, polynomial_text(a))
    print(f"Total central star decompositions listed: {total:,}")
