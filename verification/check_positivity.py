"""Theorem 1.1, checked directly.

Part 1 (independent of the paper's reductions): for every 0 <= k, l <= n <= N1,
divide the Gaussian binomial [n,k]_q by [n,l]_q exactly. Whenever the division is
exact, check that every coefficient is nonnegative. Also check that exactness agrees
with the cyclotomic criterion (2.1) on the cancelled exponent sets.

Part 2 (faster, uses the cancellation (1.1)): for 1 <= l < k <= n/2 and n <= N2,
expand prod_A (1-q^x) / prod_B (1-q^x) as an exact power series, decide
polynomiality, and check nonnegativity.

Usage: python3 check_positivity.py [N1] [N2]      (defaults 22 and 70)
"""

import sys

from common import (cyclotomic_polynomial_test, exponent_sets, gaussian_binomial,
                    poly_divide_exact, quotient_series)


def part1(N1):
    checked = polys = 0
    for n in range(0, N1 + 1):
        rows = [gaussian_binomial(n, k) for k in range(n + 1)]
        for k in range(n + 1):
            for l in range(n + 1):
                q, exact = poly_divide_exact(rows[k], rows[l])
                checked += 1
                kk, ll = min(k, n - k), min(l, n - l)
                if 1 <= ll < kk:
                    A, B = exponent_sets(n, kk, ll)
                    predicted = cyclotomic_polynomial_test(A, B)
                else:
                    predicted = (kk == ll) or ll == 0
                assert exact == predicted, (n, k, l, exact, predicted)
                if exact:
                    polys += 1
                    assert all(c >= 0 for c in q), ("negative coefficient", n, k, l)
    print(f"[part 1] n <= {N1}: {checked} pairs divided, {polys} polynomial quotients, "
          f"all with nonnegative coefficients; polynomiality matches (2.1).")


def part2(N2):
    polys = 0
    smallest = None
    for n in range(4, N2 + 1):
        for k in range(2, n // 2 + 1):
            for l in range(1, k):
                A, B = exponent_sets(n, k, l)
                is_poly, coeffs = quotient_series(A, B)
                assert is_poly == cyclotomic_polynomial_test(A, B), (n, k, l)
                if is_poly:
                    polys += 1
                    assert all(c >= 0 for c in coeffs), ("negative coefficient", n, k, l)
                    lo = min(coeffs)
                    if smallest is None or lo < smallest[0]:
                        smallest = (lo, (n, k, l))
    print(f"[part 2] 1 <= l < k <= n/2, n <= {N2}: {polys} polynomial quotients, "
          f"all with nonnegative coefficients.")


if __name__ == "__main__":
    N1 = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    N2 = int(sys.argv[2]) if len(sys.argv) > 2 else 70
    part1(N1)
    part2(N2)
