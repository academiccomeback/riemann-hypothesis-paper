# Referee report: P2_S4_b (Part II, section 4, chunk 2 of 2)

File reviewed: `paper/tex/sections/P2_S4_b.tex` (evidence `P2_S4_b.evidence.md`).
Units (file order of `results_part2.jsonl`): P2.S4.R08, P2.S4.R04, P2.S4.R06, P2.S4.R07. All four are present, in file
order, labelled `res:<id>`, with `\Origin{F}` and a `\Lean` line. No ledger remarks.

Build: `python build_section.py .../P2_S4_b.tex --name P2_S4_b_ref` gives OK, 5 pages, 0 undefined control sequences,
0 multiply defined labels, 0 overfull boxes. The 20 undefined references point to other chunks.

Overall verdict: **minor**. Every statement agrees with the Lean, and every proof is correct and complete. The key
computations were redone. The findings are about notation, a root mismatch for the editors, and one redundant paragraph.

---

## P2.S4.R08 (corollary): the top set of a host. Verdict: correct up to minors

**Statement.** Lean `UpperTheory.BernoulliSumsFrobeniusOrbits.topsChoiceH`: for 0<eps<1/52 and C8 there are Cb>0 and x0
such that, for every scale s, ranks R and `Host R` H with s.eps=eps, x0<=s.x, `RankVal`, `HostConst s C8 H` (J<=C8,
o<=C8, QS<=C8 n), and some Y with `PairWin s Y` (x^{1/J}<=Y<=x) and `PairRow Y eps H`, there is TT with
delta1 n/2<=|TT|<=2 delta1 n, `BadOK s Cb {H with TT}` and `Shares TT (x^{-1+eps})`. The definitions were unfolded and
checked against the text:
- `BadOK`: PR = primes p < ceil(X') with cls p = inert and x^{eps/4} <= addOrderOf(hPH H p). The bad set is
  `not Loc.Good B (hPH p) (bsH (stepP ..) t)`.
- `stepP` = h at a non-signal prime.
- `Loc.Good` = `IsGoodOrbit (addOrderOf h) (topsPos ..) Ltwo KG rG delta1 hG x`, and `topsPos` = {i < ord : t0+i h in TT}.
- `Ltwo` = 2 sSup{L1 p : p inert}, with `L1 p` = ceil(logb p ((k x^26)^4)) and `Scale.A` = 26.
- `Shares` and `lam`: (4 or 3)/(3o+1).

The printed (i), (ii) and (iii) and the definitions of L_2, the set P and bp match. The Lean sSup convention (0 for the empty
set) is stated explicitly, and finiteness is justified. The constants are those of the Lean proof: `topsBase` takes
Cb from `topsFrame eps Co (2(620Co/eps+1))` and x0 = max(x0, 16), with Co = max(C8, 2) in `topsChoiceH`. Part (a) is
extra and is proved in the text. It is the content of `hC0` and of `ltwo_le'`. The statement for a raw host (Lean has
`Host R`) is justified: cls, hPH, QS_pos and tower_dvd are fields of the raw host.

**Proof.** Checked against `topsChoiceH` (steps hsmall, hC0, `lt_of_classC0'`), `topsBase` (`logb_le'`, `ltwo_le'`,
`bsH_orb'`) and `topsFrame`.
- Recomputed: 4 log 2 <= log x for x >= 16, and 4(9/2+10 eps) < 19.
- So 4 log(kx^26) <= 124 log x = (620 C_o/eps)(eps/(5C_o)) log x < (620C_o/eps) log p, and the ceiling is below
  620C_o/eps+1.
- The application of P2.S4.R09 checks every hypothesis: 1/2 x^{2+8eps} <= n <= C_o x^{2+8eps}, index o <= C_o,
  L_2 <= L_b, bp is a base-point map, and ord(phi_p) >= x^{eps/4} on P.

**Findings.** Minor: (m3) frame letter e, (m4) letter t, (m8) level of C_b.

## P2.S4.R04 (lemma): windows meet a Behrend translate in at most two points. Verdict: minor (root mismatch)

**Root mismatch.** The blueprint's first root, `UpperTheory.T3.hostOfFieldOf`, has the following statement: given
ShortNorm and SmallOne, and for eps, C0, there exist CT2, C8, c6, Cb and x0, and for each raw host axiom set and good pair
a `Host R` with `HostGood` and Shares. This is the assembly theorem. It is a root of P2.S5.R07 and needs `Host` and
`HostGood` (P2.S5.R05). `hof_thick` (signature read) is the thick-set existence for L_w = `Lwv s`, which is P2.S4.R05.
Neither statement can be the content of this unit, so the writer's choice to state the unit from its other roots is the
only consistent one. trace2 had already flagged this (P2S3_P2S4.md section 3 item 11(i)). It remains a deviation from W1
that the editors must resolve in the blueprint.

**Statement.** Checked against the Lean:
- (i) is `false_of_three_distinct_in_window`. It takes any additive abelian group, 4Ls < addOrderOf a, `NoRel T L`,
  4L < addOrderOf h, and three distinct integers in [i0, i0+L).
- (ii) is `eq_of_zsmul_eqs_of_small_orders`: 0 < addOrderOf h <= 4L, and no NoRel hypothesis.
- (iii) is `Conclusion5`, from `dropping_proposition_holds`: for every Lw >= 2 there is T2 with s < n0/(4Lw),
  n0 exp(-C sqrt(log n0 log Lw))/Lw <= |T2|, `NoThreeTermRelation` (identical to `NoRel`), and both orbit
  properties for `transl T2 u0` = {s a0 + u0} (`dig s = s a0`).
- The constant is C = 32, from `hostThickExists` (`refine <32, ..>`).

The paper states (iii) for frames, which is stronger than the Lean statement for points D7, and gives the explicit 32. The
assumption that alpha has finite order loses nothing: in Lean, infinite order forces T to be empty.

**Proof.** Checked against the Lean step by step: the distinctness of the z's, D alpha = 0, |D| < ord(alpha)/2, and the
relation with (i, i') = (i2-i1, i3-i1). In (ii), N(z'-z) alpha = 0 and |N(z'-z)| < ord(alpha). In (iii), the citation of
P2.S4.R03 with n = n0 >= 1 and L = Lw >= 2.

**Findings.** Minor: (m1) root mismatch and the Lean line, (m2) duplicate definition, (m3) frame letter, (m9) deps.

## P2.S4.R06 (proposition): sparsity along orbits. Verdict: correct up to minors

**Statement.** Checked against the Lean:
- (a) is `Formalism.HC.Frame.thick_part_one`, through `thick_key`: 4Ls < n0, NoRel, 4L < addOrderOf x.
- (b) is `thick_part_two`: addOrderOf(h x) <= 4L, and no NoRel hypothesis.
- The "in particular" clause and (c) are `hostThickOrbit` and `hostThickOrbitH`, through `addOrderOf_h_dvd`.
- `InTranslate T u0 y` is y = s a0 + u0 for some s in T.

Every hypothesis and quantifier agrees with the Lean. The sketch's "L >= 1" is correctly replaced by L >= 0 (Lean: L : N).

**Proof.**
- (a) cites P2.S4.R04 (i), which is earlier in the file order. This is an equivalent route: `thick_key` repeats the same
  argument.
- (b) follows `thick_part_two`. The frame axiom kills w = N(z'-z)a0, so n0 | N(z'-z), and |N(z'-z)| < n0.
- (c) is immediate.

All three are correct.

**Findings.** Minor: (m3) H_e and the frame letter, (m4) k reused as an integer in (b), (m7) additive versus
multiplicative notation for H, (m9) deps (R04 is used but not listed).

## P2.S4.R07 (corollary): thick letters in Frobenius words. Verdict: correct up to minors

**Statement.** Checked against the Lean:
- `Thick H g` := `plc g` in `thickPlaces` = tau2(dig s + u0), s in T2, with `plc g` = g if g_2 = 1, and c g otherwise.
- `letter tau phi i` = tau phi^{i.val}, i in ZMod(orderOf phi).
- (a) is `LongWindow.main`: 4Lw < orderOf phi.2 gives `WindowTwo` Lw.
- (b) is `inert_nothree_nonthick`: 3 <= Lw, phi.1.2 = -1, not (phi = cc and Thick tau), gives `NoThree` and a non-thick
  letter.
- (c) is `long_clusters`: 1 <= j, 2j+2 <= Lw. The clauses of `Clusters` (F, sp, the six conditions, and the ∃!
  covering) are reproduced exactly, including sp(y) < N. The bound j+1 <= ord phi is also reproduced.

Packaging through data (S2, v0, Lw) instead of `Host R` uses only T2, u0, Lw, `second_set_range` and
`second_set_no_relation`, and is justified.

**Proof.** The facts (F1) to (F4) were checked.
- (a) reduces to P2.S4.R06 (a) on the A-components.
- (c) was re-checked step by step:
  - (W) follows from (a) because 2s < Lw.
  - Existence: y-q is in F by (W) with offsets 0 < q' < q+q' <= 2s; sp(y-q) = q by (W) with offsets 0 < sp < q.
  - Uniqueness holds because 1 <= l''-l' <= s contradicts y' in F.
- (b): in the case phi = c, pl is constant on the word by (F2), so no letter is thick. In the long case, (a) applies with
  (0,1,2). In the short case, R06 (b) gives at most one marked A-component, so pl(w_y) = pl(w_y phi) and hence
  phi is 1 or c, which is excluded. This also covers phi_A = 0 (phi = iota_d). All cases are correct.
- The closing paragraph, the direct proof from the root `no_three` / `TorusPairsWithVariant`, was also checked:
  - The places of thick letters have first sign -1, so phi_1 = phi_2 = -1 and phi_A ≠ 0.
  - n0 divides z0+z2-2z1 and |z0+z2-2z1| < n0/6, so z0+z2 = 2z1.
  - This gives the relation 2(z1-z0) = 1(z2-z0) with (i, i') = (1, 2).

  The paragraph is correct, but it is redundant (m6).

**Findings.** Minor: (m3) frame letter, (m4) q reused as an integer in the proof of (c), (m5) \Thick clash with chunk a,
(m6) redundant paragraph, (m9) deps.

---

## Findings (all minor) and exact fixes

- **m1 (R04, editors).** The `\Lean` line omits the blueprint's first root `UpperTheory.T3.hostOfFieldOf` and the root
  `hof_thick`. Their statements are P2.S5.R07 (the assembly) and P2.S4.R05 (Lw = Lwv). The line also lists
  `Formalism.FrobeniusOrbits.NoRel`, which is a root of P2.S4.R03 (W1: declarations of other units go in the note).
  Fix:
  - Editors: remove `hostOfFieldOf` and `hof_thick` from the `lean_roots` of P2.S4.R04, make
    `Formalism.MainNotions.UnusedSlot33.dropping_proposition_holds` (or `false_of_three_distinct_in_window`) the first
    root, and set deps to {P2.S1.R01, P2.S4.R03}.
  - Writer: drop `Formalism.FrobeniusOrbits.NoRel` from the R04 Lean line.
- **m2 (R04).** "Has no relation of length L" duplicates the definition "free of L-relations" of P2.S4.R03 (chunk a),
  which has the same content. One letter is renamed (h, h' versus i, i'). Fix: delete the definition in R04. Write
  "S is free of L-relations (\cref{res:P2.S4.R03})", with the remark that the definition is meaningful for every
  L >= 0. Use that term in R04, R06 and R07.
- **m3 (all units).** Frames are written (e,A,h,a_0) with H_e, and the R08 proof writes 2^{e+2} | Q_S. P2.S1.R01 and C.2
  write (\pg,A,h,a_0), H_\pg, 2^{\pg+2}. The page exponent is nu (W6, "was e"), and e also denotes Euler's number in
  P2.S4.R05a. Fix: replace e by \pg everywhere in the chunk: R08 statement and proof, R04 (iii), R06 statement, R07
  statement.
- **m4 (R08, R06, R07).** Reserved letters of C.1 are reused.
  - R08 (iii) uses t for elements of \Top, while the ranks (k,m,t) appear in the same statement.
  - The R06 (b) proof writes "h(ka_0)=0 implies ka_0=0 for k in Z".
  - The R07 (c) proof uses q as an integer offset.

  Fix: write tau or y for elements of \Top in R08 (for example, "the set of y in \Top such that the pattern
  T(\Top; phi_p, bp(phi_p, y))"). Write z' (or "c in Z") in R06. Write l_1 (and l_2 for q') in R07 (c).
- **m5 (R07 versus chunk a).** \Thick denotes v_0 + S_2 a_0 ⊆ A here, as in P2.S5.R05. In P2.S4.R05 (chunk a), \Thick is
  a set of non-negative integers. Fix (editors): in P2.S4.R05 rename the Behrend set S_2 and keep \Thick for the subset
  v_0 + S_2 a_0 of A. Alternatively, rename it here; one meaning only (W6).
- **m6 (R07, density).** The last paragraph of the proof is a second proof of a special case of (b). The case is
  phi_2 = -1, phi ≠ c, for the letters gamma phi^l, gamma phi^{l+1}, gamma phi^{l+2}. It is the Lean root `no_three` /
  `no_three_consecutive_thick_places`, whose extra hypothesis tau in Phi is unused. Fix: delete the paragraph and add one
  sentence after (b): "In particular, if L_w >= 3, phi_2 = -1 and phi ≠ c, then gamma phi^l, gamma phi^{l+1},
  gamma phi^{l+2} are not all thick for any l >= 0." Keep the root in the Lean line.
- **m7 (R06).** The proof of (b) uses additive notation in H_\pg (h(w) = 0, (i'-i) N h(phi) = 0), but P2.S1.R01 writes
  H_\pg multiplicatively (h(za_0) = 1). Fix: write h(w) = h(phi)^{(i'-i)N} = 1, and "h(za_0) = 1 implies za_0 = 0".
- **m8 (R08, W2).** The level of C_b and x_0 in the hierarchy is not stated. Fix: add after the constants "(level 6
  of C.4: C_b is the host-supply constant C_b)".
- **m9 (deps, editors).** The deps lists are missing results the proofs use:
  - R06 uses P2.S4.R04 (i) (not listed).
  - R07 uses P2.S4.R04 (the definition of relations) and P2.S1.R01 (not listed).
  - R04 really depends only on P2.S1.R01 and P2.S4.R03.
  - R07 does not use P1.S5.R09 or P2.S4.R01b in this packaging.

  Fix: update the deps and re-run the order check. The order stays valid, since R04 precedes R06 and R07.

No blocker and no major finding. The evidence file's claims (PROOF-READ of the cited declarations) are consistent with
what I read.
