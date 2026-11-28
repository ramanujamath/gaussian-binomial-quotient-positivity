"""Shared exact-arithmetic helpers for the verification scripts.

Everything here uses Python integers only; no floating point is involved.
"""

from itertools import combinations


def interval(lo, hi):
    """The integer interval [lo, hi] as a list."""
    return list(range(lo, hi + 1))


def exponent_sets(n, k, l):
    """Exponent sets (A, B) of Q_{n,k,l} after cancellation, for 1 <= l < k <= n/2.

    Q_{n,k,l} = prod_{x in A} (1 - q^x) / prod_{x in B} (1 - q^x),
    A = [n-k+1, n-l], B = [l+1, k].
    """
    return interval(n - k + 1, n - l), interval(l + 1, k)


def count_multiples(xs, d):
    return sum(1 for x in xs if x % d == 0)


def cyclotomic_polynomial_test(A, B):
    """Divisibility criterion (2.1): |A cap dZ| >= |B cap dZ| for every d >= 1."""
    top = max(list(A) + list(B))
    return all(count_multiples(A, d) >= count_multiples(B, d) for d in range(1, top + 1))


def first_failing_divisor(A, B):
    top = max(list(A) + list(B))
    for d in range(1, top + 1):
        if count_multiples(A, d) < count_multiples(B, d):
            return d
    return None


def quotient_series(A, B):
    """Exact power series of prod_A (1-q^x) / prod_B (1-q^x), up to degree sum(A).

    Returns (is_polynomial, coefficient list of the quotient). The quotient is a
    polynomial exactly when the series vanishes in degrees sum(A)-sum(B)+1 .. sum(A).
    """
    top = sum(A)
    num = [0] * (top + 1)
    num[0] = 1
    deg = 0
    for x in A:  # multiply by (1 - q^x)
        for i in range(deg, -1, -1):
            if num[i]:
                num[i + x] -= num[i]
        deg += x
    ser = num
    for x in B:  # divide by (1 - q^x): g_i = f_i + g_{i-x}
        for i in range(x, top + 1):
            ser[i] += ser[i - x]
    D = sum(A) - sum(B)
    is_poly = all(c == 0 for c in ser[D + 1:])
    return is_poly, ser[:D + 1]


def gaussian_binomial(n, k):
    """Coefficients of the Gaussian binomial [n choose k]_q (via the q-Pascal rule)."""
    if k < 0 or k > n:
        return [0]
    prev = [[1]]  # prev[j] = [m choose j] for current m
    for m in range(1, n + 1):
        cur = []
        for j in range(m + 1):
            left = prev[j - 1] if j - 1 >= 0 else [0]
            right = prev[j] if j <= m - 1 else [0]
            # [m j] = [m-1 j-1] + q^j [m-1 j]
            size = max(len(left), len(right) + j)
            c = [0] * size
            for i, v in enumerate(left):
                c[i] += v
            for i, v in enumerate(right):
                c[i + j] += v
            while len(c) > 1 and c[-1] == 0:
                c.pop()
            cur.append(c)
        prev = cur
    return prev[k]


def poly_divide_exact(num, den):
    """Exact division of integer polynomials (den has constant term +-1). Returns
    (quotient, remainder_is_zero)."""
    num = list(num)
    dn = len(den) - 1
    if len(num) - 1 < dn:
        return [0], all(c == 0 for c in num)
    q = [0] * (len(num) - dn)
    lead = den[-1]
    for i in range(len(num) - 1, dn - 1, -1):
        c = num[i]
        if c % lead:
            return None, False
        c //= lead
        q[i - dn] = c
        if c:
            for j, dv in enumerate(den):
                num[i - dn + j] -= c * dv
    return q, all(c == 0 for c in num[:dn])


def semigroup_mask(gens, U):
    """Bitmask (Python int) of the members of <gens> in [0, U]."""
    full = (1 << (U + 1)) - 1
    m = 1
    for g in gens:
        step = g
        while step <= U:
            m |= (m << step) & full
            step *= 2
    return m


def add_generator(mask, g, U):
    full = (1 << (U + 1)) - 1
    step = g
    while step <= U:
        mask |= (mask << step) & full
        step *= 2
    return mask


def count_in_interval(mask, L, U):
    return bin(mask >> L).count("1") if L <= U else 0


def represented_in(gens, L, U):
    mask = semigroup_mask(gens, U)
    return [x for x in range(L, U + 1) if (mask >> x) & 1]


def polynomial_triples(nmax, nmin=2):
    """All (n, k, l) with 1 <= l < k <= n/2, nmin <= n <= nmax, Q polynomial."""
    out = []
    for n in range(nmin, nmax + 1):
        for k in range(2, n // 2 + 1):
            for l in range(1, k):
                A, B = exponent_sets(n, k, l)
                if cyclotomic_polynomial_test(A, B):
                    out.append((n, k, l))
    return out


def subsets(xs, min_size=1):
    for size in range(min_size, len(xs) + 1):
        yield from combinations(xs, size)
