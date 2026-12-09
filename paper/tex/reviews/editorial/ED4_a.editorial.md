# Editorial pass ED4_a, 2 Dec 2026

Files: `P4_S3_b.tex`, `P4_S4.tex`, `P4_S5.tex`. All three were changed and rebuilt (`<key>_ed2`): 0 undefined control sequences, 0 multiply defined labels; every `\cref` target exists in some section file. Line endings kept (P4_S3_b CRLF, the other two LF). Evidence sections "EDITORIAL, 2 DEC 2026" appended to the three `.evidence.md` files.

## APPENDIX A CITATIONS

### P4_S3_b (7 entries, 7 cited)
- `res:A.5.15`: cited in the proof of `res:P4.S3.R13.L1` (continuity of phi_0: (a), replacing `res:A.5.1`, which is local and does not give continuity on the adelic Schwartz--Bruhat space; K_std-finiteness: (b), Folland reference dropped) and in `res:P4.S3.R13.ledger`.
- `res:A.5.14`: cited in the proof of `res:P4.S3.R13.L2` (opening paragraph; Step 2, (a); Step 4, (c), (d)), in `res:P4.S3.R13.L2.ledger` (1) (now "these are (a)--(c), the kernel identity is (d)"; Weil/Mumford data dropped) and in the proof of `res:P4.S3.R13.L3`. The operator S of Step 2 is the entry's operator with Y the anti-diagonal and (mu_Y, F_Y) = (nu_0, F_0); (d) is stated for exactly the pair, frames and characters of R13.L2.
- `res:A.5.16`: cited in the proof of `res:P4.S3.R13` (c) (Cartier and Knapp replaced by (a), (b)), in `res:P4.S3.R13.ledger`, and in one added sentence of the proof of `res:P4.S3.R13.L2` (the Iwasawa hypothesis holds for every majorant frame, the frame lattice being self-dual, Lean `GlobalTheory.WeilAtPlace.isSelfDualC_frameLat` as used in `UpperTheory.Lit.Sw47.fockAniso_le`; kept as a hypothesis, as in `GlobalTheory.Published.SiegelWeilUnitaryConvergent`). The statement of R13.L2 is unchanged.
- `res:A.5.17`: cited in the proof of `res:P4.S3.R13.L3` ((a) for the Hermite expansion, Reed--Simon dropped; (b) for the approximation) and in `res:P4.S3.R13.L3.ledger`. A difference was found and repaired in the proof: the text took an arbitrary level U of phi, while (b) and its Lean (`UpperTheory.Lit.Rallis.T.thetaFun_approx_by_fockVectors_of_cartanInvolutions`: there exists an open U ...) give approximation in some level U. The proof now takes U as in (b) (the later Sobolev bounds hold for any level) and adds the one-line diagonal choice that turns (b) into a single sequence.
- `res:A.5.33`: cited at Fourier completeness in the proof of `res:P4.S3.R14.L7` ((b)) and in the cutoff-vanishing step of the proof of `res:P4.S3.R14`.
- `res:A.4.36`: cited ((c)) in the proof of `res:P4.S3.R14`, with `res:A.5.33`; Tate/Weil references dropped.
- `res:A.7.6`: cited ((d), case GL, in the split chart) in the split bullet of the proof of `res:P4.S3.R13b`. Normalisation checked: the Satake parameter family of R13b at a split place is `GlobalTheory.LFun.IsSatVecGL` with eigenvalue `satEig` = q^{j(n-j)/2} e_j(B), the entry's normalisation; `paramBound_split` goes through `norm_le_of_isSatVecGL` (bound N(w)^{(n-1)/2} for bounded l(rho(y)x), l(x) != 0). At inert places R13b (b) assumes the bound, so the entry is not used there.

### P4_S4 (4 entries, 4 cited)
- `res:A.4.40`: cited in `rem:P4.S4.R03.ledger` (iii): (b) for orthonormal bases (Jacobowitz dropped), (d) for the global k with k L^ = L'^.
- `res:A.5.16`: cited in the proof of `res:P4.S4.R03` (b) and in `rem:P4.S4.R03.ledger` (ii) ((a)--(c); Cartier and Knapp dropped).
- `res:A.5.18`: cited ((a)) in `rem:P4.S4.R03.ledger` (iv) (Howe and MVW dropped); the entry states this very application.
- `res:A.7.6`: cited in `rem:P4.S4.R03.ledger` (v) ((d), case U; Macdonald dropped), in Step 2 of the proof of R03 (c), in the proof of `res:P4.S4.R04` ((c)) and in `rem:P4.S4.R04.ledger` ((a), (c); Satake/Cartier/Macdonald dropped). Values agree: split {N(w)^{(a-1)/2-i}} with Gaussian binomial eigenvalues, inert (q_v^{a-1-2l}) with base change p_triv(w), inert bound N(v)^{a-1} = N(w)^{(a-1)/2}.

### P4_S5 (1 entry, 1 cited)
- `res:A.5.25`: cited in the proof of `res:P4.S5.R02` at the split-place step, replacing `res:A.5.10` (which contains no split Hecke correspondence). The Appendix writer had not decoded the formalization's normalisation; it was decoded here: `GlobalTheory.ChainOnto.HSplitChart.hecke_vac_split_chart` (unpacking `GlobalTheory.Hk3.SplitMatch.match_split`) gives, for inverse cosets on GL_{n'} and direct cosets on GL_n, the coefficient q^{(n-j)(k-j)} [t, k-j]_q (chi_S q^{n/2})^{-k} (chi_T q^{n'/2})^j, which is the entry's second identity with chi_1(varpi) = chi_{T,w}(varpi_w)^{-1}, chi_2(varpi) = chi_{S,w}(varpi_w)^{-1} (the q-exponents agree term by term). The citation states these values; with them the entry yields exactly stepPar_w of (eq:P4S5.stepPar).

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P4_S5 | P6_S4_b (pass 1) | R02: add that the parameter relation is symmetric (downward form) | obsolete | `res:P6.S4.R05.L4` (iv) now states that R02 (a) is upward and proves the downward form itself, with pointers `GlobalTheory.DownInert.unrCorr_inert`, `GlobalTheory.SplitCorr.unrCorr_at` (P6_S4_b.tex lines 395-405). |
| P4_S5 | P6_S4_b (pass 2) | R01 (a) also for the rho-cyclic span of a lattice vacuum | applied | Lean `GlobalTheory.Hk3.howe_on_span` (on the \Lean line) read: it holds under `LocPair`, i.e. (i)-(iv) of R01, for every non-zero lattice vacuum; stated under the standing (i)-(iv), not under (i)-(iii) as the request phrased it. Proof of (a) extended by one sentence (stability of M_s from the proof of (b), then the first form). |
| P4_S5 | P6_S4_b (pass 2) | audit report item 12: reference in R05.L5 should be R01 (a) | not for this file | concerns a report and P6_S4_b. |

P4_S3_b and P4_S4 had no requests.

## CHANGED RESULTS

res:P4.S5.R01 — (a) adds the form for the rho-cyclic span of any non-zero lattice vacuum (Lean `GlobalTheory.Hk3.howe_on_span`).

## LEFT FOR THE CHIEF EDITOR

- `res:A.5.25`: the Appendix entry says the Lean normalisation was not decoded. It is now decoded (see above); the entry could record that the formalization's identity is its second identity with chi_1 = chi_{T,w}^{-1}, chi_2 = chi_{S,w}^{-1} (Appendix A files were not edited here).
- `res:P4.S3.R14.L1` (line "By the Iwasawa decomposition G_std = P_std C_0 ... as in the proof of R13 (c), transported by the chart") and the analogous use in the proof of `res:P4.S3.R14.L2` were not given a direct citation of `res:A.5.16` (they reach it through R13 (c); the R14 Ledger (A) lists the Iwasawa height with a compact set as an open input, left as it is).
- `res:A.7.6` was not cited in R13b (b) (inert), where the bound is a hypothesis; the hypothesis is discharged in `rem:P4.S4.R03.ledger` (v), which now cites the entry.
- `res:P6.S4.R05.L9` (P6_S4_b line 648) may now cite `res:P4.S5.R01` (a) in its cyclic-span form directly, dropping its own unproved remark that the cyclic span is stable.
