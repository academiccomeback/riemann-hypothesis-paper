# Evidence for P2_S4_b (Part II, section 4, chunk 2 of 2)

Units, in file order: P2.S4.R08, P2.S4.R04, P2.S4.R06, P2.S4.R07. All four are tagged Ready A; no statement pass was
required. All predicates were unfolded anyway, and the printed statements contain no Lean identifier.
No ledger entries: every proof is complete.

Note: the relayed user request (a 12-hour limit on video uploads) does not concern this chunk. Nothing in this task
produces a video.

---

## P2.S4.R08 (corollary): the top set of a host

Lean declarations read:
- `UpperTheory.BernoulliSumsFrobeniusOrbits.topsChoiceH` (68 lines): PROOF-READ.
- private `lt_of_classC0'` (same file): PROOF-READ. A prime of inert class exceeds y when (-d/p)=1 for all primes p <= y.
  The case p=2 is excluded because 2 divides Q_S (`tower_dvd`, `QS_pos`). For odd p, `kronSym` is `jacobiSym`.
- `UpperTheory.BernoulliSumsFrobeniusOrbits.topsBase` (140 lines): PROOF-READ, including the private lemmas
  `logb_le'`, `ltwo_le'` and `bsH_orb'`.
- `UpperTheory.BernoulliSumsFrobeniusOrbits.topsFrame`: PROOF-READ. It is the frame form of P2.S4.R09.
  `topsGroup` is STATEMENT-READ (it is P2.S4.R09).
- Definitions read: `GlobalTheory.EX.BadOK`, `GlobalTheory.EX.baseOf`, `GlobalTheory.EX.hPH`, `GlobalTheory.EX.PairRow`,
  `GlobalTheory.EX.PairWin`, `GlobalTheory.EX.HostConst`, `Formalism.L2.GlobalTheoryTheory.Arith.Base`,
  `.Base.Ltwo`, `.Base.L1`, `.Base.IsResidueClassZero`, `.Base.IsSg`, `.Loc.Good`, `.Loc.stepP`, `.Loc.topsPos`, `.bsH`,
  `Formalism.BasicNotions.primeClass`, `Host.cls`, `Formalism.HC.HostRaw` (structure), `GlobalTheoryTheory.kronSym`,
  `hE`, `KE`, `rE`, `dE`, `G.hG`, `G.KG`, `G.rG`, `Scale.X'`, `Scale.delta1` and `Scale.A` (= 26).

The proof follows Lean. Step 1 is `lt_of_classC0'` together with the rpow chain of `topsChoiceH`. Step 2 is
`logb_le'` and `ltwo_le'`: 4 log k + 104 log x <= 124 log x, which uses x >= 16 and eps < 1/52. Step 3 is `topsFrame`
with C_o = max(C8,2), L_b = 2(620 C_o/eps + 1), omega_p = log p/p and bp = bsH. Since stepP equals h at inert primes,
the base point is bsH(phi_p, t).

Disagreements and packaging:
- Lean states the result for a `Host R` (the structure of P2.S5.R05) and writes `{H with TT := TT}`. The proof uses only
  the raw host, through cls, hPH, QS_pos and tower_dvd. Following the note, the paper states it for a raw host.
- The hypothesis Q_S <= C8 n and the clauses of PairRow other than the Kronecker clause are not used. The paper says so.
- Of the explicit ranks, only x^{2+8eps} <= n <= 2x^{2+8eps}, k <= 2x^{9/2+10eps} and k >= m+3 are used.
- L_2 is a sSup of naturals in Lean (0 if the set is empty). The paper writes it as a max and justifies finiteness.
- Constants: C_b = C_b(eps, C_o, L_b) of P2.S4.R09, and x_0 = max(x_0 of P2.S4.R09, 16). Level (W2): both are of level 6
  of C.4; P2.S5.R07 applies R08 with C_8 = C_0', so this C_b is the host-supply constant C_b (P2.S5.tex, proof of R07,
  line "C_b = C_b(eps, C_0') > 0 and x_c"). The statement now says so.

Results used that are not in deps: none. The deps used are P1.S5.R09 (2^{nu+2} | Q_S), P2.S1.R01, P2.S3.R10 (c1),
P2.S4.R01a, P2.S4.R01b, P2.S4.R01d, P2.S4.R05a and P2.S4.R09.

## P2.S4.R04 (lemma): windows meet a Behrend translate in at most two points

Lean declarations read:
- `Formalism.MainNotions.UnusedSlot33.false_of_three_distinct_in_window` (private): PROOF-READ.
- `Formalism.MainNotions.UnusedSlot33.eq_of_zsmul_eqs_of_small_orders` (private): PROOF-READ.
- Private helpers `eq_zero_of_zsmul_eq_zero_of_abs_lt_addOrderOf` and `sub_zsmul_eq_of_two_eqs`: PROOF-READ.
- `Formalism.MainNotions.UnusedSlot33.dropping_proposition_holds`: PROOF-READ.
- `Formalism.MainNotions.UnusedSlot33.Conclusion5`, `NoThreeTermRelation`, `transl`, `coset`,
  `Formalism.FrobeniusOrbits.NoRel` and `HostThickExists`: definitions read.
- `Formalism.FrobeniusOrbits.hostThickExists`: only the first lines were read (the constant is 32). The rest of its
  proof is P2.S4.R03.
- User `field_lemmas_except_seven`: PROOF-READ. Its users are `linkG_fam_noKer` and `stabF`; these consumers are in
  later Parts.
- `UpperTheory.T3.hostOfFieldOf` (98 lines): PROOF-READ. It does not use any of the declarations above.
- `hof_thick`: PROOF-READ. `thickFrame2`: STATEMENT-READ.

**ROOT/SKETCH MISMATCH (for the editors).** The first root, `UpperTheory.T3.hostOfFieldOf`, is the assembly theorem
"from a raw host and a good pair to a good host". It is the content of P2.S5.R07, which lists it among its own roots.
It needs `Host` and `HostGood` (P2.S5.R05), so it cannot be stated in section 4 without forward references. The root
`hof_thick` is the existence of the thick set for L_w = `Lwv`, which is P2.S4.R05 (it is a root there). trace2
already reported this (P2S3_P2S4.md, section 3, item 11(i)). The unit is written as its title and sketch say, from the
remaining roots, and the Lean line lists only those roots (since the review, also without `Formalism.FrobeniusOrbits.NoRel`,
which is a root of P2.S4.R03). The deps of R04 in the blueprint (P2.S3.R01, P2.S3.R11,
P2.S4.R01c, P2.S4.R02, P2.S4.R05, P2.S4.R08) are those of the assembly. The real deps are P2.S1.R01 (frames, for (iii))
and P2.S4.R03. Recommendation: remove `hostOfFieldOf` and `hof_thick` from the roots of R04, and set its deps to
{P2.S1.R01, P2.S4.R03}.

Other remarks:
- Lean (i) and (ii) quantify over any additive abelian group, with 4Ls < addOrderOf a. In Lean this forces a to have
  finite order once T is non-empty. The paper assumes alpha has finite order.
- (iii) is `Conclusion5`, which Lean states for a point D : D7 (a later notion). It uses only the frame `D.R` and
  `HH D = D.R.A`, so the paper states it for frames. Its constant is that of `hostThickExists`, namely 32.
- Notation: the sketch's G, a, t, h, u_0, T, s and j are replaced by Gamma, alpha, gamma, phi, beta, S, z and i'. Here
  G is the Galois group of the frame, a, t, u_0, j are reserved letters (C.1), and h is the surjection of the frame.
  This follows P2.S5.R05 (C6), which writes S_2, v_0, z and i'.
- Since the review, R04 no longer defines "no relation of length L": it uses "free of L-relations" of P2.S4.R03
  (chunk a), which is Lean `NoRel` (identical to `NoThreeTermRelation`), and notes that the definition makes sense for
  every L >= 0 (vacuous for L = 0). R06 and R07 use the same term. P2.S5.R05 (C6) still says "no relation of length";
  the editors may align it.

## P2.S4.R06 (proposition): sparsity along orbits

Lean declarations read (all PROOF-READ): `Formalism.HC.Frame.thick_key`, `thick_part_one`, `thick_part_two`,
`hostThickOrbit`, `hostThickOrbitH`, and the private `sub_smul_eq_sub_smul_a0_of_dig_eq`. Also
`eq_zero_of_mem_cyclic_of_projection`, `zsmul_generator_eq_zero_iff`, `addOrderOf_h_dvd`, and the definitions
`InTranslate`, `dig`, `n0` and `Formalism.HC.Frame` (structure).

Route:
- (a) is proved by citing P2.S4.R04 (i) with (A, a_0, v_0). The term "free of L-relations" is that of P2.S4.R03. In Lean, `thick_key` and `thick_part_one` are a separate
  formal proof of the same argument (ordered triple a < b < c, relation (b-a, c-a), bound |D| < n_0), so the route is
  equivalent. P2.S4.R04 is not in the deps of R06; it is used and reported here.
- (b) follows `thick_part_two`: N = ord(h(phi)), then the frame axiom, then n_0 | N(z'-z) and |N(z'-z)| < n_0.
  H_nu is written multiplicatively, as in P2.S1.R01 (Lean: `h0 : Idx ord ->+ Additive (HGrp e)`, `HGrp e` the units mod
  2^{e+2} modulo +-1, axiom `h0 (k * gen0) = 0 -> k * gen0 = 0`, i.e. h(za_0) = 1 implies za_0 = 0).
- (c) is `hostThickOrbitH`.

Disagreements: the sketch says L >= 1, while Lean takes L in N. The sketch's letters u_0, t, x are replaced by
v_0, gamma, phi (x is the scale). The sketch lacks part (c), which is a root; it is added.

## P2.S4.R07 (corollary): thick letters in Frobenius words

Lean declarations read (all PROOF-READ unless marked):
- (a): `GlobalTheory.HTW.LongWindow.main`, `LongWindow.thick_inTranslate` and `LongWindow.letter_snd`
  (`pow_val_add` is STATEMENT-READ).
- (b): `GlobalTheory.HTW.InertWord.inert_nothree_nonthick`, `GlobalTheory.noThree_of_windowTwo`,
  `GlobalTheory.noThree_of_atMostOne`, `GlobalTheory.HTW.ConjWord.conj_word_one_place` (`cc_comm` and `plc_cc_mul` are
  STATEMENT-READ), `GlobalTheory.HTW.short_orbit_one_thick`, `UpperTheory.KStar.Words.thick_one_place`,
  `placeOf_letter_succ_ne`, `placeOf_letter_eq_iff` and `placeOf_eq_iff`. `orderOf_moving_stmt` is STATEMENT-READ: the
  paper needs only phi != 1, hence N >= 2. The wrapper statements in `GlobalTheory.T.*` were read.
- (c): `GlobalTheory.long_clusters`, `GlobalTheory.HTW.winClusters` and `winClusters_exists_step`.
- `Formalism.MainNotions.UnusedSlot33.no_three` and `no_three_consecutive_thick_places`; definition
  `TorusPairsWithVariant`.
- Definitions: `Thick`, `letter`, `WindowTwo`, `NoThree`, `Clusters`, `plc`, `plc_mem`, `Host.thickPlaces`, and the
  `Host` fields `T2`, `u0`, `Lw`, `second_set_range` and `second_set_no_relation`.

Packaging: the Lean statements are for `Host R` (P2.S5.R05, later in the order). They use only `T2`, `u0`, `Lw`, the
range condition, NoRel, and the frame. The paper states them for data (S_2, v_0, L_w) on a frame with
Thick = v_0 + S_2 a_0, which matches the thick set of P2.S5.R05. This avoids a forward reference.

Disagreements and changes:
- The sketch's tau (which clashes with the maps tau_1, tau_2) is replaced by gamma, and the cluster parameter j (a
  reserved letter) by s. "Clusters" is stated exactly as Lean `Clusters` (F, sp, the exists-unique covering).
- (b): in the case phi = c, Lean uses `noThree_of_atMostOne`. The paper observes that no letter is thick there, which
  gives both assertions directly. The routes are equivalent.
- `no_three` has the hypothesis tau in Psi, but its proof does not use it (PROOF-READ again). Since the review, its
  separate proof is deleted; its statement (L_w >= 3, phi_2 = -1, phi != c: gamma phi^l, gamma phi^{l+1},
  gamma phi^{l+2} not all thick, l >= 0, no hypothesis on gamma) is the "In particular" sentence of (b), deduced from
  (b) in two lines. The roots `no_three` and `no_three_consecutive_thick_places` stay in the Lean line.
- Deps: P1.S5.R09 and P2.S4.R01b are not needed in this packaging. Used: P2.S1.R01 (notation; not listed),
  P2.S4.R03 (the term "free of L_w-relations"; listed) and P2.S4.R06 (listed). Since the review, P2.S4.R04 is no
  longer used by R07.

## Notation points for the editors

- P2.S4.R05 (chunk a) calls the Behrend set "T_2 subset of N". P2.S5.R05 calls it S_2 and reserves the macro `\Thick`
  for v_0 + S_2 a_0 in A. This chunk follows P2.S5.R05.
- `\operatorname{pl}(g)` (the element of {g, cg} in Phi; Lean `plc`/`placeOf`) and `\operatorname{sp}` (cluster step)
  are local notation, introduced in the text before R07 and in R07 (c). `\mathcal B_p` in R08 (iii) is local.

## Build

After the repair: `python build_section.py .../P2_S4_b.tex --name P2_S4_b` gives OK, **pages=5**, 0 undefined control
sequences, 0 multiply defined labels and 0 overfull boxes. The 25 undefined references (to P1.S5.R09, P2.S1.R01,
P2.S3.R10, P2.S4.R01a/b/d, P2.S4.R03, P2.S4.R05a, P2.S4.R09, P2.S5.R07) point to other chunks, as expected.

## REVIEW RESPONSES (review `reviews/P2_S4_b.review.md`)

- m1 (R04 roots, Lean line): FIXED (writer part). Re-read `hostOfFieldOf` (sig: the assembly theorem with `Host R`,
  `HostGood`, a root of P2.S5.R07) and `hof_thick` (sig: thick set for L_w = `Lwv s`, = P2.S4.R05); neither is the
  content of R04. `Formalism.FrobeniusOrbits.NoRel` dropped from the R04 Lean line (it is a root of P2.S4.R03). Editors'
  part open: remove `hostOfFieldOf`, `hof_thick` from the lean_roots of R04, make `false_of_three_distinct_in_window`
  (first in the printed line) or `dropping_proposition_holds` the first root, set deps to {P2.S1.R01, P2.S4.R03}.
- m2 (duplicate definition): FIXED. Re-read `NoRel` and `NoThreeTermRelation` (identical bodies; `dropping_proposition_holds`
  passes the `NoRel` of `hostThickExists` as `NoThreeTermRelation`). R04 now uses "free of L-relations" of P2.S4.R03
  and notes that the definition makes sense for every L >= 0 (every set is free of 0-relations). R04 (i) ends with the
  explicit match (s_1,s_2,s_3,h,h') = (z_1,z_2,z_3,i,i'). R06 (a), (c) and R07 use the same term.
- m3 (frame letter e): FIXED. Lean `Frame.e` is the page exponent; P2.S1.R01 writes (nu,A,h,a_0), H_nu. Now \pg in R08
  statement and proof (2^{\pg+2} | Q_S), R04 (iii), R06 statement (H_\pg), R07 statement.
- m4 (reserved letters): FIXED. R08 (iii): elements of \Top are y (the pattern T(\Top; phi_p, bp(phi_p, y))). R06 (b):
  no bound integer letter; "the defining property of a frame, applied to the integer N(z'-z)". R07 (c): q, q' replaced by
  l_1, l_2; (W) restated without bound letters ("at most two integers l in [0,2s] satisfy theta(y+l)"). Also R07 (a)
  proof: l_k replaced by l_kappa (k is reserved).
- m5 (\Thick clash with chunk a): NOT FIXABLE HERE (editors). Lean `T2` is the Finset of naturals; the thick set of a
  host in P2.S5.R05 (P2_S5.tex line 88) and C.2 ("thick set") is \Thick = v_0 + S_2 a_0 in A, which this chunk follows.
  Chunk a (P2.S4.R05) uses \Thick for the set of naturals; the editors should rename it there (e.g. S_2).
- m6 (redundant paragraph): FIXED. Paragraph deleted; after (b) the sentence "In particular, if L_w >= 3, phi_2 = -1 and
  phi != c, then gamma phi^l, gamma phi^{l+1}, gamma phi^{l+2} are not all thick for any integer l >= 0" is added, with a
  two-line deduction from (b) at the end of the proof of (b). Re-read `no_three` / `TorusPairsWithVariant`: the
  sentence is their statement (tau in Psi unused). Roots kept in the Lean line.
- m7 (additive notation in H): FIXED. Re-read `Frame` (h0 into `Additive (HGrp e)`) and `thick_part_two`. R06 (b) now
  writes h(w) = h(phi)^{(i'-i)N} = (h(phi)^N)^{i'-i} = 1 and applies the frame axiom h(za_0) = 1 => za_0 = 0.
- m8 (level of C_b): FIXED. After the constants of R08: both are of level 6 of the hierarchy; C_b is the host-supply
  constant C_b and x_0 enters the threshold of the host supply (P2.S5.R07 applies R08 with C_8 = C_0').
- m9 (deps): EDITORS. Real deps: R04 {P2.S1.R01, P2.S4.R03}; R06 {P2.S1.R01, P2.S4.R03, P2.S4.R04}; R07 {P2.S1.R01,
  P2.S4.R03, P2.S4.R06} (after the m2 fix R07 no longer uses P2.S4.R04; P1.S5.R09 and P2.S4.R01b are not used). File
  order stays valid (R03 < R04 < R06 < R07).

Proofs re-checked after the changes: R04 (i), (iii); R06 (b); R07 (b) (new last sentence) and (c) (renamed offsets,
restated (W): three distinct offsets in [0,2s] subset [0,L_w) are excluded by (a), since 2s < L_w).


---

## REVIEW 2 (PASS 3)

Independent Stage B proof-level second read of `P2_S4_b.tex` (all 4 numbered results: `res:P2.S4.R08`, `res:P2.S4.R04`, `res:P2.S4.R06`, `res:P2.S4.R07`).

### Lean declarations read

**`res:P2.S4.R08`:**
- `UpperTheory.BernoulliSumsFrobeniusOrbits.topsChoiceH` (lines 30-68 of `topsChoiceH.lean`): PROOF-READ.
- `lt_of_classC0'` (private, lines 9-28 of `topsChoiceH.lean`): PROOF-READ.
- `UpperTheory.BernoulliSumsFrobeniusOrbits.topsBase` (lines 79-140 of `topsBase.lean`): PROOF-READ.
- `logb_le'`, `ltwo_le'`, `bsH_orb'` (private, lines 9-78 of `topsBase.lean`): PROOF-READ.
- `UpperTheory.BernoulliSumsFrobeniusOrbits.topsFrame` (lines 9-42 of `topsFrame.lean`): PROOF-READ.
- `GlobalTheory.EX.BadOK`, `GlobalTheory.EX.baseOf`, `GlobalTheory.EX.hPH`, `GlobalTheory.EX.PairRow`, `GlobalTheory.EX.HostConst`: STATEMENT-READ (full definitions read).
- `Formalism.L2.GlobalTheoryTheory.Arith.Base` (structure), `.IsResidueClassZero`, `.IsSg`, `.L1`, `.Ltwo`, `.Loc.stepP`, `.Loc.topsPos`, `.Loc.Good`, `Formalism.L2.GlobalTheoryTheory.Arith.bsH`: STATEMENT-READ (full definitions read).
- `Formalism.HC.Frame` (structure), `.ofNat`, `.Shares`, `.lam`: STATEMENT-READ (full definitions read).
- `UpperTheory.BernoulliSumsFrobeniusOrbits.hE`, `.KE`, `.rE`, `.dE`, `Formalism.MainNotions.G.IsGoodOrbit`: STATEMENT-READ (full definitions read).

**`res:P2.S4.R04`:**
- `Formalism.MainNotions.UnusedSlot33.false_of_three_distinct_in_window` (private, lines 24-80 of `DroppingPropositionHolds.lean`): PROOF-READ.
- `Formalism.MainNotions.UnusedSlot33.eq_of_zsmul_eqs_of_small_orders` (private, lines 81-103 of `DroppingPropositionHolds.lean`): PROOF-READ.
- `eq_zero_of_zsmul_eq_zero_of_abs_lt_addOrderOf`, `sub_zsmul_eq_of_two_eqs` (private, lines 12-22 of `DroppingPropositionHolds.lean`): PROOF-READ.
- `Formalism.MainNotions.UnusedSlot33.dropping_proposition_holds` (lines 104-139 of `DroppingPropositionHolds.lean`): PROOF-READ.
- `Formalism.MainNotions.UnusedSlot33.Conclusion5`, `.NoThreeTermRelation`, `.transl`, `.coset`, `Formalism.FrobeniusOrbits.NoRel`: STATEMENT-READ (full definitions read).
- `Formalism.FrobeniusOrbits.hostThickExists` (lines 181-200 of `ThickExists.lean`, confirming constant `32`): PROOF-READ (opening; full proof audited in `P2_S4_a`).

**`res:P2.S4.R06`:**
- `Formalism.HC.Frame.thick_key`, `.thick_part_one`, `.thick_part_two`, `.hostThickOrbit`, `.hostThickOrbitH` (lines 714-840 of `FrameFacts.lean`): PROOF-READ.
- `sub_smul_eq_sub_smul_a0_of_dig_eq` (private, lines 707-712 of `FrameFacts.lean`), `.dig_eq_zsmul`, `.eq_zero_of_mem_cyclic_of_projection`, `.zsmul_generator_eq_zero_iff`, `.addOrderOf_h_dvd`: PROOF-READ.
- `Formalism.HC.Frame.InTranslate`, `.dig`, `.n0`: STATEMENT-READ (full definitions read).

**`res:P2.S4.R07`:**
- `GlobalTheory.HTW.LongWindow.main`, `.thick_inTranslate`, `.letter_snd` (lines 10-55 of `AtMostTwoThickInWindowLongOrbit.lean`): PROOF-READ.
- `GlobalTheory.HTW.InertWord.inert_nothree_nonthick` (lines 16-47 of `InertPrimeNonthickLetterNoThreeThick.lean`): PROOF-READ.
- `GlobalTheory.long_clusters` (lines 11-20 of `LongOrbitThickLettersClustersAndLength.lean`): PROOF-READ.
- `GlobalTheory.HTW.winClusters`, `.winClusters_exists_step` (lines 8-88 of `CyclicWordMarkedClustersOfAtMostTwoInWindow.lean`): PROOF-READ.
- `GlobalTheory.HTW.short_orbit_one_thick` (lines 10-20 of `AtMostOneThickShortOrbit.lean`): PROOF-READ.
- `UpperTheory.KStar.Words.thick_one_place`, `.placeOf_letter_succ_ne`, `.placeOf_letter_eq_iff`, `.placeOf_eq_iff`, `.placeOf_snd`, `.placeOf_cc_mul`, `.pow_val_add`, `.orderOf_moving`, `.orderOf_cc` (lines 12-108 of `PlaceOfLetterInjective.lean`): PROOF-READ.
- `GlobalTheory.HTW.ConjWord.conj_word_one_place` (lines 14-22 of `ComplexConjugationOrbitOneRealPlace.lean`): PROOF-READ.
- `GlobalTheory.noThree_of_atMostOne`, `GlobalTheory.noThree_of_windowTwo`: PROOF-READ.
- `Formalism.MainNotions.UnusedSlot33.no_three`, `.no_three_consecutive_thick_places` (lines 28-116, 222-230 of `NoThreeConsecutiveThickPlaces.lean`): PROOF-READ.
- `GlobalTheory.HTW.Thick`, `.letter`, `.WindowTwo`, `.NoThree`, `.Clusters`, `.plc`, `Formalism.HC.Frame.placeOf`, `Formalism.BasicNotions.Host.thickPlaces`, `Formalism.MainNotions.UnusedSlot33.TorusPairsWithVariant`: STATEMENT-READ (full definitions read).

### Automated checks and repairs

- All 28 `\Lean{...}` declarations exist in Lean and match the printed statements.
- 0 `\LeanRef{...}` pointers appear in `P2_S4_b.tex`.
- 0 non-ASCII characters appear in `P2_S4_b.tex`.
- All 12 `\cref{...}` targets exist in `label_index.tsv` and their printed statements in `P1_S5.tex`, `P2_S1_a.tex`, `P2_S3_b.tex`, `P2_S4_a.tex`, and `P2_S5.tex` match all citations and sub-numbering.
- All 4 proofs verified step-by-step for signs, constants, exponents, quantifier order, totality conventions, and edge cases ($L=0,1,2$; $n_0=1$; $L_2=0$; $\varphi=c$; $\varphi=\iota_d$; $N=2$; cluster wrapping in $\Z/N$).
- Repairs made to `P2_S4_b.tex`: none required (0 blockers, 0 majors, 0 minors, 0 Ledger remarks).
- Compilation check: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S4_b.tex" --name P2_S4_b_rev2` succeeds with `pages=5`, `0 undefined control sequences`, `0 multiply defined labels`, `0 overfull boxes > 10pt`, and `0` `"Missing character"` lines in `main.log`.
