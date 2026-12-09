# Referee report: P8_S5_h.tex (Part VIII, Section 5, chunk 8 of 8): unit P8.S5.R26 "Theorem S, off-diagonal"

Files reviewed: `paper/tex/sections/P8_S5_h.tex`, `paper/tex/sections/P8_S5_h.evidence.md` (writer's draft; copies in
`paper/tex/build/scratch_P8_S5_h_referee/`).
Build of the draft: `build_section.py ... --name P8_S5_h_ref`: OK, 10 pages, 0 undefined control sequences,
0 multiply defined labels, 83 undefined references (other sections).

Printed results of the unit (Split REQUIRED, tracing queue `theoremS_rec`): `res:P8.S5.R26.L1` (Gram block = K_0),
`res:P8.S5.R26.L2` (Theorem S at a pair of words, = `theoremS_rec`), `res:P8.S5.R26` (the theorem, = `theoremS_of_conj`),
`rem:P8.S5.R26.constants`, `res:P8.S5.R26.C1` (family form, = `GlobalTheory.CarrierGap.offDiag`, the last Lean root of the
unit), `rem:P8.S5.R26.ledger`. All present, in a valid order, labelled, with origin marks and Lean lines.

## Unit P8.S5.R26: verdict MINOR (statements faithful to the Lean; proofs follow the Lean chain; twelve minor findings)

### (1) Statements

Read (src) and compared clause by clause:

- `TheoremSConclusion.theoremS_of_conj` (68-83): `TheoremSClosedHypotheses -> ∀ Cthr, ∃ C4 CA C, 1≤C4 ∧ Cthr≤CA ∧ 1≤CA ∧ 0≤C ∧ C≤CA ∧
  ∀ C0 CG CDel cT Cb (1≤C0, 0≤CG, 4<CDel, 0<cT, 0<Cb, 1<cT·Cb), ∃ k0, ∀ Cg cb Cw cTf CT C0f (0<cb, 0<cTf), ∃ Cn C'0 Cl0, 0≤Cn ∧
  ∀ C'≥C'0, Cl≥Cl0, ∀ D L T u u', Ties D → u≠u' → 0≤b → SizesAt … → Hyp0 … → Stand … → KTwoHypotheses … → GapHyp → LocTied →
  TFrameAt → RowBig(epsL, ddC) → RowNotScalar(epsL, ddC) → ‖K0‖² ≤ (1+(b^6)⁻¹)(d_u d_u'/D*) ∧ hsSq ≤ (1+b^(-6)) d_u d_u'/D*`.
  The printed theorem has exactly these quantifiers, constants and hypotheses (T1)-(T7). Definitions unfolded and checked:
  `SizesAt` = (Z1)-(Z8) (`placeTie`, `k0 ≤ (gOf D e).k`, `J.SzHyp`, `16 ≤ cExp·Cf`, `Cf log b ≤ (gOf D e).f log k`,
  `2rS+2+f+5 ≤ k`, `PB.SizeNumbers … (1/3) Cn`, Dstar identity, `T_u ≡ T_u' mod gS²`); `gOf` (k = D.R.k, r = rS, g1,g2 = g0,g1,
  f = |InfinitePlace E| = f_E by `Sz.Glob.f`); `Sz.cExp`; `PB.SizeNumbers` (the nine clauses, `1 ≤ 5·c·f·log k` with c = 1/3);
  `Cnt.Hyp0`, `Cnt.Stand`; `KTwoHypotheses` = Hyp0 ∧ `KTwoParameterConditions` (seven clauses, `lamS`, `IsCMUnram`);
  `GapHyp` (r ≥ 1801, 16 r^19 ≤ b_{j+1}-b_j) = (GH) of P6.S6.R43e; `LocTied`; `TFrameAt` with `Tr`, `kaS = ka/gg`, `ka = π/v`,
  `v = rd_E/2`, `gg = g0 g1`; `epsL = exp(-(1/3) k f log k)`; `ddC = duC duC'/DstC`; `PB.Terms.RowBig/RowNotScalar/RowNG/K0`;
  `SizeData₂.hsSq = hsSqD = hsNormSq (Kmat D.s u u')`. All correct. The equivalence "θ-θ̄ ∉ P for some θ ⇔ E/E+ unramified
  at P" printed in (K2) is correct (inertia group of P in the quadratic extension).
- `SpectralTiesReal.theoremS_rec` (147-240), printed as L2 for the instance in which it is used (G0 = G_e = gOf D e, de, de',
  l from the carrier, X, hb, Y, hI from the tie datum): hypotheses (A1)-(A8) match the Lean list; the instance is how
  `theoremS_rec2P`/`theoremS_rec3P` apply it.
- L1 is the equation `h1` of `PackageTie2.packageTieConc` (from `NormTie` = `Pf.normTie` and `IsoNorm` = `Pf.isoNorm`), together
  with `PackageTie.K0_eq_K_of_degSet_eq_zero`. Correct.
- `GlobalTheory.CarrierGap.offDiag` (673-684): `SWXS → RowNGP → RowsFinDim → ∀ 𝒞 sel, LocTied at selected points → RanksRow 3 𝒞 →
  LoopRowS 3 𝒞 sel → Closed 𝒞 (∀ hc, TheoremSSelected Fm 3 (sel Fm hc))`; `TheoremSSelected`, `SSel`, `SSelF`, `OwnEv`, `sC'`,
  `sCl`, `AdmissibleBoundsFromSource.hyp`, `RanksRow`, `RanksF`, `FamilyRanksHypothesis`, `UnderF`, `FamilyMidVolume`,
  `IsOrthoLattice`, `gaG`, `LoopRowS`, `Cnt.Hyp`: the printed corollary is faithful. (SW) of P8.S5.R24 is `SWXS` (checked in
  P8_S5_b.evidence.md).
- Totality: `(b^6)⁻¹` vs `b^(-6:ℝ)` agree for b ≥ 0 and b ≥ 16 by (Z6); see finding 8 for the division by D*.

### (2) Proofs

Read (src) and compared step by step: `theoremS_closedP` (256-319), `theoremS_rec3P` (127-203), `theoremS_rec2P` (41-124),
`theoremS_rec` (147-240), `packageTieConc`, `Pf.normTie`, `Pf.kmat_eq`, `Pf.kmat_iso`, `Pf.isoNorm`, `Pf.dimTie`,
`offDiag`, `theoremS_distinct_of_closed`, `offDiagonalK0_of_rows`, `selOK_of`, `STiesOK`, `SelOK`, `SizesRowS`,
`sizesRowS_of`, `sizesAt_of` (C_f = 256 confirmed), `hTF_of_ranks`, `tFrame_of_ranks`, `hA_of_ranks`, `aSz`, `Sizes3b`.

- Step 0 constants: rec3P takes (C4, CA0) from the carrier and calls rec2P/theoremS_rec/pbApplied with max(Cthr, CA0); k0 =
  max(k0 of pbApplied, k0 of carrier); thresholds = max over NG row and carrier (rec3P) and (CH5), (CH16) (closedP). As printed.
- Steps 1-8 of the theorem match `theoremS_closedP` line by line (concrete tie from FinXC, WuDecayOfGap, level subgroup,
  NeatKu, LocTied, TFrameAt; choices; Formula C; g_i ≥ 3 via kb ≥ 512; absolute convergence; kppOff; idDegenerate; NG row with
  the `hdd` identity; f_E = f by `glob_f_eq`).
- L2 Steps 1-7 match `theoremS_rec` (carrier unpacked, `inst_dOf`, local model, density input, `rowsInput_of` with
  `kv_nonneg`/`kv_identity_bound`, `energyLink_bCF`, `pbApplied`, `packageTieConc`).
- L1 matches `normTie` (K0 = K via `K_eq_parts`, `hsEmb` continuity, `kmat_eq`, `hsNormSq_of_semi`) and `isoNorm`/`kmat_iso`.
- Corollary matches `offDiag` and `offDiagonalK0_of_rows` (constants C0 = 3, CG = C_Γ, CΔ = 5, cT = 1/2, Cb = 3;
  (Cg, cb, Cw, cT', CT, C0') = (C_YL+1, 1/4, 3, 1/2, C_Tu, 3); c_exp = 1/16; last-tier largeness max(C'0, Cl0, 29)).
  Computations redone: 29·32·16 ≥ 1801; C_l m^6 L ≤ m^7 L ≤ m^5 f L ≤ C' m^5 f L ≤ k ≤ k log k; T_w = 2 impossible as
  2 mod g_S² ≠ 1; root of unity: |β|_w ≤ 2/T_u < 1 at all infinite places forces β = 0.
- Pointers of kind (c): all 30 checked with sig/src; each states what the sentence says and is routine (largest: `normTie`,
  21 lines; `gap_hypothesis_of_hypotheses`, 35 lines of arithmetic written out in the text; `level_subgroup_properties`, see
  finding 6). No real argument hidden behind a pointer.

### (3) Completeness and Ledger

All four items of the Ledger are justified: (1) neatness (`NeatKu_holds`, already item (1) of rem:P8.S2.R04.ledger);
(2) `tFrame_of_ranks` → `level_frame_of_sizes` (a real estimate: T_w ≥ (rd_E g_S/2π)^{2 r_S} does not follow from
T_w ≥ b^{m/2} and g_i ≤ b^{C_g} alone, it needs the rank formulas); (3) `sizesAt_of` with `hRw_of_ranks` and `thrRow_holds`
(column counts, mass ratios, thresholds); (4) `sizes3b_of_ranks` (dominated subtree 23). None is a routine verification.
The main line of every printed proof is on the page.

### (4) Rules and density

Density adequate (an assembly unit: the two real lemmas L1, L2 are written out; the bookkeeping is delegated).
No forbidden phrases; British spelling; no em dashes; no footnotes.

### (5) Build: OK (see top).

## Findings (all minor) and exact fixes

1. **L1 Lean line.** The first root `PackageTie2.packageTieConc` states the transfer of the bound (`ParametersTermRelations`),
   not the equality of L1, which is `Pf.normTie` + `Pf.isoNorm` (+ `K0_eq_K_of_degSet_eq_zero`). Fix: put `Pf.normTie`,
   `Pf.isoNorm`, `PackageTie.K0_eq_K_of_degSet_eq_zero` first, `packageTieConc` after them.
2. **L2 statement, auxiliary data.** "auxiliary data as in P8.S5.R06.L7" reads as if the conclusions of L7 (i0 = i0',
   representatives, pinned ν_q, non-degenerate X_0) were assumed; in `theoremS_rec` the data are arbitrary. Fix: "auxiliary
   data of the kinds listed in L7 (no property of them is assumed beyond (A1)-(A8))".
3. **W7, L2 Step 6.** The Lean identifiers RowBig, RowNotScalar, RowNG appear in the running text. Fix: "the row bounds (R1),
   (R2) of P8.S3.R01 with (η1, d) and (R4) with (η2, d)".
4. **L2 Step 7.** "(By (Z6) or (A7), b ≥ 16 …)": (Z6) is not a hypothesis of L2. Fix: "(By (A7), …)".
5. **Incomplete input lists.** L2 Step 4: (CH3) also uses (Z8) and the row-lattice representatives of the completion; theorem
   Step 7: (CH15) is applicable by (T4), (Z5), (Z8), the concrete tie, Step 3 and the choices of Step 2 (i0 = i0',
   representatives, pinned ν_q, row labelling); (CH18) also needs the non-degenerate Gram matrix of X_0 (Step 2), as
   P8.S5.R06.L5 requires. Fix: complete the lists.
6. **Theorem Step 1, level subgroup.** "because K_2 is open and contained in the compact stabiliser of the lattice" justifies
   only 0 < μ_f(K_2) < ∞; K(g) ⊆ K_2 and χ_2 = 1 on K(g) come from the congruences of the reference frame modulo g (the
   flag-level character is ψ of an integral argument there), `levelSubgroupNormalized_of_compact`. The modulus is the modulus g
   of the setting. Fix: say both methods.
7. **Theorem Step 0, (SH9).** SH is introduced through P8.S4.R07.L3 (d) (unnumbered clauses); the label (SH9) is that of (M3)
   before P8.S5.R07. Fix: "the clause (SH9) of (M3) before P8.S5.R07".
8. **Division by D* (C.1.6).** The conclusion divides by D*; the formalization's quotient has y/0 := 0, and the text does not
   say that the case D* = 0 is excluded. Under (T2) it is: D* = D*(G_e(…)) by (Z7), and under (SH1), (SH5), (SH8) every
   factor of D*(G) in (M2) before P8.S5.R07 is positive (ϖ_k > 0 and L_M > 0, v ≥ 1 give ϖ_{n∘} > 0; ri(g_i) > 0 as
   g_i ≥ 2; fd_w ≥ Vd(λ_w)/(2 sf(n∘)) > 0 as λ_w is strictly decreasing by validity). Fix: add one sentence after the
   statement.
9. **Corollary, (T5).** The clause C_l log rd_E ≤ L_x of K2 is not accounted for (Lean: from log rd_E ≤ L_x/C_l and C_l > 0).
   Fix: add it.
10. **Corollary, (d).** The closed property supplied by `hA_of_ranks` also contains 1 ≤ A, used by the counting hypothesis
    (`count_hypotheses_of_sizes`). Fix: add it.
11. **Notation (W6, C.1).** The fixed letter a (a = xb) is reused: "a ≠ c" in (K2), the function a and the bound "≤ a" in
    the corollary; e is used for Euler's number ("e^{3/4}·3e") while e is the place bijection; ς denotes the normalising scalar
    in L1 and the place bijection of S in L2; "standing hypotheses" is used both for the hypotheses on (P, L) and for those on
    the pair (u, u') in the corollary proof. Fix: c ≠ c' in (K2); a_F and A = a_F(c_out) as in P8.S5.R18; 3·exp(7/4);
    ς_S for the place bijection; "standing hypotheses on the pair" where the pair is meant.
12. **Ambiguities.** In the corollary, "u(w,τ) is the first component of the Harish-Chandra parameter" should be "the
    u-component (u_1(w,τ), …, u_k(w,τ))"; in (A3) and in the proofs, Σ∞(F) is for the totally real field F_X of the Hida
    setting X (Lean `X.B.I.F`), not the F = E+ of the Data paragraph. Fix: say so.

Nothing could not be repaired; no blocker or major finding.
