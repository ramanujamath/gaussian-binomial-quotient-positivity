"""Exhaustive checks of the individual lemmas on small instances.

These test each lemma as a stand-alone statement, with hypotheses exactly as in the
paper, over every instance in a finite box. They are a guard against misstatements;
they are not part of the proof.

  * Lemma 2.2 (two coprime generators)
  * Lemma 2.3 (an extra represented integer)
  * Lemma 2.4 (at most three generators, arbitrary intervals)
  * Lemma 3.1 (Kneser: the 2T and iterated tau*T bounds)
  * Proposition 3.5 (minimum-generator criterion, arbitrary intervals)
  * Lemma 4.1 (the covering inequalities) on polynomial triples
  * Section 5: the multiples j_x lie in {2, 3} (t = 2) or in {t, t+1, t+2} once (5.1) holds
  * Section 6: the triples left after the reductions are exactly the six in (6.3)

Usage: python3 check_lemmas.py
"""

from itertools import combinations
from math import gcd

from common import (count_multiples, exponent_sets, polynomial_triples, semigroup_mask,
                    subsets)


def in_sg(x, gens):
    return x >= 0 and (semigroup_mask(gens, x) >> x) & 1 == 1


def lemma_2_2(M=25):
    for u in range(1, M + 1):
        for v in range(1, M + 1):
            if gcd(u, v) != 1:
                continue
            top = 3 * u * v
            mask = semigroup_mask([u, v], top)
            for z in range(u * v - u - v + 1, top + 1):
                assert (mask >> z) & 1, ("2.2(i)", u, v, z)
            for N in range(u * v, top + 1, u * v):
                for z in range(0, N + 1):
                    assert (mask >> z) & 1 or (mask >> (N - z)) & 1, ("2.2(ii)", u, v, N, z)
    print(f"Lemma 2.2: all coprime u, v <= {M} pass.")


def lemma_2_3(M=8, Nmult=3):
    cases = 0
    for u in range(1, M + 1):
        for v in range(1, M + 1):
            if gcd(u, v) != 1:
                continue
            for G in range(2, M + 1):
                for N in range(u * v, Nmult * u * v + 1, u * v):
                    for eps in (1, -1):
                        target = N + eps
                        if target <= 0:
                            continue
                        for W in range(1, target + 1):
                            if target % W or gcd(G, W) != 1:
                                continue
                            lo, hi = sorted((G * N, G * (N + eps)))
                            mask = semigroup_mask([G * u, G * v, W], hi)
                            assert any((mask >> x) & 1 for x in range(lo + 1, hi)), \
                                ("2.3", u, v, G, W, N, eps)
                            cases += 1
    print(f"Lemma 2.3: {cases} instances pass.")


def satisfies_22(I, L, U):
    """Condition (2.2) for I and the interval [L, U]."""
    for d in range(1, max(I) + 1):
        cI = count_multiples(I, d)
        if cI and (U // d - (L - 1) // d) < cI:
            return False
    return True


def lemma_2_4(G=14, Umax=70):
    cases = 0
    for size in (1, 2, 3):
        for I in combinations(range(1, G + 1), size):
            mask = semigroup_mask(I, Umax)
            pref = [0]
            for x in range(Umax + 1):
                pref.append(pref[-1] + ((mask >> x) & 1))
            for L in range(1, Umax + 1):
                for U in range(L, Umax + 1):
                    if satisfies_22(I, L, U):
                        cases += 1
                        assert pref[U + 1] - pref[L] >= size, ("2.4", I, L, U)
    print(f"Lemma 2.4: {cases} (I, interval) pairs with |I| <= 3, I in [1,{G}], "
          f"U <= {Umax} pass.")


def kneser(nmax=13, taumax=4):
    def sumset(X, Y, n):
        return frozenset((x + y) % n for x in X for y in Y)

    def stab(X, n):
        return [g for g in range(n) if frozenset((x + g) % n for x in X) == X]

    cases = 0
    for n in range(1, nmax + 1):
        for size in range(1, n + 1):
            for T in combinations(range(n), size):
                if 0 not in T:
                    continue  # the paper always has 0 in T
                T = frozenset(T)
                S = T
                for tau in range(2, taumax + 1):
                    S = sumset(S, T, n)
                    H = stab(S, n)
                    h = len(H)
                    c = len(frozenset((t + g) % n for t in T for g in H)) // h
                    assert len(S) >= (tau * c - tau + 1) * h, ("Kneser", n, T, tau)
                    if tau == 2:
                        # 2T contains T + H, hence at least 2c-1 cosets
                        TH = frozenset((t + g) % n for t in T for g in H)
                        assert TH <= S
                    cases += 1
    print(f"Kneser bounds (2.T and iterated tau.T, tau <= {taumax}): "
          f"{cases} instances in Z/nZ, n <= {nmax}, pass.")


def prop_3_3(G=12, Umax=60):
    cases = 0
    for I in subsets(list(range(1, G + 1))):
        a, b, m = I[0], I[-1], len(I)
        mask = semigroup_mask(I, Umax)
        pref = [0]
        for x in range(Umax + 1):
            pref.append(pref[-1] + ((mask >> x) & 1))
        for L in range(b + 1, Umax + 1):
            for U in range(max(L, 2 * b), Umax + 1):
                r = U - L + 1
                if r < max(a, b - a + 1):
                    continue
                if not satisfies_22(I, L, U):
                    continue
                cases += 1
                assert pref[U + 1] - pref[L] >= m, ("3.5", I, L, U)
    print(f"Proposition 3.5: {cases} (I, interval) pairs with I in [1,{G}], "
          f"U <= {Umax} pass.")


def section_4_to_6(N=400):
    triples = polynomial_triples(N, nmin=4)
    remaining = set()
    for (n, k, l) in triples:
        A, B = exponent_sets(n, k, l)
        L, U, r = A[0], A[-1], k - l
        t = U // k
        assert t >= 2 and L <= t * k <= U
        if r >= 2:
            u = t * k - L
            assert t * (l - t) <= r - 1 and (t + 1) * l <= t * t + k - 1
            assert l + 1 <= t + u // t + 1 - (u % t), ("4.3", n, k, l)
        # Section 5: every generator x > r has its unique multiple at j in {t,t+1,t+2}
        if l <= k // 3:
            for x in B:
                if x > r:
                    js = [j for j in range(1, U // x + 1) if L <= j * x <= U]
                    assert len(js) == 1, (n, k, l, x)
                    if t == 2:
                        assert js[0] in (2, 3)
                    elif k >= 2 * t * t + t - 1:  # the case reached under (5.1)
                        assert js[0] in (t, t + 1, t + 2), (n, k, l, x, js, t)
        # Section 6: triples not settled by Corollary 4.3 / Lemma 2.4 / the l >= k/3+2 case
        if l >= k // 3 + 1 and r >= 2 and l > 2 * (t - 1):
            remaining.add((n, k, l))
    expected = {(15, 6, 3), (18, 7, 3), (19, 8, 3), (22, 9, 4), (29, 12, 5), (41, 12, 5)}
    assert remaining == expected, sorted(remaining)
    print(f"Sections 4-6 on {len(triples)} polynomial triples with n <= {N}: "
          f"(4.3), (4.4) hold; Section 5 multiples lie in {{t,t+1,t+2}}; "
          f"the triples with l >= floor(k/3)+1, r >= 2, l > 2(t-1) are exactly (6.3).")


if __name__ == "__main__":
    lemma_2_2()
    lemma_2_3()
    lemma_2_4()
    kneser()
    prop_3_3()
    section_4_to_6()
