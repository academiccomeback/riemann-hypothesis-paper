# Evidence for chunk P8_S5_a (unit P8.S5.R03, "Rows input and density input")

Output: `paper/tex/sections/P8_S5_a.tex` (section "Rows and Theorem S"; split lemmas `res:P8.S5.R03.L1` to `res:P8.S5.R03.L7`, proposition `res:P8.S5.R03`, ledger remark `res:P8.S5.R03.Ledger`).

## 1. What the unit is (root check and disagreements)

- The unit is two of the nineteen closed hypotheses of Theorem S, as they appear in
  `Formalism.L2.SG.TheoremSConclusion.TheoremSClosedHypotheses` (PROOF-READ, definition) and are consumed by
  `Formalism.L2.SG.SpectralTiesReal.theoremS_rec` (PROOF-READ):
  - leaf 2: `∀ D, Formalism.L2.SG.Pf.LocCP.LocTied D → Formalism.L2.SG.DataInst.DensInputAt D`, proved by
    `Formalism.L2.SG.Pf.Cnt.densInputT_holds` (PROOF-READ) = `densInputAt_of_loc (densLocBound_of_tied hL)`;
  - leaf 3: `∀ D, Formalism.L2.SG.SpectralTiesReal.RowsInputP D`, obtained from `Formalism.L2.SG.DataCut.RowsInputP`
    via `rowsInputP_of_dataCut` (PROOF-READ: argument reordering), proved by
    `rowsInputP_of_normProd (NormProd_holds D) (rowsDatumP_of_deep (CutLeavesDeep_outright D))` (all PROOF-READ at top level).
- ROOT-CHECK DISAGREEMENT: the first Lean root `Formalism.L2.SG.Pf.Coef.rowsDatumP_of_deep` is NOT the statement of the unit;
  it is the core step `CutLeavesDeep D → RowsDatumP D`, written as Lemma `res:P8.S5.R03.L6`. The printed proposition states
  `DensInputAt` (part (a)) and `RowsInputP` (part (b)), unfolded.
- SKETCH DISAGREEMENT 1: the sketch describes the abstract predicates `PB.DensInput`, `PB.RowsInput` (with the summability against
  `Vt` and the comparison `c0 c0' KV ≤ n0c M`). In Lean these abstract forms are only assembled inside `theoremS_rec`
  (via `Formalism.L2.SG.DataInst.rowsInput_of`, PROOF-READ, and `kv_identity_bound`, `kv_nonneg`, PROOF-READ) from part (b)
  plus two OTHER closed hypotheses (`RowsSumC`, `RowFormAllP`/KV identity) that are not proved in this unit. The text states the
  concrete statements and explains the assembly in the paragraph "How the proposition is used".
- SKETCH DISAGREEMENT 2: the sketch says "sd is a supremum of finite products ∏ exp(4 q_p^{-(k-2r-2)})". Lean
  (`PB.DensInput`, PROOF-READ): every x < sd satisfies x ≤ some finite product; i.e. an upper bound sd ≤ sup of finite products,
  not an equality. Printed as in Lean.
- In `DensInput k r f`, r is the tower parameter = r_S (Compat: `S.G.r = D.R.rS`); hence exponent k - 2r_S - 2 = k - m.

## 2. Lean declarations read

PROOF-READ (proof body read and the text follows it):
`Formalism.L2.SG.Pf.Coef.rowsDatumP_of_deep`, `Formalism.L2.SG.Pf.Coef.cutAt_of_deep` (top level only), `Formalism.L2.SG.Pf.Coef.CutLeavesDeep` (def),
`Formalism.L2.SG.Pf.Coef.cutAt_of_leaves` (top level), `Formalism.L2.SG.LsDatumB.CutAt` and all its component definitions (`LocOrbSum`, `LocUnram`,
`ThRestricted`, `ThSome`, `ScalKind`, `EligFinite`, `AtPtG`, `PartnerTupleSum`, `FiberTupleSum`, `CoefProd`, `PartnerCount`, `FiberCount`, `DnInDens`,
`NormRepElig`), `Formalism.L2.SG.LsDatumB` defs (`fL`, `gL`, `hL`, `kL`, `eL`, `x0L`, `kkOrb`, `phL`, `wtL`, `thL`, `thT`, `locT`, `dnT`, `zT`, `ptT`, `nrep`),
`Formalism.L2.SG.LsDatumB.rowsDatum_at`, `partnerSumC_of`, `fiberCntC_of`, `restricted_of`, `bbtop_eq_one_of`, `dens_nonneg`, `eligFinite_of`,
`partnerTupleSum_of`, `fiberTupleSum_of`, `fL_eq`, `gL_eq`, `base_factors`, `hasSum_of_fiber`, `hasSum_rst`, `hasSum_passage`, `dnInDens_of`, `atPtG_holds`,
`Formalism.L2.SG.DataCut.RowsDatumP`, `RowsInputP`, `RowsDomAtP`, `rowsDomAtP_of`, `rowsInputP_of`, `rowsInputP_of_termsFinite_sig`,
`rowsInputP_of_normProd_topUnram`, `rowsInputP_of_normProd`, `dom_points`, `rows_pair`, `chat`, `chat_eq_sum`, `rowVec_eq_chat`, `massTerm_nonneg`,
`lam_eq_of_termScal`, `density_gram_matrix_sub_posSemidef`, `psdOn_of_full`, `rowsFinAt_of`, `rowLabelExists_of`, `countable_Term`,
`normalizing_weight_nonneg`, `normalizing_weight_eq_zero`, `PartnerSumC`, `FiberCntC`, `EligAt`, `TopUnram`, `DensLocBound`, `AlpBound`, `PlacesOver`,
`densInputAt_of`, `placesOver_of`, `rowKer`, `qP`,
`Formalism.L2.SG.DataCut.densInputAt_of_loc`, `Formalism.L2.SG.Pf.Cnt.densInputT_holds`, `densLocBound_of_tied`, `densAllAt_of_tied`, `densAllAt_of_steps`,
`densValAt_of`, `densProdValAt_of`, `densMultIntAt_of`, `Formalism.L2.SG.Pf.DensLoc.densLocBound_at`, `ratio_bounds`, `prod_lower_third`, `alphaStd_split`,
`qP_lt_three_finite`, `Formalism.L2.SG.Pf.LocModel.alpBound_body`, `prod_bounds`, `topUnram_body`, `bbtop_good`, `bbsq_all`, `bb_glr` (top level),
`good_cofinite` (top level), `Formalism.L2.SG.Pf.alpBound_holds`, `placesOver_holds`, `topUnram_holds`,
`Formalism.L2.SG.Pf.ktop_sub_posSemidef`, `ktopG_hasSum`, `supportVec_of_normProd`, `normG_eq_of_loc`, `modK_eq_of_assoc` (most of it), `det_assoc_cls`,
`Formalism.L2.SG.SupportG.n0_eq_of_normG_eq`, `Formalism.L2.SG.Closed.NormProd_holds`, `Formalism.L2.SG.Closed.CutLeavesDeep_outright`,
`Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.cutLeavesDeep_of_betaInt` (top level), `Formalism.FourierDecayAlt.P.DensitySumsAndDomination.densSum`,
`Formalism.L2.SG.DataInst.rowsInput_of`, `rowVec_support`, `KrOf`, `dOf`, `Compat`, `densSet`, `supDens`, `alpD`, `aPD`, `eta₃`, `phi`, `blockWeightPhi`,
`nrm`, `gNorm`, `signPt`, `ptOfList`, `Elig`, `RowLabel`, `rowVec`, `RowsPSD`, `RowsSum`, `DensInputAt`, `RowsInputAt`, `LocalModelAt`,
`Formalism.L2.SG.SpectralTiesReal.theoremS_rec`, `kv_identity_bound`, `kv_nonneg`, `pos_facts`, `RowsInputP`, `rowsInputP_of`,
`Formalism.L2.SG.TheoremSConclusion.rowsInputP_of_dataCut`, `TheoremSClosedHypotheses`,
`Formalism.MainNotions.S.LocalSplitGroups` defs (`PlF`, `gpart`, `uP`, `qE`, `twist`, `nu`, `tMod`, `tau0`, `blkMod`, `nSh`, `blkTop`, `modPt`, `modMat`,
`locK`, `Dmin`, `zetaOf`, `kind`, `dfac`, `KtopP`, `KtopG`, `Gpt`, `n0`, `BBtop`, `BBG`, `Kglob`, `Agree`, `TotPos`),
`Formalism.MainNotions.S.Loc` defs (`LocE`, `SplitG`, `Model`, `R`, `trR`, `psiR`, `HaarOK`, `OK`, `modK`, `Mat`, `Cok`, `eCls`, `lamRaw`, `lam`, `Iso`,
`nIso`, `Cls`, `nAut`, `Pt`, `bbIntegrand`, `BB`, `Kk`, `InGLR`, `HermSp`, `HermSp.dens`), `Formalism.L2.SG.CntLocal` defs (`LocSp`, `Tn`, `MatZ`, `GZ`,
`sqrtAbsNormOfScaledGram`, `Ga`, `GaLoc`, `GaPlus`, `lattice₂`, `densP`, `ZZP`, `N0`, `EZ`, `cntE`, `nu`, `Formula`), `Formalism.L2.SG.PairVal` defs
(`massRow`, `massTerm`, `psiInf`, `phasePair`, `NormRep`, `phaseAt`, `cAt`, `orbT`, `stabIntSet`, `stabInt`, `stabAutSet`, `stabAut`, `volIdx`, `vRdef`),
`Formalism.L2.SG.TermDef` defs (`DCRel`, `TermQ`, `Gt`, `IsRel`, `IsGen`, `AtPt`, `PD`, `TermsOf`, `Term`, `Term.G`, `Term.generic`, `Term.atPt`,
`TermsAtFinite`), `Formalism.L2.SG.Corank.Pair`, `Pair.scalarPair`, `TermScal`, `ScalRel`, `ScalarEquivG`, `ScalarRepFree`, `scalarEquivT_of`,
`Formalism.MainNotions.S.Lat.PrimeHyp`, `LFlag`, `Gval`, `ZhatL`, `Formalism.MainNotions.S.Zhat`, `ZhatOM`, `IsInCell`, `Point`, `wRow`,
`Formalism.FourierDecayAlt.PB.DensInput`, `PB.RowsInput`, `TB.IsPt`, `TB.PSDOn`, `TB.level`, `TB.Pt`, `Formalism.L2.S.IsPtL`,
`Formalism.L2.SG.Pf.Cnt.DensProdValAt`, `DensMultIntAt`, `EtaLocAt`, `GaPlusDiag`, `LocSelfDual`, `Formalism.L2.SG.Pf.DensLoc.DensAllAt`,
`PI.LocDensCorank.LocDensCorank`, `PI.UnitaryGroupMassFormula.LocDensCorank.FieldCount`, `Formalism.L2.SG.DensExact.densProd`, `PI.LocProdFormula`,
`Formalism.L2.SG.Pf.autP`, `autPR`, `autR`, `Restricted`, `UnramOff`, `BBsq`, `Formalism.L2.SG.Pf.LocCP.LocTied`, `Formalism.L2.SG.Pf.LocModel.thTriv`,
`Formalism.L2.SG.Pf.LocModel.LM.DeltaUnitCof`, `PI.TermsAtPtFiniteW.ShortFin`, `FrameOp`, `termsAtFinite_of_frameOp_shortFin` (top level),
`PI.UnitaryGroupMassFormula.ScalEquivGen.scalarEquivG_holds` (top level), `scalar_rep_free` (top level), `scalar_equiv_general`,
`Formalism.L2.SG.Pf.ProdEP2Cut.StepsU`, `TupGlob.StabApprox`, `FrameGlobalPatching.FStarC` (defs only).

STATEMENT-READ only:
`local_density_corank` (and its two counts `fieldCount_holds` dom 187, `splitCount_holds` dom 65), `Formalism.L2.SG.Pf.Cnt.local_self_dual_holds`,
`jordan_decomposition_holds`, `DualityBasisChange.frameBasisL_holds`, `gaPlusDiag_of`, `not_integral_density_of_self_dual`, `mmChar_of`,
`local_unimodular_holds`, `perpendicular_definition_holds`, `Formalism.L2.SG.Pf.Asm.cJ_le`, `Formalism.L2.SG.Pf.Cnt.cJ` (def),
`Formalism.L2.SG.Pf.AlTieLG.etaLoc_of_tied`, `PI.CntNotPosW.totPos_of_flags`, `local_product_formula`, `Formalism.L2.SG.Pf.LocModel.LM.differentUnit_almost_all`,
`terms_at_point_finite`, `Formalism.L2.SG.Closed.TermsAtFinite_holds`, `PI.TermsAtPtFiniteW.sigOK_holds`, `Formalism.L2.SG.Closed.ScalarEquivG_holds`,
`Formalism.L2.SG.Closed.ScalarRepFree_holds`, `Formalism.L2.SG.Pf.LocOrbSumPf.localOrbitSum_holds`, `Formalism.L2.SG.Pf.scalKind_of`,
`Formalism.L2.SG.Pf.Coef.coefficient_product_of_local`, `Formalism.L2.SG.Pf.partnerCount_holds`, `Formalism.L2.SG.Pf.FCount.fiberCount_of_rest`,
`Formalism.L2.SG.Pf.PCount.partnerCount_holds_all`, `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.betaInt_holds`.
Not read: the bodies of the cut-datum components (see Ledger item 1), of `terms_at_point_finite` (Ledger item 2), of `mmChar_of`/`totPos_of_flags` (Ledger item 3).

## 3. STATEMENT PASS (Lean predicate → meaning in the text)

| Lean | meaning (text) |
|---|---|
| `D : D7` | a point P (P3.S4.R02) |
| `PlF D` = `HeightOneSpectrum (𝓞 D.host.F)` | finite places v of F = E^+ (N1) |
| `D.s.atP p` | local datum at v: F_v, E_v, conjugation, order O_v, ψ_{E,v}, optional splitting datum (N1) |
| `Loc.Model`, `Agree δ M p` | local model M_v and its agreement with the local datum: OK (non-arch., char 0, Haar μ with μ(R)=1), same cj, O, splitting, ψ_0 = ψ_E(−·δ^{-1}) (N2) |
| `Model.R`, `psiR`, `Cls`, `nAut`, `nIso`, `BB`, `Kk` | order R_v, character ψ_{R,v}, local classes (marked cokernels), |Aut c|, #Iso, local Bessel coefficient, local kernel (N2) |
| `Point`, `ptMat`, `Dmin`, `kind`, `Gpt`, `n0` | points, mat(y), D_l(y), kind ζ(y), invariant G(y), N_c(y) (N3) |
| `modPt`, `dfac`, `KtopP`, `KtopG`, `BBtop`, `BBG`, `autR` | local reduction y_v, phase ϑ_v, K^top, B_v(y;c), B(y;ζ,θ), |Aut θ| (N3) |
| `TB.Pt`, `TB.IsPt`, `signPt`, `ptOfList`, `phi`, `KrOf`, `Kglob`, `dOf`, `Compat` | list points, y(**y**), φ(**y**), top kernel K_{r_S+1}; tower datum D(H,δ,M,u,u'); compatibility (N4) |
| `FlagG`, `LFlag`, `IsRowReps`, `wRow`, `massRow`, `massTerm` | flags, representatives of row lattices, weights, masses (N5) |
| `TermDef.Term`, `Term.G`, `generic`, `relevant`, `atPt`, `Elig`, `EligAt`, `Corank.TermScal`, `RowLabel` | terms, G(γ), predicates, "at y", eligible, Γ(y), scalar partners, row labelling (N5) |
| `NormRep`, `phaseAt`, `volIdx`, `vRdef`, `cAt`, `chat`, `rowVec` | normal representative, phase, volume index vi, coefficient c(γ,y), ĉ_ϱ, row vector c_ϱ (N6) |
| `CntLocal.LocSp`, `GaPlus`, `HermSp.dens`, `densP`, `densSet`, `supDens`, `alpD`, `aPD`, `eta₃`, `EZ`, `cntE`, `nu`, `Formula` | local space, Gr_v(Z), local density D_v(Z), density set 𝔇, sd, α_v, α°_v(T), η_v, E_Z(Λ), orbit counts, counting formula (N7) |
| `Lat.PrimeHyp` | prime hypothesis (N8) |
| `LocTied` | locally tied (N1) |
| `TB.PSDOn Y k` | the matrix (k(y,y'))_{y,y'∈Y} is positive semidefinite |
| `PB.DensInput k r f sd` | part (a)(iv) |
| `RowsPSD` | the PSD conclusion of part (b) |

Conventions made explicit: Lean `finprod` (value 1 for infinite support) — all products used have finite support (L4(i)); `tprod` (1 if not multipliable) — stated in (N7); `sSup ∅ = 0` — stated; division by 0 = 0 in `chat`/`rowVec` — stated (ĉ = 0 if N_c(y) = 0); `relIndex` orientation: vi = [Σ^int : Σ^int∩Σ^aut]/[Σ^aut : Σ^int∩Σ^aut] (Mathlib `H.relindex K` = [K : H ⊓ K]).
Descriptions given in words with a reference (not unfolded to the last field): the row-lattice conditions (P8.S2.R01; cf. P14.S4.D01a), the double-coset relation on flags, "admissible", "lifts into", "frame condition", "generic", "relevant" (P8.S2.R01), the scalar pair predicate (P8.S2.R05), the exact block normalisation of local reductions and the corner shift (P8.S3.R14), the frame factors in Gr_v(Z), "primitive" in the density count, Σ^aut and Σ^int.

## 4. Results used that are not in the unit's deps

Used in proofs: P8.S3.R14 (local models, local kernel, local reductions, tower datum), P8.S2.R01 (terms, predicates), P8.S2.R05 (scalar pairs of corank one),
P8.S3.R05 (list points of the tower datum), P8.S4.R07 (Hida setting of the tower theory), A.8.6 (local densities/point counts, cited in L2 Step 3).
Mentioned in the introduction or the usage paragraph only (forward, not used in proofs): P8.S3.R01, P8.S5.R06, P8.S5.R07, P8.S5.R26.
In deps and used: P2.S4.R01b, P3.S4.R02, P4.S4.R00a. In deps, not used explicitly: P1.S5.R09.
External classical citations: Jacobowitz, Amer. J. Math. 84 (1962) (Jordan splittings; section numbers to verify); Neukirch, Algebraic Number Theory, I (8.2) and III (1.3) (to verify numbering); Eisenbud, Commutative Algebra, §20.2 (Fitting ideals; to verify numbering).
The finite-field count in L2 Step 3 is quoted as classical; no comparison with a published formula in this normalisation was made (the archive proves it: `local_density_corank`, dom 293).

## 5. Route

Follows the Lean route throughout. Small differences: L1 merges `prod_bounds`, `prod_lower_third`, `ratio_bounds`; L2 is stated with the local sign η_v (Lean states it with `etaF`, the global splitting type, and needs `LocTied` for the comparison); L3(iii) is proved without the hypothesis m+f+5 ≤ k that `AlpBound` carries (only m ≥ 2 is used); in L4 the local expansions are finite sums (finite support from `bbsq_all`), so no infinite-sum interchange is needed; part (a)(iv) gives the explicit witnesses (places, Nv, p_v); part (b) passes through L7 (= `dom_points`) exactly as `rowsDomAtP_of`, and through the truncation `psdOn_of_full`.

## 6. DELEGATED TO THE FORMALIZATION (pointers of kind (c))

1. `Formalism.L2.SG.LsDatumB.atPtG_holds` — PROOF-READ — leading minors are invariant under unitriangular multiplication; signs cancel.
2. `Formalism.L2.SG.Pf.Cnt.local_self_dual_holds` — STATEMENT-READ — localisation of the unimodular base lattice is self-dual.
3. `Formalism.L2.SG.Pf.AlTieLG.etaLoc_of_tied` — STATEMENT-READ (via `EtaLocAt`) — under the local tie the local and global splitting signs agree.
4. `Formalism.L2.SG.Pf.placesOver_holds` — PROOF-READ (`placesOver_of`) — Nv ≥ p_v and at most [F:Q] places over p.
5. `Formalism.L2.SG.Pf.LocModel.LM.differentUnit_almost_all` — STATEMENT-READ (`DeltaUnitCof`) — δ_v is a unit at almost all places.
6. `Formalism.L2.SG.Pf.LocModel.topUnram_body` — PROOF-READ (with `bbtop_good`; `bb_glr` top level) — evaluation of the local Bessel integral at places where everything is integral.
7. `Formalism.L2.SG.Pf.LocModel.bbsq_all` — PROOF-READ — finitely many classes with prescribed determinant ideal.
8. `Formalism.L2.SG.Pf.det_assoc_cls` — PROOF-READ — isomorphic cokernels have associated determinants (Fitting ideals).
9. `Formalism.L2.SG.Pf.modK_eq_of_assoc` — PROOF-READ (most of it) — determinant bookkeeping of local reductions.
10. `local_product_formula` — STATEMENT-READ (`PI.LocProdFormula`) — classical product formula over the finite places.
11. `Formalism.L2.SG.LsDatumB.hasSum_passage` — PROOF-READ — summation over a restricted product of absolutely summable families.
12. `Formalism.L2.SG.LsDatumB.dnInDens_of` — PROOF-READ — a normal representative lies in E_{Z_γ}(Λ_γ).
13. `Formalism.L2.SG.Closed.ScalarEquivG_holds` — STATEMENT-READ (top of `scalarEquivG_holds`: refl/symm/trans lemmas of size 4–6) — scalar partnership is an equivalence relation.
14. `Formalism.L2.SG.Closed.ScalarRepFree_holds` — STATEMENT-READ (top of `scalar_rep_free`, dom 60) — the scalar relation does not depend on the representative of a class.
15. `Formalism.L2.SG.DataCut.rowLabelExists_of` — PROOF-READ — countability of terms and an injection of the quotient into N.
16. `Formalism.L2.SG.DataCut.psdOn_of_full` — PROOF-READ — passing from all rows to a finite set of rows adds PSD rank-one terms.
17. `Formalism.L2.SG.DataInst.rowsInput_of` (with `Formalism.L2.SG.SpectralTiesReal.theoremS_rec`, PROOF-READ) — assembly of the abstract rows input from part (b) and two other closed hypotheses; no argument.

## 7. Ledger entries (real arguments not reconstructed), with Lean entry points

1. The cut datum (C1)–(C7) of L6: `Formalism.L2.SG.Pf.Coef.cutAt_of_deep` (dom 2531; children `PCount.partnerCount_holds_all` 1419, `cutAt_of_leaves` 295, `GaPlusTh_holds` 112, `volIdxProd_of_prodE` 67) applied to `Formalism.L2.SG.Closed.CutLeavesDeep_outright` (dom 1142; `cutLeavesDeep_of_betaInt`, `betaInt_holds`); components `localOrbitSum_holds`, `locUnram_holds`, `thRestricted_holds_of`, `scalKind_of`, `coefficient_product_of_local`, `partnerCount_holds`, `fiberCount_of_rest`, `thSome_holds`.
2. Finiteness of the terms at a point (L6(0)): `terms_at_point_finite` (dom 122).
3. Total positivity of G(F') and integrality of the frame lattice for generic flags (L2 Step 1): `PI.CntNotPosW.totPos_of_flags` (51), `Formalism.L2.SG.Pf.Cnt.mmChar_of` (47) with `local_unimodular_holds` (19); Jordan splitting in the normalisation used: `gaPlusDiag_of`, `jordan_decomposition_holds`.

## 8. Build

`python paper/tex/build_section.py paper/tex/sections/P8_S5_a.tex --name P8_S5_a`: OK, **16 pages**, 0 undefined control sequences, 27 undefined references (other sections, expected), 8 overfull boxes (max 57pt).

## REVIEW RESPONSES (referee of chunk P8_S5_a, 2026-11-23; report in paper/tex/reviews/P8_S5_a.review.md)

1. (major, L6/Ledger 1: (C4),(C5) ledgered though derivable) FIXED: the cut datum now lists the actual `CutAt` components: (C4) coefficient product formula (`LsDatumB.CoefProd`), (C5) partner counts (`PartnerCount`), (C6) fibre counts (`FiberCount`), with h_v, k_v, e_v defined (`hL`, `kL`, `eL`) and f_v = h_v k_v, g_v = h_v e_v; the former (C4),(C5) are now the tuple sums (P),(F), proved in the text from (C2),(C4)-(C6) following `partnerTupleSum_of`, `fiberTupleSum_of`, `base_factors` (PROOF-READ); old (C6),(C7) renumbered (C7),(C8); proofs of (3),(4),(5) updated.
2. (major, (b)/Ledger 1: main line of the cut datum not on the page) PARTLY FIXED: the ledger now gives, from the body of `cutAt_of_leaves` (PROOF-READ at top level), which declaration proves each of (C1)-(C8) and which leaf hypotheses feed (C4)-(C6) (full names checked with `rhx find`/`sig`). NOT REPAIRED: the leaves (`PairVal.NormRepExists`, `Pf.NormRepMove`, `Coef.PhaseLocG`, `Coef.VolIdxProd`, `PCount.ExistP`, `SumFrP`, `FrGlobP`, `IntGenP`, `TauOneReduction`, `PartnerIsomorphismCount` = `partnerCount_holds_all` (1419), `FCount.FibSum`, `DensTh`) and `CutLeavesDeep_outright` (1142) are not reconstructed; this needs a tracing pass.
3. (minor, L2 Step 3: imprecise citation) FIXED: the count is stated and derived (induction on orthogonal complements, base counts N^x(d), N^0(d); inert isotropic count cited to Bose-Chakravarti 1966, split case computed); exponent and product ranges re-verified by hand; formal counterpart `PI.LocDensCorank.LocDensCorank` / `DensExact.densProd` (STATEMENT-READ) added to the Lean line. Not compared with a published statement of the degenerate primitive count beyond the base counts.
4. (minor, (N1) local datum) FIXED: abstract rank-2 algebra with embedding, standard character, splitting datum exactly over g_0, g_1 (`D.s_split` as used in `local_models_split_cofinite`, PROOF-READ), reduced and unramified by the model axioms (`LocE.reduced`, `LocE.unram`).
5. (minor, (N2) agreement of splitting data) FIXED: same isomorphism and uniformiser only (`Agree`, PROOF-READ); self-duality of O_v for psi^0 stated (`LocE.additive_character_dual_ring`).
6. (minor, terminology vs P8.S3.R14) FIXED: "local model data", "tower point"; dictionary sentence added after (N2).
7. (minor, Hida setting "real places") FIXED: f_H is the number of archimedean places of E (`HidaSetting.pl`).
8. (minor, scalar pairs cited to P8.S2.R05) FIXED: cited to P8.S2.R01 (where "scalar" and the corank s_0 are defined).
9. (minor, totality conventions) FIXED: Lebesgue integral with value 0 if not integrable (N2), tsum in K_v (N2), relative index 0 if infinite (N6), definition of "multipliable" with the convention value 1 (N7).
10. (minor, L4 (i) pointers) FIXED: finiteness now pointed to `LocModel.cls_of_bb_ne` and `LocalOrbitGerms.Cls.finite_S` (STATEMENT-READ and PROOF-READ respectively; method: R_v/dR_v finite, class determined by reductions of the image and of the adjugate column, `finite_classes`); method for delta_v added (self-duality of O_v for psi_{E,v} cofinitely, `DiffTrivCof`, and for psi^0_v).
11. (minor, L5 finite products) FIXED: sentence added; `Pf.bbtop_mulSupport_finite` (STATEMENT-READ) added to the Lean line.
12. (minor, W6 letters) FIXED: L7 bound renamed sd_0 (prop (b) uses sd'), Phi renamed Diag_phi, matrix indices a,b renamed \mathsf i,\mathsf j; in the new count, q -> \mathsf q, n -> r_1, rank d -> \mathsf d. Not changed: the letters delta, theta, Lambda, psi, which follow P8.S3.R14 and P8.S2.R01.
13. (minor, Ledger 2, 3 hypotheses) FIXED: signature condition (`PI.TermsAtPtFiniteW.sigOK_holds`, STATEMENT-READ) and r_S+1 negative directions (`PI.CntNotPosW.gflag_pos` hypothesis hq : q' = r+1, STATEMENT-READ; `totPos_of_flags` PROOF-READ) named; `frameBasisL_holds` added.
14. (minor, overfull boxes) FIXED: long formulas displayed, Ledger names broken; now 1 box > 10pt (13pt).

DELEGATED TO THE FORMALIZATION (added by the referee):
- `Formalism.L2.SG.Pf.LocModel.cls_of_bb_ne` — STATEMENT-READ (22 lines, dom 2) — a non-zero Bessel integral has a point where the integrand is non-zero.
- `Formalism.MainNotions.LocalOrbitGerms.Cls.finite_S` — PROOF-READ (with `finite_classes`) — finiteness of classes of given determinant by reduction modulo the determinant.
- `Formalism.L2.SG.LsDatumB.partnerTupleSum_of`, `fiberTupleSum_of` — PROOF-READ — the bookkeeping now written out in the text (tuple sums (P), (F)).
Removed pointer: `Formalism.L2.SG.Pf.LocModel.bbsq_all` (its statement is square-summability, not the finiteness claimed).

Build after repair: `build_section.py ... --name P8_S5_a`: OK, 19 pages, 0 undefined control sequences, 31 undefined references (all to other sections), 1 overfull box > 10pt (13pt).

## CLOSURE (closing editor, job P8_S5_a, 2026-11-30)

Ledger remark `res:P8.S5.R03.Ledger` had three items. Per item:

1. **Cut datum (C1)-(C8)**: kind (4) for (C1), kind (5) for (C2)-(C8).
   - (C1) written as new Lemma `res:P8.S5.R03.L10` (local orbit sums); the double-coset functions were moved from the proof of L6 into a notation paragraph (N9) placed before it. Lean read: `Formalism.L2.SG.Pf.LocOrbSumPf.localOrbitSum_holds` (PROOF-READ), `locOrbSum_of` (PROOF-READ), `orbCut_all` (PROOF-READ), `Formalism.L2.SG.Pf.LocOrbCut.orbitDecomposition_of_integrand`, `orbitDecomposition_of_three` (PROOF-READ, top level), `orbFin_of` (PROOF-READ, most), `bb_eq_sum` (PROOF-READ, top level: compact support via `DoubleCosetMeasures.Final.suppCompact`, finiteness `bbFinite`, normalisation `bbNorm`), `val` (PROOF-READ); definitions `IntegrandConstantOnOrbit`, `OrbitMeasureCosetCount`, `IntegralOrbitOfCoset`, `OrbCut`, `IsZO`, `wtZ`, `ModShift`, `NAutNe`, `LsDatumB.LocOrbSum`, `kL`, `hL`, `nIsoO`, `FourierDecayAlt.A5.Cos`. STATEMENT-READ: `modShift_holds`, `nAutNe_of`.
   - (C2)-(C8) remain in the rewritten Ledger remark, with entry points and sizes: `locUnram_holds` / `LocUnramB.locUnram_triv` (namespace 59 decls), `thRestricted_holds_of` / `LocUnramB.thRestricted_of` (55 lines), `scalKind_of` (26; PROOF-READ at top level: rests on `Closed.ScalarDr_holds`, `ScalKindPf.scalarZeta`), `Coef.coefficient_product_of_local` (25), `partnerCount_holds` (31) with namespace `PCount` (266 decls) and `PCount.partnerCount_holds_all` (1419), `FCount.fiberCount_of_rest` (25), `thSome_holds` (27; PROOF-READ at top level: `ThSomePf.thSome_of` 21 and `PI.CntNotIntW.integral_on_pairs_holds` 36), leaf `PairVal.NormRepExists`; leaves supplied by `Closed.CutLeavesDeep_outright` (1142; namespace `FrameGlobalPatching` 652 decls); `cutAt_of_leaves` (PROOF-READ, top level), `cutAt_of_deep` (2531).
2. **Finiteness of the terms at a point (L6 (0))**: kind (4). New Lemma `res:P8.S5.R03.L9` with a structured proof (facts F1-F3, Steps 1-5); L6 (0) now proved from it (`Formalism.L2.SG.LsDatumB.eligFinite_of`, PROOF-READ). Lean read: `terms_at_point_finite` (PROOF-READ), `PI.TermsAtPtFiniteW.termsAtFinite_of_frameOp_shortFin` (PROOF-READ), `termsAtFinite_of` (PROOF-READ), `zhatReduce_of` (PROOF-READ), `fixedZhat_of` (PROOF-READ), `related_gen` (PROOF-READ), `frameOp_holds` (PROOF-READ: Eichler part in full, Levi part skimmed), `cellReduce_holds` (PROOF-READ), `CellW.bd_all` (PROOF-READ) with `CellW.bd_step` (first 45 lines read); definitions `TermsAtFinite`, `ZhatReduce`, `FixedZhatFinite`, `CellReduce`, `FrameOp`, `CarrierRow`, `ZhatIntegral`, `HeisOp`, `heisFun`, `SkewSolve`, `RowsDep`, `RightInv`, `FInt`, `ResFin`, `ShortFin`, `LoB`, `UpB`, `CellW.BDm`, `CellW.Intg`, `ndS`, `Formalism.MainNotions.S.IsInCell`, `TermDef.DCRel`, `TermDef.TermStable`, `PI.SplitRow.SplitRow`, `Saturated.IsSplitRow`. STATEMENT-READ: `split_row_iso`, `heisOp_holds`, `fInt_holds`, `resFin_holds`, `shortFin_holds`, `skewSolve_holds`, `rowsDep_holds`, `rightInv_holds`, `carrierRow_holds`, `zhatIntegral_holds`, `PI.TCS.termStable_holds`, `term_function_const`, `PI.UnitaryGroupMassFormula.BetaModX.positive_weight_holds`, `PI.UnitaryGroupMassFormula.IdCellInSW.traceOne_holds`, `PI.TermsAtPtFiniteW.sigOK_holds`, `CellW.close_rel`, `CellW.fin_of_cong`.
3. **Integrality and positivity for generic flags (L2 Step 1)**: kind (4) for the positivity (new Lemma `res:P8.S5.R03.L8`, the signature argument of `gflag_pos` written out); for the integrality the real step (M = Lambda cap U is contained in the unimodular Lambda) is written in Step 1 of L2 (kind (4)), and the identification of Gr_v(Z) with the Gram matrix of a local basis of M is delegated (kind (3)) with its method stated (genericity with witness 1, frame conditions, local frame factors). Lean read: `PI.CntNotPosW.totPos_of_flags` (PROOF-READ), `gflag_pos` (PROOF-READ), definitions `Pm`, `ed`, `vv`, `cz`, `zt`, `cz'`, `zt'`, `beta`, `zt2`, lemmas `h_e_ed`, `h_ed_e`, `h_ed_ed` (PROOF-READ), `h_v_v`, `h_v_zt`, `h_zt_zt`, `hermForm_*`, `leadingMinor_full_eq_prod`, `lead_r`, `card_le_of_negFamily` (STATEMENT-READ); `Formalism.L2.SG.Pf.DensLoc.densLocBound_at` (PROOF-READ), `Cnt.densAllAt_of_tied`, `densAllAt_of_steps`, `DensAllAt` (PROOF-READ), `Cnt.mmChar_of` (PROOF-READ), definitions `MMChar`, `GlueSet`, `MMof`, `UPair`, `MMg`, `UUS`, `R3.BB`; `R3.forward` (PROOF-READ), `R3.MMof_eq` (PROOF-READ), `DualityBasisChange.frameBasisL_holds` (PROOF-READ), `span_locFam` (PROOF-READ, top level), `latP_MMof` (PROOF-READ), definitions `locFam`, `g0`, `vfam`, `CntLocal.GaPlus`, `GaLoc`, `phi`, `CntLocal.EZ`, `TermDef.IsGen`, `FrameBasisL`, `GaPlusDiag`; `PairSpanDimension.isCompl` (PROOF-READ), `eq_zero_of_orth` (PROOF-READ), `perpendicular_definition_holds` (PROOF-READ), `local_unimodular_holds` (PROOF-READ, top level; not needed for the integrality). STATEMENT-READ: `jordan_decomposition_holds`, `gaPlusDiag_of`, `PI.UnitaryGroupMassFormula.CntFormula.DetGa.det_Ga`, `ga_det_ne`, `Asm.glueSet_eq_empty`.

Other edits: (N5) definition of the Gram matrix of the two frames corrected to the entries <f_{0,i}, f'_j> (the form is conjugate-linear in the first variable; this matches `ZhatL` = `hT (frame F0 a) (frame F' b)` and P8.S2.R01 (O4); the old text had the complex conjugate). Citations made section-level (Neukirch Ch. I Sec. 8 and Ch. III Sec. 1; Eisenbud Ch. 20; Jacobowitz without section numbers). Introduction sentence on the cut datum rewritten. Build: `P8_S5_a_close` OK, 25 pages, 0 undefined control sequences, 40 undefined references (all in the label index), 2 overfull boxes > 10pt (max 17pt).

### DELEGATED TO THE FORMALIZATION (added at closure)
- `PI.CntNotPosW.h_v_v`, `PI.CntNotPosW.h_zt_zt` (and the neighbours `h_v_zt`, `hermForm_vector_orth_second`, `hermForm_anisotropic_orth_second`, `hermForm_second_anisotropic`): STATEMENT-READ (definitions read); inner products of explicit combinations, from <e_a,e*_b> = delta.
- `PI.CntNotPosW.leadingMinor_full_eq_prod`: STATEMENT-READ (dom 10); a row/column operation on the Gram matrix, D_{r+1} = beta det P.
- `PI.CntNotPosW.card_le_of_negFamily`: STATEMENT-READ; Sylvester's law of inertia (classical, proved in Lean).
- `PI.CntNotPosW.totPos_of_flags`: PROOF-READ; specialisation of `gflag_pos` to the archimedean embeddings.
- `Formalism.L2.SG.Pf.Cnt.DualityBasisChange.frameBasisL_holds`, `Formalism.L2.SG.Pf.Cnt.R3.forward`: PROOF-READ (top level); the local frame family is a basis of the localisation of Lambda cap U; bookkeeping with genericity, admissibility and frame conditions.
- `PI.UnitaryGroupMassFormula.CntFormula.DetGa.det_Ga`: STATEMENT-READ (dom 5); det Gr(Z) = +-G(Z).
- `Formalism.L2.SG.Pf.Cnt.PairSpanDimension.isCompl`: PROOF-READ; non-degeneracy of U from det Gr(Z) != 0.
- `Formalism.L2.SG.Pf.Cnt.jordan_decomposition_holds`, `Formalism.L2.SG.Pf.Cnt.DualityBasisChange.gaPlusDiag_of`: STATEMENT-READ; Jordan splitting (classical, proved in Lean).
- `PI.TermsAtPtFiniteW.sigOK_holds`: STATEMENT-READ; the signature hypothesis holds for every point.
- `PI.TermsAtPtFiniteW.zhatIntegral_holds`, `PI.TermsAtPtFiniteW.carrierRow_holds`, `PI.TCS.termStable_holds` (dom 37), `term_function_const`: STATEMENT-READ; verifications from the definitions of lift, frame conditions and admissibility; invariance of G under the relation.
- `split_row_iso`: STATEMENT-READ; splitting of a row lattice along X_d(F_0) (as in clause (4) of P14.S4.D01b).
- `PI.TermsAtPtFiniteW.fInt_holds`: STATEMENT-READ; n_d <f_c,x> integral on Lambda.
- `PI.TermsAtPtFiniteW.heisOp_holds`: STATEMENT-READ (64 lines); Eichler transformations lie in N_Lambda(F_0).
- `PI.UnitaryGroupMassFormula.IdCellInSW.traceOne_holds`: STATEMENT-READ (33 lines); theta in O_E with theta + conj(theta) = 1.
- `PI.TermsAtPtFiniteW.frameOp_holds`: PROOF-READ (most); the construction is written in Step 1 of L9.
- `PI.TermsAtPtFiniteW.CellW.bd_all` (PROOF-READ), `PI.TermsAtPtFiniteW.CellW.close_rel` (STATEMENT-READ), `PI.TermsAtPtFiniteW.cellReduce_holds` (PROOF-READ); bounded denominators and congruence classes, written in Step 2 of L9.
- `PI.TermsAtPtFiniteW.zhatReduce_of`, `termsAtFinite_of`, `fixedZhat_of`, `related_gen`: PROOF-READ; the main line, written out in Steps 3 to 5.
- `PI.TermsAtPtFiniteW.rowsDep_holds`, `rightInv_holds`, `skewSolve_holds`: STATEMENT-READ; linear algebra (the skew-solve argument is written in Step 5).
- `PI.UnitaryGroupMassFormula.BetaModX.positive_weight_holds`: STATEMENT-READ; total positivity of P (the Sylvester argument is written).
- `PI.TermsAtPtFiniteW.shortFin_holds`: STATEMENT-READ; finiteness of lattice vectors of given norm in a totally definite subspace (classical, proved in Lean).
- `PI.TermsAtPtFiniteW.resFin_holds`: STATEMENT-READ; Lambda/c Lambda finite.
- `Formalism.L2.SG.LsDatumB.eligFinite_of`: PROOF-READ; L6 (0) from L9.
- `Formalism.L2.SG.Pf.LocOrbSumPf.modShift_holds`: STATEMENT-READ; the matrix of y_v is the local matrix of y plus the corner shift.
- `Formalism.L2.SG.Pf.LocOrbCut.bb_eq_sum`: PROOF-READ (top level); the integral as a finite sum over cosets (compact support).
- `Formalism.L2.SG.Pf.LocOrbCut.val`, `Formalism.L2.SG.Pf.LocOrbCut.orbFin_of`, `Formalism.L2.SG.Pf.LocOrbSumPf.locOrbSum_of`: PROOF-READ; integrand constant on double cosets; grouping.
- `Formalism.L2.SG.Pf.LocOrbSumPf.nAutNe_of`: STATEMENT-READ; |Aut c| != 0.


## CLOSURE (PASS 2)

Pass 2 inspected all remaining cut-datum items (C2)--(C8) of `res:P8.S5.R03.Ledger`. Three of the seven items — (C2), (C3), (C7) — are small cones (5 to 59 declarations) and are now proved in full as new Lemmas `res:P8.S5.R03.L11`, `res:P8.S5.R03.L12`, and `res:P8.S5.R03.L13` (with `(C2)` part (ii) and `(C7)` conditional on `(C8)`, normal representatives). The remaining four items — (C4), (C5), (C6), (C8) — remain in `res:P8.S5.R03.Ledger`, now expanded with the explicit chain of intermediate statements from `coefProd_of_steps`, `PCount.partnerCount_ctx`, `fiberCount_of`, and `FrameGlobalPatching.FStar.cutLeavesDeep_of_betaInt`.

Build: `build_section.py P8_S5_a.tex --name P8_S5_a_close`: OK, 28 pages (was 25 in Pass 1), 0 undefined control sequences, 0 multiply defined labels, 3 overfull boxes > 10pt (max 17pt), 41 undefined references (all to labels of other files listed in `label_index.tsv`).

Per remaining item (kind; Lean read; action):
- (C2) Unramified places and restrictedness of theta(gamma): kind (4), WRITTEN as Lemma `res:P8.S5.R03.L11` (part (i) unconditional `LocUnram`; part (ii) conditional on `(C8)`, matching `thRestricted_of`). PROOF-READ: `locUnram_holds`, `LocUnramB.locUnram_triv`, `LocUnramB.local_unram`, `LocUnramB.orb_int`, `LocUnramB.int_of_orbL`, `LocModel.good_cofinite`, `thRestricted_holds_of`, `LocUnramB.thRestricted_of`, `PCount.eligRel_holds`. STATEMENT-READ: `LsDatumB.LocUnram`, `LsDatumB.ThRestricted`, `PCount.tupZ_restr`, `PCount.atMat_zT`.
- (C3) Equal kinds of scalar partners: kind (4), WRITTEN as Lemma `res:P8.S5.R03.L12` (`scalKind_of`). PROOF-READ: `scalKind_of`, `ScalKindPf.zeta_core`, `ScalKindPf.kind_eq`, `ScalKindPf.cell_of_at`, `Closed.ScalarDr_holds`, `scalar_pair_dr`, `PI.ScalarPairDr.W.scalarDr`, `PI.ScalarPairDr.W.core` (MemThPairs.lean), `PI.ScalarPairDr.W.exists_b`, `PI.ScalarPairDr.W.Dr_zero_of`. STATEMENT-READ: `LsDatumB.ScalKind`, `Corank.Pair.scalarPair`, `Corank.TermScal`.
- (C7) Local integrality and existence of local classes theta_v(gamma): kind (4), WRITTEN as Lemma `res:P8.S5.R03.L13` (conditional on `(C8)`, matching `thSome_of`). PROOF-READ: `thSome_holds`, `ThSomePf.thSome_of`, `ThSomePf.detL`, `ThSomePf.detG` (lines 510-653), `PI.CntNotIntW.integral_on_pairs_holds`, `intOnEZR_of`, `intLR_of`, `intGR_of`, `normGR_of`, `congruence_global_holds`, `cong_one`, `cong_two`, `locDiff_of`, `locGen_of`, `frIntG_of`. STATEMENT-READ: `LsDatumB.ThSome`, `dualApprox_of`, `trace_dual_lattice`, `small_powers_bound`, `dual_lattice_powers`.
- (C4) Coefficient product formula: kind (5), STILL OPEN in `res:P8.S5.R03.Ledger`, with intermediate chain (`coefProd_of_steps` -> `coefProd_of`, `phase_well_defined`, `phaseAtRep_of` + `PhaseLocG` + `psi_product_e`, `volProd_of` + `volIdxProd_of_prodE`). STATEMENT-READ: `coefProd_of_steps`, `phaseLoc_of`, `psi_product_e`, `phaseAtRep_of`, `volProd_of`, `volIdxProd_of_prodE`, `PhaseLoc`, `VolIdxProd`; PROOF-READ: `coefficient_product_of_local`, `coefProd_of`.
- (C5) Partner counts: kind (5), STILL OPEN in `res:P8.S5.R03.Ledger`, with intermediate chain (`partnerCount_holds` -> `partnerCount_ctx` -> `ExistP`, `SumFrP`, `FrGlobP`, `IntGenP`, `TauOneReduction`, `partnerCount_holds_all`). PROOF-READ: `partnerCount_holds`, `partnerCount_ctx`.
- (C6) Fibre counts: kind (5), STILL OPEN in `res:P8.S5.R03.Ledger`, with intermediate chain (`fiberCount_of_rest` -> `fiberCount_of` -> `Exist`, `FibSum`, `DensTh`, `GaPlusTh_holds`). PROOF-READ: `fiberCount_of_rest`, `fiberCount_of`; STATEMENT-READ: `FibSum`, `DensTh`, `GaPlusTh_holds`, `nu_not_class_holds`.
- (C8) Normal representatives: kind (5), STILL OPEN in `res:P8.S5.R03.Ledger`, with intermediate chain (`CutLeavesDeep_outright` -> `cutLeavesDeep_of_betaInt` -> `countAt_holds`, `unimodAt_holds`, `stabApprox`, `fStarC_of_int`, `betaInt_holds`). PROOF-READ at top level: `CutLeavesDeep_outright`, `cutLeavesDeep_of_betaInt`, `fStarC_of_int`.

## DELEGATED TO THE FORMALIZATION (PASS 2)

- `Formalism.L2.SG.Pf.LocModel.good_cofinite`, `Formalism.L2.SG.Pf.LocUnramB.orb_int`, `Formalism.L2.SG.Pf.LocUnramB.local_unram` — PROOF-READ — cofinite goodness outside g_0 g_1, unipotent integrality by back-substitution, and local unramified double-coset evaluation in L11(i).
- `Formalism.L2.SG.Pf.PCount.tupZ_restr`, `Formalism.L2.SG.Pf.LocUnramB.thRestricted_of` — STATEMENT-READ (`tupZ_restr`), PROOF-READ (`thRestricted_of`) — cofinite triviality of shifted local cokernel in L11(ii).
- `Formalism.L2.SG.Pf.ScalKindPf.cell_of_at`, `ScalKindPf.kind_eq`, `PI.ScalarPairDr.W.exists_b`, `PI.ScalarPairDr.W.Dr_zero_of`, `PI.ScalarPairDr.W.core`, `Formalism.L2.SG.Closed.ScalarDr_holds`, `Formalism.L2.SG.Pf.ScalKindPf.zeta_core` — PROOF-READ — cell reduction, sign cancellation in kind = D_{r+1}/D_r, and linear-algebra/Cramer transfer for scalar partners in L12.
- `PI.CntNotIntW.integral_on_pairs_holds`, `locDiff_of`, `locGen_of`, `intLR_of`, `congruence_global_holds`, `intGR_of`, `normGR_of`, `Formalism.L2.SG.Pf.ThSomePf.detL`, `Formalism.L2.SG.Pf.ThSomePf.detG`, `Formalism.L2.SG.Pf.ThSomePf.thSome_of` — PROOF-READ — strong approximation for dual lattice clearing denominators at nonsplit places, mod-g_S^2 congruences at split places, and invertibility of the shifted determinant in L13.


## PASS 2 REFEREE

Statement audit of `res:P8.S5.R03.L11`, `res:P8.S5.R03.L12`, `res:P8.S5.R03.L13`, and `res:P8.S5.R03.L6`: `L11`(i), `L12`, `L13`, `L6` are EXACT; `L11`(ii) is a correctly proved stronger form (weaker hypothesis `NormRepElig` instead of `NormRepExists` in `thRestricted_holds_of`). Label uniqueness verified (15 local labels, 0 duplicates, 0 missing `\cref` targets).

Repairs applied in `P8_S5_a.tex`:
1. `res:P8.S5.R03.L11`(ii) (line 265): noted $G(y_\gamma)=G(\gamma)\ne0$ and recorded the `NormRepExists` vs `NormRepElig` distinction against `thRestricted_holds_of`.
2. `res:P8.S5.R03.L12` (line 277): replaced undefined $Y(F_0,F')$ with $U_1\cap U_2\cap X^+(F_0)^\perp$ and cleaned up $0\cdot z'+\sum_{\mathsf j} v_{\mathsf j}\mathbf f'_{\mathsf j}$ to $v_{r_S}z'+\sum_{a<r_S}v_a\mathbf f'_a$.

Build `P8_S5_a_g`: OK, 28 pages, 0 undefined control sequences, 0 multiply defined labels, 3 overfull boxes > 10pt (max 17pt), 41 undefined references (external).

## EDITORIAL, 2 DEC 2026

Job ED8_a (editorial pass).

**Appendix A citations.**
- `res:A.3.13`(b) and `res:A.4.39` (both Sylvester's law of inertia; the two entries overlap): cited in the proof of res:P8.S5.R03.L8, where r_S+2 pairwise orthogonal vectors with negative norms under tau would give r_S+2 negative directions of tau o h on V (x)_{E,tau} C (non-degenerate, signature (k+r_S, r_S+1) by res:P4.S4.R00a).
- `res:A.3.13`(c): cited in Step 4 of the proof of res:P8.S5.R03.L9 (P is the orthogonal complement of the non-degenerate span of the e_c, f_c and z, which carries all r_S+1 negative directions at every tau, so P is totally positive definite). res:A.4.39 is not cited there: it bounds only the dimension of negative definite subspaces and does not by itself give definiteness on the complement.
- `res:A.3.11`: cited in Step 4 of the proof of res:P8.S5.R03.L9 (finitely many vectors of a given norm in Lambda cap P; Lambda is finitely generated, P totally positive definite).
- `res:A.4.40`(a): cited in Step 2 of the proof of res:P8.S5.R03.L2 (Jordan splitting of a hermitian matrix with entries in O_v, E_v/F_v unramified or split; the Jacobowitz reference replaced).

**Requests.** None addressed to this file.

**Changed statements.** None.

**Build.** `build_section.py ... --name P8_S5_a_ed2`: OK, 28 pages, 0 undefined control sequences, 0 multiply defined labels, 46 undefined references (other files).

## CLOSURE (PASS 3)

Pass 3 resolved three of the four remaining open cut-datum items of `res:P8.S5.R03.Ledger` completely — `(C8)`, `(C4)`, and `(C6)` — and reduced the fourth item `(C5)` (partner counts) all the way to its two deep engine sub-theorems `(P1)` (global patching of partner frames, `PCount.FrGlob`, ~690 dominated declarations) and `(P2)` (local partner lattice count, `ThinScalesBound.T2` / `FamilyLocalModel`, 1,296 dominated declarations). Closing `(C8)` also discharged the conditional hypothesis of Pass 2's `res:P8.S5.R03.L11`(ii) (`(C2)`) and `res:P8.S5.R03.L13` (`(C7)`), so seven of the eight cut-datum statements are now proved unconditionally in the section (`res:P8.S5.R03.L10`--`L20`), and `(C5)` is reduced in `res:P8.S5.R03.L21` to `(P1)` and `(P2)` in the shortened `res:P8.S5.R03.Ledger`. Two notation paragraphs `(N10)` (cells, local tuples, chosen normal representative invariants) and `(N11)` (local terms, partner lattice sets, totality conventions) were added before `L15` and `L21` respectively. No other section file in `paper/tex/sections/P*.tex` (excluding generated `P16_S15.tex`) references `res:P8.S5.R03.Ledger`. Classical theorems needed in Pass 3 are already in Appendix A (`res:A.4.20`, `res:A.4.36`(a), `res:A.4.42`(a)), and the three Appendix A requests carried over from Pass 1/2 were merged on 2 Dec 2026 (`res:A.4.40`(a), `res:A.3.13`/`res:A.4.39`, `res:A.3.11`); the Pass 1 request to `P14_S4_g.tex` (`res:P14.S4.D01b` clause (4), `split_row_iso`) has also already been applied there.

Build: `build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex" --name P8_S5_a_close3`: OK, 45 pages (was 28; +17 pages), 0 undefined control sequences, 0 multiply defined labels, 0 missing characters, 4 overfull boxes > 10pt (max 19pt), 51 undefined references (all external labels verified in `label_index.tsv`), 0 non-ASCII bytes, 0 duplicate labels, 0 bad `\cref` targets, 0 `\LeanRef`/`\texttt` in printed statements, 137/137 Lean names in `L14`--`L21` verified in Lean.

Per remaining Ledger item (kind; Lean declarations read; action):

- **(C8) Normal representatives (`PairVal.NormRepExists`)**: kind (4) real argument, CLOSED as Lemma `res:P8.S5.R03.L14` (also making `L11`(ii) and `L13` unconditional in `L6`). Contrarily to the Pass 1/2 impression, `cutAt_of_deep` proves `(C8)` directly via `PCount.normRepExists_ctx` -> `NormRepX.norm_representative_holds` (dom=61) -> `PI.NRL.normRepStep_of_trace` (dual vectors modulo $g_S$, trace fix via $\omega=(1+\sqrt{-d})/2$, Eichler transvection row elimination).
  - PROOF-READ: `Formalism.L2.SG.Pf.PCount.normRepExists_ctx`, `Formalism.L2.SG.Pf.normRepExists_of`, `Formalism.L2.SG.Pf.NormRepX.norm_representative_holds`, `Formalism.L2.SG.Pf.Coef.normRepElig_of`, `Formalism.L2.SG.Pf.PCount.eligRel_holds`, `Formalism.L2.SG.Pf.FinXP.atPtRelevant_holds`, `Formalism.L2.SG.Pf.cell_rep_iff`, `PI.NRL.normRepStep_of_trace`, `PI.NRL.normRepStep_of`, `PI.NRL.rowVec_of`, `PI.NRL.traceOne`, `PI.NRL.residue_onto`, `PI.NRL.exact_dual`, `PI.NRL.global_dual`, `PI.NRL.pre_rowvec`, `PI.NRL.trace_fix`, `PI.NRL.exists_undo`, `PI.NRL.row_elim`, `PI.NRL.exists_mul_eq_one_add_smul_of_rows_ge`, `PI.NRL.tvEquiv`, `PI.NRL.tvMap`; definitions `PCount.CtxP`, `PI.NRL.NormRepStep`, `PairVal.NormRepExists`.
  - STATEMENT-READ: `PI.NRL.tv_mem_NLam`, `PI.NRL.tv_actsBy`, `Formalism.L2.SG.Pf.FinXP.relevant_of_cell`.

- **(C4) Coefficient product formula (`LsDatumB.CoefProd`)**: kind (4) real argument, CLOSED as Lemmas `res:P8.S5.R03.L15` (phase well-definedness and local-global product formula via `res:A.4.20` and `res:A.4.36`(a)) and `res:P8.S5.R03.L16` (volume-index factorisation via intermediate congruence group $C_Z$, strong approximation `res:A.4.42`(a), unimodularity of $S_v$, block retraction, and coset counting).
  - PROOF-READ: `Formalism.L2.SG.Pf.Coef.cutAt_of_deep`, `cutAt_of_leaves`, `coefficient_product_of_local`, `coefProd_of_steps`, `coefProd_of`, `phaseProd_of`, `phaseAtRep_of`, `phaseLoc_of`, `phaseLoc_L`, `local_phase_typed_places`, `volProd_of`, `Formalism.L2.SG.Pf.phase_well_defined`, `phaseWellDef_of`, `norm_representative_move`, `PI.NRCW.normRepMove_of_steps`, `PI.NRCW.stepExp`, `stepGlob`, `stepLoc`, `stepTr`, `core_Z`, `psi_product_e`, `product_formula_e`, `Formalism.L2.SG.Pf.ZsVolAsm.volIdxProd_of_prodE`, `ZsVolCut.volIdxProd_of`, `ZsVolAsm.orbitStabilizerIndex_holds`, `orbitAction_holds`, `ZsVolOrb.orbStabE_of_act`, `ProdE.prodE_CZ_of_approxC`, `prodE_of`, `idxRatio_glob`, `ProdEApprox.approxC`, `approx_core`, `ProdEP2Cut.locIdxC_of_count`, `locIdx_at'`, `idxRatio_conj_of_unimod`, `ProdEP2Core.cj_eq_cj_img`, `ProdEP2Uni.unimodAt_holds`, `idxRatio_norm`, `unimod_of_norm`, `CountAt.countAt_holds`, `countAt_of_parts`; definitions `Coef.PhaseProd`, `Coef.VolIdxProd`, `Coef.VolProd`, `LsDatumB.CoefProd`, `PairVal.PhaseWellDef`, `DecompSimple`, `ZsVolCut.CZ`, `CountAt.BlockRetr`, `CountAb.Data`, `CountAb.cellRel`, `PI.ProdFormulaE.ProdFormulaE`.
  - STATEMENT-READ: `PI.NRCW.stepGram`, `PI.NRCW.glob_entry`, `PI.NRCW.loc_entry`, `Formalism.L2.SG.Pf.simple_decomposition_holds`, `Formalism.L2.SG.Pf.cell_point_uniqueness`, `Formalism.L2.SG.Pf.FCount.ptT_eq`, `Formalism.L2.SG.Pf.Coef.local_class_holds`, `phase_class_holds`, `wtL_finite`, `wtL_count`, `Formalism.L2.SG.Pf.TupActB.moveCZ_holds`, `ontoCZ_holds`, `Formalism.L2.SG.Pf.ZsVolAsm.fibreIndex_holds`, `ZsVolOrb.stabilizer_in_congruence_holds`, `ZsVolFin.finR`, `orbitFinite_holds`, `Formalism.L2.SG.Pf.IndexCocycleOrbits.idxCocycle`, `Formalism.L2.SG.Pf.ProdEApprox.good_places`, `finIdx_at`, `Formalism.L2.SG.Pf.CountAt.blockRetr_holds`, `CountAb.card_cells'`, `ProdEP2Cut.cShape`.

- **(C6) Fibre counts (`LsDatumB.FiberCount`)**: kind (4) real argument, CLOSED as Lemmas `res:P8.S5.R03.L17` (global realisation of restricted local double-coset tuples via strong approximation `res:A.4.42`(a), also discharging `PCount.ExistP` of `(C5)`), `res:P8.S5.R03.L18` (local double-coset invariance, stabiliser approximation, orbit constancy, and fibre/partner orbit partitions `FibSum` and `SumFr`, also discharging `PCount.SumFrP` of `(C5)`), `res:P8.S5.R03.L19` (equal local densities for equal marked cokernels via Bass stable-range-one lifting over semilocal $R_v$ and congruence of $\mathrm{Gr}_v(Z)$), and `res:P8.S5.R03.L20` (assembly of `(C6)` from `L17`--`L19`, the counting formula, and total positivity via `L8`).
  - PROOF-READ: `Formalism.L2.SG.Pf.PCountEx.exist_holds`, `exist_of`, `locReal_typed`, `Formalism.L2.SG.Pf.FibPart.fibSum_of`, `sumFr_of`, `FibQ.tupFun_holds`, `FibD.dict_holds`, `FibD.mem_aaF`, `TupGlobApprox.stabApprox`, `TupFinal.repAtTup_of_stab`, `TupOnto.repAtTup_of_glob`, `nLamOnto_holds`, `TupGlob.globMove_of`, `TupOrb.orbZT_holds`, `orb_eq`, `Formalism.L2.SG.Pf.Coef.densTh_of_ga`, `densTh_of`, `SplitCoefficientComponents.GaPlusTh_holds`, `gaPlusTh_of`, `LiftOrb_holds`, `liftOrb_of`, `RF.srLift_holds`, `srLift_of_finMax`, `SRL.srLift_of_finite`, `Formalism.L2.SG.Pf.FCount.fiberCount_of_rest`, `fiberCount_of`, `Coef.nu_not_class_holds`, `FCount.nuNotCls_of`, `PI.CntNotIntW.not_integral_holds`, `Formalism.L2.SG.Pf.pcount_restr`, `totPos_of_kind`, `FCount.eligible_totally_positive`; definitions `PCount.Exist`, `PCountEx.LocRealAt`, `FibPart.{TupFun,RepAtTup,OrbZT}`, `FCount.FibSum`, `PCount.SumFr`, `PCount.frPart`, `TupGlob.Dict`, `TupGlob.TieG`, `StabIntSh.ddPow`, `Coef.GaPlusTh`, `FCount.DensTh`, `CntLocal.Formula`, `LsDatumB.{FiberCount,IsLCls,InOrbP,kkOrb}`.
  - STATEMENT-READ: `Formalism.L2.SG.Pf.PCountEx.locRealAt_ord`, `Formalism.L2.SG.Pf.density_congruence_holds`.

- **(C5a) Partner counts — outer reduction and six leaves**: kind (4) real argument, WRITTEN as Lemma `res:P8.S5.R03.L21` (preceded by notation paragraph `(N11)`), discharging 6 of the 8 leaves of `Formalism.L2.SG.Pf.partnerCount_holds` (`hU`, `hR`, `hE`, `hS`, `hI` via `intGenP_holds`, `hτ` via `tau_one_holds`) and reducing `PartnerIsomorphismCount` to `(P2)` (`ThinScalesBound.T2` / `FamilyLocalModel` at the models $M_v$ with $\mathbf f_2=\mathbf f_1$) via Schur-complement / gluing-module marked isomorphisms (`BI.integralIsomorphism_holds`, `partnerCount_of_iso`).
  - PROOF-READ: `Formalism.L2.SG.Pf.partnerCount_holds`, `PCount.partnerCount_ctx`, `partnerCount_of`, `frCount_ctx`, `pcount_frCount`, `frCount_of`, `frLoc_of`, `intGenP_holds`, `IntegralGeneration.zzplus_int`, `tau_one_holds`, `tauOne_of_typed`, `tauOne_of_xi`, `tauOne_of_vector`, `xiTyped_of_ctx`, `vcTied_of`, `partnerCount_of_iso`, `partnerCount_of_integral`, `partnerCount_of_shUnit`, `partnerCount_of_modUnits`, `partnerIsomorphismCount_of_bounds`, `shUnit_holds`, `bridgeBA_of`, `BI.integralIsomorphism_holds`, `BI.card_isoT_G`, `BI.Fψ`, `BI.eG`, `BI.CG`/`NF`; definitions `LsDatumB.PartnerCount`, `PCount.{PartnerIsomorphismCount,IntGenP,Tau1,FrGlob,FrGlobP,locSet}`, `ThinScalesBound.{T2,FamilyLocalModel,FrameK}`, `LsDatumA.LocalCountHypotheses`, `MainNotions.S.Loc.{Term,HermSp.{IsGeneric,Ident,Respects,SendsTo,Wb,Lset,iotaGraph}}`, `Loc.Model.{nIsoBA,linQ,linQRaw}`.
  - STATEMENT-READ: `Formalism.L2.SG.Pf.PCount.modKind_of`, `leadZZ_holds`, `BI.thetaIso`, `BI.schur_eq`.

- **(C5b) Partner counts — remaining two deep sub-theorems `(P1)` and `(P2)`**: kind (5) STILL OPEN in shortened `res:P8.S5.R03.Ledger`:
  - `(P1)` Global patching of partner frames (`PCount.FrGlob`): `Formalism.L2.SG.Pf.FrameGlobalPatching.frGlob_of_fstar`, `FStar.fStarC_of_int` (596), `FStar.betaInt_holds` (74), ~690 declarations in namespace `FrameGlobalPatching`. PROOF-READ (top level): `Closed.CutLeavesDeep_outright`, `FrameGlobalPatching.frGlob_of_fstar`, `frGlob_of`, `patchC_holds`, `patchC_of_full`, `FStar.cutLeavesDeep_of_betaInt`, `fStarC_of_int`, `fStarC_of_beta`, `fStarC_of_leaves'`, `fStarC_of_route2`, `betaInt_holds`, `lprPart_holds`; STATEMENT-READ: `FStar.betaRat_holds`, `pinB_holds`, `iotaStep_holds`.
  - `(P2)` Local partner lattice count (`ThinScalesBound.T2` / `FamilyLocalModel`): `Formalism.L2.SG.LsDatumA.integralClosureRank_and_residueTrdegLe` (1,296 dominated declarations, feeding `PCount.partnerCount_holds_all`, 1,419). PROOF-READ (top level): `PCount.partnerCount_holds_all`, `LsDatumA.integralClosureRank_and_residueTrdegLe`, `globalCount_of_split_mode`, `globalCount_of_module`, `localCount_of_module`, `localCount_of_glue`, `modSide0G`, `modSideUG`, `LocalCountModules.localCountZeroGlobal_holds`, `localCountUnitGlobal_holds`.

## DELEGATED TO THE FORMALIZATION (PASS 3)

Every new `\LeanRef` pointer introduced in `res:P8.S5.R03.L14`--`L21` (all 124 verified in Lean):

- **L14 (normal representatives)**:
  - `PI.NRL.residue_onto`, `PI.NRL.exact_dual`, `PI.NRL.global_dual`, `PI.NRL.pre_rowvec`, `PI.NRL.traceOne`, `PI.NRL.trace_fix`, `PI.NRL.rowVec_of`, `PI.NRL.row_elim`, `PI.NRL.exists_undo`, `PI.NRL.normRepStep_of`, `Formalism.L2.SG.Pf.NormRepX.norm_representative_holds`, `Formalism.L2.SG.Pf.cell_rep_iff`, `Formalism.L2.SG.Pf.normRepExists_of`, `Formalism.L2.SG.Pf.FinXP.atPtRelevant_holds`, `Formalism.L2.SG.Pf.PCount.eligRel_holds`, `Formalism.L2.SG.Pf.Coef.normRepElig_of` — PROOF-READ — the Steps 1--3 construction and relevance/eligibility implications written out in full in L14.
  - `PI.NRL.tv_mem_NLam`, `PI.NRL.tv_actsBy` — STATEMENT-READ — verification that the explicit Eichler transvection $T_{e_{\mathsf a},v,\lambda}$ is an isometry in $N_\Lambda(F_0)$ and acts on $\mathbf f_0$ by $1+E_{\mathsf a}(\mathsf w)$.

- **L15 (phase well-definedness and local-global product)**:
  - `PI.NRCW.stepExp`, `PI.NRCW.core_Z`, `PI.NRCW.stepGlob`, `PI.NRCW.stepLoc`, `PI.NRCW.stepTr`, `PI.NRCW.normRepMove_of_steps`, `norm_representative_move`, `Formalism.L2.SG.Pf.phase_well_defined`, `Formalism.L2.SG.Pf.Coef.phaseLoc_L`, `Formalism.L2.SG.Pf.Coef.local_phase_typed_places`, `Formalism.L2.SG.Pf.Coef.phaseLoc_of`, `product_formula_e`, `psi_product_e`, `Formalism.L2.SG.Pf.Coef.phaseAtRep_of`, `Formalism.L2.SG.Pf.Coef.phaseProd_of` — PROOF-READ — the phase move, trace-dual integrality, local phase evaluations, and additive product formula written out in L15.
  - `PI.NRCW.stepGram`, `Formalism.L2.SG.Pf.simple_decomposition_holds`, `Formalism.L2.SG.Pf.cell_point_uniqueness`, `Formalism.L2.SG.Pf.FCount.ptT_eq` — STATEMENT-READ — Gram identity $N^*\widehat Z(F_2)=\widehat Z(F_1)M'$, block-antidiagonal invariance of $\operatorname{tr}_{-1}(L)+\operatorname{tr}_1(U)$, and Bruhat uniqueness of the point $y$.

- **L16 (volume-index factorisation and coefficient product formula)**:
  - `Formalism.L2.SG.Pf.ZsVolAsm.orbitAction_holds`, `Formalism.L2.SG.Pf.ZsVolAsm.orbitStabilizerIndex_holds`, `Formalism.L2.SG.Pf.ZsVolCut.volIdxProd_of`, `Formalism.L2.SG.Pf.ProdE.prodE_of`, `Formalism.L2.SG.Pf.ProdEApprox.approx_core`, `Formalism.L2.SG.Pf.ProdEApprox.approxC`, `Formalism.L2.SG.Pf.ProdE.idxRatio_glob`, `Formalism.L2.SG.Pf.ProdEP2Uni.unimod_of_norm`, `Formalism.L2.SG.Pf.ProdEP2Uni.idxRatio_norm`, `Formalism.L2.SG.Pf.ProdEP2Uni.unimodAt_holds`, `Formalism.L2.SG.Pf.ProdEP2Core.cj_eq_cj_img`, `Formalism.L2.SG.Pf.ProdEP2Cut.idxRatio_conj_of_unimod`, `Formalism.L2.SG.Pf.CountAt.countAt_of_parts`, `Formalism.L2.SG.Pf.CountAt.countAt_holds`, `Formalism.L2.SG.Pf.ProdEP2Cut.locIdx_at'`, `Formalism.L2.SG.Pf.ProdEP2Cut.locIdxC_of_count`, `Formalism.L2.SG.Pf.ProdE.prodE_CZ_of_approxC`, `Formalism.L2.SG.Pf.ZsVolAsm.volIdxProd_of_prodE`, `Formalism.L2.SG.Pf.Coef.volProd_of`, `Formalism.L2.SG.Pf.Coef.coefProd_of`, `Formalism.L2.SG.Pf.Coef.coefficient_product_of_local` — PROOF-READ — the Steps 1--3 factorisation and assembly written out in L16.
  - `Formalism.L2.SG.Pf.IndexCocycleOrbits.idxCocycle`, `Formalism.L2.SG.Pf.ZsVolOrb.stabilizer_in_congruence_holds`, `Formalism.L2.SG.Pf.TupActB.moveCZ_holds`, `Formalism.L2.SG.Pf.TupActB.ontoCZ_holds`, `Formalism.L2.SG.Pf.ZsVolAsm.fibreIndex_holds`, `Formalism.L2.SG.Pf.ZsVolFin.finR`, `Formalism.L2.SG.Pf.ZsVolFin.orbitFinite_holds`, `Formalism.L2.SG.Pf.ProdEApprox.good_places`, `Formalism.L2.SG.Pf.ProdEApprox.finIdx_at`, `Formalism.L2.SG.Pf.ProdEP2Cut.cShape`, `Formalism.L2.SG.Pf.CountAt.blockRetr_holds`, `Formalism.L2.SG.Pf.CountAb.card_cells'`, `Formalism.L2.SG.Pf.Coef.wtL_count`, `Formalism.L2.SG.Pf.Coef.wtL_finite`, `Formalism.L2.SG.Pf.Coef.local_class_holds`, `Formalism.L2.SG.Pf.Coef.phase_class_holds` — STATEMENT-READ — index cocycle, $C_Z$-action / orbit-finiteness / bad-place / compact-open-index bookkeeping, block retraction and coset-count identification with $\mathrm{vol}_v$, and local-class phase/volume splitting.

- **L17 (global realisation of restricted local double-coset tuples)**:
  - `Formalism.L2.SG.Pf.PCountEx.locReal_typed`, `Formalism.L2.SG.Pf.LocModel.good_cofinite`, `Formalism.L2.SG.Pf.PCountEx.exist_of`, `Formalism.L2.SG.Pf.PCountEx.exist_holds` — PROOF-READ — split-place local realisation and global assembly by strong approximation written in L17.
  - `Formalism.L2.SG.Pf.PCountEx.locRealAt_ord` — STATEMENT-READ — non-split diagonal undoing and denominator clearing for local double-coset realisation.

- **L18 (local double-coset invariance, stabiliser approximation, and orbit partitions)**:
  - `Formalism.L2.SG.Pf.FibQ.tupFun_holds`, `Formalism.L2.SG.Pf.TupGlobApprox.stabApprox`, `Formalism.L2.SG.Pf.FibD.dict_holds`, `Formalism.L2.SG.Pf.TupGlob.globMove_of`, `Formalism.L2.SG.Pf.TupOnto.nLamOnto_holds`, `Formalism.L2.SG.Pf.TupOnto.repAtTup_of_glob`, `Formalism.L2.SG.Pf.TupFinal.repAtTup_of_stab`, `Formalism.L2.SG.Pf.TupOrb.orb_eq`, `Formalism.L2.SG.Pf.TupOrb.orbZT_holds`, `Formalism.L2.SG.Pf.FibPart.fibSum_of`, `Formalism.L2.SG.Pf.FibPart.sumFr_of` — PROOF-READ — invariance, strong-approximation stabiliser lift, global divisibility/congruence translation, Levi/Eichler lift, orbit constancy, and orbit partitions written in L18. (Also cites `ZsVolFin.finR`, listed under L16.)

- **L19 (equal local densities for equal marked cokernels)**:
  - `Formalism.L2.SG.Pf.Coef.SplitCoefficientComponents.gaPlusTh_of`, `Formalism.L2.SG.Pf.SRL.srLift_of_finite`, `Formalism.L2.SG.Pf.Coef.SplitCoefficientComponents.liftOrb_of`, `Formalism.L2.SG.Pf.Coef.SplitCoefficientComponents.GaPlusTh_holds`, `Formalism.L2.SG.Pf.Coef.densTh_of`, `Formalism.L2.SG.Pf.Coef.densTh_of_ga` — PROOF-READ — Bass stable-range-one lift, marked-cokernel double-coset equivalence, Gram congruence, and density equality written in L19.
  - `Formalism.L2.SG.Pf.density_congruence_holds` — STATEMENT-READ — invariance of the local primitive-tuple congruence count $\mathcal D_v(Z)$ under $\mathrm{GL}_m(\mathcal O_v)$-congruence of $\mathrm{Gr}_v(Z)$.

- **L20 (fibre counts)**:
  - `Formalism.L2.SG.Pf.pcount_restr`, `PI.CntNotIntW.not_integral_holds`, `Formalism.L2.SG.Pf.FCount.nuNotCls_of`, `Formalism.L2.SG.Pf.Coef.nu_not_class_holds`, `Formalism.L2.SG.Pf.FCount.eligible_totally_positive`, `Formalism.L2.SG.Pf.totPos_of_kind`, `Formalism.L2.SG.Pf.FCount.fiberCount_of`, `Formalism.L2.SG.Pf.FCount.fiberCount_of_rest` — PROOF-READ — restrictedness, vanishing outside integral orbits, total positivity transfer via $\zeta(y)=\zeta(y_0)$, and three-case assembly written in L20. (Also cites `FCount.ptT_eq`, listed under L15.)

- **L21 (reduction of partner counts to (P1) and (P2))**:
  - `Formalism.L2.SG.Pf.partnerCount_holds`, `Formalism.MainNotions.ThinScalesBound.T2`, `Formalism.L2.SG.Pf.PCount.IntegralGeneration.zzplus_int`, `Formalism.L2.SG.Pf.PCount.intGenP_holds`, `Formalism.L2.SG.Pf.PCount.xiTyped_of_ctx`, `Formalism.L2.SG.Pf.PCount.vcTied_of`, `Formalism.L2.SG.Pf.PCount.tauOne_of_typed`, `Formalism.L2.SG.Pf.PCount.tau_one_holds`, `Formalism.L2.SG.Pf.PCount.shUnit_holds`, `Formalism.L2.SG.Pf.PCount.BI.card_isoT_G`, `Formalism.L2.SG.Pf.PCount.BI.integralIsomorphism_holds`, `Formalism.L2.SG.Pf.PCount.bridgeBA_of`, `Formalism.L2.SG.Pf.PCount.partnerIsomorphismCount_of_bounds`, `Formalism.L2.SG.Pf.PCount.partnerCount_of_iso`, `Formalism.L2.SG.Pf.PCount.frLoc_of`, `Formalism.L2.SG.Pf.PCount.frCount_of`, `Formalism.L2.SG.Pf.PCount.partnerCount_of` — PROOF-READ — local integrality, witness-1 class matching, Schur-complement gluing-module isomorphism bijection, and assembly written in L21.
  - `Formalism.L2.SG.Pf.PCount.BI.schur_eq`, `Formalism.L2.SG.Pf.PCount.BI.thetaIso` — STATEMENT-READ — Schur-complement identity $\det Z_i=\mathsf u\det Y_i$ and canonical block-elimination isomorphism $R_v^{r_S+1}/Z_iR_v^{r_S+1}\xrightarrow\sim\mathrm{CG}_i$.

## REFEREE 3

Independent blind-unfolding referee audit of Pass 3 on `P8_S5_a.tex` (full report in `paper/tex/reviews/closure/P8_S5_a.referee3.md`; blind unfolding notes written before reading `.tex`/`.closure.md`/`.evidence.md` in `paper/tex/build/scratch_ref3_P8_S5_a/blind_lean_notes.md`).

- **Statement audit (10 numbered results, before repair)**: 3 `EXACT` (`res:P8.S5.R03.L14`, `res:P8.S5.R03.L19`, `res:P8.S5.R03.L6`), 0 `DEVIATION`, 7 `WRONG` (`res:P8.S5.R03.L10`, `res:P8.S5.R03.L15`, `res:P8.S5.R03.L16`, `res:P8.S5.R03.L17`, `res:P8.S5.R03.L18`, `res:P8.S5.R03.L20`, `res:P8.S5.R03.L21`), 0 `NOT CHECKED`. All 7 `WRONG` verdicts stemmed from three systemic definitional errors in `(N9)`, `(N10)`, `(N11)` together with explicit misuses in `L17` and `L21`, all repaired in place.
- **Proof review (before repair)**: 5 blockers, 6 majors, 2 minors — all repaired in place (`needs_proof_repair = []`).
- **Ledger check**: `res:P8.S5.R03.Ledger` verified honest and accurate (`ledger_remarks_after = 1`: `(P1)` `FrameGlobalPatching.frGlob_of_fstar`, ~690 decls, and `(P2)` `ThinScalesBound.T2` / `LsDatumA.integralClosureRank_and_residueTrdegLe`, 1,296 decls; all 20 entry points and dominated declaration counts verified against `decls.sqlite`).
- **Mechanical checks after repair**: 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines, 175/175 unique `\LeanRef`s (lines 223–740) and all `\Lean` entries verified in `decls.sqlite`, 0 missing `\cref` targets, 0 non-ASCII bytes, pure CRLF (`LF = CRLF = 740`).
- **Build**: `build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex" --name P8_S5_a_g`: OK, **47 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 53 undefined references (all external labels in `label_index.tsv`), 9 overfull boxes > 10pt (max 40pt).

### Additional Lean declarations read and delegated by Referee 3

- PROOF-READ: `Formalism.MainNotions.S.TieN.IntUp`, `Formalism.L2.SG.LsDatumB.{kkOrb,InOrbP,phL,wtL,thL,IsLCls,hL,kL,eL,x0L}`, `Formalism.L2.SG.Pf.LocOrbSumPf.modShift_holds`, `Formalism.L2.SG.Pf.LocOrbCut.local_phase_orbit_eq`, `Formalism.L2.SG.Pf.FinXP.{atPtRelevant_holds,relevant_of_cell,rel_of_matRel,matRel_of_cell}`, `Formalism.L2.SG.CntLocal.{ZhatLoc,ZZP}`, `Formalism.L2.SG.Pf.PCount.{tupZ,locF',zzplus_locF',frLoc_of}`, `PI.NRCW.{stepTr,trace_int_of_mul_dd}`, `Formalism.L2.SG.Pf.Coef.local_phase_typed_places`, `Formalism.L2.SG.Pf.ZsVolFin.finR`, `Formalism.L2.SG.Pf.CountAt.{UP,KU,Va,BlockRetr,blockRetr_holds,countAt_of_parts}`, `Formalism.L2.SG.Pf.ProdEP2Cut.{g0,XP,CShapeAt,cShape}`, `Formalism.L2.SG.Pf.ProdEP2Core.cj`, `Formalism.L2.SG.Pf.ProdE.Y0`, `Formalism.L2.SG.Pf.FCount.{thL_inv,theta_of_tuple,nuNotCls_of}`, `Formalism.MainNotions.S.Loc.HermSp.{IsFrame,Admissible,MMfam,IsTerm,IsGeneric,ZZplusOf,ZZplus}`, `Formalism.L2.SG.Pf.PCount.BI.{hb_corner,schur_eq}`.
- STATEMENT-READ: `Formalism.MainNotions.S.LocalSplitGroups.cornerSh`, `Formalism.L2.SG.Pf.WittFlags.flag_witt`, `Formalism.L2.SG.Pf.Cnt.counting_iso_inverse`, `PI.UnitaryGroupMassFormula.CntFormula.{orbit_count_first_stage,orbit_count_second_stage,finite_level_index}`, `Formalism.L2.SG.Pf.FCount.theta_of_class`, `Formalism.L2.SG.Pf.PCount.InOrbZ`.
- New `\LeanRef` pointers added in repaired proofs (all verified in `decls.sqlite`): `Formalism.L2.SG.Pf.LocOrbCut.local_phase_orbit_eq`, `Formalism.L2.SG.Pf.FinXP.matRel_of_cell`, `Formalism.L2.SG.Pf.FinXP.relevant_of_cell`, `PI.NRCW.trace_int_of_mul_dd`, `Formalism.L2.SG.Pf.WittFlags.flag_witt`, `Formalism.L2.SG.Pf.Cnt.counting_iso_inverse`, `PI.UnitaryGroupMassFormula.CntFormula.orbit_count_first_stage`, `PI.UnitaryGroupMassFormula.CntFormula.orbit_count_second_stage`, `PI.UnitaryGroupMassFormula.CntFormula.finite_level_index`, `Formalism.L2.SG.Pf.FCount.thL_inv`, `Formalism.L2.SG.Pf.FCount.theta_of_tuple`, `Formalism.L2.SG.Pf.FCount.theta_of_class`, `Formalism.L2.SG.Pf.PCount.zzplus_locF'`.



## CLOSURE (fourth pass, 9 Dec 2026)

Ledger remark before this pass: `res:P8.S5.R03.Ledger`, items (P1) global patching of partner frames (entry points `FrameGlobalPatching.frGlob_of_fstar`, `FStar.fStarC_of_int` 596, `FStar.betaInt_holds` 74; sub-engines `starExists2_holds` 92, `fwdC_of_loc` 55, `omega_part_holds` 40, `lprPart_holds` 147, `bwdC_of'''`, `bwdN_holds` 9, `bwdTerm'_holds` 29, `betaRat_holds` 9, `Uniq.uniqC_holds` 30, `patchC_holds` 18) and (P2) local partner lattice count (`LsDatumA.integralClosureRank_and_residueTrdegLe`, 1296).

Action: (P1) was taken first (smaller). Its Lean structure (pasted from the lookup tool):

```
[theorem] Formalism.L2.SG.Pf.FrameGlobalPatching.frGlob_of_fstar  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/FrGlobOfFstar.lean:21-23, dom=21)
    21| theorem frGlob_of_fstar (hA : FStarC Zd u u' F0 what₂) : Formalism.L2.SG.Pf.PCount.FrGlob Zd u u' F0 what₂ :=
    22|   frGlob_of Zd hA (patchC_holds Zd u u' F0 what₂)
```
```
[theorem] Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.fStarC_of_leaves'  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/FStarBwdBetaF.lean:27-33, dom=319)
    27| theorem fStarC_of_leaves' (hC : CtxP u u' F0 what₂) (hLP : LprPart Zd u u' F0 what₂)
    28|     (hRat : BetaRat Zd u u' F0 what₂) (hInt : BetaInt Zd u u' F0 what₂) : FStarC Zd u u' F0 what₂ :=
    29|   fStarC_of_route2 Zd (starExists2_holds Zd u u' F0 what₂ hC)
    30|     (fwdC_of_loc Zd hC.2.1 (omega_part_holds Zd u u' F0 what₂) (genXi_holds Zd) hLP)
    31|     (bwdC_of''' Zd hC (bwdN_holds Zd u u' F0 what₂) (bwdTerm'_holds Zd u u' F0 what₂) (bwdBeta'_of_leaves Zd hRat hInt))
    32|     (Uniq.uniqC_holds Zd u u' F0 what₂)
```

New notation paragraph (N12) and eight new lemmas `res:P8.S5.R03.L22`--`L29`, placed after `res:P8.S5.R03.L21` and before `res:P8.S5.R03.L6` (inside a `\begingroup\emergencystretch=4em ... \endgroup` to tame line breaks of long `\LeanRef`s).

### Items

| item / entry point | kind | Lean declarations read | action |
|---|---|---|---|
| (P1) assembly: `frGlob_of_fstar`, `frGlob_of`, `FStar.fStarC_of_route2`, `FStar.equiv_of_corr`, `FStar.frPart_eq` | (4) | all PROOF-READ (plus defs `FrGlob`, `FStarC`, `PatchC`, `GlobSet`, `StarExists2`, `FwdC`, `BwdC`, `UniqC`, `RelN`, `IsPartner`, `cls`, `Ctx`, `StarHyp`, `Coherent`, `frPart`, `locSet`, `LsDatumA.LocalCountHypotheses`, `unipotentFrameFixers`, `Moves`, `CntLocal.N0`, `CntLocal.NilradicalFlagMoved`, `CntLocal.EZ`, `MainNotions.S.Lat.NLam`, `IsAutLam` read) | written as `res:P8.S5.R03.L29`: (P1) follows from (Q1) StarExists2, (Q2) LocIn, (Q3) the conclusion of BwdTerm'+BwdBeta' (partner property of `nF'_2`) |
| `Uniq.uniqC_holds` (30) | (4) | PROOF-READ `Uniq.uniqC_holds`, `Uniq.rigid`, `Uniq.detGa'`, `Uniq.gz_atMat`, `Uniq.mem_unipotent_fixer_of`, `Uniq.unipotent_frame_fixer_props`; STATEMENT-READ `Uniq.det_blocks` | written as `res:P8.S5.R03.L22` (Gram determinant, rigidity) and `res:P8.S5.R03.L24` |
| `fwdC_of_loc` (55), part `n_move_holds` / `NMoveP.exists_move` | (4) | PROOF-READ `n_move_holds`, `NMoveP.exists_move` (full body), `FStar.fwdC_of`, `FStar.NMove`, `FStar.OmCls` | the unipotent move written as `res:P8.S5.R03.L23`; `fwdC_of` assembled in `L29`; the remaining part `LocIn` is open item (Q2) |
| `omega_part_holds` (40) | (4) | PROOF-READ `omega_part_holds`, `omPart_of`, `omCls_of_om`, `OmP.comb_eq`, `OmP.exists_om`, `OmP.om_unique`, `OmP.eq_zero_of_orth`, `modeMatrixDet_eq_adjointDet`, `omega_local_holds`, `omLoc_at`, `omega_representative_holds`, `OmR.pair_core`, `OmR.inv_dc`, `OmR.qu_dc`, `OmR.inv_eqv`, `OmR.qu_of_det`, `OmR.Inv`, `OmR.QU`; STATEMENT-READ `OmL.omL_eq`, `OmL.descend`, `OmR.sp_dc`, `Loc.HermSp.om`, `Loc.HermSp.om'`, `Loc.HermSp.Ident` | written as `res:P8.S5.R03.L28` |
| `patchC_holds` (18) | (2)+(4) | PROOF-READ `patchC_holds`, `patchC_of_full`, `patchC_of`, `locFullC_holds`, `LocalDenominators.latPatch_holds`, `LocalDenominators.exists_isLattice_eq_localLattice`; STATEMENT-READ `LocalDenominators.localLattice_eq_iff`, `card_pi_of_unique`, `PI.UnitaryGroupMassFormula.UJClassMass.interLocF`, `Loc.HermSp.IsSelfDual` | written as `res:P8.S5.R03.L25`; classical local-global principle for lattices, cited as `res:P3.S1.R17` and O'Meara, Introduction to Quadratic Forms, \S81, and stated to be proved from scratch in the Lean |
| `bwdN_holds` (9) with `BwdNA.main` (10) | (4) | PROOF-READ `bwdN_holds`, `BwdNA.main`, `BwdNA.stepB`, `BwdNA.stepW`, `BwdNA.stepD`, `BwdNA.glift`, `BwdNA.dual_sum`, `BwdNA.ext_top`, `BwdNP.exists_y`, `BwdNP.sd_of_loc`, `Host.exists_trace_one`; STATEMENT-READ `BwdNA.ext_lat`, `witt_extension_theorem`, `BwdNP.pair_int`, `BwdNP.memX`, `BwdNP.z_mem`, `BwdNP.unit_of_frame`, `BwdNA.SD`, `Loc.HermSp.Prim` | written as `res:P8.S5.R03.L26` (Eichler transitivity on self-dual lattices; Witt's theorem cited as `res:A.4.38`) and `res:P8.S5.R03.L27` |
| `bwdC_of'''` | (4) | PROOF-READ `bwdC_of'''`, `bwdC_of`, `BwdCut.mem_EZ_of`, `bwdPair_of''`, defs `BwdN`, `BwdTerm`, `BwdTerm'`, `BwdPair`, `BwdBeta`, `BwdBeta'` | assembled in `L29`; its leaves `BwdTerm'`, `BwdBeta'` are open item (Q3) |
| `starExists2_holds` (92) | (5) | PROOF-READ `starExists2_holds`, `starExists2_of_good`, `starExists2_of_parts`, `starFrameU_holds`, `FsLA.frame_la` (full body), `starGlob` (full body), `starIdentG` (full body), `cohGen_of`, `cohGood_of`, `locSet_eq_single`, `starCoh_of`, `starGenLoc_of_P`; STATEMENT-READ `starMinors_holds`, `FsLA.isom_ext`, `FsLoc.localLattice_preserves_cofinite`, `FsLoc.starPhi`, `CohU.GramInv`, `CohU.lat_eq_of_Lset`, `frameGenLoc_holds`, defs `CohGen`, `CohIota`, `CohGood`, `CohHyp`, `CohInt`, `CohDG`, `GlobGramNe`, `StarFrameU`, `starCompat` | still open as (Q1); not written for lack of room in this run; it also needs the local-global genericity criterion `frameGenLoc_holds` (34), which was not read |
| `lprPart_holds` (147) with `locIn_of_xi` (46) | (5) | STATEMENT-READ `locIn_of_xi`, `locIn_of'`, `locIn_of` (body), `LocInA.locSet_back`, `lprPart_holds`, `LprEx.lprPart_of_iota`, `lprPart_of'`, `lprPart_of` (body), `LprU.psi_unique`, `LprEx.lprExist_of` (body), `ScalarFramePf.gfacts_of`, `ScalarFramePf.identResp_lt`; defs `LocIn`, `LocPart`, `GenPart`, `GenXi`, `LprPart`, `LprExist` | still open as (Q2) |
| `bwdTerm'_holds` (29) | (5) | STATEMENT-READ `bwdTerm'_holds`, `bwdTerm'_of_gx`, `bwdTerm'_of'`, `btGen_of`, `rowLat_of_move`, `GenXiRev` | still open (part of (Q3)) |
| `betaRat_holds` (9) | (5) | PROOF-READ `betaRat_holds` (full body) | still open (part of (Q3)); not written since (Q3) cannot be closed in this run |
| `betaInt_holds` (74) | (5) | STATEMENT-READ `betaInt_holds`, `betaInt_of` (first half), `PinB`, `pinB_holds`, `LsetB`, `IotaB`, `BetaInt`, `BetaRat`, `ScalarOf`, `BHyp`, `OmB`, `W0₂`, `IotaC₂`, `Scalar₂`, `IsPair₂`, `BetaCore₂`, `betaCore₂_of` (body), `bwdBeta'_of_core` (body), `bwdBeta'_of_leaves` | still open (part of (Q3)) |
| (P2) `LsDatumA.integralClosureRank_and_residueTrdegLe` (1296) | (5) | STATEMENT-READ `integralClosureRank_and_residueTrdegLe`, `PCount.partnerCount_holds_all` (body); dominator tree listed | still open, unchanged text |

### Statement check of the new results (against the first Lean root on each `\Lean` line)

- `L22` (i): `Uniq.detGa'` states `(Ga T T' Z).det = (-1) ^ (D.R.rS + 1) * GZ T T' Z`; with `ga_gram` (used in `uniqC_holds`) `Ga` is the Gram matrix of `Sum.elim F0.fvec F'₂.fl.fvec`. The printed form is for flags `F,F'` (the Gram matrix of two frames); `gz_atMat` gives `GZ = Gpt` for `AtMat w Z`. (ii) is `Uniq.rigid` verbatim (family `v` with invertible Gram matrix, `X ≤ span v`, isometries `a b` fixing `X`, moving `X^⊥` into `X`, agreeing on `v`).
- `L23`: `NMoveP.exists_move` verbatim: hypotheses `Zhat F P = Zhat F Q`, `Gflag F Q ≠ 0`, condition `hom` quantified over `c` with `∀ a, S.hT (F.e a) (∑ b, c b • P.fvec b) = 0` (only the first `r_S` vectors), conclusion isometry fixing `F.fvec`, `P.fvec ↦ Q.fvec`, `(n-1) orth F.X ⊆ F.X`. `n_move_holds` adds the automatic `Xflag` condition, i.e. membership in `unipotentFrameFixers`.
- `L24`: `UniqC` (hypotheses `Ctx γ Z`, `StarHyp`; only `ZhatL (lf D F0) F'₂ = Z` and `Ctx` are used in the proof, so the printed statement assumes only `Ẑ(F'_2)=Z` besides the context; this is the Lean statement with an unused hypothesis dropped, a correctly proved stronger form).
- `L25`: (ii) is `LatPatch` (∃! lattice with prescribed `lattice₂`); (i) is `exists_isLattice_eq_localLattice`; (iii) is `patchC_of` + `card_pi_of_unique`, and the application to local sets is `locFullC_holds`/`patchC_holds` (`PatchC`).
- `L26`: `BwdNA.main` verbatim, with `SD` spelled out; the trace-one element is a hypothesis `htr` of `main`, discharged in `bwdN_holds` by `Host.exists_trace_one`; the printed lemma uses the host field's element directly (the lemma is only applied in `V` over the host field).
- `L27`: `BwdN` (∃ n ∈ unipotentFrameFixers, n '' Λ₂ = γ.lam) under `CtxP`, `Ctx γ Z`, `StarHyp`, `Λ₂ ∈ GlobSet`.
- `L28`: (ii) is `OmPart` (= `OmCls F0 F'₂ F'`); (iii) combines with `NMove`; the determinant claims are `OmDet`; (i) is the combination of `OmLoc` and `OmRep` made in `omPart_of`.
- `L29`: (Q1) = `StarExists2`, (Q2) = `LocIn` (with `IsRowReps` from the standing data), (Q3) = `IsPartner γ Z (mapL n … (liftF F'₂))` for all `n` with `n '' Λ₂ = γ.lam` (this is what `bwdC_of'''` derives from `BwdTerm'` and `BwdBeta'` via `mem_EZ_of` and `bwdPair_of''`, for an arbitrary such `n`); conclusion `FrGlob` (= (P1) of `L21`), and the bijection is `equiv_of_corr` read in the inverse direction.

### DELEGATED TO THE FORMALIZATION (fourth pass)

- `Formalism.L2.SG.TermLoc.locH` — STATEMENT-READ — definition pointer for the canonical local spaces.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.OmP.exists_om`, `...OmP.om_unique` — PROOF-READ — solving an invertible linear system.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.frPart_eq` — PROOF-READ — unfolding of definitions.
- `Formalism.MainNotions.S.Loc.HermSp.Ident` — STATEMENT-READ — definition pointer for the cross-vector clause.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.Uniq.detGa'` — PROOF-READ — block determinant computation.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.Uniq.gz_atMat` — PROOF-READ — leading minors under unitriangular factors.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.NMoveP.exists_move`, `...n_move_holds` — PROOF-READ — pointers attached to the construction written in `L23` (only the bookkeeping is delegated).
- `Formalism.L2.SG.Pf.LocalDenominators.exists_isLattice_eq_localLattice` — PROOF-READ — approximation at one place (method stated).
- `Formalism.L2.SG.Pf.LocalDenominators.localLattice_eq_iff` — STATEMENT-READ — comparison of completion and localisation of lattices (standard).
- `Formalism.L2.SG.Pf.LocalDenominators.latPatch_holds`, `Formalism.L2.SG.Pf.FrameGlobalPatching.patchC_of`, `...card_pi_of_unique`, `...locFullC_holds`, `...patchC_holds` — PROOF-READ (card_pi_of_unique STATEMENT-READ) — local-global principle (classical) and cardinality of a product with cofinitely many singleton factors.
- `Formalism.BasicNotions.Host.exists_trace_one` — PROOF-READ — `c=(1+\sqrt{-d})/2`.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.BwdNA.dual_sum`, `...BwdNA.glift` — PROOF-READ — extension of functionals/lifts through projective quotients over a Dedekind domain.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.BwdNA.stepB`, `...stepW`, `...stepD`, `...main` — PROOF-READ — pointers attached to the argument written in `L26`.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.BwdNP.unit_of_frame` (STATEMENT-READ), `...BwdNP.sd_of_loc` (PROOF-READ), `...BwdNP.memX` (STATEMENT-READ), `...BwdNP.z_mem` (STATEMENT-READ), `...BwdNP.pair_int` (STATEMENT-READ), `...BwdNP.exists_y` (PROOF-READ), `...bwdN_holds` (PROOF-READ) — local-to-global transfer of membership, integrality and self-duality (method stated in `L27`).
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.modeMatrixDet_eq_adjointDet` — PROOF-READ — determinants via the minor identity at one place.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.OmL.omL_eq` (STATEMENT-READ), `...OmL.descend` (STATEMENT-READ), `...omLoc_at` (PROOF-READ), `...omega_local_holds` (PROOF-READ) — localisation of the cross vector and descent of `X`.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.OmR.inv_dc`, `...OmR.qu_dc`, `...OmR.inv_eqv` — PROOF-READ — invariance along the generating relation of flag classes.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.OmR.pair_core`, `...omega_representative_holds` — PROOF-READ — pointers attached to the argument written in `L28` Steps 3–4.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.OmP.comb_eq`, `...omCls_of_om`, `...omPart_of` — PROOF-READ — linear algebra in `span(f')`.
- `Formalism.HermitianLatticesTheory.isomAct_lattice` — STATEMENT-READ — image of a lattice under a linear automorphism is a lattice.
- `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.fwdC_of`, `...bwdC_of'''`, `...equiv_of_corr`, `...fStarC_of_route2`, `Formalism.L2.SG.Pf.FrameGlobalPatching.frGlob_of`, `...frGlob_of_fstar` — PROOF-READ — assembly.

All 66 Lean names on the new `\Lean` lines and in the new `\LeanRef`s, and the `\texttt` names in the rewritten Ledger remark, were checked against `decls.sqlite` (script `build/scratch_close4_P8_S5_a/check_refs.py`).

### Other edits
- Intro paragraph of the section, first paragraph of the proof of `L21`, the cut-datum paragraph and item (C5) in the proof of `L6`: rewritten to cite `L29` and the open items (Q1)–(Q3), (P2).
- `res:P8.S5.R03.Ledger`: rewritten; (P1) replaced by (Q1), (Q2), (Q3) with entry points and sizes; (P2) unchanged.

### Build
`python build_section.py .../P8_S5_a.tex --name P8_S5_a_close4`: OK, 58 pages (47 before), 0 undefined control sequences, 0 multiply defined labels, 9 overfull boxes > 10pt (max 40pt, in text of earlier passes), 23 distinct undefined references, all present in `label_index.tsv`; file is pure ASCII with CRLF line ends.


## REFEREE 4 (independent referee, 9 Dec 2026)

Scope: the 20 results listed for this file (L14-L20 added by pass 3; L10, L11, L13 proof changed by pass 3; L21-L29, L6 changed or added by pass 4). Every Lean declaration below was read with `rhq.py sig/src/file` or `rhx.py deps`; quoted Lean is pasted from that output. All `\Lean`/`\LeanRef` names of the 20 results were checked to exist (script `build/scratch_referee4_P8_S5_a/check_refs.py`, outputs `refs_rest.tsv`); the declaration sizes quoted in `res:P8.S5.R03.Ledger` were rechecked (script `ledger_sizes.py`) and are exact.

### Finding R4-1 (N12, affects the meaning of L27, L28, L29 and of (P1) in L21): sign twists of the local frames omitted
Lean read: `Formalism.L2.SG.TermLoc.locTerm` (STATEMENT-READ, definition), `Formalism.L2.SG.TermLoc.sgnP`, `Formalism.L2.SG.TermLoc.sgnP'` (STATEMENT-READ), `Formalism.L2.SG.Pf.PCount.tLoc`, `Formalism.L2.SG.Pf.PCount.locF'`, `Formalism.L2.SG.Pf.PCount.locSet`, `Formalism.L2.SG.Pf.PCount.FrGlob` (STATEMENT-READ).
```
   150| def sgnP (p : PlF D) (a : Fin (D.R.rS + 1)) : (D.s.atP p).Ep :=
   151|   match (D.s.atP p).split with
   152|   | some sg => sg.e.symm ((-1) ^ (D.R.rS - a.val), 1)
   153|   | none => 1
   157| def sgnP' (p : PlF D) (b : Fin (D.R.rS + 1)) : (D.s.atP p).Ep :=
   158|   match (D.s.atP p).split with
   159|   | some _ => sgnP D p b
   160|   | none => (-1) ^ (D.R.rS - b.val)
   218| def locTerm (Z : LocDat D) (p : PlF D) (Λ : Submodule (𝓞 D.host.E) (VS D).V) {T T' : D.host.E}
   219|     (F : LFlag (VS D) D.R.rS T) (F' : LFlag (VS D) D.R.rS T') (Tn T'n : ℕ) :
   220|     Loc.Term (Vp D p) (Z.M p) D.R.rS where
   221|   abelian₂ := lattice₂ D Z.M p Λ
   222|   f a := (sgnP D p a * frFac Z.δ p a) • baseChange₂ D p (frame F a)
   223|   f' b := (sgnP' D p b * frFac Z.δ p b) • baseChange₂ D p (frameAct (frame F') (admXi D Λ F F')⁻¹ b)
   424| def tLoc (p : PlF D) (γ : TermDef.Term D u u' F0 what₂) : Loc.Term (Vp D p) (Zd.M p) D.R.rS :=
   425|   locTerm Zd p γ.lam (lf D F0) (repF γ) (Tu D u) (Tu D u')
   427| def locF' (p : PlF D) {T' : D.host.E} (F' : LFlag (VS D) D.R.rS T') : Fin (D.R.rS + 1) → Vp D p :=
   428|   fun b => (TermLoc.sgnP' D p b * frFac Zd.δ p b) • baseChange₂ D p (frame F' b)
```
(N12) said the local frames are the images under the base change "multiplied by the unit frame factors of (N7)", omitting the signs `sgnP`, `sgnP'`. The local sets, reference data and global set of (N12), hence the printed meaning of L27-L29 and of the open items (Q1)-(Q3), were not those of the Lean. The lemmas stay true (their proofs use only that the factors are units). Change: (N12) now states the signs epsilon_v(a), epsilon'_v(b) and cites `locTerm`, `sgnP`, `sgnP'`, `locF'`.

### Finding R4-2 (L21, statement): object used before its definition
`res:P8.S5.R03.L21` (P1) speaks of "the localisation t_{1,v} of the chosen normal representative" and "the localisation f'_{2,v}", defined only in (N12) after the lemma (Lean `FrGlob` uses `tLoc` and `locF'`, quoted above, and `locH`). Change: a parenthetical pointer to (N12) added in (P1). Otherwise (P1) = `FrGlob`, (P2) = `FamilyLocalModel` at the family's models with `f₂ = t₁.f`, (C5) = `LsDatumB.PartnerCount` (all STATEMENT-READ).

### Finding R4-3 (L24, statement): hypothesis narrower than the Lean
Lean read: `FStar.UniqC` (STATEMENT-READ), `FStar.Uniq.uniqC_holds` (PROOF-READ), `FStar.RelN`, `FStar.IsPartner`, `FStar.cls`, `CntLocal.N0`, `CntLocal.NilradicalFlagMoved` (STATEMENT-READ).
```
   119|       ∀ F' F'' Λ₂ Λ₃, IsPartner γ Z F' → IsPartner γ Z F'' → RelN γ F'₂ F' Λ₂ → RelN γ F'₂ F'' Λ₃ →
   120|         (Λ₂ = Λ₃ ↔ cls γ Z F' = cls γ Z F'')
   434|       have hZ' : Formalism.MainNotions.S.Zhat F0 F'₂.fl = Z := hS.1
```
Λ₂, Λ₃ are arbitrary `Submodule (𝓞 D.host.E) (VS D).V`; of `StarHyp` only `hS.1` is used (the paper's dropping of the other clauses is a correctly proved stronger form). The paper said "Λ_2, Λ_3 lattices". Change: "O_E-submodules of V (for instance lattices)".

### Finding R4-4 (L16 proof, minor): the subgroup C_Z was described loosely and the lift was unexplained
Lean read: `Formalism.L2.SG.Pf.ZsVolCut.stZSet`, `...CZ` (STATEMENT-READ), `ZsVolAct.MoveCZ`, `ZsVolAct.OntoCZ` (STATEMENT-READ), `TupActB.moveCZ_holds` (PROOF-READ), `TupAct.moveCZ` (deps read: `TupAct.lift_move`, which uses `TupOnto.nLamOnto_holds`), `StabIntSh.EntryShape` (STATEMENT-READ).
```
    23| def stZSet (Z L : PairVal.MatR D) : Set (PairVal.GLR D) :=
    24|   {a | ∃ a' : PairVal.GLR D, (a : PairVal.MatR D) = L⁻¹ * (a' : PairVal.MatR D) * L ∧ IsLoUni (a' : PairVal.MatR D) ∧
    25|     ∃ b : PairVal.MatR D, IsUpUni b ∧ (a' : PairVal.MatR D) * ZhatOM Z * b = ZhatOM Z ∧
    26|       ∀ p : PlF D, ∃ l ρ : Matrix (Fin (D.R.rS + 1)) (Fin (D.R.rS + 1)) (D.s.atP p).Ep,
    27|         Formalism.MainNotions.S.TieN.IntLow (M p) l ∧ Formalism.MainNotions.S.TieN.IntUp (M p) ρ ∧
    28|         ∀ Z' : PairVal.MatR D, CntLocal.ZZP (M := M) δ u u' p (ZhatOM ((a' : PairVal.MatR D) * ZhatOM Z' * b)) =
    29|           l * CntLocal.ZZP (M := M) δ u u' p Z' * ρ}
    31| def CZ (Z L : PairVal.MatR D) : Subgroup (PairVal.GLR D) := Subgroup.closure (stZSet M δ u u' Z L)
```
(`ZhatOM Z = Z * Sg`, `AtPt.zhatOM_eq`.) The paper said the local normalisations of A', B' "preserve the local lattice integrality conditions". Change: the generating condition now reads (A'Z'S_±B'S_±)_v = ℓ_v Z'_v ρ_v with ℓ_v ∈ U^-(R_v), ρ_v ∈ U^+(R_v) for all Z'; the lift to N_Λγ(F_0) × N_Λγ(F') is tied to the Levi/Eichler construction of L18(ii) (`lift_move`, `nLamOnto_holds`); a local `\emergencystretch` group was put around that paragraph (layout only).

### Finding R4-5 (L18(ii) proof, minor): why F_2 lies in E_Z(Λ_γ) was not said
Lean read: `TupOnto.repAtTup_of_glob` (PROOF-READ), `TupLift.repAtTup_of` (PROOF-READ), `TupLift.modG_lift`, `Closed.TermStable_holds`, `Closed.TermFun_holds` (STATEMENT-READ).
```
   222|   · refine ⟨fun a b hab => Matrix.one_apply_ne (ne_of_lt hab).symm, fun a => Matrix.one_apply_eq a, fun b => ?_⟩
   223|     rw [frameAct_one', hf2 b]
   224|     exact modG_lift hT' p₁.1 p₁.2.2.1 hFΛ hν.1 hm' hνF hmF' htie
   225|       (fun c => by have := hadm₁.2.2 c; rwa [frameAct_one'] at this) b
   226|   · exact (hFun.2.2.2.1 ⟨F₁, p₁⟩ ⟨F2, pd2⟩ hdc).1 hgen₁
```
Change: one sentence: the term, genericity and frame conditions are class invariants (`TermStable_holds`, `TermFun_holds`) and admissibility with witness 1 follows from that of F_1 and the congruence N ≡ M' (`modG_lift`).

### Results checked and found in order (no change)
- L22 (`FStar.Uniq.detGa'`, `gz_atMat`, `rigid`, `CntLocal.Ga`, `CntLocal.GZ`, `CntLocal.ga_gram`, `Uniq.det_blocks`: STATEMENT-READ and PROOF-READ). The expansion (det = det Z det W - ab D_r(Z) D_r(W) for the corners a, b) was redone by hand.
- L23 (`FStar.NMoveP.exists_move`, `FStar.n_move_holds`, `FStar.NMove`, `FStar.unipotentFrameFixers`: STATEMENT-READ; argument checked step by step: injectivity of A, im A = ker ℓ, isometry, (n-1)X^⊥ ⊆ X).
- L25 (`FrameGlobalPatching.PatchC`, `patchC_of`, `patchC_of_full`, `patchC_holds`, `LatPatch`, `LocFullC`, `locFullC_holds`, `card_pi_of_unique`, `LocalDenominators.latPatch_holds`, `localLattice_eq_iff`, `exists_isLattice_eq_localLattice`, `GlobSet`, `TermLoc.lattice₂`: STATEMENT-READ / PROOF-READ).
- L26 (`FStar.BwdNA.main`, `stepB`, `stepW`, `stepD`, `glift`, `dual_sum`: PROOF-READ; the identity <v+Bv,v'+Bv'>-<v,v'> = (1-c-c̄)σ(v,v') was redone).
- L27 (`FStar.BwdN`, `FStar.bwdN_holds`, `BwdNP.sd_of_loc`, `BwdNP.unit_of_frame`, `memX`, `z_mem`, `pair_int`, `exists_y`: PROOF-READ).
- L28 (`FStar.OmPart`, `OmDet`, `OmLoc`, `OmRep`, `omPart_of`, `modeMatrixDet_eq_adjointDet`, `omega_local_holds`, `omLoc_at`, `OmL.omL_eq`, `OmL.descend`, `omega_representative_holds`, `OmR.pair_core`, `OmR.inv_dc`, `OmR.qu_dc`, `OmP.comb_eq`, `omCls_of_om`: PROOF-READ). The statement combines `OmDet`, `OmLoc`, `OmRep`, `OmPart` and `NMove`: a correctly proved stronger form.
- L29 (`FStar.StarExists2`, `FwdC`, `BwdC`, `LocIn`, `BwdTerm'`, `BwdBeta'`, `BwdPair`, `fwdC_of`, `bwdC_of'''`, `bwdPair_of''`, `equiv_of_corr`, `fStarC_of_route2`, `FStarC`, `frGlob_of`, `frGlob_of_fstar`, `fStarC_of_int`, `fStarC_of_beta`, `fStarC_of_leaves'`: STATEMENT-READ / PROOF-READ). (Q3) as printed is the conclusion `IsPartner γ Z (mapL n (liftF F'₂))` that `bwdC_of'''` derives from `BwdTerm'` and `BwdBeta'`.
- L6 (`DataCut.RowsDatumP`, `Coef.rowsDatumP_of_deep`, `Pf.UnramOff`, `Pf.Restricted`, `DataCut.PartnerSumC`, `DataCut.FiberCntC`, `CntLocal.Formula`: STATEMENT-READ). The hypothesis `(VS D).SigOK` of `RowsDatumP` holds for every point (`PI.TermsAtPtFiniteW.sigOK_holds`, already said in the proof of L9).
- L14 (`PairVal.NormRepExists`, `PairVal.NormRep`, `PCount.normRepExists_ctx`, `PCount.EligRel`, `eligRel_holds`, `DataCut.EligAt`, `TermDef.AtPt`: STATEMENT-READ); L15 (`Coef.PhaseProd`, `PairVal.PhaseWellDef`, `PairVal.phaseAt`, `PairVal.phasePair`, `PairVal.psiInf`, `Coef.yT`: STATEMENT-READ); L16 (`LsDatumB.CoefProd`, `Coef.VolProd`, `Coef.VolIdxProd`, `ZsVolCut.volIdxProd_of`: STATEMENT-READ / PROOF-READ); L17 (`PCount.Exist`, `LsDatumB.Rst`, `LsDatumB.IsLCls`, `PCountEx.exist_holds`: STATEMENT-READ); L18 (`FCount.FibSum`, `PCount.SumFr`, `FibPart.TupFun`, `FibPart.RepAtTup`, `FibPart.OrbZT`, `FibPart.Pre`, `TupGlobApprox.stabApprox`: STATEMENT-READ); L19 (`FCount.DensTh`, `Coef.GaPlusTh`: STATEMENT-READ); L20 (`LsDatumB.FiberCount`, `FCount.nuNotCls_of`: STATEMENT-READ / PROOF-READ); L21 (`Pf.partnerCount_holds`, `PCount.partnerCount_ctx`, `PCount.CtxP`, `PCount.IntGenP`, `PCount.Tau1`, `PCount.PartnerIsomorphismCount`, `ThinScalesBound.T2`, `FamilyLocalModel`, `FrameK`, `LsDatumA.LocalCountHypotheses`, `Loc.HermSp.Ident`, `Loc.Model.Mat`, `nIso`, `nIsoBA`: STATEMENT-READ).
- L10, L11, L13: proofs compared with the 2 Dec text; the new (N9) objects are used consistently; no gap found.

### Build
`python build_section.py ".../P8_S5_a.tex" --name P8_S5_a_ref4`: OK, 58 pages, 0 undefined control sequences, 0 multiply defined labels, 7 overfull boxes > 10pt (max 40pt; 9 before), 23 distinct undefined references, all in `label_index.tsv`. The script's "ERROR: ![]..." line is the content dump of an underfull box in the proof of L28 (log line 992), not a TeX error; it was there before this pass. File pure ASCII, CRLF kept.
