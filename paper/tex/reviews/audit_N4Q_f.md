# Audit N4Q_f (proof-level check only)

Scope: no statement in scope (results_audited = 0). Proof-level check of the passages changed between 2 Dec (build/before_stageB) and now, for 24 results in P10_S4_a, P10_S4_b, P10_S5_a, P10_S5_e, P10_S6_a. Each changed passage was diffed sentence by sentence (scratch script build/scratch_audit_N4Q_f/pdiff.py) and checked against the Lean proof bodies; every new or changed \LeanRef was looked up.

Files changed: sections/P10_S4_a.tex, sections/P10_S5_a.tex, sections/P10_S5_e.tex. Recompiled as P10_S4_a_audit4, P10_S5_a_audit4, P10_S5_e_audit4: 0 undefined control sequences, 0 multiply defined labels each. No statement was changed.

## Table

| id | first Lean root | verdict (proof) | what differed / what was checked | what I changed |
|---|---|---|---|---|
| res:P10.S4.R01 | UpperTheory.Gal.G3.vFin_holds | OK | (a) new AdicKer argument (preimages of x_{b+a}, finite inverse limits, ker = l^b H) matches AdicKer_of; AdicFin_of lifting matches. (b) new conjugation-of-cover + uniqueness-of-splitting-cover-operator argument matches hopGal_of = comm_of_conj o OpConj o OpUniq (math checked: c' = sigma_Z^{-1} o c, sigma'_j = sigma_Y^{-1} o sigma_j). (c) trace identities correct. | none |
| res:P10.S4.R04.L1 | UpperTheory.Gal.TranscendenceTraces.wtPt_holds | OK | (a) base change along p o z, indicator of v_0, ptOne: matches wtExt_of line by line. (c) choice of Omega_0, pt(v o y) = z: correct. | none |
| res:P10.S4.R04.L2 | UpperTheory.Gal.TranscendenceTraces.wtNormal_holds | OK | composition order fixed to sigma_j o x = z, matching Counts (`x ≫ σ j = z`); finitely many values of phi over affine U_0: correct. | none |
| res:P10.S4.R04.L3 | UpperTheory.Gal.TranscendenceTraces.trChar_holds | OK | new exactness sketch for Phi matches LocFinSec / LocFinGeo (local section of an etale surjective cover over a finite pullback); strict-Henselisation argument correct. | none |
| res:P10.S4.R04 | UpperTheory.Gal.TranscendenceTraces.all_holds | OK | trace splitting via (b) (b proved from L1, L3 only, b_Y = p' finite): no circularity, consistent with trSplitQ_of using corrEqQ; image factorisation finiteness argument correct; trLin_holds / trRel_holds pointers exist and match. | none |
| res:P10.S4.R02 | UpperTheory.Gal.Int.Geo.repEx_holds | OK | configuration-space Galois closure + trace splitting = Galois splitting-cover operator, equal to h_g by hopSpec (HopSpec: hop is IsCorrOp and = tr o pull t); continuity of rho(sigma)^{-1}: fine. | none |
| res:P10.S4.R05.L1 | UpperTheory.Gal.Mod.esGen_holds | REPAIRED (pointer) | Order fixed to galMap(sigma-bar) o Fr = absFrob, matching FrEx (`Fr ≫ galMap kb t τ = absFrob`); baseFacts/nwtOne/corrPull use matches esGen. But "(absFrob)^* = tr_{id,1} = id ... by uniqueness in L3(b)" cites a uniqueness that the statement of L3(b) does not contain. | pointed instead to the characterisation of tr_{p,w} by derived lifts established in the proof of L3(b) (\LeanRef trChar_holds) plus tr_{id,1} = id from L3(b) |
| res:P10.S4.R05 | UpperTheory.Gal.Mod.esStep_holds | OK | t_{g(delta)} = a(delta) o s_{g(delta)} matches Cover.fix (`H.t g = H.s g ≫ a δ`) and R13; new lies-over chain with u_{j,Omega} of degree m_j matches Cover.Lies; pushforward/base-change computation correct. | none |
| res:P10.S4.R06 | UpperTheory.Gal.Seam.HT.htSpecGood | OK | descent of r to L' via left inverse of M; restriction of scalars embeds into (sum R_nu)^{[L':Q_l]}: correct (exists_model_of_mem, subAdm, isCrysAt_of_sub exist and match). | none |
| res:P10.S4.R07 | UpperTheory.Gal.Seam.crysStep_holds | OK | preimages u_r of v_r under injective pi'^*, finite support: correct (negVan, matIn_holds, matInS exist). | none |
| res:P10.S4.R08 | UpperTheory.Gal.Int.Geo.jumpStep_holds | OK | new explicit Hodge-Tate eigenbasis construction from B_dR checked step by step (jumps, independence via A.10.7(a), idempotent splitting, coordinate projection, relation only for sigma in G_{L''}); matches GlobalTheory.T.deRham_exists_hodgeTate_eigenbasis (relation for g in G_K with g in G_{K'}, K' >= K, LL; multiplicities = multV = jumps of the tau-component). lowCov_holds, tate_no_twisted_invariants_complexPadic exist and match. | none |
| res:P10.S4.R09 | UpperTheory.Ru.crystallineComparison.normOfPt' | OK | l != 0 in K, d_j = 0 case, generic point of Y \ Y[1/pi]: correct. | none |
| res:P10.S5.R05.L1 | GlobalTheory.T.exists_finiteCover_projSpace_reduced_fibre_origin | REPAIRED (wording) | construction matches exists_jet_forms (m = card S + 1, n = m + m, induction on k with `(k : ℕ∞) ≤ Order.coheight x`) and hB (at most one bad c_l). The new text used "coheight" in the sense of the Lean specialisation order, i.e. codimension, the opposite of the usual commutative-algebra meaning (coht p = dim A/p); read in the usual sense the induction claim is false. | rewrote the induction sentence and the final contradiction in terms of codimension in Z |
| res:P10.S5.R05.L2 | GlobalTheory.T.exists_hodge_cohomology_equiv_cech_differentials | OK | torsion-freeness, sign rule of sigma^*, notation c_*: fine. | none |
| res:P10.S5.R05.L4 | UpperTheory.etaleCorrespondence_local_parameters_statement | OK | new Q, Q' and formally-etale lifting argument checked: (Q A_y)_{jk} = delta_k(c_2^# t'_j) = (M Q)_{jk}, Q Q' = I. | none |
| res:P10.S5.R05.L5 | GlobalTheory.T.complementaryModule_standardOpens_iff | OK | omega_{A_I} membership iff P y in A_I; s unit in A_I: correct. | none |
| res:P10.S5.R05.L8 | UpperTheory.Cb.exists_chart_lift_of_finite_cover | REPAIRED + LEDGER | Checked: m_{j,j} by dual basis and m_{i,j} rescaling (Acts constant becomes prod xi_l/xi_i), minors kappa_L independent of i, Step 3 formula equals LCupRel (`δ(cupE (ext0 a) γ - ext0 w) = (-1)^(q+1) • (join … - (-1)^p • edge1 w)`), Step 3 descent = EdgeInj/EdgeB, Step 4 (d = 0, rho kills omega_{A_{I'}}). Faults: (i) the reason given for Koszul exactness ("multiplying by the unit (xi_i/xi_j) (x) 1 ... M_{I,J} projective over A_{j} (x) A_{j}") is wrong when j is not in I (that element is not in the coefficient ring); (ii) edge_2 used without definition (edge_1 defined only in Step 2); (iii) the Step 1 congruence and the Step 2 comparisons are outlines with undefined bicomplexes and unstated Koszul-Cech principles. | (i) replaced the reason: r_1..r_d regular on A_{i} (x) A_{j} (quotient A_{j}[(xi_i/xi_j)^{-1}] of dim d) and M_{I,J} flat over it; (ii) defined edge_1, edge_2 at first use; (iii) added remark "Ledger" (rem:P10.S5.R05.L8.ledger) with Lean entry points |
| res:P10.S5.R05 | UpperTheory.Cb.lefschetz_fixedPoint_finite_etale_correspondence | OK | derivation of hypothesis (5) via b_0 and unit multiplier: correct. | none |
| res:P10.S5.R19.L2 | UpperTheory.Gal.Int.Geo.Plan.pack | OK | s_omega, N_omega notation matches P10_S3_c; coset set K_j/K(N) matches pKSNice; item (5) and Step 2 consistent with R13 and L1(b)(ii). | none |
| res:P10.S5.R19.L3 | UpperTheory.Gal.Int.Geo.Pack.rep | REPAIRED (citation use) | R14(b) hypotheses with shift -m and the Q_0 bookkeeping for (3) correct. In (1), the text claimed R14(c)(iii) yields tau = iota^{-1} o tau_1 with multiset containing {s - lambda_{1,s}}; the printed R14(c)(iii) only gives some bridge, some induced tau and a lacunary set of a distinct integers (the specific tau is in the Lean proof richOf). | conclusion of (1) now taken exactly from printed R14(c)(iii) (lacunary set of a integers), de Rham from (3); tau = iota^{-1} o tau_1 kept as a parenthetical attributed to \LeanRef richOf |
| res:P10.S6.R01 | GlobalTheory.HodgeTateCochar.mem_closure_of_jumps | OK | 1 (x) g is L'-linear, intertwines, maps tau'-piece to tau_2-piece; K_1-independence of omega_lambda z_i and dimension bound MS <= SN; filtration exhaustive/separated; pi_coord properties: all correct. | none |
| res:P10.S6.R02 | UpperTheory.Gal.Int.Div.senWLac_holds | OK | N = 0 case; inverse of 1 + eps: trivial edits, correct. | none |

proofs_checked = 22 (listed results whose proofs changed and were checked; all 22 listed results). Repairs: 4 (P10.S4.R05.L1, P10.S5.R05.L1, P10.S5.R05.L8, P10.S5.R19.L3). Ledger: P10.S5.R05.L8.

## Details with pasted Lean

### res:P10.S4.R05.L1 (pointer)

`UpperTheory.Gal.Mod.frobTors` (proof uses the derived-lift characterisation):
```
   155|   have e1 := (TranscendenceTraces.trChar_holds m 0 (𝟙 X) (Wt.const X 1) (TranscendenceTraces.wtLin_holds.2.2 (𝟙 X) 1) hm).2.2 _
   156|     (fam_sums m p f hp h hm) k
```
`UpperTheory.Gal.TranscendenceTraces.TrChar`:
```
   283| def TrChar : Prop := ∀ (q : ℕ) [NeZero q] (i : ℤ) {Z S : Scheme.{0}} (p : Z ⟶ S) [IsFinite p] (w : Wt Z), IsWt p w →
   284|   IsUnit (q : Γ(S, ⊤)) → (trFam p w q i).Over (tr0 p w q i) ∧ (trFam p w q i).Sums w ∧
   285|     ∀ τ : Fam p (res _ (tw q i)) (res _ (tw q i)), τ.Sums w → ∀ n, tr p w q n i = τ.op n
```
The statement of res:P10.S4.R04.L3 (b) has no uniqueness clause; the characterisation is in its proof (trChar_holds, opEq_holds). FrEx order, confirming the new text:
```
    33|     ∃ Fr : geom kb t ⟶ geom kb t, Fr ≫ pullback.snd _ _ = pullback.snd _ _ ∧ Fr ≫ galMap kb t τ = absFrob _ p f hp h ∧
```

### res:P10.S5.R05.L1 (wording)

`GlobalTheory.EtProj.Jets.exists_jet_forms`:
```
   462|   have hcoh : ∀ x : X, Order.coheight x ≤ d := fun x => GlobalTheory.AffineCover.coheight_le_of_smooth p inferInstance x
   463|   set m := S.card + 1 with hm
   464|   set n := m + m with hn
...
   509|   have key : ∀ k, k ≤ d → ∃ c : Fin k → vanS ι S n,
   510|       (∀ i, genericPoint X ∈ fOpen ι (c i).1) ∧
   511|       (∀ x : X, x ∉ Simg → (∀ i, x ∉ fOpen ι (c i).1) → (k : ℕ∞) ≤ Order.coheight x) ∧
```
Here Order.coheight is taken in the specialisation order of the scheme (generic point on top), so it is the codimension of x; the paper's "coheight" read with the usual meaning (dim A/p) would say the common zero locus has dimension >= d. Text now says codimension.

### res:P10.S5.R05.L8 (reason for Koszul exactness; Ledger)

`UpperTheory.Gal.productCup_of_system.KoszulColumns.r_formula` and `r_mul_v`:
```
    24| private lemma r_formula (i j a : Fin (d + 1)) :
    25|     T.r n11 T.mu i j (toLex (a, j)) =
    26|       ((T.X a * (T.X i)⁻¹ : Sˣ) : S) - ((T.X j * (T.X i)⁻¹ : Sˣ) : S) * ((T.Y a * (T.Y j)⁻¹ : Sˣ) : S) := by
```
```
    75| private lemma r_mul_v (i j a : Fin (d + 1)) :
    76|     T.r n11 T.mu i j (toLex (a, j)) * ((T.X i * (T.X j)⁻¹ : Sˣ) : S) = T.r n11 T.mu j j (toLex (a, j)) := by
```
The unit X_i X_j^{-1} lives in the ambient ring S (all xi invertible), not in the coefficient ring of M_{I,J} when j is not in I; the Lean combines it with a localisation step (`loc_step`, powers of (x j / x i) (x) 1 move M (insert j I) J into M I J). The paper now gives a self-contained reason (regular sequence on A_{i} (x) A_{j}, flatness of M_{I,J}).

Step 3 formula confirmed by `lCupRel_of`:
```
   348|   have hdY : ∀ v, GlobalTheory.DI.delta (cupE μ (ext0 (κ := ι) a) γ - ext0 (κ := ι) w) v =
   349|       (-1 : ℤ) ^ (q + 1) • ((join μ a fun J => γ (uni ∅ J)) - (-1 : ℤ) ^ p • edge1 (κ := ι) w) v := by
```
Ledger entry points (all exist): `zEx_of`, `zAct_of` (uses `PTheta`, `PCmp`), `zId_of` (with `rCupTop_of`), `yBig_of`, `yCmpT_of`, `yCmpG_of` (with `K3` from `koszulThree_of_det`), `yMain_of`, and the Koszul-Cech principles `KoszulCocycleExistsWithPrescribedComponent`, `KoszulBoundaryOfComponentMemIdeal`, `CechKoszulSystemCocycleGluing`, `CechKoszulSystemBoundaryCriterion`, `FiltrationBoundaryCriterion` (namespace UpperTheory.Gal.productCup_of_system). The congruence being outlined is `ZAct`:
```
   174| def ZAct : Prop := ∀ (F K : Type) [Field F] [Field K] [Algebra ℂ F] [Algebra ℂ K] [Algebra F K] [IsScalarTower ℂ F K] (d : ℕ)
   175|   (x : Fin (d + 1) → Fˣ), IsFinCover ℂ K (xv x) → ∀ (τ : DR ℂ K →ₗ[K] K), IsTop ℂ K (xv x) τ → ∀ (ρ : F →ₗ[ℂ] ℂ), IsRes ℂ (xv x) ρ → ∀ (a p : ℕ), a ≤ d → ∀ c ∈ ((sysZ K x a).cx n11 (sysZ K x a).mu).Z (d + 2), IsDiag K x τ a c →
   176|   ∀ α ∈ (omCx (rB ℂ K (xv x)) a).Z p,
   177|   α - (fun J => resP (DR ℂ K) ρ (∑ i, muP F K τ (top c (uni (Finset.univ.filter (· ≤ i)) J)) (α (Finset.univ.filter (i ≤ ·))))) ∈
   178|     (omCx (rB ℂ K (xv x)) a).B p
```

### res:P10.S5.R19.L3 (use of R14(c)(iii))

`UpperTheory.Gal.Int.Geo.richOf` (the specific tau is a choice made inside this proof):
```
    55|   let τ₀ : E →+* Om l := ι.symm.toRingHom.comp τc
...
    76|   exact ⟨P, AI, hT, v, A, hv, hP, _, inferInstance, inferInstance, inferInstance, Bw, hBw, τ₀, J', hJ',
    77|     wtJumps lam, card_wtJumps lam, fun j hj => hsub j hj, hl⟩
```
`UpperTheory.Gal.Int.Div.HTRichEx` (what is needed for basic (iii)):
```
    59|     ∃ (τ : E →+* Qbar l) (J : Multiset ℤ), IsJumpsAt P Bw (ρ.comp (Dec (F := E) A).subtype) τ J ∧
    60|       ∃ J₀ : Finset ℤ, J₀.card = a ∧ (∀ j ∈ J₀, j ∈ J) ∧ Lacunary J₀
```
The printed res:P10.S4.R14 (c)(iii) gives exactly this existential form; the proof now takes only that, and records tau = iota^{-1} o tau_1 as the formalization's choice.
