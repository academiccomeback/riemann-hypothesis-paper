# Evidence: chunk P2_S1_b (Part II, Section 1, units P2.S1.R09 to P2.S1.R12a)

Output: `paper/tex/sections/P2_S1_b.tex` (body only, no `\section`; continues `P2_S1_a.tex`).
Evidence words: PROOF-READ (Lean proof body read; text follows it), STATEMENT-READ, INFERRED.

Conventions taken over from the sibling chunk `P2_S1_a.tex` (already on disk when this chunk was written), so that the two halves read as one section: the raw-host axioms (RH1) to (RH9), `\sigma_u`, `[u]\in H_\nu`, `\iota` for the embedding, `c_E`, `N'_\ell`, `I(\mathfrak P)`, `D(\mathfrak P)`, the standing raw host "fixed before P2.S1.R05", `K=\Q(y)` with `Gal(E/K)=gal^{-1}(\Phi)` (text before P2.S1.R07), the constants `c_\Xi`, `\nu_\Xi` of P2.S1.R02 (iii), conditions (Q1), (Q2) of P2.S1.R02. Letters: units and integers `u` (as in P2_S1_a; see the report on `u` under REVIEW RESPONSES, m9), divisors `\delta`, Euler function `\varphi`, embeddings `\iota`. The reserved letters m, j, f, x, a, k, n, u_0, i were avoided as bound variables (after the repair: exponent `alpha` in (a) of R09, the root of unity `omega_u`, `lambda_beta` and `v_0` in (b4), `z_0` in R10, `c_0`, `N_0` in R12a; no summation index `i`).

Compiled alone (after the repair): OK, 13 pages, 0 undefined control sequences, 40 undefined references (all to labels of other chunks: P2.S1.R02/R03/R05/R06/R07/R08, P1.S2.R02, P2.S3.R01), 0 multiply defined labels, 0 overfull boxes > 10pt. Compiled together with P2_S1_a.tex (scratch build `paper/tex/build/scratch_P2_S1_b_repair/`): OK, 27 pages, 0 multiply defined labels, 6 undefined references (P1.S2.R02, P1.S5.R09, P2.S3.R01), 0 overfull boxes > 10pt (two overfull lines of 14pt and 23pt in the proof of P2.S1.R12 (ii), (iii), caused by unbreakable resolved references, were removed by rewording).

---

## P2.S1.R09 Root discriminant of E: formula and bounds (proposition, F, Ready A)

Lean read:
- PROOF-READ (whole files `RdDiff.lean` 1-341, `RdArith.lean` 1-429, `RdBound.lean` 1-398, `DvdDiscrOfInertia.lean` 1-266): `Formalism.HC.Der.Rd.log_rd`, `log_discr_sub`, `log_discr_tower`, `absNorm_diff`, `minpoly_map`, `adjoin_top`, `gal_inj`, `log_norm_weight`, `log_abs_norm_sub_one_mul_totient_eq`, `log_abs_eval_one_cyclotomic_eq_vonMangoldt`, `abel`, `weight_sum`, `sum_totient_pow`, `order_dvd_iff`, `mem_ker_iff`, `KK`, `card_KK`, `rho`, `rho_nonneg`, `rho_eq`, `rho_le`, `half_le_rho`, `rho_le_half`, `KK_gcd`, `SS`, `log_index_le`, `SS_le`, `rho_two`, `le_SS`, `cycRat`, `dvd_discr_of_inertia`, `hcl_eq_one`, `log_rd_eq`, `rd_pos`, `two_dvd`, `hH_art`, `div_d`, `div_q`, `q_ne_d`, `exists_d`, `exists_two`, `rho_d`, `rho_q`; `Formalism.HC.Der.discr_primes`, `rd_ge`, `rd_le`, `rd_sq_ge`.
- STATEMENT-READ (structures): `Formalism.HC.HostRaw` (all fields), `Formalism.HC.HostCore`, `Formalism.HC.HostDer`, `Formalism.HC.HostRaw.rd`, `HostRaw.condN`, `Formalism.FrobeniusOrbits.HostHyp`, `Formalism.HC.Frame.natCard_GG`.
- Mathlib facts used by the Lean proofs and cited by name in the text (not read): `conductor_mul_differentIdeal`, `differentIdeal_eq_differentIdeal_mul_differentIdeal`, `NumberField.absNorm_differentIdeal`, `discr_dvd_discr`, `IsCyclotomicExtension.Rat.natAbs_discr`, `not_dvd_discr_iff_forall_liesOver`, `card_inertia_eq_ramificationIdxIn`, `eval_one_cyclotomic_prime_pow`.

Root check: first root `log_rd` is statement (a), first equality (hypothesis hU = "sigma_u fixes E iff u in U"); `abel` is the second equality. Confirmed.

Disagreements with the sketch / changes:
- The sketch lists (a) and the host bounds (b). The general inequalities `half_le_rho`, `rho_le_half` (b1), `log_index_le` (b2), `SS_le` (b3), `le_SS` (b4) are Lean roots but were not in the sketch; they are stated as part (b) of the proposition; the host bounds became (c).
- `rd_ge`, `rd_le`, `rd_sq_ge` are in the census entry C3-R09 but not in `lean_roots`; added to the Lean line (they are statements of the unit).
- The index reports `half_le_rho`, `rho_le_half`, `SS_le`, `le_SS`, `log_index_le`, `discr_primes`, `rd_ge`, `rd_le`, `rd_sq_ge` as outside the cone: the host bounds are fields of `HostDer`, filled by `HostRaw.der`; whether any consumer uses them is not decided here (W8).
- Sketch exponent `e` written `\nu` (page exponent); `rd_E` written with `\rd`.

Route (where it differs from Lean, equivalent):
- (a) `|Phi_m(1)|=exp Lambda(m)` for m > 1: after the repair the text cites it (Washington, Introduction to Cyclotomic Fields, Ch. 2), as Lean does: the private `log_abs_eval_one_cyclotomic_eq_vonMangoldt` (PROOF-READ again for the repair) is a case split on `IsPrimePow m` and Mathlib's `eval_one_cyclotomic_prime_pow`, `eval_one_cyclotomic_not_prime_pow`. The earlier derivation by `prod_{1<e|m} Phi_e(1)=m` and induction was removed (review m1). The cyclotomic polynomial is not given a letter (Phi is the global symbol for the half of G fixing K).
- (b1) The text uses `rho_U(delta)=1-1/[Gamma_delta : Gamma_delta cap U]`; Lean proves the two half-bounds by explicit injections `v -> u0 v`. Same content.
- (c) fact (F_d): Lean `exists_d` uses the d-sign `art_ch` and `KK_gcd`, `rho_d` uses (RH8); the text uses P2.S1.R06 (ii) at l=d and P2.S1.R06 (v) (inertia at d is {1, iota_d}), which gives rho_U(Q_S q)=1/2 at once.
- (c1) `2 | disc E`: Lean `exists_two` uses `KK_gcd` on the H_nu-coordinate; the text takes directly u = 3 mod 2^s, u = 1 mod N'_2. Primes dividing disc E divide N: Lean via `discr_dvd_discr` and the discriminant of Q(zeta_N); the text via the tower identity of (a) and the same discriminant.
- (b2), (b3), (b4), (c2), (c3) follow Lean (`log_index_le`, `SS_le`, `le_SS` with `rho_two`, `rd_ge`, `rd_le`, `rd_sq_ge`).

Results used that are not in the unit's deps [P2.S1.R03, P2.S1.R06]: P1.S5.R09 (raw-host axioms (RH1), (RH2), (RH5), (RH7), (RH9)), P2.S1.R05 (a) (art surjective) and (b) ([E:Q]=4|A|), P2.S1.R01 (G, iota_d). P2.S1.R03 itself is not used in the proof (the statement is for any raw host).

Ledger: none.

## P2.S1.R10 Roots of unity (lemma, F, Ready B)

Lean read:
- PROOF-READ: `Formalism.HC.Der.norm_mu`, `kc_no_root_d`, `kc_iod_fix`, `kc_conj_mul_self`, `kc_eq_of_pow_eq_one` (file `KcEqOfPowEqOne.lean` 1-115); `kc_sqd_ne_zero`, `kc_mem_Psi_iff`, `kc_gal_conj`, `kc_sqd_mem`, `kc_fixK`, `kc_cc_not_mem`, `kc_iod_not_mem` (`KcBase.lean` 1-80); `Formalism.FrobeniusOrbits.Mu.mu_le_ram`, `mu_mem_pow`, `mu_card_le_two` (`MuCardLeTwo.lean` 1-102); `Formalism.TwoAdicCyclotomicDecomposition.odd_intCast_mem_iff`, `odd_card` (first lines).
- STATEMENT-READ: `Formalism.HC.HostRaw.K`, `HostRaw.conj`, `Formalism.HC.Frame.Psi`, `Frame.sg`, `Frame.cc`, `Frame.iod`; `Formalism.HC.HostRaw.MuPM`, `Formalism.HC.ModData.muPM` (signatures only).

Root check: `norm_mu` is the statement. Confirmed. Evidence upgraded from SR (blueprint) to PR.

Disagreements / changes: `lean_roots` lists `HostRaw.MuPM` and `ModData.muPM`; the unit note says they have no user in the cone and are to be omitted; they are omitted from the statement and the Lean line. The statement no longer redefines K: it refers to K = Q(y) as fixed before P2.S1.R07 (Lean `HostRaw.K = ℚ⟮sqd⟯`, re-read). Step 1 writes the primitive d-th root z_0 (was eta, which is the map of P2.S1.R02); Step 2 writes the geometric sum without an index (was i, reserved for the Tate twist); this is still `kc_eq_of_pow_eq_one` (`geom_sum₂_mul`, re-read). Route: Lean shows `d in Q^(d-1)` via `prod (1-mu)` over primitive d-th roots and bounds the ramification index; the text uses total ramification of d in Q(mu_d) and multiplicativity of ramification indices; same conclusion (e >= d-1 > 2 = |I(P)|).

Results used not in deps [P2.S1.R05, P2.S1.R06]: the description Gal(E/K)=gal^{-1}(Phi) (text before P2.S1.R07 in P2_S1_a, from (RH4)); P1.S5.R09 / P2.S1.R01 for c, iota_d, c_E.

Ledger: none.

## P2.S1.R11 Characters of Gal(E/Q) as Dirichlet characters; kept and bounded characters (lemma, F, Ready A)

Lean read:
- PROOF-READ: `Formalism.HC.AnyGrp.theta`, `theta_mem`, `thetaA` (def), `theta_art`, `thetaA_toA`, `prim_theta`, `keptInXp`, `exceptional_character_condition`, `o_eq`, `QS_le`, `exact_data`, `host` (file `AnyLevel.lean` 1-210); `UpperTheory.Top.twistAny` with private `exA`, `exSign`, `dvd_lemma_3` (`TwistAny.lean` 1-169); `Formalism.HC.HostRaw.dir`, `dirAt`, `IsPrimOf`, `prim`, `isPrimOf_prim`, `isPrimOf_iff`, `dir_unit`, `Kept`, `kept_iff`, `Bounded`, `KeptInXp`, `ExceptionalCharacterKept` (`Analytic.lean` 95-160); `Formalism.HC.HostRaw.art_eq_of_prim_eq`; `Formalism.HC.EvenGrp.thetaB`, `EvenGrp.mem_iff` (Mathlib duality inside).
- STATEMENT-READ: `Formalism.HC.Level.cyc`, `Level.ofSub`, `Formalism.HC.Frame.psC`, `Frame.Xp`, `Frame.Xm`, `Frame.TrivialOnFirstFactor`, `Frame.Char`, `Formalism.HC.An.Induces`, `Formalism.HC.PChar.of`, `UpperTheory.Top.TwistForm`; `Formalism.HC.ModData` (structure), `ModData.eta`, `ModData.toA`, `ModData.xiA`, `ModData.w`, `ModData.art`, `EvenGrp.xi`, `EvenGrp.B`.

Root check: first root `theta_mem` is (i) "theta^(chi) in X^+"; with `prim_theta` and `keptInXp` it is (i). Confirmed.

Disagreements with the sketch / changes:
- (i), (ii) are stated for an arbitrary subgroup Xi (as in Lean `keptInXp`, `exceptional_character_condition`, which are for any Xi); the sketch said Xi = <psi>. Kept is defined relative to Lambda_Xi = {chi^*: chi in Xi}, which is Lambda_psi for Xi = <psi>.
- (iii) is `UpperTheory.Top.twistAny` (root of P2.S1.R12 in the blueprint); it is proved here (PROOF-READ now; the census had it SR) and P2.S1.R12 (vi) cites it. Exponents i, j written beta_1, beta_2.
- The count "4o, o kept, 3o bounded" (sketch: INFERRED, needs injectivity) is not a Lean statement (checked again: no declaration of the index counts kept or bounded characters; `HostRaw.Bounded` is a set with no counting lemma). After the repair (review m4) it is no longer part (iv) of the lemma: it is a remark (not a unit of the blueprint), label `rem:P2S1-count`, placed right after P2.S1.R11, marked in its text as a deduction for the exposition with no counterpart in the formalization, with its full proof (injectivity of theta -> chi_theta from surjectivity of art, |Lambda_Xi| = |Xi|, character counts of quotients of G), stated for general Xi with |Xi| (o only for Xi = <psi>, so that the reserved o is not reused). The meta-sentence at the end of the proof of P2.S1.R11 was deleted. The lemma P2.S1.R11 now has parts (i) to (iii) only, all with Lean counterparts; origin F. FOR APPENDIX B: the remark after P2.S1.R11 (count of kept and bounded characters) is a deduction written for the exposition and is not formalized.
- Lean `theta` is `thetaA (snd(g) * w(chQ g))`; written theta^(chi)(g1,g2,t) = chi_B(pr_B(t + w(g1))).

Route: (ii) as Lean (explicit u = 1 mod Q_S, 1 mod d, non-residue mod q; art(u) = (-1,1,w(-1))). (iii) as Lean (`exA`: character of B through xi = pr_B o eta, duality; `exSign` for the two sign characters; splitting of art(u)).

Results used not in deps [P1.S5.R09, P2.S1.R03]: P2.S1.R02 (definition of xi and eta, surjectivity of xi, duality, (ii)), P2.S1.R01 (X^+, X^-, tau_1), P1.S2.R02 (Lambda_psi, chi^*); Davenport Ch. 5 (uniqueness of the inducing primitive character).

Ledger: none.

## P2.S1.R11a Abelian data, host fields, layers, window pairs, the set B_psi (definition, F, Ready A)

Lean read (all `src`): `UpperTheory.V.AbF`, `AbF.ker`, `AbF.deg`, `AbF.HasMu`, `AbF.cyc`, `AbF.ofChar`, `AbF.ker_ofChar` (PROOF-READ), `IsAbField`, `IsCompField`, `UpperTheory.Top.IsChiField`, `isCompField_ofChar` (PROOF-READ), `PrimePair`, `UpperTheory.Top.WinPair`, `UpperTheory.Top.PageN`, `IsLayer`, `pK`, `Kstar`, `hStar`, `ordC`, `pOne`, `Bchi`, `Lchi`, `condF`, `HasMuQ`. All match the sketch's unfolding.

Changes relative to the sketch (no change of meaning):
- integer variable a -> u and embedding j -> iota, to match P2.S1.R03 as written in P2_S1_a; exponent r of a layer -> s (r is reserved); datum written frak a = (M,H) as in the sketch.
- The Jacobi-symbol convention for arbitrary q,d >= 1 is stated explicitly (Lean `jacobiSym` with natural lower argument; at 2 the factor is 1 for odd u, 0 for even u).
- "A host field is a composite field of (frak a_psi, ...)" is stated with the justification (`ker_ofChar`).
- The sketch's claims on L_psi(l) ("contains mu_l", "its fields are the fields isomorphic to Q(zeta_{l N_psi})") are not Lean statements; each is justified in one line in the definition.
- `pK`, `pOne` are `sInf` (0 on the empty set); the text says they exist by Dirichlet's theorem (non-emptiness is not proved at the Lean definition; INFERRED that later users prove it where needed). `condF` is `sInf`; the text defines cond(E) only for fields that embed into a cyclotomic field (P2.S1.R12a (ii) proves this for host fields).
- `WinPair` duplicates the first root of P2.S3.R01 (as the note says). After the repair (review m6) item (5) no longer repeats the definition: it says that the window pairs at (eps,Y) are the pairs admissible at (eps,Y) of P2.S3.R01 (the blueprint home of `UpperTheory.Top.WinPair`, already written in P2_S3_a.tex in full and cited by P2_S3_b, P2_S5), and `UpperTheory.Top.WinPair` moved in the Lean line from the roots to "referred to in (5), stated in P2.S3.R01". Item numbering kept, because P2_S5.tex cites P2.S1.R11a (6) (page condition) and (3). No result before P2.S3.R01 uses the notion (grep of P1_*, P2_S1_*, P2_S2_*). FOR THE EDITORS: the pointer in (5) is a forward reference to a definition; if a forward pointer is not wanted, either delete the words "window pairs" from the title of P2.S1.R11a or move the definition here and make P2.S3.R01 the reference.
- "contains mu_l" was defined twice (for data in (1), for fields in (7), with different meanings at l = 2). After the repair (review m6) the datum notion of (1) (Lean `AbF.HasMu`) is called "l-cyclotomic"; "contains mu_l" is kept only for fields (Lean `HasMuQ`); L_psi(l) is "l-cyclotomic" in (8).
- Conventions made explicit at the end of the definition (review m6; Lean re-read: `AbF.HasMu (A) (l : ℕ)`, `HasMuQ (l : ℕ)`, `IsLayer (l j : ℕ)`, `Lchi (ψ) (l : ℕ)`, `WinPair (eps Y : ℝ)`, `PageN (eps x : ℝ)`): the formalization states (1), (7), (8) for every natural l, (5) for all real eps, Y and (6) for all real x; the paper defines and uses them only for prime l, eps > 0, Y > 1, x > 0.

Ledger: none.

## P2.S1.R12 Host field of psi (theorem, F, Ready A)

Lean read:
- PROOF-READ: `UpperTheory.Top.fieldChi` (all, with private `conductor_divisor_bounds`), `HostParam.Seam.FieldRows`, `Formalism.HC.HostAx`, `HostAx.ofRaw`, `HostRaw.der`, `Formalism.HC.HostDer`, `UpperTheory.Top.KerChi`, `UpperTheory.Top.TwistForm`, `UpperTheory.Top.twistAny`, `Formalism.HC.AnyGrp.keptInXp`, `exceptional_character_condition`, `AnyGrp.QS_le`, `AnyGrp.o_eq`, `Formalism.HC.Frame.two_pow_le_ord`, `HostRaw.Exact`, `HostRaw.PsQ`, `UpperTheory.Top.isChiField` (lines 5-44 of 52 printed; the remaining lines are the converse implication).
- STATEMENT-READ: `UpperTheory.Top.ordAny` (statement and first lines), `UpperTheory.Top.kerChiAny` (statement; its content is P2.S1.R03 (c)), `AnyGrp.psQ`, `AnyGrp.exists_sqq`, `AnyGrp.exact`, `EvenGrp.QS_dvd`.

Root check: `fieldChi` is the statement (existential in the frame and the host; the paper states it for the explicit objects of P2.S1.R02, P2.S1.R03, which are the Lean witnesses). Confirmed.

Disagreements / changes: the threshold e_1 of the sketch is written nu_Xi (the name used for the constant of P2.S1.R02 (iii) in P2_S1_a); e_0(psi) = max(nu_Xi, 2, 4N_psi, 64 o) as read in the proof. The hypothesis q != 3 is part of the Lean statement and is only recorded (`FieldRows.q_ne_three`); the proof says it is unused. (vi) is cited from P2.S1.R11 (iii), where `twistAny` is proved. Lean line after the repair (review m5): `UpperTheory.Top.twistAny`, `UpperTheory.Top.TwistForm`, `Formalism.HC.AnyGrp.keptInXp`, `Formalism.HC.AnyGrp.exceptional_character_condition` are roots of P2.S1.R11 only (which proves them) and are listed as inputs in the Lean line of P2.S1.R12 (`fieldChi` uses them at lines 55-56 of its proof, re-read). LEAN_ROOTS CHANGE TO REPORT: move these four names from `lean_roots` of P2.S1.R12 to `lean_roots` of P2.S1.R11 in results_part2.jsonl, and re-run the order check (P2.S1.R11 precedes P2.S1.R12 and is already in its deps, so no reordering is expected).

Results used: all listed deps; nothing outside them.

Ledger: none.

## P2.S1.R12a Fields with the host-field property: CM, conductor, level (lemma, F, Ready B)

Lean read:
- PROOF-READ: `UpperTheory.V.isCMField_of_isChiField` (all); `UpperTheory.V.conductor_bounds_of_isChiField` with private `descend`, `finrank_le`, `lcm_le_mul'` (all); `UpperTheory.V.HV.hostCond` (all); private `exists_modEq_one_unitOfCoprime_not_mem_host_H`, `unitOfCoprime_not_mem_host_H_of_cond`, `exists_coprime_modEq_one_chi_ne_one_of_primitive`, `subgroup_eq_of_chr_hasLevel` (all, `HostCond.lean` 50-324); `UpperTheory.V.HV.hostLevel` (all); `UpperTheory.V.Chr.abLevel` and `UpperTheory.V.Chr.levChange` (top level); `UpperTheory.V.HV.Host`, `Host.N`, `Host.H`, `Host.q` (= chi.N), `UpperTheory.V.Chr.HasLevel`.
- STATEMENT-READ / not read: `exists_coprime_modEq_of_modEq_one_div` (CRT lifting; meaning taken from its use), the helpers of `Chr.abLevel` (`down`, `exists_sub`) and of `Chr.levChange` (`level_iff`, `change`), `Chr.levGal`, `Chr.clsOnto`; `HostParam.SlopeTestRemainingChoices.GaussRoot.exists_gauss` (used through its conclusion G^2 = -q, sigma_a G = (a/q) G), Mathlib `NumberField.IsCMField.of_isAbelianGalois`.

Root check: (i) `isCMField_of_isChiField`, (ii) `conductor_bounds_of_isChiField`, (iii) `hostCond`, `hostLevel` (with `Host`, `Host.N`, `Host.H`, `Chr.HasLevel` unfolded). Confirmed. Evidence upgraded from SR to PR for `hostCond`, `hostLevel`.

Route (iii) differs from Lean, equivalently: Lean obtains the level from the general Part XII lemmas `Chr.abLevel`, `Chr.levChange` and minimality from uniqueness of the subgroup at a level (`subgroup_eq_of_chr_hasLevel`, via `Chr.levGal`). Those lemmas are not units of the paper before this point; the text proves what is needed directly by Galois theory of cyclotomic fields: descent to Q(zeta_{N_E}) (as in `descend`), independence of the fixing subgroup H_n(E) from the embedding (normality of E), the preimage property under level change, exactness of H_E at every prime of N_E (Lean's case analysis: p = q, p = d with u = -1; p | N_psi with v_p(N_E) = v_p(N_psi) by primitivity; p = 2 with u = 1 + 2^{nu+1}), and minimality by CRT. (i) follows Lean, with the CM conclusion for an abelian totally complex field proved in four lines instead of citing `IsCMField.of_isAbelianGalois`. Repair: in Step 2 of (iii) the extension of alpha_F^{-1} tau' alpha_F to an automorphism of Q(zeta_N) is now justified by normality of Q(zeta_N)/Q (splitting field of X^N - 1), not of F (review m7); the conjugation automorphism is c_0 (was c') and cond(E) in (ii) is N_0 (was c'') (review m8).

Results used not in deps [P2.S1.R11a]: none from the paper; standard facts (quadratic Gauss sums, Ireland-Rosen Ch. 6; primitive characters, Davenport Ch. 5).

Consumers (Part XII): `vwinAt_of_joint` ((i), (ii)), `thmHV` ((iii)); `UpperTheory.V.HV.hostIndex` still has no unit (as the note says).

Ledger: none.

---

STATEMENT PASS: not required (all six units are Ready A or B).

Ledger entries for the whole chunk: none.

Side effect to report: a combined test build (both halves of the section) was written by the harness to `paper/tex/build/scratch_P2_S1_b_writer_combined/` (the harness names its output directory after `--name`); nothing else outside the output files and `paper/tex/build/P2_S1_b/` was written.

Page count reported by the harness: 13 pages (`build_section.py ... --name P2_S1_b`: OK, pages=13, 0 undefined control sequences).

Repair pass: the combined test build of both halves was written to `paper/tex/build/scratch_P2_S1_b_repair/` (the scratch directory of this chunk and role); nothing else outside the two output files and `paper/tex/build/P2_S1_b/` was written. After the repair: OK, pages=13, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt.

---

## REVIEW RESPONSES (review `paper/tex/reviews/P2_S1_b.review.md`)

- m1 (R09, density) FIXED: the four-line derivation of Phi_beta(1) = exp Lambda(beta) and of its positivity is replaced by one sentence citing Washington, Introduction to Cyclotomic Fields, Ch. 2 (|N(omega_u - 1)| is the value at 1 of the delta_u-th cyclotomic polynomial: p for a power of the prime p, 1 otherwise). Positivity is not needed (absolute values). Lean re-read: `log_abs_eval_one_cyclotomic_eq_vonMangoldt` uses exactly these two Mathlib values. The cyclotomic polynomial is no longer given the letter Phi (global symbol of C.2).
- m2 (R09, W6) FIXED: eta = zeta^{1-u} renamed omega_u; the primitive d-th root of R10 Step 1 renamed z_0; the three kappas: p-exponent of (a) now alpha, alpha'; the index of (b1) is written [Gamma_delta : Gamma_delta cap U] with no letter; kappa_beta of (b4) now lambda_beta; g(beta') removed with the derivation (m1); g' = gcd(delta, delta') of (b2) now delta''. Also renamed, in the same spirit: u_0 of (b4) (reserved, C.1) now v_0; the ideal a of (a) now b (a is the abelian datum of R11a), and the element x of (a) removed by rephrasing. kappa now occurs only as kappa_d in R10.
- m3 (R10, W6) FIXED: Step 2 no longer has a summation index (the geometric sum is written out with dots); the statement refers to K = Q(y) as fixed before P2.S1.R07 instead of redefining it.
- m4 (R11, W4/W5) FIXED: part (iv) moved to a remark (`rem:P2S1-count`) right after the lemma, stated for general Xi (|Xi| in place of o), marked as a deduction for the exposition with no Lean counterpart, with its proof; the last sentence of the proof of R11 deleted. Recorded above under P2.S1.R11 and as a line "FOR APPENDIX B" (Appendix B is not this chunk's file; editors to add it).
- m5 (R11/R12, W1) FIXED: twistAny, TwistForm, AnyGrp.keptInXp, AnyGrp.exceptional_character_condition kept as roots of R11 and listed as inputs ("these four stated in P2.S1.R11") in the R12 Lean line. LEAN_ROOTS CHANGE reported under P2.S1.R12: editors to move them from P2.S1.R12 to P2.S1.R11 in results_part2.jsonl and re-run the order check.
- m6 (R11a) FIXED: the datum notion is now "l-cyclotomic" (fields keep "contains mu_l"); item (5) now refers to the admissible pairs of P2.S3.R01 instead of repeating them, WinPair moved out of the roots of R11a (duplication REPORTED to the editors, with the forward-pointer caveat, under P2.S1.R11a); the restrictions to prime l, eps > 0, Y > 1, x > 0 are stated as explicit conventions at the end of the definition, with the Lean generality (natural l, arbitrary reals).
- m7 (R12a, justification) FIXED: "(F/Q is normal)" replaced by "(Q(zeta_N)/Q is normal: it is the splitting field of X^N - 1)". Re-checked: alpha_F^{-1} tau' alpha_F is a Q-automorphism of the subfield F of Q(zeta_N), and it extends because Q(zeta_N)/Q is normal; the rest of Step 2 is unchanged.
- m8 (R12a, W6) FIXED: c' renamed c_0, c'' = cond(E) renamed N_0 (sentence reworded: E embeds into Q(zeta_{N_0}) by the definition of the conductor).
- m9 (section-wide, W6) REPORTED, no text change (the letter is fixed by P2_S1_a.tex, another agent's file, and by the blueprint sketches): `u` is reserved in C.1 (word) but is used throughout Section 1 for residue classes and integers prime to N (sigma_u, art(u), [u], delta_u, "u lies in H"). Proposal to the editors: either add to C.2 the exception "u: a residue class or an integer prime to the modulus, in P2.S1 only" or rename it (e.g. to v) in both halves of Section 1 at once. NOTATION PROPOSALS (statement-level symbols introduced in this chunk): delta_u (additive order of u - 1), Gamma_delta (kernel of reduction mod delta), rho_U(delta) (note: clashes with the place map rho_t of C.2; alternative proposal: varrho_U), S_U, f_U (least divisor with Gamma_{f_U} in U), chi_theta (primitive character of theta o art), theta^{(chi)}, chi_B, pr_B, Lambda_Xi, theta_q, "kept", "bounded", abelian datum frak a = (M, H), "lies in H", "l-cyclotomic", frak a_psi, "field of", "composite field", "host field", "prime pair", "window pair" (= admissible pair), "page condition", "layer", L_psi(l), B_psi, p_K, h^*, p_1, o', cond(E), N_E, H_E, H_{M_1}(E). Local bound letters only inside one proof: omega_u, alpha, alpha', lambda_beta, v_0, D_beta, L_0, delta'', z_0, s_0, kappa_d, c_0, N_0, L_1, zeta_1, alpha_F, C(u).

## EDITORIAL, 2 DEC 2026: RAW-HOST AXIOM NAMES

Old Part II names (RH1) to (RH9) replaced by Part I's names (R1) to (R5) (R5)(a)-(e), so that Part II follows Parts 0 and I.

Map used (by content, checked against the definition res:P1.S5.R09 in P1_S5.tex): (RH1) -> (R1) [q, d prime, q = 3 mod 8, d = 7 mod 16, (-d/q) = 1; the clause nu >= 2 of (RH1) is in (R2) in Part I]; (RH2) -> (R2) [nu >= 2, 2^(nu+2) | Q_S, gcd(Q_S,qd) = 1, (-d/l) = 1 for odd primes l | Q_S]; (RH3), (RH4) -> (R3) [E Galois, the isomorphism gal, y^2 = -d, sigma(y) = g_2(sigma) y]; (RH5) -> (R5) (a) [compatibility of art with the cyclotomic action through iota]; (RH6) -> (R5) (b) [art(-1) = c]; (RH7) -> (R5) (c) [h of the A-coordinate of art(u) is [u]]; (RH8) -> (R5) (d) [u = 1 mod Q_S q gives art(u) in {1, iota_d}]; (RH9) -> (R5) (e) [u = 1 mod Q_S d gives art(u)^2 = 1]. Part I's (R4) (the root of unity and the embedding) was data, not a numbered axiom, in the old Part II list. No mathematical content, label, \Lean line or origin mark changed; Part II's letters for the data are kept.

- 9 old tokens renamed: line 3 (comment, (RH1) to (RH9) -> (R1) to (R5)); 80 ((RH5) -> (R5)(a)); 86 ((RH9) -> (R5)(e)); 92 ((RH1), (RH2) -> (R2), as nu >= 2 and 2^(nu+2) | Q_S are both in (R2); (RH7) -> (R5)(c)); 94 ((RH2) -> (R2); (RH7) -> (R5)(c)). All in the proof of res:P2.S1.R09 or in a comment.
- Noted, not changed: lines 92 and 94 write t(art(u)) for the A-coordinate, which P2.S1.R01 calls g_A.
- Build: python build_section.py .../P2_S1_b.tex --name P2_S1_b_rh -> OK, 13 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 8pt); 41 undefined references (other sections).


---

## REVIEW 2 (PASS 3)

Stage B proof-level second read of `paper/tex/sections/P2_S1_b.tex` (all 7 numbered environments: `res:P2.S1.R09`, `res:P2.S1.R10`, `res:P2.S1.R11`, `rem:P2S1-count`, `res:P2.S1.R11a`, `res:P2.S1.R12`, `res:P2.S1.R12a`; all 6 proof blocks; 0 `\LeanRef` pointers; all 119 unique dotted Lean identifiers in `\Lean{...}` lines checked, 118 in the project index plus Mathlib `NumberField.IsCMField.of_isAbelianGalois` verified at `IsCMFieldOfIsChiField.lean:60`).

### Lean declarations read in this pass

- **`res:P2.S1.R09`**
  - `PROOF-READ`: `Formalism.HC.Der.Rd.log_abs_eval_one_cyclotomic_eq_vonMangoldt`, `log_abs_norm_sub_one_mul_totient_eq`, `log_norm_cyc`, `absNorm_map_algebraMap_eq_pow_finrank`, `log_norm_root`, `adjoin_top`, `gal_inj`, `minpoly_map`, `absNorm_diff`, `log_discr_tower`, `log_discr_sub`, `log_norm_weight`, `log_rd` (`RdDiff.lean`); `sum_totient_pow`, `weight_sum`, `order_dvd_iff`, `mem_ker_iff`, `KK`, `abel`, `rho_eq`, `rho_le`, `half_le_rho`, `rho_le_half`, `KK_gcd` (`RdArith.lean`); `SS`, `log_index_le`, `SS_le`, `rho_two`, `le_SS` (`RdBound.lean`); `cycRat`, `dvd_discr_of_inertia`, `hcl_eq_one`, `log_rd_eq`, `rd_pos`, `two_dvd`, `hH_art`, `div_d`, `div_q`, `q_ne_d`, `exists_d`, `exists_two`, `rho_d`, `rho_q`, `Formalism.HC.Der.discr_primes`, `rd_ge`, `rd_le`, `rd_sq_ge` (`DvdDiscrOfInertia.lean`).
- **`res:P2.S1.R10`**
  - `PROOF-READ`: `Formalism.HC.Der.kc_eq_of_pow_eq_one`, `kc_no_root_d`, `kc_iod_fix`, `kc_conj_mul_self`, `norm_mu` (`KcEqOfPowEqOne.lean`); `kc_sqd_ne_zero`, `kc_mem_Psi_iff`, `kc_gal_conj`, `kc_sqd_mem`, `kc_restrict_mem_Psi`, `kc_fixK`, `kc_cc_not_mem`, `kc_iod_not_mem` (`KcBase.lean`); `Formalism.FrobeniusOrbits.Mu.mu_le_ram`, `mu_mem_pow`, `mu_card_le_two` (`MuCardLeTwo.lean`).
- **`res:P2.S1.R11` and `rem:P2S1-count`**
  - `PROOF-READ`: `Formalism.HC.AnyGrp.data`, `frame`, `o_eq`, `twoGroup`, `QS_le`, `exact_data`, `thetaA`, `theta`, `theta_mem`, `thetaA_toA`, `host`, `psQ`, `exact`, `exists_sqq`, `theta_art`, `prim_theta`, `keptInXp`, `exceptional_character_condition`, `o_eq_level` (`AnyLevel.lean`); `UpperTheory.Top.twistAny` with private `exA`, `exSign`, `mem_ann_zpowers_iff_apply_eq_one`, `xiW_zpowers_eq_one_iff_apply_unitsMap`, `dvd_lemma_3` (`TwistAny.lean`); `Formalism.HC.An.Induces`, `Induces.unique`, `induces_of`, `Formalism.HC.Frame.psC`, `TrivialOnFirstFactor`, `Xp`, `Xm`, `Formalism.HC.HostRaw.dir`, `dirAt`, `IsPrimOf`, `prim`, `isPrimOf_prim`, `isPrimOf_iff`, `dir_unit`, `Kept`, `kept_iff`, `Bounded`, `KeptInXp`, `ExceptionalCharacterKept` (`Analytic.lean`); `Formalism.HC.HostRaw.art_eq_of_prim_eq`, `Formalism.HC.EvenGrp.thetaB`, `mem_iff` (`OfCharLevel.lean`); `Formalism.HC.Level.cyc`, `Level.ofSub` (`ExplicitFormulaErrorOfHostConditions.lean`).
  - `STATEMENT-READ`: `UpperTheory.Top.TwistForm`, `Formalism.HC.EvenGrp.xi`, `Formalism.HC.ModData.eta`.
- **`res:P2.S1.R11a`**
  - `PROOF-READ`: `UpperTheory.V.AbF`, `AbF.ker`, `AbF.deg`, `AbF.HasMu`, `AbF.ofChar`, `AbF.cyc`, `IsAbField`, `IsCompField`, `condF`, `IsLayer`, `Kstar`, `ordC`, `pK`, `hStar`, `pOne`, `Bchi`, `AbF.ker_ofChar`, `isCompField_ofChar`, `AbF.hasMu_cyc`, `prime_of_mem_Bchi` (`StmtFields.lean`); `UpperTheory.Top.IsChiField`, `WinPair`, `PageN`, `VAt`, `VWinAt`, `VWin`, `exists_pageN` (`ExistsPageN.lean`); `UpperTheory.V.PrimePair`, `Lchi` (`PrimeSetBoundDataOfPrimitiveChar.lean`); `UpperTheory.V.HasMuQ` (`LemmaK.lean`).
- **`res:P2.S1.R12`**
  - `PROOF-READ`: `UpperTheory.Top.fieldChi` with private `conductor_divisor_bounds` (`FieldChi.lean`); `UpperTheory.Top.ordAny` (`OrdAny.lean`); `UpperTheory.Top.kerChiAny` (`KerChiAny.lean`); `UpperTheory.Top.isChiField` (`IsChiField.lean`).
  - `STATEMENT-READ`: `HostParam.Seam.FieldRows`, `UpperTheory.Top.KerChi`, `Formalism.HC.HostRaw.Exact`, `HostRaw.PsQ`, `Formalism.HC.HostAx`, `Formalism.HC.HostDer` (all 30 fields checked against `res:P2.S1.R05`--`res:P2.S1.R10`).
- **`res:P2.S1.R12a`**
  - `PROOF-READ`: `UpperTheory.V.isCMField_of_isChiField` (`IsCMFieldOfIsChiField.lean`); `UpperTheory.V.conductor_bounds_of_isChiField` with private `lcm_le_mul'`, `descend`, `finrank_le` (`ConductorBoundsOfIsChiField.lean`); `UpperTheory.V.HV.hostLevel` with private `coe_unitsMap`, `pm_iff`, `jac_iff` (`HostLevel.lean`); `UpperTheory.V.HV.hostCond` with private `unitsMap_unitOfCoprime_coe_eq`, `exists_coprime_modEq_of_modEq_one_div`, `subgroup_eq_of_chr_hasLevel`, `exists_coprime_modEq_one_chi_ne_one_of_primitive`, `unitOfCoprime_not_mem_host_H_of_cond`, `exists_modEq_one_unitOfCoprime_not_mem_host_H` (`HostCond.lean`).
  - `STATEMENT-READ`: `UpperTheory.V.HV.Host`, `Host.N`, `Host.H`, `UpperTheory.V.Chr.HasLevel`.

### Repairs applied in `paper/tex/sections/P2_S1_b.tex` (proof-only; 0 statements changed)

1. `res:P2.S1.R09` (proof of (c1) and (c2), lines 92 and 94; major): replaced undefined `h(t(\mathrm{art}(u)))` by `h(g_A(\mathrm{art}(u)))` to match `res:P2.S1.R01` and raw-host axiom `(R5)(c)` in `P2_S1_a.tex` (and avoid reusing the reserved letter `t` as an undefined coordinate function).
2. `res:P2.S1.R11` (proof, `(P1)`, line 134; minor): replaced "By the definition of $\xi$ and $\eta$ in \cref{res:P2.S1.R02}" with "By the definition of $\eta$ in \cref{res:P2.S1.R02} and $\xi=\mathrm{pr}_B\circ\eta$" (since `res:P2.S1.R02` names the second component $\beta$, while $\xi$ is introduced in `res:P2.S1.R11`).
3. `res:P2.S1.R12a` (proof of (iii), Step 3, line 241; minor): expanded `($\gcd(\cond,N_E/p)=\cond/p$)` to `($\gcd(\cond,N_E/p)=\cond/p$ and $\operatorname{lcm}(\cond,N_E/p)=N_E$)` so that determination of the residue class $u \in (\Z/N_E\Z)^\times$ by CRT is immediate.

### Verification build

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S1_b.tex" --name P2_S1_b_rev2`: `OK`, 13 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines in `main.log`, 0 overfull boxes > 10pt (max 8pt), 0 non-ASCII characters; 41 undefined references (all to verified labels in `P2_S1_a.tex`, `P1_S2.tex`, `P2_S3_a.tex`). Scratch archive written to `paper/tex/build/scratch_rev2_P2_S1_b/lean_audit.txt`.
