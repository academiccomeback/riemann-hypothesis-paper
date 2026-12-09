# Review of P7_S7_j (unit P7.S7.R41a, "The local operator system")

Referee pass over `paper/tex/sections/P7_S7_j.tex` (draft as delivered by the writer; a copy of the draft is kept in
`paper/tex/build/scratch_P7_S7_j_referee/P7_S7_j.orig.tex`). One unit, printed as D1, D1.rem, D2, D3, lemmas L1 to L11,
ledger remarks L2.ledger, L5.ledger, the theorem and a final ledger remark.

## Verdict for the unit: MAJOR

The definitions D1 to D3 unfold `Sys`, `Pend` and the 13 clauses of `admitted` correctly (checked field by field,
see below). Every lemma statement that I checked agrees with its Lean root. The written proofs of L1, L2, L3, L4, L6 to L10
are correct (key computations redone: the exponent E = 0 of L7 Step 5, the q-binomial identity, the q-Vandermonde
reduction of L6, the exponent identity l(N-2r+l)+(r-l)(N-r+l)=r(N-r) and the value pi_v(j+1) in L9(iii), the bounds
c_l >= 0 and c_r >= alEven in L9(iv), the numerical step of L10(b)). The defects are: the quantifier structure of the
theorem, the hypothesis of the "Moreover" clause and of L11, one false step in L11(b), and the two ledgers, both of which
can be reconstructed from the Lean.

## Statement checks (Lean -> paper)

- First root `Pf.packet_statements_hold : admitted D X Y -> Conclusion₂ D X Y`; `Conclusion₂` =
  Conclusion0 ∧ Conclusion1 ∧ ExpansionsMultiply ∧ Conclusion2 ∧ projection_lemma_base_level ∧ VolumeRatio₂ ∧
  MassRatio₂ ∧ PointsLemma ∧ Conclusion4 ∧ Conclusion5 ∧ LowTermBound (FormalGroupSystem.lean 775-777). Each clause
  read (lines 630-716) and compared with theorem (1)-(11): contents agree, quantifiers do NOT (finding 1).
- `Stmt` = (∀ p X Y, admitted -> Conclusion₂) ∧ `RelativePresentationLiterature` (∀ p n' k1 t m c r TT a b lam0 w,
  `Std` -> Sv ≤ m·gam p·Σ al). The "Moreover" clause and L11 assume more than `Std` (finding 2).
- `Sys` (G, Fl, Lv, Ch, std, vp, unif, eO, eO_spec, dG, dG_spec, om), `GAtP` (O, Kf, P, comp, lev, e), `Places`
  (w, nV, n', W, Qq, ι, σ, j, setting = HidaSetting, m, r, lam0, dom), `Fills` (w_ge: max(c,-λ0(s)_last) ≤ w(1,s);
  w_mono for all j ≥ 1; domJ), `Levels`, `Chain`, `Level.M` = funMod HtupW, `Dl0`/`deltaLTw`/`deltaL`, `natAct`,
  `Tminus`, `Level.yv`, `Sys.Tt`, `ecal`, `qh`, `FF`, `cl`, `Ttu`, `Zop`, `mHat`, `vsc`, `vGe`, `vGeK`, `vEqK`,
  `alEven`, `vm`, `Iprod`, `stab`, `ind`, `EA`, `ZA`, `coordZA`, `ThZA`, `nu`, `al`, `cap`, `lsz`, `lgp`, `de`, `gam`,
  `gB`, `gA`, `dSet`, `Nprime`, `PrZ`, `Pr`, `Sv`, `Std`, `OmBasis`: all agree with D1 (a)-(l). Only omission: the
  field `GAtP.e` (unused here) is not mentioned (finding 16).
- `Pend` (Kc, Oc, Oc_val, witt_mem_integers_Cp, Oc_K, Oc_rank1, be, Rep, Rep_lat, Rep_ex, stab_fin, Frm, ThA, bc, ThF,
  ThF_frm, DelF, Del_deg, len, len_edge, len_other, Aw, aw, weight_update_at_place, aw_tgt, Xi), `PhAt`, `eS`, `eT`,
  `kerF`, `ker`, `geC`, `inLatC`, `LowAt`, `volE`, `colHt`, `colFac`, `colExp`, `PI`, `PIv`, `PIvS`, `LowAtI`, `EntB`,
  `applyD`, `linSub`, `atPi`: agree with D2.
- `admitted` = adm1 ∧ adm2 ∧ adm2b ∧ adm2c ∧ adm3 ∧ adm3b ∧ ArchimedeanSignatureMatching ∧ adm5 ∧ MinkowskiCounting ∧
  adm6 ∧ adm7 ∧ adm8 ∧ adm11; `DworkLemma`, `ExtensionLocalCondition`, `ExtensionGeneratorCondition`, `BeProp`,
  `Simeq`, `expS`, `inParam(K)`, `ExpansionEquality`, `ExpansionDecomposition`, `SelectionLemmas.adm3`: agree with
  (A1)-(A11) (adm6 for j ≤ mm, the others for j < mm, as printed). `Simeq` only asks that f-g have no constant term
  (finding 15).
- Lemma roots compared at statement level: `FormB`/`formB_lim` (L3), `restTmEquiv`, `RestWeylEdge`, `vt_FQ` (L2),
  `RestPlaces` (L4: rational g_v, `LowAtI` with constant i0), `PlacewiseLowerBoundEvenShift`, `RestBU`,
  `EntryBoundOfHypotheses`, `Conclusion1`/`SConcl`/`InClass`, `ExpansionsMultiply`/`InProdA` (L5 (a)-(e)),
  `CountLoc` (L6), `RestHecke` (L7 + L9 (i), (ii)), `ThmCi` (L8 is a more general form), `KernelCommutationUpToUnits`
  (L9), `form_of_place`/`PlaceB`/`EntCondition` (L10(a)), `LowTermBound` (L10(b)), `gA_rat`, `gB_le`, `gA_ge`,
  `Pr_nonneg` (L11). All agree.
- Root `Pf.stmt6G` (statement `RamifiedSublatticeVolumeOfAdmissible` -> `LemmaVVolumeGeneral`): family-level; it is
  stated and proved as `res:P7.S7.R13a.L6` in P7_S7_h.tex (its Lean line lists `stmt6G`). The draft says it is "not
  stated" (finding 14).

## Findings (as found in the draft)

1. MAJOR, theorem res:P7.S7.R41a, statement. All eleven clauses are placed under "for all v ∈ 𝒱, j < 𝗆 and G ∈ Int_j".
   Lean quantifies each clause separately: Conclusion0, ExpansionsMultiply, Conclusion2, projection_lemma_base_level,
   the second half of Conclusion5 and LowTermBound do not quantify over places, Conclusion4 is ∀ v ∃ u m ∀ j, Conclusion5
   (first half) ∀ v. When 𝒱 = ∅ (Fin 0 places; Std then imposes nothing) the printed theorem is vacuous while Lean
   asserts (1), (3), (4), (5), (10b), (11); and (9), (10), (11) rebind j and G. Fix: give every clause its own
   quantifiers, as in Lean, and display the bound of (11) explicitly.
2. MAJOR, L11 and the "Moreover" clause, statement. L11 assumes "the conditions of D1(b), (c), (h) at one place",
   which include a local Frobenius datum, monotonicity of w(·,s) for all l ≥ 1 and dominance of all lifted weights.
   `RelativePresentationLiterature` assumes only `Std` (p prime, 5 ≤ p, 2 ≤ n', n' even, 1 ≤ r, 2r ≤ k, 1 ≤ m, base
   weight, dominance of λ0, max(c,-λ0(s)_{k-1}) ≤ w(1,s), w(l,s) ≤ w(l+1,s) only for 1 ≤ l < m). So the printed
   "Moreover" is weaker than Lean; D1(h) also misdescribes Std. Fix: state Std explicitly in L11, refer to it in the
   theorem and in D1(h).
3. MAJOR, L11(b), proof. "the condition 2e+1 ∉ d(s) ... depend[s] only on e modulo n'/2" is false: d(s) ⊆ [0,n')
   (Lean `dSet` is a Finset ℕ of residues and `2*e+1 ∈ dSet TT s` compares natural numbers), so the condition holds for
   all 2e+1 ≥ n'. Fix: choose E with also 2E+1 ≥ n'; then the tail is periodic in e mod n'/2 (cap only). This is the
   route of `gA_rat`/`tsum_rat` (periodic integers plus a finite exceptional set). Also say in D1(k) that the condition
   is on the integer 2e+1.
4. MAJOR, ledger L5.ledger (L5 (a)-(e), entry `Pf.rests`, dominator subtree 432). Essential: theorem (2), (3), (6) are
   L5 and (4), (5), (7)-(11) use L5 (a)-(c). Reconstructible: (a)-(c) are `first_theorem_place_bound`,
   `second_lemma_place_bound`, `hecke_place_bound`, each an application of P7.S3.R16 (1)-(3) over the extension of
   `nm_restNorm_of_place` (dom 39), with the Gaussian input `restBeta` (P7.S3.R08) and `restGc` (dom 88), the jet
   identification `eb_brJet`, the scale `ea_brScale` and the numbers `ea_brNum` (dom 34); (d), (e) are
   `theta_kernel_expansion` (dom 11) and `expansions_multiply` (dom 14). Not reconstructed in this pass.
5. MAJOR, ledger L2.ledger (inclusion eq:R41a-weyledge, entry `Pf.restWeylEdge`, dom 26). Reconstructible:
   `lc_main` (elementary-divisor basis g of an edge, L_v = g·diag(p^{-1} x i, 1)·W^N), `la_extO`/`la_tw_diag` (twisting),
   `dl_pos` = `dl_P` (row-weight scaling of the Weyl module) + `dl_indep` (independence of Dl0 from the basis g, i.e.
   GL_N(O)-invariance up to the determinant), `lb_tensor`, `lb_zpow_sum`, `tenV_scale`. The draft's description of the
   route omitted the independence step. Not reconstructed in this pass (route now written in the remark).
6. MINOR, L1(d), case e_O = 0. "take a = ⌊g⌋, b = 1: the image of x lies in O_c" does not follow for g < 0
   (x p^{-⌊g⌋} ∈ O_c only). Missing: p is a unit of O when e_O = 0, so p^{±1} ∈ O_K ⊆ O_c. (Lean `vGeK_of_geC` treats
   both cases by the contradiction argument with `exists_ab`.)
7. MINOR, L2(d), proof. The existence of g ∈ GL_N(K) with gO^N = O ισ^s(L_v) is not shown (if no g existed, the
   intersection defining Δ(λ,Λ) would be all of K[y]); and P5.S2.R11 is stated over Z, the passage to O and K is not
   said.
8. MINOR, order. The proof of L3 uses L2(a), which was printed after L3 (W3).
9. MINOR, W7 / C.1(9). Lean identifiers in running text: `Conclusion₂`, `PrZ`, `Pr` (D1.rem),
   `ArchimedeanSignatureMatching`, `MinkowskiCounting` (paragraph after D3), `prv_and_kernel_commutation_up_to_units_of_rests`
   (first line of the theorem's proof).
10. MINOR, W4. L6 is marked origin F, but its printed proof is a reduction to the q-Vandermonde identity, not the
    formal route (`countLoc` not read): it is origin R.
11. MINOR, W3 style. L7 Step 5: "E = ... = 0, as one sees by expanding". The cancellation should be shown.
12. MINOR, W6 / C.1(1). Letters with fixed meaning reused as bound variables throughout (a, b, c, d, f, k, n, q, r, t,
    u, x, j: e.g. q = residue field size and u = dim U in L6, b = number of places in L3/L10, a_j, a'_j in (A5)). The
    writer filed a notation note; not repaired here (needs an editors' replacement list).
13. MINOR, wording. EA_j, ZA_j are sets of quadruples (v,r,a,b), called "triples" (D2, D3).
14. MINOR, final ledger remark. The root `stmt6G` is said to be "not stated"; it is stated and proved as
    res:P7.S7.R13a.L6.
15. MINOR, conventions. ≃ is defined only for f, g without constant term, while Lean `Simeq` only requires that f-g
    have none; and exp is used in Low (D2) for Φ_{j,v}, whose constant term vanishes only under (A2c) (Lean's `expS` is
    a truncated exponential defined for every series).
16. MINOR, D1. The datum at p contains a natural number (`GAtP.e`, used only in a lattice sandwich elsewhere) that D1
    does not mention; harmless but the unfolding should say it is omitted.
17. MINOR, L10(b), proof. "maps K_{m'}G' into the O-span of the elements α·Π T̃ K_{m'}G'" with α ∈ 𝔒(A), not in O;
    the argument needs only "is a finite sum of such elements".
18. MINOR, layout. 26 overfull boxes (max 77 pt): (A5b), L2(c), the displays of D1(k), L10(b), the ledger remarks.
19. MINOR, W5 evidence. Three printed proofs are the writer's own route and not PROOF-READ: L1(c) (rational product
    rule; Lean `valuation_coeff_ge_prod_rat` statement only), L2(d) (Lean `vt_FQ` reduces to `vt_HtupW_le`, not read),
    L11(b) (Lean `gA_rat`). They are correct after fixes 3 and 7; recorded.

Density: no textbook re-derivation needs cutting (L6, L8 are short reductions to cited identities); no proof is too thin
except the ledgered L5 (finding 4).

## Repair (done in place)

All findings fixed except 4, 5 (ledgers: routes written, proofs not reconstructed) and 12 (letter reuse, left to the
editors). Details in the evidence file, section REVIEW RESPONSES. Build `python build_section.py ... --name P7_S7_j`:
OK, 30 pages, 0 undefined control sequences, 0 multiply defined labels, 28 undefined references (all to other chunks:
P7.S7.R01, P7.S7.R01.rem, P7.S3.R16, P7.S3.R08, P5.S2.R11, P7.S7.R13a.L6, P7.S3.R04, P7.S3.R03), 17 overfull boxes
(max 44 pt, ledger remarks with long Lean names).
