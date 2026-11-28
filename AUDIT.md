# Audit notes

This audit compares the revised manuscript with the draft "Gaussian_Quotient_Positivity" (dated 5 Nov 2026).

## Verdict

I checked every step of the proof by hand, and every lemma was also tested numerically (see `verification/`). **I found no mathematical error.** All 27 triples of the finite certificate, both tables and every explicit representation check out. The external results the proof uses were checked against their sources:

- GLY Proposition 3.3 assumes the subset-counting condition and concludes that a regular sequence with degrees in A exists. Proposition 3.6 then gives positivity. Corollary 1.7 is the bound n > 2k⌊(k−1)/2⌋ + k − ℓ. Remark 3.12 suggests using the interval structure. All of these match how the draft cites them.
- The Gatzweiler–Krattenthaler reference is Ramanujan J. 69 (2026), Article 13, doi 10.1007/s11139-025-01285-2. I added its arXiv number, 2502.06032.

## Points that needed fixing or clarifying (all fixed in the revision)

1. **Lemma 3.2 of the draft (Lemma 3.4 now), case H ⊄ 2P.** The draft says "pH ≤ ⌊h/2⌋" without a reason. The reason is that pH > h/2 would give 2(P∩H) = H ⊆ 2P, so the exceptional coset E must be H itself. This is now stated.
2. **Section 5, the claim j_x ∈ {t, t+1, t+2}.** This holds only after the bound k ≥ 2t² + t − 1, which is derived from the assumption that I is a counterexample. It is false for polynomial triples in general (for example (77, 6, 2)). The draft's order of argument was correct. The revision says explicitly that the claim uses (5.1).
3. **Lemma 4.1.** The bound 1 ≤ h ≤ r − 1 (now i) was asserted without proof. The two cases r = 2 and r ≥ 3 are now written out.
4. **Lemma 4.4 (Lemma 4.4 now).** The draft says "each coset contains at least h − ⌈ℓ/d⌉ members of A" without explanation. The reason is that the complement of A mod b is a run of e ≤ ℓ consecutive residues. This is now stated.
5. **Kneser's theorem, iterated form.** This was in the text after Lemma 4.2. It is now Lemma 3.1, with a proof, and it covers the 2T case used in Section 3 too. It also records the fact T + H ⊆ τT, which both sections use.
6. **The pigeonhole fact** (X ⊆ C, Y ⊆ D, |X|+|Y| > |H| ⇒ X+Y = C+D) was used several times without being stated. It is now Lemma 3.2.
7. **Overloaded symbols.** The draft reuses u, v, d, h, e, s, W, D and T with different meanings in different sections. For example, u means a generator, a missing-element count and an offset. The revision uses γ and η for the coset counts in Section 3. In Section 4 it uses \bar I, K, κ for the residue set and stabilizer, θ for the offset of tk, and y in Lemma 4.4. Letters defined inside a proof are now stated to be local to that proof.
8. **Hilbert series.** The draft says the quotient *is* a Hilbert series. The identification of S/(f) with ∏(1−q^a)/∏(1−q^b) for a regular sequence is standard, and now has a citation (Stanley 1978).
9. **(41,12,5).** The draft's final bound |R| ≥ 10 − 5 ≥ 4 is correct; it now reads 10 − 5 = 5 ≥ 4. The reason the exceptional case forces m = 4 and b = 12 is spelled out.
10. **Small corrections.** "Appendix Appendix A" is fixed, the address reads "Phase II", and the reduction from Theorem 1.2 to Theorem 1.1 has moved to Section 2.3 so that the logical order is linear.

## Numerical cross-checks (see `verification/run_all_output.txt`)

- Theorem 1.1 holds by direct exact division for n ≤ 22, and via the cancelled form for n ≤ 70.
- Theorem 1.2 holds for all 663 polynomial triples with n ≤ 48, across 31,739,723 subsets.
- Lemma 2.4 and Proposition 3.5 hold as stand-alone statements on about 4.3 million (I, interval) instances.
- For n ≤ 400, the triples left after the reductions of Section 6 are exactly the six in (6.3).
