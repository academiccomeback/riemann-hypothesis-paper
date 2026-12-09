# Evidence for P8_S5_h (unit P8.S5.R26, Theorem S off-diagonal)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_h.tex`.
Printed results: `res:P8.S5.R26.L1` (Gram block of the point = K_0), `res:P8.S5.R26.L2` (Theorem S at a pair of
words, from the carrier; the tracing-queue declaration `theoremS_rec`), `res:P8.S5.R26` (the theorem),
`rem:P8.S5.R26.constants`, `res:P8.S5.R26.C1` (family form, Lean root `GlobalTheory.CarrierGap.offDiag`),
`rem:P8.S5.R26.ledger`.

## Split (Split REQUIRED, tracing queue `theoremS_rec`)
The Lean proof is the chain `theoremS_of_conj` -> `theoremS_closedP` -> `theoremS_rec3P` -> `theoremS_rec2P` ->
`SpectralTiesReal.theoremS_rec` -> `TheoremS.pbApplied` (= P8.S5.R07 (b)) and `PackageTie2.packageTieConc`.
Real lemmas chosen: L1 = `packageTieConc` + `normTie` + `isoNorm` (HS norm of the point's Gram block equals
||K_0||); L2 = `theoremS_rec` (verification of every hypothesis of the main row from the carrier and the closed
hypotheses (1)-(3), (15)-(19)). The outer levels `theoremS_rec2P` (non-generic row, dd identity),
`theoremS_rec3P` (carrier, constants) and `theoremS_closedP` (concrete tie, choices, Formula C, absolute
convergence, degenerate part, remaining closed hypotheses) are the proof of the theorem (Steps 0-8).
L2 is stated for the instance used: `theoremS_rec` is stated for a general global size datum (G0, de, de', l) and a
separately given Hida setting X, bridge hb, full datum Y, iso hI; we state it for an archimedean tie datum
(`STies`, which contains X, hb, Y and hI) and the carrier's G_e = gOf D e, de_u, de_u', l(u,u'), which is how
`theoremS_rec2P`/`theoremS_rec3P` apply it.

## Lean declarations read
PROOF-READ (body read, text follows it):
- `Formalism.L2.SG.TheoremSConclusion.theoremS_of_conj`, `...TheoremSClosedHypotheses` (def, 19 conjuncts)
- `Formalism.L2.SG.PoincareAmplitudeLowerBounds.theoremS_closedP`, `...theoremS_rec3P`, `...theoremS_rec2P`
- `Formalism.L2.SG.SpectralTiesReal.theoremS_rec`
- `Formalism.L2.SG.PackageTie2.packageTieConc`, `...ParametersTermRelations`, `...NormTie`, `...IsoNorm` (defs)
- `Formalism.L2.SG.Pf.normTie`, `Formalism.L2.SG.Pf.isoNorm`, `Formalism.L2.SG.Pf.kmat_iso`, `Formalism.L2.SG.Pf.dimTie`
- `Formalism.L2.SG.Pf.kmat_eq` (first 27 lines read: identification of the setting's Gram block with K)
- `Formalism.L2.SG.PackageTie.K0_eq_K_of_degSet_eq_zero`
- `Formalism.L2.SG.SpectralTiesReal.STies` (structure), `STies.concTie`, `STies.duC_eq`, `STies.dstC_eq`
- `Formalism.L2.SG.RowsConc.ConcTie`, `duC`, `DstC`, `ddC`, `epsL`, `TFrameAt`, `KppOffC`, `AbsConvTied`, `absConvTied_of_full`
- `Formalism.L2.SG.RowsOther.kppOff_of_termZero`, `Formalism.L2.SG.RowsOther.KppTermZero`
- `Formalism.L2.SG.Pf.SatGram.idDegenerate_tO`
- `Formalism.L2.SG.Pf.fundExistsC_holds`
- `Formalism.L2.SG.Closed.level_subgroup_properties`, `Formalism.L2.SG.Pf.levelSubgroupNormalized_of_compact`
- `Formalism.MainNotions.VanishingOnXAndXPlus.primeHyp_of_stand`, `Formalism.MainNotions.rootOfUnity_eq_one_of_modT`
- `Formalism.L2.SG.PoincareAmplitudeLowerBounds.cardC_holds`, `...CardC`
- `Formalism.L2.SG.DataInst.inst_dOf`, `Formalism.L2.SG.DataInst.unram_host`, `Formalism.MainNotions.LocalModelPeriodLattices.unramE`
- `Formalism.L2.SG.DataInst.rowsInput_of`, `Formalism.L2.SG.SpectralTiesReal.kv_nonneg`, `...kv_identity_bound`, `...KVIdentity`
- `Formalism.L2.SG.MassDataConc.energyLink_bCF`
- `Formalism.L2.SG.PoincareAmplitudeLowerBounds.SizesAt`, `Formalism.L2.SG.SpectralTiesReal.gOf`, `Formalism.FourierDecayAlt.Sz.cExp`
- `Formalism.MainNotions.S.Cnt.Hyp0`, `...Cnt.Stand`, `Formalism.MainNotions.VanishingOnXAndXPlus.Hyp0`/`Stand` (abbrevs)
- `Formalism.MainNotions.NonGenericAndKTwoTheorems.KTwoHypotheses`, `...KTwoParameterConditions`, `Formalism.HermitianLatticesTheory.IsCMUnram`
- `Formalism.MainNotions.S.lamS` (RelevantZeroGramTerms.lean:165), `Formalism.L2.SG.ConcreteSettingExists.GapHyp`
- `Formalism.L2.SG.Pf.LocCP.LocTied`, `Formalism.MainNotions.S.Bridge.kaS`, `Formalism.BasicNotions.Host.ka`, `Host.v`, `Formalism.MainNotions.S.gg`, `Formalism.MainNotions.S.Tr`, `Formalism.MainNotions.S.Lat.gS`
- `Formalism.BasicNotions.SizeData2.hsSq`, `Formalism.MainNotions.S.hsSqD`, `Formalism.MainNotions.S.KD`, `Formalism.MainNotions.S.Kmat` (defs)
- `Formalism.L2.SG.CntLocal.Formula` (def; contains 0 < c)
- Family form: `GlobalTheory.CarrierGap.offDiag`, `Formalism.L2.SG.ThmSOwn.TheoremSSelected`, `SSel`, `SSelF`,
  `Formalism.MainNotions.S.OwnEv`, `sC'`, `sCl`, `Formalism.MainNotions.AdmissibleBoundsFromSource.hyp`,
  `Formalism.MainNotions.LocalBesselAndTopKernel.hyp`, `Formalism.L2.SG.Pf.SzHypFam.RanksRow`, `Formalism.MainNotions.PX.RanksF`,
  `...FamilyRanksHypothesis`, `...UnderF`, `...FamilyMidVolume`, `Formalism.MainNotions.S.gaG`, `...idxRows`,
  `Formalism.L2.SG.ThmSOwn.LoopRowS`, `Formalism.L2.SG.ThmSOwn.theoremS_distinct_of_closed`, `...TheoremSDistinctWords`,
  `...TheoremSAtData`, `...offDiagonalK0_of_rows`, `...selOK_of`, `...SelOK`, `...STiesOK`, `...SizesRowS`,
  `Formalism.L2.SG.Pf.SzHypOf.sizesRowS_of`, `Formalism.L2.SG.Pf.SzHypFam.hTF_of_ranks`, `...tFrame_of_ranks` (top),
  `...hRw_of_ranks` (top), `...hA_of_ranks`, `...aSz`, `Formalism.MainNotions.Sizes3b`, `Formalism.MainNotions.PX.TFrame`,
  `Formalism.MainNotions.Stand_of`, `Formalism.MainNotions.NonGenericAndKTwoTheorems.Hyp_of`, `Formalism.MainNotions.klogk_of`,
  `Formalism.L2.SG.ThmSOwn.gap_hypothesis_of_hypotheses`, `Formalism.MainNotions.count_hypotheses_of_sizes`,
  `Formalism.L2.SG.ThmSOwn.absConvTied_holds`, `Formalism.L2.SG.Pf.ThresholdLevels.thrRow_holds` (top),
  `Formalism.L2.SG.Pf.SzHypOf.sizesAt_of` (top level; sub-lemmas statement-read only)
STATEMENT-READ:
- `Formalism.L2.SG.TheoremS.pbApplied` (owned by P8.S5.R07; used through its printed statement (b))
- `Formalism.L2.S.LocIso` (structure), `Formalism.MainNotions.S.LocalSplitGroups.PlF`
- `Formalism.L2.SG.Closed.NeatKu_holds`, `Formalism.L2.SG.PoincareInHH.Cut.neatKu_of_gamUnipKu`, `...gamUnipKu_holds`, `...latOfLattice_holds`, `Formalism.L2.SG.Closed.AutKCompact_holds`
- `Formalism.L2.SG.Pf.fundExists_of_lat`, `Formalism.L2.SG.Full.FundExistsC`, `Formalism.L2.SG.TermOp.AbsConvT`,
  `Formalism.FourierDecayAlt.PB.Terms.AbsConv`, `...IdDegenerate`, `Formalism.L2.SG.Pf.WuDecayOfGap`, `...FinXC`
- `Formalism.L2.SG.ThmSOwn.sTiesOK_of`, `Formalism.MainNotions.S.two_le_scb`, `Formalism.MainNotions.S.Cnt.Hyp` (first 12 lines),
  `Formalism.L2.SG.Pf.SzHypFam.sizes3b_of_ranks` (first 14 lines), `Formalism.MainNotions.BridgeLemma.level_frame_of_sizes`
- `GlobalTheory.CarrierGap.theoremS_leaves_of_carrierG` (root of P8.S5.R06), `CompanionTheory.Lime.BM.wuDecayOfGap_holds'`,
  `CompanionTheory.Lime.BM.uniqGap_holds`
Census entry read: `audit_C10#C10-R36` (consistent with the Lean; it calls the proofs wiring proofs).

## STATEMENT PASS (Ready C)
- `TheoremSClosedHypotheses` = conjunction of 19 statements, matched in order with items (1)-(19) of P8.S5.R06
  (LocalModelAt, LocTied->DensInputAt, RowsInputP, RowNGP, KppOffC, CarrierP, KernelExponentAgreement, FoldOKC,
  OOIntAllC, AbsConvC, FinXC, WuDecayOfGap, ChoicesC, FormulaC, RowsSumC, RowFormAllP, MassDataHypAll, LinkAll,
  SplitAll) -> printed as "(CH1) to (CH19)". It is a hypothesis of the theorem in Lean (`h`), so the printed theorem
  assumes them; they are discharged by P8.S5.R06 (as in `offDiag`).
- `D7` -> point (P3.S4.R02); `SizeData₂` -> size data (P3.S4.R03); `STies` -> archimedean tie datum (P8.S4.R07.L3(a));
  `Formalism.BasicNotions.Ties D` -> P tied (P3.S4.R08a); `0 ≤ L.sc.b` -> b ≥ 0.
- `SizesAt CA C0 CG CDel cT Cb Cn k0` -> (SZ): exists e, τ, Cp, Th(=Θ), Cf with (Z1) placeTie (= (H4) of P8.S4.R07),
  (Z2) k0 ≤ (gOf D e).k = k, (Z3) `J.SzHyp` = SH of P8.S4.R07.L3(d) for (G_e, de_u, de_u', T_u, T_u', d_u, d_u', l),
  (Z4) 16 ≤ cExp·Cf, Cf log b ≤ f(G_e) log k with f(G_e) = |InfinitePlace E| =: f_E, cExp = ½min((CΔ−4)/2,(cT·Cb−1)/4),
  (Z5) 2r_S+2+f+5 ≤ k, (Z6) `PB.SizeNumbers` (k, r_S, f_E, b, g0, g1, 1/3, Cn) = SN of (M8),
  (Z7) Dstar of the size configuration = D*, (Z8) T_u ≡ T_u' mod gS², gS = g0·g1.
- `Hyp0` = StandingHypotheses ∧ StandingNumericalData ∧ 1 ≤ C0 -> Hyp_0 of P8.S4.R07.L3(d).
- `Stand` -> standing hypotheses of P8.S5.R06.L3 (r_S ≥ 1; T_u, T_u' primes ≥ 3 split completely; g0 ≠ g1 primes split
  completely; gcd(gS, T_u T_u') = 1; T_u ≡ T_u' mod gS).
- `KTwoHypotheses` = Hyp0 (same constants) ∧ `KTwoParameterConditions Cl Cg CT` -> (T3) ∧ (K2); (K2) unfolded clause
  by clause: Cl m^6 L ≤ k log k; (kb)^8 ≤ g_i ≤ b^Cg; Cl k m^3 < |λ_a(τ) − λ_c(τ)| (a ≠ c in Fin r; `lamS` =
  (v_1..v_{k−1}, −b_1..−b_m)); Cl log rd_E ≤ L; log f ≤ r_S²; T_w ≤ b^{CT m} and gcd(T_w, g0g1) = 1; `IsCMUnram E`
  (totally complex; star = complex conjugation under every embedding; every maximal ideal P has θ with θ − θ̄ ∉ P).
  L = `large₂.sc.L` is read as L_x (as in P8.S4.R07.L3(d)).
- `GapHyp` -> (GH) of P6.S6.R43e (r ≥ 1801; 16 r^19 ≤ b_{j+1} − b_j).
- `LocTied` -> locally tied ((N1) before P8.S5.R03): LocIso at every finite place of F.
- `TFrameAt` -> (TF): `Tr D w` = T_w, `kaS` = ka/gg, ka = π/v, v = rd_E/2, gg = g0 g1, so 1 ≤ T_w (2π/(rd_E gS))^{2 r_S}.
- `RowBig`, `RowNotScalar` -> (R1), (R2) of P8.S3.R01 for the system `T.Y.tO u u'` = orbital system X_{u,u'};
  `epsL D` = exp(−(1/3) k f log k); `ddC` = dim C_u(X) dim C_u'(X)/D*(X) (dimensions of the setting, not of the point).
- `(T.Y.tO u u').K0` -> K_0 of X_{u,u'}; `L.hsSq u u'` = `hsSqD` = ||KD||²_HS with KD = Kmat D.s = (c_u c_u')^{−1/2} P_u* P_u'
  -> ||K(u,u')||²_HS of the point (P3.S4.R19).
- `L.sc.b ^ (−(6:ℝ))` (rpow) vs `(L.sc.b^6)⁻¹`: equal for b ≥ 0 (packageTieConc); b ≥ 16 by (Z6), printed as b^{−6}.
- Constants C₄, C: existential, not used in hypotheses or conclusion (printed, with a remark).
- Family form: `TheoremSSelected Fm 3 s` = OwnEv (∃ x0 ∀ x ≥ x0 ∀ i) of [hyp(3, sC', sCl, CYL+1, 1/4, 3, 1/2, CTu) →
  ∀ x > x1, x ≥ s.1, ∀ u ≠ u': ||K0||² ≤ (1+b^-6) d_u d_u'/D*]; sC' = C_kLow, sCl = min(C_fL, C_w, C_Δ, C_Count, C_h0r, C_gap)
  (parameter record P3.S4.R04a); `RanksRow 3` = closed: eventually hyp → `FamilyMidVolume` (exact rank formulas, with
  gaG = ∏_{typed v} ∏_{i=1}^k (Nv^i − 1) and idxRows as in P8.S4.R07.L3(d)); `LoopRowS 3 𝒞 sel` = for every aF,
  closed: eventually, Cnt.Hyp(...) ∧ ConcTie ∧ AbsConv → RowBig ∧ RowNotScalar.

## Disagreements between sketch and Lean
- The sketch omits that the Lean statement is conditional on `TheoremSClosedHypotheses` (19 closed hypotheses),
  on `Ties D` and on `0 ≤ b`; the printed statement includes them (Lean followed).
- The sketch writes the loop-row hypotheses with d_u d_u'/D*; Lean uses `ddC` (setting dimensions). Printed as Lean;
  equality with d_u d_u'/D* is derived in the proof (concrete tie + (Z7)).
- The sketch's "KTwoHypotheses" contains Hyp0 again; printed as (T3) ∧ (K2) (equivalent).
- `SizesAt` uses f(G_e) = |Σ∞(E)| in (Z4), (Z6) and D.R.f in (Z5); printed with f_E and f; f_E = f is derived
  from the carrier compatibility (as `theoremS_rec2P`/`glob_f_eq` do).
- No disagreement on the conclusion.

## Results used that are not in the unit's deps
P3.S4.R01, P3.S4.R02, P3.S4.R03, P3.S4.R04a, P3.S4.R08a, P3.S4.R10, P3.S4.R11, P3.S4.R19, P6.S6.R43b, P6.S6.R43d,
P6.S6.R43e (and (GH) defined before it), P6.S6.R43f, P8.S3.R01.D1, P8.S3.R14, P8.S4.R07 (with P8.S4.R07.L1, L3 and
rem:P8.S4.R07.L3.energy), P8.S5.R03 (with notation (N1), (N6), (N7), (N8)), P8.S5.R06 (with L3, L4, L5, L7, L8, L10, L11),
rem:P8.S2.R04.ledger. All precede P8.S5.R26 in file order. P8.S6.R12 is mentioned only as the consumer (not used).
Deps not used directly: P5.S2.R11 and A.8.5 (enter only inside the closed hypotheses / P8.S5.R06 machinery);
P8.S2.R06 enters only through the split inputs (CH19); P8.S5.R24 is cited only for (SW) in the corollary.
Route notes: the root-of-unity clause of the prime hypothesis follows the Lean route (archimedean bound
|β|_w ≤ 2/T_u < 1 forces β = 0), not the cyclotomic-unit route.

## DELEGATED TO THE FORMALIZATION (30 pointers of kind (c) in the text)
1. `Formalism.L2.SG.PackageTie.K0_eq_K_of_degSet_eq_zero` — PROOF-READ — summing a summable family over a partition.
2. `Formalism.L2.SG.Pf.dimTie` — PROOF-READ — dimension of a tensor product of the local spaces.
3. `Formalism.L2.SG.Pf.kmat_eq` — PROOF-READ (main part) — identification of the setting's Gram block with K via T ↦ T♯.
4. `Formalism.L2.SG.Pf.normTie` — PROOF-READ — HS norm under the HS embedding and the isometric transport.
5. `Formalism.L2.SG.Pf.kmat_iso` — PROOF-READ — Gram block transported by an isomorphism of Gram data (adjoints).
6. `Formalism.L2.SG.Pf.isoNorm` — PROOF-READ — HS norm invariant under unitary conjugation.
7. `Formalism.L2.SG.DataInst.unram_host` — PROOF-READ (one line to the host's cmUnram) — tower formula of differents.
8. `Formalism.L2.SG.DataInst.inst_dOf` — PROOF-READ — all clauses hold by rfl / definition of the tower datum.
9. `Formalism.L2.SG.SpectralTiesReal.kv_identity_bound` — PROOF-READ — series bounded by a bound of partial sums.
10. `Formalism.L2.SG.SpectralTiesReal.kv_nonneg` — PROOF-READ — sign of a product of positive numbers.
11. `Formalism.L2.SG.DataInst.rowsInput_of` — PROOF-READ — bundling of (R1)-(R6).
12. `Formalism.L2.SG.MassDataConc.energyLink_bCF` — PROOF-READ — clauses true by the definition of the mass datum.
13. `Formalism.L2.SG.Closed.level_subgroup_properties` — PROOF-READ (with levelSubgroupNormalized_of_compact) — open subgroup of a compact group.
14. `Formalism.L2.SG.SpectralTiesReal.STies.duC_eq` — PROOF-READ — dimension of column spaces from the Gram-data iso.
15. `Formalism.L2.SG.SpectralTiesReal.STies.dstC_eq` — PROOF-READ — field of the automorphic tie.
16. `Formalism.L2.SG.SpectralTiesReal.STies.concTie` — PROOF-READ — bundling of the concrete tie.
17. `Formalism.L2.SG.RowsConc.absConvTied_of_full` — PROOF-READ — composition of (CH8)-(CH10).
18. `Formalism.L2.SG.RowsOther.kppOff_of_termZero` — PROOF-READ — a sum of zeros is zero.
19. `Formalism.L2.SG.Pf.SatGram.idDegenerate_tO` — PROOF-READ — G = 0 on identity terms (content in P8.S2.R05(b)).
20. `Formalism.MainNotions.VanishingOnXAndXPlus.primeHyp_of_stand` — PROOF-READ — repackaging plus the root-of-unity fact.
21. `Formalism.MainNotions.rootOfUnity_eq_one_of_modT` — PROOF-READ — archimedean size argument written in the text.
22. `Formalism.L2.SG.PoincareAmplitudeLowerBounds.cardC_holds` — PROOF-READ — cardinality through a bijection.
23. `Formalism.L2.SG.ThmSOwn.gap_hypothesis_of_hypotheses` — PROOF-READ — arithmetic of the standing inequalities (written in text).
24. `Formalism.L2.SG.ThmSOwn.selOK_of` — PROOF-READ — closure bookkeeping (closed_with) of the listed inputs.
25. `Formalism.L2.SG.ThmSOwn.offDiagonalK0_of_rows` — PROOF-READ — instantiation of constants and closure bookkeeping.
26. `Formalism.MainNotions.S.two_le_scb` — STATEMENT-READ (5 lines) — b = e^{L_x} ≥ 2 for size data.
27. `Formalism.MainNotions.Stand_of` — PROOF-READ — clauses of the numerical data (written in text).
28. `Formalism.MainNotions.NonGenericAndKTwoTheorems.Hyp_of` — PROOF-READ (with klogk_of) — inequality chain written in text.
29. `Formalism.L2.SG.ThmSOwn.absConvTied_holds` — PROOF-READ — same composition as 17.
30. `Formalism.MainNotions.count_hypotheses_of_sizes` — PROOF-READ — tuple of clauses already available.

## Ledger entries (rem:P8.S5.R26.ledger)
1. Neatness of the levels K''_w (concrete tie) — entry `Formalism.L2.SG.Closed.NeatKu_holds`
   (via `Formalism.L2.SG.PoincareInHH.Cut.neatKu_of_gamUnipKu`); same as item (1) of rem:P8.S2.R04.ledger.
2. Frame condition (TF) from the exact rank formulas (family form) — entry `Formalism.L2.SG.Pf.SzHypFam.tFrame_of_ranks`
   (via `Formalism.MainNotions.BridgeLemma.level_frame_of_sizes`).
3. Size conditions (Z1)-(Z8) at the selected points (family form) — entries `Formalism.L2.SG.Pf.SzHypOf.sizesRowS_of`,
   `...sizesAt_of`, `Formalism.L2.SG.Pf.SzHypFam.hRw_of_ranks`, `Formalism.L2.SG.Pf.ThresholdLevels.thrRow_holds`.
4. Ratio bounds (T_u/T_u' ≤ a, Vandermonde ratios) from the rank formulas (family form) — entry
   `Formalism.L2.SG.Pf.SzHypFam.sizes3b_of_ranks`.
The pointwise theorem (res:P8.S5.R26) depends only on ledger item 1 beyond earlier units; the corollary also on 2-4.

## Build
`build_section.py ... --name P8_S5_h`: OK, pages = 10, undefined control sequences = 0, multiply defined labels = 0,
overfull boxes > 10pt = 0; 83 undefined references (other sections, expected).

## REVIEW RESPONSES (referee, 2026-11-23; report: paper/tex/reviews/P8_S5_h.review.md)
All twelve findings were minor; all fixed in place. Statements and proofs changed were re-checked against the Lean
(`theoremS_of_conj`, `theoremS_closedP`, `theoremS_rec3P`, `theoremS_rec2P`, `theoremS_rec`, `packageTieConc`, `normTie`,
`isoNorm`, `offDiag`, `offDiagonalK0_of_rows`, `levelSubgroupNormalized_of_compact`, `Hyp_of`, `count_hypotheses_of_sizes`,
`hA_of_ranks`, `aSz`; all PROOF-READ by the referee).
1. L1 Lean line: reordered; first roots now `Pf.normTie`, `Pf.isoNorm`, `PackageTie.K0_eq_K_of_degSet_eq_zero`, then
   `packageTieConc`, `kmat_eq`, `kmat_iso`.
2. L2 statement: auxiliary data now "of the kinds listed in L7 (no property of them is assumed beyond (A1) to (A8))", as in
   `theoremS_rec` (arbitrary data).
3. L2 Step 6: Lean names RowBig/RowNotScalar/RowNG replaced by "(R1), (R2) of P8.S3.R01 with (η1, d) and (R4) with (η2, d)".
4. L2 Step 7: "(By (Z6) or (A7) …)" corrected to "(By (A7) …)".
5. Input lists completed: L2 Step 4 ((CH3) also uses (Z8) and the row-lattice representatives of the completion,
   `Y.rowsOK`); theorem Step 7 ((CH15): (T4), (Z5), (Z8), concrete tie, Step 3, choices; (CH16): (T1), (T3), (T4), (Z5),
   (Z8), concrete tie, Step 3, choices; (CH18): also the non-degenerate Gram matrix of X_0), as in `theoremS_closedP`.
6. Theorem Step 1: the level-subgroup sentence now names both methods: K(g) ⊆ K_2 and χ_2 = 1 on K(g) by the congruences of
   the reference frame modulo the modulus g of X (`flagLevelCharacter_eq_psi_divN`, `psi_Z`), and 0 < μ_f(K_2) < ∞ from the
   open K(g) ⊆ K_2 ⊆ compact stabiliser (`AutKCompact_holds`). Pointer unchanged (routine: PROOF-READ).
7. Theorem Step 0: "(SH9)" now cited as the clause (SH9) of (M3) before P8.S5.R07.
8. Division by D*: rem:P8.S5.R26.constants now says that under (T2) D* > 0 (so no y/0 convention is needed), with the
   computation: by (Z7) D* = D*(G_e(…)), and under (SH1), (SH5), (SH8) every factor of D*(G) in (M2) before P8.S5.R07 is
   positive (ϖ_{n∘} > 0 from ϖ_k > 0, v ≥ 1, L_M > 0; ri(g_i) > 0 as g_i ≥ (kb)^8 ≥ 2; fd_w ≥ Vd(λ_w)/(2 sf(n∘)) > 0 as
   λ_w is strictly decreasing under validity). Evidence: INFERRED from the printed definitions (M2), (M3) of P8_S5_d.tex
   (checked against `J.SzHyp`, `SizeData.Dstar` by the P8_S5_d referee); not a separate Lean declaration.
9. Corollary (T5): the clause C_l log rd_E ≤ L_x added (from log rd_E ≤ L_x/C_l, C_l > 0; `Hyp_of`, line 255).
10. Corollary (d): now contains A ≥ 1 (`hA_of_ranks`: `one_le_aSz`), used by `count_hypotheses_of_sizes` (`logf_of`).
11. Notation: (K2) indices c ≠ c' (not a ≠ c); involution y ↦ ȳ; corollary function a_F and value A = a_F(c_out) as in
    P8.S5.R18, A = 3·exp(7/4) (= e^{3/4}·3e of `aSz 3`, no clash with the bijection e); place bijection of S written ς_S
    (ς stays the normalising scalar of L1); "standing hypotheses on the pair (u,u')" vs "on (P, L)" separated in (T4), the
    corollary proof and Ledger item (3).
12. Ambiguities: u(w,τ) = (u_1(w,τ),…,u_k(w,τ)), the u-component of the HC parameter (`uS` = `(hcW u τ).u`); Σ∞(F) in (A3),
    L2 Step 5 and theorem Step 7 is now Σ∞(F_X) for the totally real field F_X of X (Lean `X.B.I.F`).
Build after repair: `build_section.py … --name P8_S5_h`: OK, 11 pages, 0 undefined control sequences, 0 multiply defined
labels, 0 overfull boxes > 10pt; 91 undefined references (other sections; the new ones are the added cross-references to
(M2), (M3) before P8.S5.R07, P3.S4.R01 and P8.S5.R06.L3).

## CLOSURE (closing editor, job P8_S5_h+1, 2026-11-30)

Ledger remark `rem:P8.S5.R26.ledger` had 4 items. One is resolved (kind 1); three remain open and the remark
was rewritten (now items (1) to (3); old items (2), (3), (4) became (1), (2), (3)); the references in the proof
of `res:P8.S5.R26.C1` were renumbered. No printed statement was changed; no result was added.
The sentence "Recorded in Appendix D" was removed.

### Old item (1): neatness of the levels K''_w — kind (1), WRITTEN ELSEWHERE
- Now `res:P14.S2.R23.L5` (P14_S2_g, "Trivial stabilisers in the column level"): for a Hida setting satisfying (K),
  h in H(u)_f, gamma in Gamma(u), h^{-1} gamma_f h in K_u imply gamma = 1. Printed statement read; it is exactly
  the neatness used (Lean `NeatKu X u hK` = `ColsDim.StabTriv (iotaF X u) (Ku X u hK)`).
- Hypothesis (K) of that lemma = `X.LevelSubgroupCharacter`; in the concrete tie it is the component `T.Y.hK` of
  the completion (read in `STies.concTie`, PROOF-READ: `hN : ∀ u, NeatKu T.X u T.Y.hK`), i.e. clause (1) of
  `res:P14.S4.D01b`, part of the completion Y.
- Lean read: `Formalism.L2.SG.Closed.NeatKu_holds` (PROOF-READ, 2 lines: `neatKu_of_gamUnipKu` with
  `latOfLattice_holds`, `gamUnipKu_holds`); `Formalism.L2.SG.PoincareInHH.Cut.neatKu_of_gamUnipKu` (PROOF-READ);
  `Cut.NeatKu`, `Cut.GamUnipKu`, `Cut.LatOfLattice` (STATEMENT-READ); `Cut.gamFinKu_of` (PROOF-READ, first 60 lines);
  `Formalism.L2.SG.SpectralTiesReal.STies.concTie` (PROOF-READ).
- Action: cited `res:P14.S2.R23.L5` in Step 1 of the proof of `res:P8.S5.R26` (with the statement of neatness and
  the source of (K)) and in (a) of the proof of `res:P8.S5.R26.C1`.
- Caveat for the editors: the proof of `res:P14.S2.R23.L5` itself has an open step (its Step 2, item (2) of
  `rem:P14.S2.R23.ledger`, the neatness of K_2 at the level primes, Lean `gamUnipKu_holds`, dom 74). That is an
  open item of P14_S2_g, not of this file.

### Old item (2), now (1): frame condition from the rank formulas — kind (5), STILL OPEN (main line added)
- Lean read: `Formalism.L2.SG.Pf.SzHypFam.tFrame_of_ranks` (PROOF-READ), `BridgeLemma.level_frame_of_sizes`
  (PROOF-READ), `BridgeLemma.TFrame_of_sizes` (PROOF-READ), `TfFacts.tframe`, `TfFacts.frame_tcrit`,
  `TfFacts.tcrit_ge`, `TfFacts.tcritLow`, `TfFacts.ratio_le`, `TfFacts.Gam_le`, `TfFacts.E_le`, `TfFacts.gg_ge`
  (PROOF-READ, CriticalLevelLowOfRefined.lean 185-382), `tfFacts_of` (PROOF-READ), `PX.TFrame`,
  `UnitaryVolumeMass.cTvA`, `cTvD` (STATEMENT-READ), `S.Tcrit`, `S.VV`, `S.gg`, `Host.ka` (STATEMENT-READ),
  `BridgeLemma.degree_ratio_product_formula` (PROOF-READ: from `P.massRatioFormula` and `P.exponent_sizes`),
  `BridgeLemma.critical_level_lower_bound` (PROOF-READ: from `P.critical_threshold_lower_bound`),
  `SzHypFam.familyBesselBoundFirstPart_of_ranksF`, `localSplitExponents_of_forty_le_sCl` (PROOF-READ).
- Not read: `P.massRatioFormula` (dom 22), `P.exponent_sizes`, `P.critical_threshold_lower_bound` (dom 24; built
  from `bracket_bound_alt`, `vandermondeNonTop`, `vandermondeTop`, `edgeFactors`, `vandermondeWords` in a file of
  1039 lines). Cone of `tFrame_of_ranks`: 3032 declarations (shared infrastructure included).
- Action: the ledger item now states the route of the formalization (definition of the critical level, the
  two-sided level formula (A), the lower bound (D), and the contradiction step, which was read) and names exactly
  what is not reconstructed: (A) and (D). Not resolvable in this run: (D) is a Vandermonde analysis of about
  1000 lines; it is also needed by P8_S6_d and P14_S4_g.

### Old item (3), now (2): size conditions at the selected points — kind (5), STILL OPEN
- Entry points (sizes only, STATEMENT-READ of the names in the remark): `SzHypOf.sizesRowS_of` (cone 1465),
  `SzHypOf.sizesAt_of` (cone 1078), `SzHypFam.hRw_of_ranks` (PROOF-READ, 10 lines; cone 2760),
  `ThresholdLevels.thrRow_holds` (cone 911). Action: sizes added to the remark.

### Old item (4), now (3): ratio bounds — kind (5), STILL OPEN
- Lean read: `SzHypFam.sizes3b_of_ranks` (PROOF-READ), `SzHypFam.aSz`, `one_le_aSz` (PROOF-READ),
  `BridgeLemma.family_critical_level_ratio` and `critical_level_ratio_le_exp` (PROOF-READ: from
  `P.critical_threshold_words`), `BridgeLemma.family_level_ratio_bound` (STATEMENT-READ). Cone 2969.
- Action: the remark states the route (ratio of critical levels at most e^{3/4}, then (A)).

### Items addressed to the editors (D)
None in this evidence file (no line addressed to "the editors").

### Flagged proofs (C)
None: audit_P8_f lists no `needs_proof_repair` for P8.S5.R26; the referee report has no unrepaired finding.

### DELEGATED TO THE FORMALIZATION (additions by the closing editor)
31. `Formalism.L2.SG.Closed.NeatKu_holds` — PROOF-READ — instantiation of the neatness statement at the
    completion; the mathematics is `res:P14.S2.R23.L5` (cited), the pointer only records the instance.

### Build after closure
`build_section.py ... --name P8_S5_h_close`: OK, 12 pages, 0 undefined control sequences, 0 multiply defined
labels, 0 overfull boxes > 10pt; 93 undefined references (all to other files; every \cref target is in the
label index or in this file).

## CLOSURE (PASS 2)

Every remaining open item (old items (1), (2), (3) of `rem:P8.S5.R26.ledger`) is now **resolved**. The
remark `rem:P8.S5.R26.ledger` was converted from `[Ledger]` to `[Resolution of the family estimates]`
(retaining the label so cross-file references in `P14_S4_g.tex` and `P16_S15.tex` resolve); **0** Ledger
remarks remain in `P8_S5_h.tex`.

### Old item (1): frame condition (TF) from the exact rank formulas — kind (1), WRITTEN ELSEWHERE
- Resolved in Pass 2 of `P14_S4_g.tex` as `res:P14.S4.W20.L4` ("Frame condition from the exact rank formulas",
  proved from `res:P14.S4.W20.L2` and `res:P14.S4.W20.L3`), under $s'(\Fam), s_l(\Fam) \ge 40$.
- Verified `res:P14.S4.W20.L4` in `P14_S4_g.tex` (with $C'_F \ge 40, C_{l,F} \ge 40$, $C_0 = 3$, and exact
  rank formulas of `(F2)`). Updated item `(a)` and the threshold clause in the proof of `res:P8.S5.R26.C1`
  to cite `\cref{res:P14.S4.W20.L4}` and raise the last-tier bound from $29$ to $\max\{C'_0, C_{l,0}, 40\}$.

### Old item (2): size conditions (Z1)–(Z8) at the selected points — kind (4), REAL ARGUMENT WRITTEN
- Added `res:P8.S5.R26.L3` ("Size conditions at the selected points", `\Origin{F}`) before `res:P8.S5.R26.C1`.
- Lean read:
  - PROOF-READ: `Formalism.L2.SG.Pf.SzHypOf.sizesRowS_of`, `Formalism.L2.SG.Pf.SzHypOf.sizesAt_of` (first 45
    lines + statement), `Formalism.MainNotions.LocalBesselAndTopKernel.hyp`,
    `Formalism.MainNotions.AdmissibleBoundsFromSource.hyp`.
  - STATEMENT-READ: `Formalism.L2.SG.Pf.SzHypFam.hRw_of_ranks`, `SzHypFam.szRowsAt_of_ties`,
    `SzHypFD.fdl_of_ties`, `ThresholdLevels.thrRow_holds`, `ThresholdOrder.thrAt_of_pos`,
    `ThresholdAtPlaceBounds.thrSet_pos_at`, `ThresholdAtPlaceBounds.first_size_lower_bound`,
    `ThresholdBounds.supI_pos`, `ThresholdBounds.sSup_be_image_cutIntervalLong_pos`,
    `ThresholdBounds.P_ne`, `ThresholdBounds.q_ne`, `ThmSOwn.size_numbers_of_hypotheses`.
- Proof gives all four steps: row size data (`hRw_of_ranks` / `fdl_of_ties`), positivity of the finite
  non-empty threshold set (`thrSet_pos_at` via evaluating at $Y = \frac{11}4 - v_l$ in both cutting intervals),
  pointwise verification of `(Z1)`–`(Z8)` (`sizesAt_of`), and closure under raising last-tier thresholds
  (`sizesRowS_of`).
- Updated `(b)` in the proof of `res:P8.S5.R26.C1` to cite `\cref{res:P8.S5.R26.L3}`.

### Old item (3): word ratio bounds with $A = 3\exp(7/4)$ — kind (4), REAL ARGUMENT WRITTEN
- Added `res:P8.S5.R26.L4` ("Word ratio bounds from the critical-level comparison", `\Origin{F}`) before
  `res:P8.S5.R26.C1`.
- Lean read:
  - PROOF-READ: `Formalism.L2.SG.Pf.SzHypFam.sizes3b_of_ranks`,
    `Formalism.MainNotions.BridgeLemma.level_ratio_bound`,
    `Formalism.L2.SG.ThmSOwn.offDiagonalK0_of_rows` (first 35 lines).
  - STATEMENT-READ: `Formalism.L2.SG.Pf.SzHypFam.familyBesselBoundFirstPart_of_ranksF`,
    `BridgeLemma.family_critical_level_ratio`, `BridgeLemma.critical_level_ratio_le_exp`,
    `BridgeLemma.family_level_ratio_bound`, `Formalism.FourierDecayAlt.P.Sz5.tcritWords_of`,
    `P.vandermondeWords`, `P.Sz4.vand_le`, `P.vandermondeTop`, `P.vandermondeNonTop`,
    `Formalism.MainNotions.vand_ratio_of`.
- Proof derives $\mathrm{Vand}(u(u',\tau))/\mathrm{Vand}(u(u,\tau)) \le e^{\frac{k}{2}+1}$ and
  $T_{\rm crit}(u,\tau)/T_{\rm crit}(u',\tau) \le e^{3/4}$, then combines with the two-sided ratio formula
  of `res:P14.S4.W20.L2` (error $\epsilon_k = f\,2^{3-k} \le 1$) and the $C_0 = 3$ window condition to deduce
  $\Tu u^{\,kf} \le (3 e^{7/4}\,\Tu{u'})^{kf}$ and hence $\Tu u/\Tu{u'} \le A = 3\exp(7/4)$.
- Updated `(d)` in the proof of `res:P8.S5.R26.C1` to cite `\cref{res:P8.S5.R26.L4}`.

### DELEGATED TO THE FORMALIZATION (Pass 2 additions)
32. `Formalism.L2.SG.Pf.SzHypFD.fdl_of_ties` — STATEMENT-READ (cone small) — formal-degree lower bound from
    Harish-Chandra's formula (\cref{res:A.6.1}) and the formal-degree tie.
33. `Formalism.L2.SG.Pf.SzHypFam.szRowsAt_of_ties`, `SzHypFam.hRw_of_ranks` — STATEMENT-READ — bundling of
    mid-volume identities, mass ratio, $L$-bounds, and formal-degree bound along a family.
34. `Formalism.L2.SG.Pf.ThresholdAtPlaceBounds.first_size_lower_bound`, `ThresholdBounds.P_ne`,
    `ThresholdBounds.q_ne`, `ThresholdBounds.supI_pos`, `ThresholdBounds.sSup_be_image_cutIntervalLong_pos`,
    `ThresholdAtPlaceBounds.thrSet_pos_at`, `ThresholdOrder.thrAt_of_pos`, `ThresholdLevels.thrRow_holds` —
    STATEMENT-READ — positivity of the cutting polynomials at $Y = \frac{11}{4} - v_l$ from $4\Delta$-spacing
    and $b_1 \ge 40mk\Delta$, yielding $\Theta > 0$ on the finite non-empty threshold set.
35. `Formalism.L2.SG.ThmSOwn.size_numbers_of_hypotheses`, `SzHypOf.sizesAt_of` — STATEMENT-READ / PROOF-READ —
    pointwise arithmetic checking `(Z1)`–`(Z8)` from $s' \ge \max\{70, 8C_n\}$ and $s_l \ge 256$.
36. `Formalism.L2.SG.Pf.SzHypOf.sizesRowS_of` — PROOF-READ — conjunction of closed properties via threshold
    raising.
37. `Formalism.FourierDecayAlt.P.vandermondeTop`, `vandermondeNonTop`, `Sz4.vand_le`, `vandermondeWords`,
    `Sz5.tcritWords_of`, `BridgeLemma.critical_level_ratio_le_exp`, `BridgeLemma.family_critical_level_ratio`,
    `MainNotions.vand_ratio_of` — STATEMENT-READ — splitting the Vandermonde quotient into top-edge and
    bulk factors gives $|\log(\mathrm{Vand}(u')/\mathrm{Vand}(u))| \le \frac{k}{2} + 1$.
38. `Formalism.MainNotions.BridgeLemma.level_ratio_bound`, `family_level_ratio_bound`,
    `Formalism.L2.SG.Pf.SzHypFam.sizes3b_of_ranks` — PROOF-READ — algebraic combination of the window bound
    $\Dstar/\du{u'} \le 9\Dstar/\du u$, \cref{res:P14.S4.W20.L2}, and Step~1's critical-level bound.

### Build after Pass 2
`build_section.py ... --name P8_S5_h_close`: OK, 13 pages (+1 over Pass 1's 12 pages), 0 undefined control
sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 0pt), 101 undefined references (all external
or new cross-refs to `P14_S4_g` and `A.6.1`).


## PASS 2 REFEREE

Pass 2 referee checked all Pass 2 added/changed results (`res:P8.S5.R26.L3`, `res:P8.S5.R26.L4`, `res:P8.S5.R26.C1`, `rem:P8.S5.R26.ledger`) against the Lean source (`sizesRowS_of`, `SizesRowS`, `sizesAt_of`, `size_numbers_of_hypotheses`, `fdl_of_ties`, `szRowsAt_of_ties`, `first_size_lower_bound`, `P_ne`, `q_ne`, `supI_pos`, `sizes3b_of_ranks`, `aSz`, `Sizes3b`, `vand_le`, `vandermondeWords`, `critical_level_ratio_le_exp`, `level_ratio_bound`, `offDiag`, `offDiagonalK0_of_rows`, `selOK_of`, `hTF_of_ranks`, `hA_of_ranks`, `StandingHypotheses`, `StandingNumericalData`).

Repairs applied in `P8_S5_h.tex`:
- `res:P8.S5.R26.L3` statement: clarified that $k_0$ and $C_n$ may depend on the outer and middle constants of the family (`Fm.cOut ++ Fm.cMid CH`, independent of $s',s_l$).
- `res:P8.S5.R26.L3` Step 3 proof: fixed `$k\le k^{C_l}\le b_1^2\le b^2$` to `$k\le k^{C_l}\le b_1\le b^2$`.
- `res:P8.S5.R26.L4` statement and `res:P8.S5.R26.C1` proof (d): replaced "satisfying the property (F2) of `res:P8.S5.R26.C1`" for a single family $\Fam$ with the inner rank-formula property in `(F2)` (`PX.RanksF Fm`), and clarified how `(F2)` yields closedness in `C1` (d) (`hA_of_ranks`).

Post-repair build `P8_S5_h_g`: OK, 13 pages, 0 undefined control sequences, 0 multiply defined labels.

## EDITORIAL, 2 DEC 2026

- No Appendix A entries for this file.
- Requests. FROM P8_S5_d: applied: Step~4 of the proof of `res:P8.S5.R26.L2` writes clause (R6) as s_d(B) = sd/alpha (was sd_B), the notation of the entry s_d of the mass datum and of (R6) in P8_S5_d; RowBig, n_{0c} and r no longer occur. FROM P14_S4_g (twice): already satisfied (`rem:P8.S5.R26.ledger` and the proof of `res:P8.S5.R26.C1` cite `res:P14.S4.W20.L4` for the frame condition).
- No printed statement changed.
Build `--name P8_S5_h_ed2`: OK, 13 pages, 0 undefined control sequences, 0 multiply defined labels; every \cref target of the file exists in some section file (checked by script).
