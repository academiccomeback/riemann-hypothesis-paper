# Audit N4Q_i: P15_S2 (Appendix A.2), proof-level check

Scope: no statement in scope (results_audited = 0). Proof-level check of the proofs of
res:A.2.1, A.2.3, A.2.4, A.2.5, A.2.6, A.2.7, A.2.9, A.2.10, A.2.12, diffed against
`build/before_stageD/P15_S2.tex` (2 Dec).

Finding of the diff: every change made between 5 and 7 Dec to these proofs is a change to a
literature citation (theorem/section numbers, full bibliographic data, removal of
"from memory" markers), plus the general "Sources and conventions" sentence (l.8). No
`\LeanRef`, no `\cref` to an Appendix A entry, and no sentence about the formalization was
added or changed. Per the brief, citation-only changes need no Lean check; I checked each
changed citation against the primary or secondary text that the 7 Dec citation pass
downloaded (`build/scratch_stageE_A1_A2/`: the extracted text of Montgomery-Vaughan Chapters 11-12, the OCR
of Bombieri, Asterisque 18, and the saved arXiv/ar5iv pages), and I checked every
mathematical claim inside a changed passage.

| id | first Lean root (\Lean line) | verdict (proof) | what changed 5-7 Dec / what differed | what I changed |
|---|---|---|---|---|
| res:A.2.1 | GlobalTheory.LandauPageRegion.main | OK | MV citation widened to SS11.1-11.2, Thm 11.3, Cors 11.8, 11.10, 11.12; marker removed. Checked against MV text: Thm 11.3 = zero-free region per character; Cor 11.8 (Landau) = at most one zero of the product over chi mod q; Cor 11.10 (Page) = across moduli q <= Q; Cor 11.12 = beta_1 <= 1 - c/(q^{1/2} log^2 q). These match (a), (c) and (b). | none |
| res:A.2.3 | none with general weights (unit-coefficient: Formalism.HermitianLattices.Ext.PrimesInProgressions.turan_power_sum_bound) | OK | Ten Lectures: Theorem 2 changed to Theorem 4 (p. 94), with the full title. Two secondary sources quote "[Montgomery, Theorem 4, p. 94]" and display exactly the printed bound 2(N/(8e(M+N)))^N min_j abs(b_1+...+b_j) for 1 = abs(z_1) >= ... >= abs(z_N), M+1 <= nu <= M+N. | none |
| res:A.2.4 | Formalism.HermitianLattices.Ext.PrimitiveCharacterCasts.ZD.zero_density_box | OK | New sentence: Montgomery, Topics, Thm 12.2, gives (Q^2T)^{3(1-s)/(2-s)} log^9 for 1/2 <= s <= 4/5 and (Q^2T)^{2(1-s)/s} log^14 for 4/5 <= s <= 1 (Q >= 1, T >= 2), confirmed by a secondary source. The deduction of (a) is correct: 2(1-s)/s <= 3(1-s)/(2-s) iff 5s >= 4, and Q'^2T >= 2, so (a) holds with B_M = 14. Bombieri Theoreme 14 added for (b): the OCR confirms that Theoreme 14 (p. 41) is the log-free estimate sum_{q<=T} sum_chi N(a,T;chi) << T^{c(1-a)}, with the exceptional zero excluded. Adding that single zero changes C_G only, and taking T' = max(Q,T) gives the (Q^2T)^{c(1-s)} form. | none |
| res:A.2.5 | none lossless (variant: Formalism.HermitianLattices.Ext.PrimesInProgressions.deuring_heilbronn_lossy) | OK | Bombieri "Theorem 14" changed to "Theoreme 16 (deduced from Theoreme 14)"; IK SS18.3 title added. The OCR confirms that Theoreme 16 (p. 41) is the Deuring-Heilbronn repulsion for primitive chi of modulus <= T, abs(t) <= T, proved in two lines from Theoreme 14. Applied with T' = NT, it gives the printed single-modulus form: characters mod N inject into their primitive inducers of conductor <= N, Euler factors do not vanish for Re s >= 1/2, the exceptional zero is simple (Landau-Page), and c_DH <= min(c_2/e, c_3) handles the case (1-beta_1)log(NT) > c_2/e trivially. | none |
| res:A.2.6 | GlobalTheory.LogDerOneProof.logDerOne_holds | OK | MV: Lemmas 12.1 (N=1) and 12.6 (N>1), Theorems 12.5 and 12.10, Theorems 10.13 and 10.17; the "verification pending" sentence was removed. Checked against MV text: Lemma 12.1 / 12.6 are the partial-fraction formulas over abs(gamma - t) <= 1, uniform in -1 <= sigma <= 2. Theorem 12.5 (x >= c > 1, T >= 2) and Theorem 12.10 (error (12.8)) both give R << (log x) min(1, x/(T<x>)) + (x/T) log^2(qxT), which is at most the printed C_D(y log^2(NyT)/T + log y). Theorems 10.13 and 10.17 are the unit-window counts that MV use. | none |
| res:A.2.7 | none classical (archive: GlobalTheory.Lin.primesRel_holds) | REPAIRED | The "from memory" marker was removed from "Gallagher (1970), Theorem 7, for the uniqueness of (chi_1,beta_1) and the relative-error bound". The secondary verification ("see the proof of [Gallagher, Theorem 7]") supports only the relative-error / prime-sum part: Theorem 7 bounds the prime sums over primitive characters with the exceptional main term subtracted. The uniqueness of the exceptional pair is the Landau-Page lemma, not Theorem 7, so that attribution was unsupported. | Gallagher's Theorem 7 is now cited only for the relative-error bound. Uniqueness is now derived from res:A.2.1 (a): take c_1 <= c_LP/2. For M >= 3, log(2M) < 2 log M, so (1 - c_1/log M, 1) lies in Re s > 1 - c_LP/log(M(abs(Im s)+2)), which holds at most one zero counted with multiplicity and summed over chi mod M. |
| res:A.2.9 | GlobalTheory.T.normPrimesImagQuad_short_interval_lower_bound | OK | Fogels 1962-65 and Thorner-Zaman references completed (bibliographic only; the citation pass confirmed them from IMPAN tables of contents and arXiv journal metadata). These are "related results", not used in the proof. | none |
| res:A.2.10 | GlobalTheory.multiplicative_large_sieve | OK | Bombieri 1965, Bombieri-Davenport 1969 (two papers) and Gallagher 1967 completed. For C_LS = 1, "Montgomery-Vaughan 1974" was corrected to "The large sieve, Mathematika 20 (1973)", with "cf." the 1974 JLMS paper on Hilbert's inequality. All of these agree with the standard data. | none |
| res:A.2.12 | UpperTheory.BernoulliSumsFrobeniusOrbits.select | OK | Alon-Spencer, Chapter 4 ("The Second Moment"): marker removed. Correct. | none |

Counts: proofs checked 9; proofs repaired 1 (res:A.2.7); Ledger remarks 0; statements
corrected 0.

## Details

No statement was in scope, so there is no DEVIATION or WRONG verdict and no Lean is pasted.

### res:A.2.7: the repaired passage

Before (7 Dec):
`Gallagher, \emph{Invent.\ Math.}\ 11 (1970), Theorem~7, for the uniqueness of $(\chi_1,\beta_1)$ and the relative-error bound.`

After:
`Gallagher, \emph{Invent.\ Math.}\ 11 (1970), Theorem~7, for the relative-error bound. The uniqueness of $(\chi_1,\beta_1)$ is the Landau--Page part of \cref{res:A.2.1}~(a) once $c_1\le c_{LP}/2$: for $M\ge3$ one has $\log(2M)<2\log M$, so $(1-c_1/\log M,1)$ lies in the region $\re s>1-c_{LP}/\log(M(\abs{\im s}+2))$, which contains at most one zero, counted with multiplicity and summed over $\chi\bmod M$, of the functions $L(s,\chi)$.`

Why it holds: for real s in (1 - c_1/log M, 1), we have 1 - s < c_1/log M <= c_LP/(2 log M) < c_LP/log(2M).
So s lies in the Landau-Page region of res:A.2.1 (a) at Im s = 0. That region contains at most
one zero counted with multiplicity and summed over chi mod M. Hence there is at most one pair
(chi_1, beta_1), and beta_1 is simple.

The statement is unchanged: it asserts the existence of c_1 in (0, 1/8], and
min(1/8, c_LP/2) is admissible. The following lower-bound argument (i)-(iv) holds for any
c_1 in (0, 1/8] and is unaffected.

### Remaining unverified citation markers (unchanged, still marked in the text)

- Gallagher (1970), Theorems 6 and 4, in res:A.2.4.
- Iwaniec-Kowalski, Theorem 18.2, in res:A.2.5. The SS18.3 title is confirmed.

Both still carry their "primary text to verify" markers, so the text is honest about them.

## Build

`python build_section.py sections/P15_S2.tex --name P15_S2_audit4`: 0 undefined control
sequences, 0 multiply defined labels, 0 overfull boxes. There are 41 undefined references,
all to other files; no undefined `res:A.2.*` reference.
