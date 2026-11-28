"""Theorem 1.2, checked exhaustively.

For every polynomial triple (n, k, l) with 1 <= l < k <= n/2 and n <= N, and every
nonempty subset I of B = [l+1, k], check that the interval A = [n-k+1, n-l] contains
at least |I| members of the additive semigroup <I>.

Subsets are enumerated depth-first; the semigroup is kept as a bitmask of [0, U],
so each step is a few shifts.

Usage: python3 check_semigroup.py [N]      (default 48)

The number of subsets grows like 2^(k-l); n <= 48 takes about 20 seconds.
"""

import sys

from common import add_generator, count_in_interval, exponent_sets, polynomial_triples


def check_triple(n, k, l):
    A, B = exponent_sets(n, k, l)
    L, U = A[0], A[-1]
    worst = [None]  # smallest slack |A cap <I>| - |I|
    count = [0]

    def dfs(start, mask, size):
        for idx in range(start, len(B)):
            g = B[idx]
            new = add_generator(mask, g, U)
            got = count_in_interval(new, L, U)
            slack = got - (size + 1)
            count[0] += 1
            if worst[0] is None or slack < worst[0]:
                worst[0] = slack
            assert slack >= 0, ("deficient subset", (n, k, l))
            dfs(idx + 1, new, size + 1)

    dfs(0, 1, 0)
    return count[0], worst[0]


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 48
    triples = polynomial_triples(N, nmin=4)
    total = 0
    tight = 0
    for (n, k, l) in triples:
        c, w = check_triple(n, k, l)
        total += c
        tight += (w == 0)
    print(f"n <= {N}: {len(triples)} polynomial triples with 1 <= l < k <= n/2, "
          f"{total} subsets I checked; |A cap <I>| >= |I| in every case "
          f"(equality attained for some I in {tight} triples).")
