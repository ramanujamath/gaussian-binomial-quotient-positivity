# Positivity of polynomial quotients of Gaussian binomial coefficients

**Author:** Sumit Kumar Jha (Independent Researcher, Greater Noida, India), sumitkumarjha75@gmail.com

This repository contains the manuscript and the verification code for a proof of the
**Gatzweiler–Krattenthaler conjecture**:

> If 0 ≤ k, ℓ ≤ n and the quotient [n choose k]_q / [n choose ℓ]_q of Gaussian binomial
> coefficients is a polynomial in q, then all of its coefficients are nonnegative.

For 1 ≤ ℓ < k ≤ n/2 the quotient equals ∏_{x∈A}(1−q^x) / ∏_{x∈B}(1−q^x) with
A = [n−k+1, n−ℓ] and B = [ℓ+1, k]. The paper proves a counting statement: **for every
nonempty I ⊆ B, the interval A contains at least |I| integers that are sums of elements of I**.
By a criterion of Gatzweiler, Levicán-Santibáñez and Yoshida (arXiv:2603.22226), this shows
that the quotient is the Hilbert series of a finite-dimensional graded complete intersection,
so its coefficients are nonnegative.

## Contents

| Path | What it is |
|---|---|
| `manuscript/gaussian_quotient_positivity.tex` | LaTeX source of the paper |
| `manuscript/gaussian_quotient_positivity.pdf` | Compiled paper (14 pages) |
| `verification/` | Exact-arithmetic Python checks (standard library only) |
| `verification/run_all_output.txt` | Output of the most recent full run |
| `AUDIT.md` | Notes from a line-by-line audit of the proof |

## Verification

Requires Python 3.8+; no third-party packages.

```bash
cd verification
python3 run_all.py          # all checks, about 3 minutes
```

| Script | Checks |
|---|---|
| `check_positivity.py [N1] [N2]` | Theorem 1.1 by exact division of Gaussian binomials for all 0 ≤ k, ℓ ≤ n ≤ 22, and via the cancelled form for n ≤ 70; that polynomiality matches the cyclotomic criterion (2.1) |
| `check_semigroup.py [N]` | Theorem 1.2 for every polynomial triple with n ≤ 48 and every nonempty I ⊆ B (≈ 3.2 × 10⁷ sets) |
| `check_lemmas.py` | Lemmas 2.2, 2.3, 2.4 and Proposition 3.5 as stand-alone statements on every instance in a finite box; Kneser's bound (Lemma 3.1) in Z/NZ for N ≤ 13; Lemma 4.1 and the Section 5–6 reductions on all polynomial triples with n ≤ 400 |
| `check_certificate.py [MU]` | Appendix A (the 27 triples and the 21 divisor witnesses), Table A.2, the four-row table in Proposition 6.1 and its divisor d, and the arithmetic identities in Section 5 |

The computations are supplementary checks. The proof itself, including every finite case, is
written out in the manuscript.

## Building the PDF

```bash
cd manuscript
latexmk -pdf gaussian_quotient_positivity.tex
```

## References

- M. Gatzweiler and C. Krattenthaler, *A positivity conjecture for a quotient of q-binomial coefficients*, Ramanujan J. 69 (2026), Article 13. [doi:10.1007/s11139-025-01285-2](https://doi.org/10.1007/s11139-025-01285-2)
- M. Gatzweiler, F. Levicán-Santibáñez and A. Yoshida, *Cyclotomic generating functions, empty weighted complete intersections and positivity*, [arXiv:2603.22226](https://arxiv.org/abs/2603.22226v1)
