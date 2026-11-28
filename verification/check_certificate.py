"""The finite certificate of Appendix A and the explicit arithmetic of Sections 5-6.

  1. Enumerate the parameters (A.1); check that they produce exactly the six
     triples of (6.3) together with the 21 triples of Table A.1.
  2. Check that each divisor in Table A.1 violates (2.1), and that the six triples
     of (6.3) are polynomial.
  3. Check every explicit representation used for (22,9,4) and (29,12,5) (Table A.2),
     and the claim for (41,12,5).
  4. Check the four interval rows of Proposition 6.1 and the divisor d = floor(U/5)+1
     for 7 <= mu <= MU, and that t = 2 is forced for mu >= 7.
  5. Check the small arithmetic facts used in Section 5.

Usage: python3 check_certificate.py [MU]      (default 2000)
"""

import sys
from fractions import Fraction

from common import (count_multiples, cyclotomic_polynomial_test, exponent_sets,
                    first_failing_divisor, represented_in, subsets)

BOUNDARY = {(15, 6, 3), (18, 7, 3), (19, 8, 3), (22, 9, 4), (29, 12, 5), (41, 12, 5)}

TABLE_A1 = {
    (21, 8, 3): 4, (25, 10, 4): 5, (28, 11, 4): 5, (26, 11, 4): 5,
    (32, 13, 5): 6, (45, 13, 5): 6, (35, 14, 5): 7, (33, 14, 5): 6,
    (49, 14, 5): 7, (36, 15, 6): 7, (39, 16, 6): 7, (54, 16, 6): 7,
    (42, 17, 6): 8, (40, 17, 6): 7, (58, 17, 6): 8, (43, 18, 7): 8,
    (46, 19, 7): 8, (49, 20, 7): 4, (47, 20, 7): 9, (67, 20, 7): 9,
    (87, 20, 7): 9,
}

TABLE_A2 = {
    (8, 9, 10, 11): {18: (8, 10), 19: (8, 11), 20: (9, 11), 22: (11, 11)},
    (8, 9, 10, 12): {18: (8, 10), 20: (8, 12), 21: (9, 12), 24: (12, 12)},
    (8, 9, 11, 12): {18: (9, 9), 19: (8, 11), 22: (11, 11), 24: (12, 12)},
    (8, 10, 11, 12): {18: (8, 10), 19: (8, 11), 20: (8, 12), 24: (12, 12)},
    (9, 10, 11, 12): {18: (9, 9), 20: (9, 11), 22: (10, 12), 24: (12, 12)},
}


def enumerate_A1():
    out = set()
    for mu in range(1, 7):
        for sigma in range(3):
            k, l = 3 * mu + sigma, mu + 1
            for t in range(2, (mu + 2) // 2 + 1):
                for u in range(0, k - l):
                    if l + 1 <= t + u // t + 1 - (u % t):
                        out.add(((t + 1) * k - u - 1, k, l))
    return out


def part1_2():
    triples = enumerate_A1()
    assert triples == BOUNDARY | set(TABLE_A1), sorted(triples ^ (BOUNDARY | set(TABLE_A1)))
    assert not (BOUNDARY & set(TABLE_A1))
    for (n, k, l), d in TABLE_A1.items():
        # witness inequality from the appendix
        assert (n - l) // d - (n - k) // d < k // d - l // d, ((n, k, l), d)
        A, B = exponent_sets(n, k, l)
        assert count_multiples(A, d) < count_multiples(B, d)
        # sanity: these are also the parameters (A.1) describes
        assert 2 * k <= n
    for (n, k, l) in BOUNDARY:
        A, B = exponent_sets(n, k, l)
        assert cyclotomic_polynomial_test(A, B), (n, k, l)
    # Note: the witness listed is a valid one; report where it is not the least.
    nonleast = {T: (d, first_failing_divisor(*exponent_sets(*T)))
                for T, d in TABLE_A1.items() if first_failing_divisor(*exponent_sets(*T)) != d}
    print(f"Appendix A: (A.1) yields {len(triples)} triples = 6 boundary triples + "
          f"21 excluded by Table A.1; all witnesses violate (2.1); boundary triples "
          f"are polynomial.")
    if nonleast:
        print(f"  (witnesses that are valid but not the least failing divisor: {nonleast})")


def part3():
    # (22, 9, 4), I = {6,7,8,9}: 14, 15, 16, 18
    A, _ = exponent_sets(22, 9, 4)
    reps = {14: (7, 7), 15: (6, 9), 16: (8, 8), 18: (9, 9)}
    for x, (p, q) in reps.items():
        assert x == p + q and x in A and {p, q} <= {6, 7, 8, 9}
    # (29, 12, 5): Table A.2 and the full set {8,...,12}
    A, _ = exponent_sets(29, 12, 5)
    assert A == list(range(18, 25))
    for I, reps in TABLE_A2.items():
        assert len(reps) == 4
        for x, (p, q) in reps.items():
            assert x == p + q and x in A and p in I and q in I, (I, x)
    full = {18: (8, 10), 19: (8, 11), 20: (8, 12), 21: (9, 12), 22: (10, 12)}
    for x, (p, q) in full.items():
        assert x == p + q and x in A
    # The case analysis: which subsets need these tables?
    for T in BOUNDARY:
        n, k, l = T
        A, B = exponent_sets(n, k, l)
        for I in subsets(B):
            got = len(represented_in(I, A[0], A[-1]))
            assert got >= len(I), (T, I)
    # (41,12,5): the exceptional configuration m = 4, b = 12
    A, B = exponent_sets(41, 12, 5)
    assert A == list(range(30, 37)) and 36 // 12 == 3
    print("Boundary triples (6.3): every explicit representation checks, and every "
          "subset of B satisfies the inequality.")


def rows(mu, sigma):
    """(u, L, U) rows of Proposition 6.1 for k = 3mu+sigma, l = mu+1, t = 2."""
    table = {0: [(2 * mu - 2, 4 * mu + 2, 6 * mu)],
             1: [(2 * mu - 2, 4 * mu + 4, 6 * mu + 3)],
             2: [(2 * mu - 2, 4 * mu + 6, 6 * mu + 6), (2 * mu, 4 * mu + 4, 6 * mu + 4)]}
    return table[sigma]


def part4(MU):
    for mu in range(1, MU + 1):
        for sigma in range(3):
            k, l, r = 3 * mu + sigma, mu + 1, 2 * mu + sigma - 1
            # t = 2 forced for mu >= 7 by (6.2)
            if mu >= 7:
                for t in range(3, (mu + 2) // 2 + 1):
                    assert t * (mu + 1 - t) > 2 * mu + sigma - 2, (mu, sigma, t)
            # the rows are exactly the u allowed by (4.3) with t = 2
            allowed = [u for u in range(0, r) if l + 1 <= 2 + u // 2 + 1 - (u % 2)]
            assert allowed == [row[0] for row in rows(mu, sigma)], (mu, sigma, allowed)
            for (u, L, U) in rows(mu, sigma):
                assert L == 2 * k - u and U == L + r - 1
                if mu >= 7:
                    d = U // 5 + 1
                    assert mu + 2 <= d and 2 * d <= k and 3 * d < L and 5 * d > U, \
                        (mu, sigma, u)
                    n = U + l
                    A, B = exponent_sets(n, k, l)
                    assert count_multiples(B, d) >= 2 and count_multiples(A, d) <= 1
    print(f"Proposition 6.1: for 1 <= mu <= {MU} the four rows are exactly the "
          f"solutions of (4.3) with t = 2; for mu >= 7, t = 2 is forced and "
          f"d = floor(U/5)+1 violates (2.1).")


def part5():
    assert Fraction(1, 3) + Fraction(1, 4) + Fraction(1, 5) == Fraction(47, 60)
    for m in (4, 5, 6):
        assert 3 + (m - 2) // 3 + (m - 2) // 4 + (m - 2) // 5 == m - 1
    for m in range(4, 200):
        if 13 * m <= 86:
            assert m in (4, 5, 6)
    # t(2t^2+t-1) - (t+1)(t^2-6) = t^3 + 5t + 6, as polynomials (degree 3: 4 points suffice)
    for t in range(-5, 50):
        assert t * (2 * t * t + t - 1) - (t + 1) * (t * t - 6) == t ** 3 + 5 * t + 6
    # (t+1)(3t-2) - t^2 + 1 = 2t^2 + t - 1
    for t in range(-5, 50):
        assert (t + 1) * (3 * t - 2) - t * t + 1 == 2 * t * t + t - 1
    print("Section 5 arithmetic: 1/3+1/4+1/5 = 47/60, the floor identity for m = 4,5,6, "
          "and both polynomial identities check.")


if __name__ == "__main__":
    MU = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    part1_2()
    part3()
    part4(MU)
    part5()
