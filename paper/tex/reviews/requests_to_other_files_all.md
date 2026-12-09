# REQUESTS TO OTHER FILES, collected from the closure reports of both passes

### P3_S4_a (pass 1)

- P7_S1.tex, `res:P7.S1.R03` (8): it says that M_G and the edge operators are defined "before res:P7.S7.R13a.L1"; the definition of M_G is the paragraph "Local gain data and their lattices" of P7_S7_i.tex, before `res:P7.S7.R13d.L1`.
- P16 (Appendix D tables and the ledger statistics of P16_S15.tex, "Part 3 (5 remarks ...)"): Part III now has 2 Ledger remarks (`res:P3.S4.R01e.ledger`, `res:P3.S4.R08a.ledger`); the rows for `res:P3.S4.R09a.ledger`, `rem:P3.S4.R22c.ledger`, `rem:P3.S4.R19.ledger` should be removed and the two remaining rows reduced to the residues now stated.

### P3_S4_b (pass 1)

- P11_S4_b.tex, `res:P11.S4.R05.D1` (b): "the finite set V_D of avoided places of D" is now defined in `res:P3.S4.R09a` (b); add the citation. The paragraph "Norm choices" before it may cite `res:P3.S4.R09a` (b) for the comparison maps c_{w,j}, which are part of a norm choice.
- P6_S10_a.tex, `res:P6.S10.R04` (c): its reference "the basic tie (e) of res:P3.S4.R08a (A1)" is still correct; (e) is now stated with the measures sc(r,ε)μ_G(ε) and the sign vector of R04 itself.
- P16 (Appendix D): the row of `res:P3.S4.R09a.ledger` should be removed and the row of `res:P3.S4.R08a.ledger` reduced to the two records above.

### P3_S4_c (pass 1)

- P14_S4_f.tex, `res:P14.S4.O12.ledger`: "This is the open item of rem:P3.S4.R22c.ledger" should cite `res:P14.S7.R06b` and `rem:P14.S7.R06b.ledger` instead; rem:P3.S4.R22c.ledger is no longer a Ledger remark (it now records the correspondence (F1)-(F3) = res:P14.S7.R06b (i), (ii), (v), (iii), (iv)).
- P14_S7_a.tex, `rem:P14.S7.R06b.ledger`: the sentence "The same five theorems are the subject of the Ledger remark of res:P3.S4.R22c" should be removed (that remark is now an ordinary remark pointing to res:P14.S7.R06b).
- P16 (Appendix D): rows of `rem:P3.S4.R22c.ledger` and `rem:P3.S4.R19.ledger` to be removed.

### P4_S3_b (pass 1)

- P15_S5.tex, `res:A.5.7`(b): the entry states the formalization's form of the first-term identity (arbitrary Schwartz-Bruhat Phi, height of open finite level, weak-closure vanishing of the residue) and attributes it to Kudla-Rallis, Ichino and Gan-Qiu-Takeda, whose theorems concern K-finite data. Either verify that the cited theorems cover this form, or say that this form is proved in the formalization (`PositivityTheory.Rg.Rsw.resCore`) and restrict the attribution to the K-finite case. `res:P4.S3.R14` relies on the formalization's own proof, still open in items (A)-(C) of `res:P4.S3.R14.ledger`.
- P15_S5.tex, `res:A.5.1`: Appendix A requests 1 and 2 above would naturally become new parts of this entry.

### P4_S4 (pass 1)

- P15_S5.tex, `res:A.5.2`(b): the moderate-growth bound is stated for Schwartz-Bruhat functions with Phi in S(M_{m x d}(A_F)); the paper uses it for theta functions in the lattice model (here `rem:P4.S4.R03.ledger`(i)). If request 1 of the P4_S3_b closure (change of model) is added to Appendix A, `res:A.5.2` could say that its bounds hold for theta functions through that change of model.
- P15_S5.tex, `res:A.5.10`(b): takes the K_S x K_T-fixity of lattice vacua as a hypothesis of the setting (as does `res:P4.S5.R01`(iii)); Appendix A request 3 above supplies it.

### P6_S2 (pass 1)

- P7_S5_d.tex, `res:P7.S5.R13.ledger`: it says that the two at-point inputs are inputs "which the ledgers of res:P6.S2.R07, res:P6.S2.R08 defer to this Part". Those remarks of P6_S2 are no longer Ledger remarks; they now state that the applications are made in the proof of res:P7.S5.R13 ((K2), (K3)). The wording there can say that the inputs are open items of Part VII itself.
- P7_S2.tex (around line 338) and P7_S5_b.tex (note (1) after res:P7.S5.R05): they rely on res:P6.S2.R08 (iii), whose statement is now complete (theta_B is defined in res:P6.S2.R03.rem) but whose proof remains open (res:P6.S2.R08.ledger).
- P16_S13_a.tex (table of results): add rows for res:P6.S2.R06b.L4 (Lean GlobalTheory.SigmaConj.sgStar_facts), res:P6.S2.R06b.L5 (GlobalTheory.JetConj.JetRel), res:P6.S2.R06b.L6 (GlobalTheory.T.galois_taylorSeries_canonicalOddTheta_all) and res:P6.S2.R06b.L7 (GlobalTheory.JetConj.galois_translate_sgStar); the rows of res:P6.S2.R03.ledger, res:P6.S2.R06b.ledger, res:P6.S2.R07.ledger (if listed) are no longer Ledger remarks.
- P15_S4.tex (Appendix A): entries requested above (the editors may extend res:A.4.5 instead).

### P6_S3 (pass 1)

- P6_S5_a.tex, res:P6.S5.R03.L4: res:P6.S3.R04 (b) now cites it for the existence of charts at twist places for every stage (its own remark rem:P6S5a.ledgerR03 records the open part of its proof).
- P16_S13_a.tex (table of results): the first Lean root of res:P6.S3.R02 is now GlobalTheory.ChainOnto.LevFacts (editors' item F16); the row should be updated if it lists ontoAll_of_classicalTheorems.
- P15 (Appendix A): requests 1 and 2 above.

### P6_S4_a (pass 1)

- P6_S6_a (res:P6.S6.R08 (b), rem:P6.S6.R08.ledger), or a new definition unit: list all axioms of grid data, of their Weil data and of volume data (Lean `GlobalTheory.ChiGrid.GridData`, `GridData.Weil`, `GlobalTheory.FunObj.Vol`, `Vol.IsRow`); res:P6.S4.R02 and res:P6.S9.R06 quantify over these records.
- Editors / a definition unit for real data: the full model laws (`Formalism.IndefR.Links.RealDat.IsModels`, 21 clauses) and theta-pair laws (`RealDat.IsThP`, 7 clauses); used by res:P6.S4.R03, res:P6.S6.R08, res:P6.S9.R06.D1.
- Blueprint (editors): the Lean root `GlobalTheory.SW.level_theta_span` belongs to P6.S4.R03 (it is the analytic core of res:P6.S4.R03.L5), not to P6.S4.R02a; and `GlobalTheory.T.exists_separating_models` (root of P6.S9.R06) is used in res:P6.S4.R02.L5 (C6), which now cites res:P6.S9.R06.L2 (b) by forward reference.
- P6_S6_f (rem:P6.S6.R42a.L1.ledger, items (a)-(c)): the support argument of the small vector of res:P6.S4.R04.L2 and of the coset vector of res:P6.S4.R02.L7 is written here following `GlobalTheory.SuppLevO.finE_mem_lev` and `GlobalTheory.CosSupport.cosSupp`; the editor of P6_S6_f may cite these for fact (a) of that Ledger if the level data agree.

### P6_S4_b (pass 1)

- P6_S3 (res:P6.S3.R02.ledger (i)): state the trivial bound also for a spherical vector with a bounded non-zero matrix coefficient (not only for unitarisable representations); res:P6.S4.R05.L1 (PB) cites it in that form (Lean `GlobalTheory.Core.Rk.BdSplit.paramBound_split`, `GlobalTheory.Core.Rk.ParamInert.paramBoundOn_nonsplit`).
- P4_S5 (res:P4.S5.R02): the parameter transfer is stated for the upward direction; res:P6.S4.R05.L4 (iv) needs the downward form (a non-zero theta integral of a spherical eigenvector of U(T) gives a spherical eigenvector of U(S) with the same relation). A sentence there that the relation is symmetric (Lean `GlobalTheory.DownInert.unrCorr_inert`, `GlobalTheory.SplitCorr.unrCorr_at`) would allow a pure citation.
- P6_S4_a / editors: a defining unit for real data with all clauses of the laws (`Formalism.IndefR.Links.RealDat.IsModels`, `IsChain`, `IsThP`, `IsFam`, `GlobalTheory.LiftRows.Given`, `GoodTypes`, `FWT.QGuard`, `ParameterChoice'`); used by res:P6.S4.R05 and its lemmas.

### P6_S5_a (pass 1)

- P6_S4_a / editors: a defining unit for real data with all clauses of its laws and of (G) (`Formalism.IndefR.Links.RealDat`, `GlobalTheory.LiftRows.Given`, `GlobalTheory.Hk3.Core`); res:P6.S5.R05 to res:P6.S5.R07 quantify over these records.
- P15_S6 (res:A.6.7): if the compact Schur orthogonality entry does not already cover the unfolding over a definite unitary group used in res:P6.S5.R05 (i), add a sentence (Lean `GlobalTheory.T.unfolding_schur_orthogonality_definite_coefficients`).

### P6_S5_b (pass 1)

- Part XIV (P14_S4_e res:P14.S4.O00b or P14_S4_g res:P14.S4.D07a), or P6_S5_a: a defining unit for the real datum of the indefinite realisation and its six core conditions (GlobalTheory.Hk3.Core: lev, grp, fam, models, chain, thP) is missing; P6_S5_b (rem:P6.S5.R11.ledger) and P6_S5_a (its ledger on P6.S5.R05) both depend on it.
- A unit for the Galois output of the rational theta lift (GlobalTheory.T.conjugatesOfRationalThetaLift_from_characterisation, GlobalTheory.LowRow.GalOut), wherever the rational theta lift is treated (Part XIV or Part VI), would close rem:P6.S5.R12.ledger.
- res:A.5.9 (P15_S5): its part (a) is stated for rk B <= 2 rk A only; P6_S5_b uses the convergent range rk B > 2 rk A (proved in the formalization). If A.5.9 is meant to cover both ranges, its statement should say so.

### P6_S6_a (pass 1)

- `P13_S5_c.tex` (its text paraphrases (H6)-(H10) as "the five conditions of the character tuples of the point"): (H6)-(H10) of res:P6.S6.R08 now range over the finite places of the coefficient field LL (Lean `RealDat.twPl`, `RealDat.mu`); any sentence there or in `P14_S4_e.tex` that speaks of places of E for these tuples should be aligned.
- `P6_S9_b.tex` (`res:P6.S9.R06.D1`): it refers to "the Eisenstein-series tie (H2) and the group record (H11) ... of res:P6.S6.R08 (a)"; these are now written out there; no change needed, but its remark `res:P6.S9.R06.D1.rem` may drop any statement that they are undefined.
- Whoever defines the indefinite realisation data (family datum, real datum and its laws, face) for `rem:P6S5a.ledgerR05` and `rem:P6.S4.R03.ledger` (ii) should also close items (1)-(2) of `rem:P6.S6.R08.ledger`.

### P6_S6_b (pass 1)

- P6_S6_a.tex (`res:P6.S6.R08`, `res:P6.S6.R10a`, `rem:P6.S6.R08.ledger`): the objects used by the remaining Ledgers of this file (grid choices with their classes, expansions, flat integrability and vectors; v_K; matched pairs, big and small kernels; the maps j_X, theta_down, e_0 of the real datum) are introduced there only by name. Defining them would allow the items of `res:P6.S6.R10c.Ledger` to be written. If P6_S6_a also defines the grids of a real datum (Lean `GlobalTheory.Grid.GridPre` with `GridPre.Is`), the paragraph "The grid" here should cite it and `res:P6.S6.R10b.Ledger` (i) can be dropped.
- P16_S13_a.tex (Appendix B table): add rows for the new results `res:P6.S6.R10b.L4` (`GlobalTheory.KernelSeminorm.thetaGrowth`), `.L5` (`GlobalTheory.FockDensity.fockDense`), `.L6` (`GlobalTheory.Mem.Lift.IsKerSys.lift`), `.L7` (`GlobalTheory.T.automorphicForm_uniformLimit_discreteSeries_series`), `.L8` (`GlobalTheory.CuspPureApprox.exists_sum_approx_pure_cusp_form`), `.L9` (`GlobalTheory.T.definite_unitary_cuspidal_decomposition`); `res:P6.S6.R10b.AssemblyLedger` is no longer a Ledger remark.
- P16 (Appendix D, if it lists the items of the former R10b Ledger as open): items (i)-(v), (vii), (ix) and part of (viii) are now proved in this file; the open items are those of the new `res:P6.S6.R10b.Ledger` (i)-(iii) and `res:P6.S6.R10c.Ledger` (a)-(e).
- P6_S7_b.tex: it uses (LC) under the same name; it may cite the definition of (LC) in the paragraph "The grid" of this file (before `res:P6.S6.R10b.L4`).

### P6_S6_c (pass 1)

- P6_S7_c.tex, `res:P6.S7.R18.Ledger`, inputs (E7) and (E4): the place-by-place flat dictionary (`GlobalTheory.FlatPlace.big_placeAt`, via `GlobalTheory.DblStepLoc.contr_flat_expand` and `GlobalTheory.LastStepOne.first_step_flat`) and `GlobalTheory.RowOneCos.offAt_of_shape` (via `GlobalTheory.RowOneCos.inBig_fb`) rest on the local-model flattening laws `GlobalTheory.LocMod.flatFB_holds` (dominated subtree 212), `GlobalTheory.FlatBFLoc.flatBF_of_laws` (210) and `GlobalTheory.FlatLawsDuality.flatLaws_all` (7). The blueprint listed the first as a root of P6.S6.R16, but no result of P6_S6_c uses them; (E7), (E4) should name them among their inputs so that they are accounted for where they are used.
- P15_S5.tex, `res:A.5.1` (c): the printed clause describes the properties of "a Weil datum" but does not state its existence; P6.S6.R15 uses the existence (for every standard character and every pair of characters with chi|A^x = eta^s, chi'|A^x = eta^{s'} there is a Weil datum with (W1)-(W6)), which is on the Lean line of A.5.1 (`GlobalTheory.Published.WeilRepresentationExists`). An explicit existence clause would make the citation exact.
- P16_S13_a.tex (Appendix D): the Ledger remarks `res:P6.S6.R15.ledger`, `res:P6.S6.R16.ledger`, `res:P6.S6.R17.ledger`, `res:P6.S6.R18.ledger`, `res:P6.S6.R21.ledger`, `res:P6.S6.R25.ledger` no longer exist; `res:P6.S6.R19.ledger` and `res:P6.S6.R26.ledger` remain with reduced content.
- P6_S6_d.tex, proof of `res:P6.S6.R30` (input (1)): it refers to "the ledger" of R26; the remaining open item is exactly R26.L1 as described in `res:P6.S6.R26.ledger`.

### P6_S6_d (pass 1)

- P6_S6_c, res:P6.S6.R18.L1 (present in the file, not yet in the label index): when indexed, the citations "equivariance law of the
  BF flattening ... proof of \cref{res:P6.S6.R18} (Step 1)" in (F4) of R32.L2 and (E1) of R32.L8 can point to it directly.
- P6_S6_c, res:P6.S6.R19.ledger item (1) (equivariance of the FB flattening under R_B): the computation is sketched in (E3) of the
  proof of res:P6.S6.R32.L8 (following `flatFB_flagN` and `jacobiToBesselFlat_intertwines_weilAction`); the R19 editor may use it.
- P6_S6_c, res:P6.S6.R26.ledger law (i) (BiAct): res:P6.S6.R32.L11 depends on it; when it is resolved, nothing changes here.
- P6_S6_c, res:P6.S6.R25: the twist index set is written 𝒯 there (clash with the top set of C.2); this file uses 𝔖 and says so.

### P6_S6_e (pass 1)

- P16_S13_a.tex (appendix table of results): rows for res:P6.S6.R42.L5led, L6led, L7led, L10led, L11led now refer to remarks titled "Formal sources of ..." (no longer ledgers); new results res:P6.S6.R42.L16 (Lean root `GlobalTheory.MiTop.TailColumnRecursion.pos_0`), L17 (`GlobalTheory.StepVecLaw.stepVec_lifts`), L18 (`GlobalTheory.GoodFix.thDn_act`), L19 (`GlobalTheory.T.itSpans_MY_succ`) should be added.
- P6_S3.tex, res:P6.S3.R02 (d), (j): cited here for stages of the chain of the real datum with principal level (trivial pair (H, chi_H)); its proof uses only (M1)-(M5) and applies; no change needed, but the statement could say explicitly that it holds for every admissible pair (H, chi_H), including the trivial one.

### P6_S6_f (pass 1)

- P6_S3, res:P6.S3.R05: the statement is printed for stages for (c,w) only; it is used here (L4, L7, via (N12)) for stages for c. Add "(or for c)" to the hypotheses, as in res:P6.S3.R04; the printed proof applies verbatim (the only twisted-specific step, |chi_{s'}| = 1, is P6.S3.R02 (a) for stages for c). Lean: `GlobalTheory.T.thetaLiftUpwards_in_cuspSpan`, `GlobalTheory.T.thetaLiftUpwardsAdjoint_of_rapidDecay`, `GlobalTheory.T.thetaLiftChain_fockVector_levelLaws`. (Referee finding F9.)
- P6_S5_a, res:P6.S5.R05.L1: the inputs (F) and (B) of its proof are delegated there as routine verifications. (F) rests on the one-place identity, now res:P6.S6.R42a.L11, which carries a real argument and is still open, and on the induction of res:P6.S6.R42a.L12. (B) is proved in the formalization by the doubling route of res:P6.S6.R42a.L13, not by "a direct estimate of the Gaussian integral". L11 to L13 are stated for arbitrary hermitian spaces, models, Weil data and vacuum vectors, so they can be cited there.
- P6_S3, res:P6.S3.R04.ledger (iii): the untwisted analogue of the spherical property off S is handled here by a two-sentence argument (disjoint supports; `GlobalTheory.T.thetaChainStep_fockVector_sphericalOffS`). The twisted version there may be closable the same way (`GlobalTheory.T.twistedChainStep_fockVectors_spherical_offS`). This is a suggestion only.

### P6_S6_g (pass 1)

- P15_S6, res:A.6.8: part (b) restates res:P6.S6.R43e as a theorem of the literature. R43e is proved in the paper (P6_S6_g) except for the non-vanishing of the Bessel integral recorded in rem:P6.S6.R43e.ledger. A.6.8(b) should cite res:P6.S6.R43e and that open item instead of the literature; the qualitative decay of request 1 above could replace or complement A.6.8.
- P6_S6_e, res:P6.S6.R42.L1 (h) and (e): define in ordinary mathematics the bottom hypotheses (B1)-(B7) and the level hypothesis (listed in rem:P6.S6.R44.ledger(a)), and the column forms and pairings at z t_S used by the bottom relation (rem:P6.S6.R44.ledger(b)); then the bottom relation can become a numbered result and R44's hypotheses complete.

### P6_S7_a (pass 1)

- `P13_S5_b.tex` (remark citing `SquareLM.twisted_square_local_matching` and `SquareAgree.twisted_theta_integrals_agree` as unproved): the same transport is item (4) of `res:P6.S7.R05.ledger` and item (1) of `res:P6.S7.R06.ledger`; whoever closes it should cite these items so that the open transport is recorded in one place.
- `P6_S9_a.tex` (`res:P6.S9.R01.ledger`, the list of the (Inp) properties): the uniqueness of the vacuum line of a moved lattice (`GlobalTheory.VacLine.eq_smul_of_lift`) is now used in `res:P6.S7.R02.L1`, Step 1; it should be visible among the listed properties if it is one of them.

### P6_S7_b (pass 1)

- `P6_S6_b.tex`, `res:P6.S6.R10c`(c) and item (c) of `res:P6.S6.R10c.Ledger`: "matched pair" is now defined in ordinary mathematics in (N12) of `P6_S7_b.tex` (paragraph "Matched pairs"); the proof can cite it and the Lean names `IsMatched`, `kerBig`, `kerSmall` can leave that Ledger as undefined objects.
- `P6_S7_a.tex`, (N8) (definition of square constants: "every pair matched for r and the frames of S"): the same definition can be cited from (N12) of `P6_S7_b.tex`.
- `P6_S6_a.tex`, `res:P6.S6.R10a` (the flipped local datum T_flip(mu,Phi,w) is named but not defined): it is built from the local square flip, which is item (3) of `res:P6.S7.R13.Ledger`; whoever defines T_flip there should define the local square flip, and this file can then cite it.
- `label_index.tsv` (not a section file): labels of `P6_S6_b.tex` such as `res:P6.S6.R10b.L4` to `L9` are missing from the index; this file therefore cites the statement of (LC) by the paragraph "The grid" (after `res:P6.S6.R10b.D1`).

### P6_S7_c (pass 1)

- `P6_S6_c.tex`, `res:P6.S6.R21.ledger`: item (a) of R21 (u -> contr(u,v) is a theta function) is listed there as not proved. The proof of `res:P6.S7.R18.L3`(c) now writes the argument (following `GlobalTheory.ContrComb.contr_comb_main`) for the stronger bi-theta property; the closer of P6_S6_c may move or adapt it there, so that the argument stands before its first use.
- `P6_S6_a.tex`, `res:P6.S6.R10a`: the local factor aa(w) of s_AA is used there by name only; its definition (Lean `GlobalTheory.FunObj.aaScalar`: coefficient times origin value of the local unfolding term of the bare local grid through the diagonal elements `aaElt`, times a product of |pi^{v'-v}|^{r r'/4} over the opposite path) is now described in the proof of `res:P6.S7.R19.L1`; R10a should define it.
- `P6_S6_a.tex` / `P6_S6_c.tex`: the paper has no ordinary-mathematics definition of the local grid model (local unfolding terms, flattening at a place, tensors along the opposite path); the open items (E2), (E4), (E5) of `res:P6.S7.R18.Ledger` cannot be written before such a definition exists.

### P6_S7_d (pass 1)

- P6_S6_a, res:P6.S6.R08 (b): list among the axioms of a grid datum the signature axiom used here (negative index 0 at the top nodes and at the nodes of the row at height m), and among the axioms of a choice the chain-vector identity form(Theta_t y) = e_0 lift_t(y) under the chain condition (Lean `GlobalTheory.RowTest.form_Th`); this file now cites res:P6.S6.R08 (b) for both instead of rem:P6.S6.R08.ledger.
- P6_S6_a, res:P6.S6.R08 (b) / res:P6.S6.R10a: define the local unfolding terms (`GlobalTheory.FunObj.unfTerm`: coefficient, datum = flat tensor of the moved flipped local datum, local levels), the place models and vacua of the normal datum, and the normalised finite Fock compositions; these are the objects needed to write Ledger items (B) and (C) of res:P6.S7.R21.Ledger.
- P6_S6_a, res:P6.S6.R10a (pairAt): state that the branching pairing B^br is the pairing attached to the tensor product of the standard branching maps of res:P7.S6.R15.L7 (Lean `GlobalTheory.FunObj.brPair` = `pairBK` composed with `Formalism.L2.Col.Br.brStd`); the proof of res:P6.S7.R21.L3 now uses this description.

### P6_S8_b (pass 1)

- `P16_S13_a.tex` (Appendix D table, row `\cref{res:P6.S8.R02.L11a}`, status "PR/SR/INF+L", and row
  `\cref{res:P6.S8.R02}`, status "PR/SR/INF+L"): remove the mark "+L" from both rows (no ledger remains), and add
  rows for the new results `res:P6.S8.R02.L12` to `res:P6.S8.R02.L18` with their first roots (listed above).
- `label_index.tsv`: add the labels res:P6.S8.R02.L12 (definition), L13 to L18 (lemmas); the title of
  res:P6.S8.R02.L11a is now "The route of the formalization; where the gap is used".
- `P15_S6.tex` (`res:A.6.5`, sentence "cited in Part VI for comparison with res:P6.S8.R02"): no change needed; if a
  list of what Part VI uses from `res:A.6.2`(a) is kept, add: analyticity of K-finite vectors and irreducibility of
  the (g,K)-module are now used in `res:P6.S8.R02.L13`(c) and `res:P6.S8.R02.L18`.

### P6_S8_c (pass 1)

- P16_S13_a.tex (Appendix D table): add rows for the new lemmas res:P6.S8.R05.L5 to res:P6.S8.R05.L10 (first Lean roots: GlobalTheory.TraceDiagonal.trace_eq_integral_diagonal; GlobalTheory.T.siegel_compact_translate_bound; GlobalTheory.T.regular_semisimple_conjugate_unipotent_translate; MainStatements.WeightKernel.Dec.decay_holds; GlobalTheory.T.weightedOrbitalIntegral_GL_zero_of_radical_integrals; MainStatements.WeightKernel.vanish).
- P15_S6.tex, Remark rem:A65-ledger: could add that the trace identity used with A.6.3(c) (trace = integral of the diagonal kernel) is proved in res:P6.S8.R05.L5. Optional.

### P6_S8_d (pass 1)

- P16_S13_a.tex (Appendix D table): add rows for res:P6.S8.R09.L3 (first Lean root GlobalTheory.CuspIntertwiner.existsUnique_intertwiner) and res:P6.S8.R09.L4 (GlobalTheory.CuspRepr.exists_allMaps).
- P14_S2_k.tex, rem:P14.S2.R31d.L2.ledger (and the proof of res:P14.S4.R10ah in P14_S4_d.tex): these apply res:P6.S8.R09 in the form of its first Lean root (top-level hypotheses). The paper proves (a), and (b) only relative to the standing conditions; the bridge given_of_top / characterisation_of_weak is open (rem:P6.S8.R09.ledger (2)). Those remarks should cite rem:P6.S8.R09.ledger (2) so that the dependence is visible.
- P15_S6.tex, res:A.6.2(a): optional clause "K-finite vectors are dense in the smooth vectors (Frechet topology)" (Appendix A request 2).

### P6_S9_a (pass 1)

- P6_S7_a.tex, (N5) (definite theta pairs): the definition lists "a vacuum vector e_0 and Weil operators ... with characters and signs" only. The formalization's pairs also carry: (V1) e_0 holomorphic and al(x)U_x e_0 = e_0 on La_0; (V2) the local form of e_0 at every p (`LocForm`); and the axioms of `WeilO` (maps/add/smul/one/mul, lift, inert, split). P6_S9_a states (V1), (V2) and the lifting axiom (W3) and uses them; (N5) should list them (or refer to P6_S9_a's Notation). Also: the Heisenberg translate W_z of (N5) includes the phase ph(pt(z)) = exp(pi i q(pt z)) (Lean `Wd` = `wdPh` * `U`).
- P13_S5_c.tex, lines 106, 110, 128 and 343: "the CM-theta inputs (which hold at every point, \cref{res:P6.S9.R01})" / "the CM-theta inputs are \cref{res:P6.S9.R01}": res:P6.S9.R01 does not prove the CM-theta inputs (the 22 fields of `GlobalTheory.NormSum.Inp`); the formalization proves them (`GlobalTheory.NormSum.inp_all`), and the paper reproduces only the parts used in P6_S9_a, with (I2), (V), (I4deg) open in `res:P6.S9.R01.ledger`. The citation should be to `res:P6.S9.R01.ledger` (or a Ledger of P13_S5_c) with that wording.
- P16_S13_a.tex (Appendix D), rows for res:P6.S9.R01 (lines 1087-1091): the ledgered content of res:P6.S9.R01.ledger is now (I2), (V), (I4deg) only; (I1), (I3) (modulo (V)) and (I4) (modulo (I4deg)) are proved in `res:P6.S9.R01.L5`, `L7`, `L6`.

### P6_S9_b (pass 1)

- P6_S4_a (conventions of the section of `res:P6.S4.R02`): the description of a grid datum's vertex datum lists the ranks and signatures of the core spaces only. It should also state that the row nodes V_{i,0} (1 <= i <= m) have rank r + i(r+6) and m/2 negative entries at every real place (Lean `ChiGrid.Node.neg`, `LSp.IsV`), and that the grid parameters at gap constant C are those of `res:P6.S9.R06.L12`. L2 Step 2 of this file now states these facts and cites the vertex datum.
- P6_S4_a line 24, condition (Gap): "1 <= l+1 < m" should read "1 <= l < m" for the 1-indexed b of `res:P3.S4.R01`. This is referee finding F14, still unrepaired there; Lean `CuspAlongSmoothLifts.Sizes` agrees with `res:P6.S9.R06.L1` of this file.
- P6_S6_a (`res:P6.S6.R08` and its Ledger): (H2), (H11) and the real datum are still at the level of Lean names there. This file states (H2) and (H11) in words in `res:P6.S9.R06.D1.rem` and lists the components of a real datum that its proofs use; `res:P6.S6.R08` should state them in ordinary mathematics.

### P6_S9_c (pass 1)

- P6_S6_a.tex, res:P6.S6.R08 / rem:P6.S6.R08.ledger: unfolding the real datum (its model conditions `models_HE`, `models_gE`, `models_jX` and the core condition) would close item 4 of res:P6.S9.R07.ledger.
- P6_S6_b.tex, res:P6.S6.R10c (d): could state the conclusion for every base choice (choices satisfying all conditions of admissibility except the real condition), since its proof uses only those; res:P6.S9.R07 now uses it in that form.
- P6_S7_d.tex, res:P6.S7.R22.use: says (S1)-(S3) "are discharged" where the theorem is applied; they remain an open item (res:P6.S9.R07.ledger, item 1).

### P6_S10_a (pass 1)

- P14_S7_a.tex, rem:P14.S7.R02a.ledger and the proof of res:P14.S7.R02a (a): the step "(B) with constant C_0' implies the size rows" is now res:P6.S10.R08.L1 (b) (for x >= 44^4, x > x_F); the ledger item can be replaced by this citation.
- P14_S3_a.tex (res:P14.S3.R02b) / P7_S6_c.tex (res:P7.S6.R15): unfolding the record of tied symmetric column forms (at least its hermitian part and its level-zero forms) is the prerequisite for closing res:P6.S10.R09.Ledger.

### P6_S10_b (pass 1)

- P14_S7_a.tex, Step 8 of the proof of res:P14.S7.R02: it can cite res:P6.S10.R16 (d) (with (b)), the counting clause res:P6.S10.R08 (iii) supplying log T_u <= C m L_x; the bound for l_d is not needed.
- P3_S4_b.tex, res:P3.S4.R21b: its Lean line lists `nums_wts_of_tuSize`, `numsL_wtsL_fam`; the corresponding printed statement is now res:P6.S10.R16.L2.

### P7_S2 (pass 1)

- P7_S5_c, res:P7.S5.R11.P1, hypothesis (b) (line about "The curve dictionary (the ledger remark of \cref{res:P7.S2.R10}, item (1))"): the Ledger remark of R10 no longer exists; cite `\cref{res:P7.S5.R20.D1}~(d)` instead.
- P7_S5_d, list item "the curve dictionary recorded in the ledger remark of \cref{res:P7.S2.R10}, item~(1)": same change, cite `\cref{res:P7.S5.R20.D1}~(d)`.
- P7_S5_f, answer to its request "If P7_S2 states or proves it as part (c) of res:P7.S2.R10, the two statements should be merged": P7_S2 does not state (CD); res:P7.S5.R20.D1 (d) is the only statement and needs no change. Suggestion for its Ledger item (4): steps (i) and (iv) of the recorded structure can be written now in a few lines, following the Lean `GlobalTheory.CurveSigmaAlg.secondEisensteinAlgebraic_of_invAlg` and `GlobalTheory.CurveDictionary.s2_in_unramified_closure` (both PROOF-READ here): apply res:P7.S5.R05.L12 (a) with (m, n) = (-1, 2), so alpha = -1 + 2 omega_d = sqrt(-d), alpha-bar = -alpha, N = d and alpha(alpha - alpha-bar) = -2d; hence s_2(Lambda) = -(2d)^{-1} sum_{P in S} wp_Lambda(P) with d P in Lambda, P not in Lambda. (i) wp_Lambda(P) is algebraic by res:P6.S2.R06b.L3 (i), so s_2(Lambda) is algebraic. (iv) (kappa^{-4} lambda g_2(Lambda), kappa^{-6} lambda g_3(Lambda)) is a good model of Lambda at p (coefficients of W_g in W(F_p-bar), unit discriminant, p >= 5), so res:P7.S2.R10 (a) with N = d (p does not divide d) gives kappa^{-2} iota wp_Lambda(P) in O_W, and as |2d| = 1, kappa^{-2} iota s_2(Lambda) lies in O_W, in particular in breve Q_p. This removes two of the six steps from item (4); the norm relation (v), the coboundary relation and (vi) remain.
- P16_S13_b, table row of res:P7.S2.R10 (line 86): the description "Integrality of p-power torsion on inert model and explicit Lubin--Tate power-series dictionary" is inaccurate: (a) is integrality of torsion points of order PRIME to p on a good model (at every p >= 5 not dividing d), and (b) is the genus-one model with a Lubin-Tate isomorphism at inert p; the curve dictionary is res:P7.S5.R20.D1 (d). Suggested text: "Integrality of prime-to-p torsion on good models; genus-one models with Lubin--Tate isomorphism at inert primes."
- reviews/label_index.tsv (regenerated by the editors, not by closers): the title of res:P7.S2.R10 changed (see above); res:P7.S2.R10.ledger no longer exists.

### P7_S4_b (pass 1)

- P16_S13_a (table of results and Lean roots): add rows for `res:P7.S4.R09.L7` to `res:P7.S4.R09.L13` and
  `res:P7.S4.R11.L7` to `res:P7.S4.R11.L9` (first roots as listed above); reason: new numbered lemmas.
- Appendix D (ledger list), wherever it enumerates the Ledger remarks: remove `res:P7.S4.R09.ledger` and
  `res:P7.S4.R11.ledger`; reason: both remarks are resolved and deleted (their labels no longer exist; no other file
  of `tex/sections` refers to them).
- `label_index.tsv`: regenerate (10 new lemma labels, 2 remark labels removed).
- P7_S4_b itself, not changed here: `res:P7.S4.R11.L1` uses the reserved letter q for the number of blocks (noted in
  `audit_P7_b.md`, style only); left as is because the instruction of this pass forbids changing statements without
  cause.

### P7_S5_a (pass 1)

- label_index.tsv (regenerated by the workflow): add res:P7.S5.R07.L12-L21 (they are new labels of this file; res:P7.S5.R08.L6-L8 are already present).
- P15_S8.tex, res:A.8.4: part (i) is now proved in the paper for the Weierstrass formal group (res:P7.S5.R08.L6-L8 when |2| = 1; res:P7.S5.R07.L17-L18 at every prime). The appendix proof could cite these instead of "citation from memory".
- Blueprint (editors only): the units P7.S5.R07 and P7.S5.R08 now use A.8.4 (ii) (R07, through L10) and no longer A.8.4 (i) (R08); deps lists may be updated.

### P7_S5_c (pass 1)

- P7_S5_d (res:P7.S5.R13.L2, and the use of (Hyp) in res:P7.S5.R13 through res:P7.S5.R13.L9): the requested implication (Hyp) => (Hyp*) was not written in this pass (budget; it needs definitions of the reading objects first). res:P7.S5.R13.L2 should cite res:P7.S5.R11.LG as the open step rather than "the implication recorded in res:P7.S5.R11 (after (Ad)) and res:P7.S5.R11.R1 (d)".
- P7_S5_f (res:P7.S5.R20.L1 (5) and res:P7.S5.R20.L1.ledger): nothing on (Int) or (I-a)-(I-d) is proved here; no change needed. Note that res:P7.S5.R11.L15 cites Steps 2, 5, 7 and fact (R3) of the proof of res:P7.S5.R20.L5 (which use none of (I-a)-(I-d)); if that proof is restructured, those steps should stay citable (ideally as numbered lemmas).
- P7_S5_a (res:P7.S5.R08.L7, L8): cited by res:P7.S5.R11.L9 for the cube relation of the short Weierstrass curve over C_p; no change requested.

### P7_S5_d (pass 1)

- P7_S5_c.tex (res:P7.S5.R11, sentence after (Ad); res:P7.S5.R11.LG item (v)): please write the implication (Hyp) => (Hyp*); res:P7.S5.R13.L2 now relies on it through res:P7.S5.R11.L8. The Lean proof (`Formalism.L2.Ker.reading_is_kernel`, 14 lines, with `theta_coset_kernel`, `twist_lattice_kernel`, `kernel_comparison_holds`, `IntOff.*`, `half_periods_torsion`, `snum_relIdx`; all PROOF-READ by this editor) is elementary: the kernel of a reading is the push-forward of a twisted-lattice theta function, which the Heisenberg relations expand as a finite sum over pairs (x,y) of coset representatives of translates U_{x+y}e with coefficients alpha_Q(x) hat(Phi_x)(y) alpha_Q(y) exp(-pi i E(x,y)); these are algebraic and integral outside S(u,mu) (values of exp(pi i r) with r rational of denominator dividing the level c, the inverse of a relative index whose prime factors divide c, and the reading coefficients), and the translation vectors are killed by c modulo the lattice. About one page.
- P6_S2.tex (res:P6.S2.R08.ledger, item (2)): the injections of the stage-0 stabilisers of the twisted chains at the constructed points are now proved in res:P7.S5.R19.L3; cite it there. Items (1) of res:P6.S2.R08.ledger and res:P6.S2.R07.ledger (the Part VII inputs to (K2), (K3)) remain open in res:P7.S5.R13.ledger items (i), (ii); cite res:P7.S5.R13 (the consumer) rather than "Part VII".

### P7_S5_e (pass 1)

- P16_S13_a.tex (table of results and Lean roots, Appendix B): add the new lemma res:P7.S5.R19.L12 with first Lean root `GlobalTheory.T.local_model_bound_place_over_second_embedding`.
- P7_S7_j.tex, res:P7.S7.R41a.D3: the preamble says "In (A2) to (A11)" while the clauses are labelled (A1) to (A9) (with (A2b), (A2c), (A3b), (A5b)); it should read "In (A2) to (A9)" (the Lean conjunct `adm11` is the clause (A9)).
- P6_S2.tex, res:P6.S2.R08.ledger item (2): the injections for the twisted chains ("not reconstructed here") are now written in the proof of res:P7.S5.R19.L3; the Ledger item can cite \cref{res:P7.S5.R19.L3}.
- P7_S5_f.tex, res:P7.S5.R20.L2.ledger: its last sentence refers to the shape verification "inside P7.S5.R19 (GlobalTheory.ShapeRows.shape)"; P7.S5.R19 now cites P7.S5.R20.L2 directly, so the sentence can say that.
- P14_S2_j.tex, res:P14.S2.R31b and rem:P14.S2.R31b.ledger: the records of column inputs (conditions `.Ok` with their step-zero clauses, laws `TC.Laws` with the chain law and its `stab_inj`, pins, `ColT`, `ColPin`) are used by P7.S5.R19.D4, L2 and L3; unfolding them would complete the statement pass of P7.S5.R19.D4 (referee finding 6 of P7_S5_e).

### P7_S5_f (pass 1)

- P7_S2 (res:P7.S2.R10 and its Ledger): the curve dictionary is now stated in ordinary mathematics in res:P7.S5.R20.D1 (d). If P7_S2 states or proves it as part (c) of res:P7.S2.R10, the two statements should be merged (one definition, cited by the other file), and item (4) of res:P7.S5.R20.L1 with its Ledger entry should then cite that result.
- P7_S5_c (res:P7.S5.R11.P1 and its Ledger, last item): hypothesis (c), the statement (Int), is "described, not defined" there; it is now defined in res:P7.S5.R20.D1 (a)-(c), and reduced in res:P7.S5.R20.L5 to four statements. If P7_S5_c proves (Int) or some of (I-a) to (I-d), item (5) of res:P7.S5.R20.L1 should cite it and the Ledger entry should be shortened. res:P7.S5.R11.P1 (b) and res:P7.S5.R13 (CM-c) cite a part (c) of res:P7.S2.R10 that the printed res:P7.S2.R10 does not have (note of the referee, still true at the time of this edit).
- P7_S5_e (res:P7.S5.R19 (b)): the statement would be easier to apply if it named the bundle property that certifies its row (note of the referee; the proof of res:P7.S5.R20 (ii) works with the statement as printed).
- P6_S2 (res:P6.S2.R03.rem): the unitary covariance (I-d) of the basic family, and the two companion relations (Lean `Formalism.MainNotions.TaylorLogMetric.eq22`), are not stated anywhere in the paper; their natural place is next to the definition of the basic family.

### P7_S6_b (pass 1)

- `P14_S2_j.tex`, rem:P14.S2.R31b.ledger (records of the column input not unfolded): res:P7.S6.R12.L4 and res:P7.S5.R19.L3 use the following features of step 0 of the twisted column chains of a column input: classes = orbits of the step-0 group on decorated points with fixed representatives; free action (level law); transports depending only on the unitary component and the character value; decoration = O_E-lattice with linear forms at the positions; up-moves and dilations acting on decorations; the class bijection between tuples preserving decorations of representatives. If the column input is ever unfolded, these should be among the stated properties.
- Appendix A file (P15): add the entry proposed above (no existing res:A.* entry covers it; the blueprint lists `GlobalTheory.Published.InducedSimpleLowestAlcove` as UNASSIGNED).

### P7_S6_c (pass 1)

- `P7_S6_b.tex`, res:P7.S6.R12.Ledger item (5) (transport for (c)): this transport, including the sign law at constructed points (`baseSigns_of_bPt`) and the induction of `view_at_built`, is now proved as res:P7.S6.R15.L8; the proof of P7.S6.R12 (c) can cite it instead of the Ledger item (a forward reference inside Part VII, Section 6).
- The file that introduces tied symmetric column forms (P14.S2.R30b / P14.S3.R02b in `P14_S2_i.tex` / `P14_S3_a.tex`, also P14.S4.W11 in `P14_S4_f.tex`, P6.S10.R09 in `P6_S10_a.tex`): the object `ColsTiedSym` is named but not defined anywhere in the paper; res:P7.S6.R15.Ledger (1)(a)-(c), (3), (4) list exactly the properties P7.S6.R15 uses; a definition giving at least these properties would allow these items to be closed.
- `P14_S4_f.tex`, the ledger of P14.S4.W05, W07-W11 ("P7.S6.R15 ... has not been read; that unit must print the six statements in the form used here"): P7.S6.R15 prints the six statements, (i)-(vi) and (vii), (viii); its proof is complete modulo res:P7.S6.R15.Ledger (1)-(5).
- `P5_S2_b.tex`, res:P5.S2.R28 (optional): Step 4 of res:P7.S6.R15.L7 shows that, when σ_n = λ_N, the raising map ι of P5.S2.R28 equals the explicit standard raising map, so br of P5.S2.R28 can be taken to be the standard branching map b_{λ,σ}.

### P7_S7_b (pass 1)

- P15 (Appendix A): add the entry above; res:P7.S7.R38.L17 can then cite it by \cref instead of the textbooks.
- No other requests.

### P7_S7_d (pass 1)

- P7_S7_b, `res:P7.S7.R38` (MV7): no change requested. For the chief editor: when this report was written, P7_S7_b
  still carried the remark `res:P7.S7.R38.Ledger` (open entries on `res:P7.S7.R38.L9`, `.L10`, `.L12`, `.L13`).
  `res:P7.S7.R21.L17` (LB3), and through it `res:P7.S7.R21`, use `res:P7.S7.R38` as a cited theorem; the status of
  Local Theorem A in the finished paper is therefore that of `res:P7.S7.R38`.
- P7_S7_b: keep the labels `res:P7.S7.R38`, `res:P7.S7.R38.D1`, `res:P7.S7.R38.L7`, `res:P7.S7.R38.R1`, the item
  number "(2)" of the remark `res:P7.S7.R38.R1`, the lettering (a) to (e) of the hypotheses of `res:P7.S7.R38`, and
  the names of the quantities of `res:P7.S7.R38.L7` (nu, delta_0, y_0, d, Y_0, E, Xi) and of `res:P7.S7.R38`
  (r, a, E, Y_lambda, d_lambda, n^0_lambda, S_lambda, kappa, D, theta_lambda). They are quoted in the proofs of
  `res:P7.S7.R21.L24` (a) and of `res:P7.S7.R21.L17` (LB3). If any of them changes, those two places must follow.
- P7_S7_c: keep the item number "(ii)" of `res:P7.S7.R39` (Smith decomposition over Z_p), quoted in the proof of
  `res:P7.S7.R21.L24` (a).

### P7_S7_e (pass 1)

- P7_S7_g (res:P7.S7.R13.L24 and res:P7.S7.R13.Ledger, item (L5)): the extended window theorem is NOT established in P7_S7_e (res:P7.S7.R40.R2 remains open). The proof of res:P7.S7.R13.L24 must keep its dependence on it explicit; when its closing editor reconstructs the derivation of (A2), (A3) from `G.extended_windows_theorem`, the two first conclusions are described in res:P7.S7.R40.R2. The other inputs it names from "the local model results" can now be cited precisely: extremal projector res:P7.S7.R40.L25; flat models res:P7.S7.R40.L31; joint isotypic projectors res:P7.S7.R40.L32; Witt identification res:P7.S7.R40.L16; Cartan surjectivity and domain property res:P7.S7.R40.L12, L13; dual height basis and inclusion res:P7.S7.R40.L5, L7; perfectness res:P7.S7.R40.L8; Weyl dimension for V res:P7.S7.R40.L14(c).
- P7_S7_g (res:P7.S7.R13.L1): the lattices of the two-letter model are the case (Pairs) of the paragraph "Flat models" before res:P7.S7.R40.L31 (same recipe); a cross-reference would help.
- P7_S7_f (rem:P7.S7.R33.formal (2) and rem:P7.S7.R33.ledger (D)): the fields of the package of res:P7.S7.R40 listed there (flatness at the top, test side, clauses 11B and 22) are now proved: res:P7.S7.R40.L31 (Top), res:P7.S7.R40.L18 with L24, res:P7.S7.R40.L32, res:P7.S7.R40.L19 with L30.
- P7_S7_d (res:P7.S7.R21.L5, clauses (A1), (A2) and the ledger rem:P7S7R21-ledger): the isotypic projectors, their commutation and the bound of their denominators by p^{C(n,2) floor(log_p(l+n-1))} are now available as res:P7.S7.R40.L32, res:P7.S7.R40.L21 (c) and res:P7.S7.R40.L22; the inclusion p^e nabla inside Delta is res:P7.S7.R40.L23; the restriction lemmas are res:P7.S7.R40.L27 to L29.
- P5_S2_a (res:P5.S2.R12): its proof remarks that the formalization proves nabla_Z = dual of Delta_Z by integer divided-power extractions; this argument is now on the page, over any domain with fraction field of characteristic 0, in res:P7.S7.R40.L20 (d), (e), (f).
- P16_S13_a (index of results, lines 1357-1378) and `label_index.tsv`: add res:P7.S7.R40.L20 to res:P7.S7.R40.L32 (order in the file: L1-L17, L20-L24, L18, L19, L30, L25-L29, L31, L32, R40, R1, R2).
- P16_S15 (ledger statistics): P7_S7_e keeps one Ledger remark, with one item instead of ten.
- Blueprint (deps of P7.S7.R40; not edited): add P5.S2.R01, P5.S2.R02, A.3.4, A.6.7; forward references to P7.S7.R13.L1, L16, L16a, L24 and P7.S7.R21.L1 to L5 occur only in definitions of the paragraph "Flat models", in the paragraph on joint projectors (definition of Iso, recalled in the text) and in the Ledger remark.

### P7_S7_f (pass 1)

- `P7_S7_e.tex`, `res:P7.S7.R40.R2` item (L2) "Flat models at the top": the statement is now proved in `P7_S7_f.tex` as `res:P7.S7.R33.L10` (iii), (iv) for the parity labelling of the letters and the flat weight (d(s),0,...,0) at every s (this is the case `vec = parity` of `Formalism.MainNotions.G.FlatTop`; other labellings are not treated there). The editor of `P7_S7_e.tex` may cite `res:P7.S7.R33.L10` or copy the argument; note that `res:P7.S7.R33.L10` comes after R40 in the paper and uses only `res:P7.S7.R40.L1`, `L2`, `L3`.
- `P7_S7_e.tex`, `res:P7.S7.R40.L4`: the proof gives, in addition to `pi_I <= A_r`, the lower bound `pi_I >= rho * sum_s lambda_{s,m}` (rho = min(r, m+1)); `res:P7.S7.R33.L19` (ii) uses it by reference to that proof. Adding the lower bound to the printed statement of `res:P7.S7.R40.L4` (and `ord(pi_I) <= sum_s sum_{beta<r} (lambda_{s,beta} - lambda_{s,m})` to `res:P7.S7.R40.L5`) would make the citation exact (Lean: `Formalism.MainNotions.Pf14.ten_basisO`, `Pf14.edge_lattice_adapted_basis`).
- `P7_S7_e.tex`, `res:P7.S7.R40.R1`: its sentence "the other is the plane-counting theorem in its ledger" stays correct; the plane-counting theorem is now the open proposition `res:P7.S7.R33.L14`.
- `label_index.tsv`: new labels `res:P7.S7.R33.L9` to `res:P7.S7.R33.L22` and `eq:P7.S7.R33.Nsharp`.

### P7_S7_g (pass 1)

- P7_S7_e.tex (res:P7.S7.R40.R2): item (L3) of res:P7.S7.R13.Ledger depends on the extended closed form of the column-system theorem and on the extremal projector statement listed in the ledger of P7.S7.R40; if those are closed there, item (L3) here should be revisited.

### P7_S7_h (pass 1)

- P7_S8.tex (proof of res:P7.S8.R08, ledger item (L8)): hypothesis (H2) of res:P7.S7.R13a (y_v M_G in M_G, y_v M^na in M^na) remains to be discharged there; for M^na it follows in a few lines from P7.S7.R40.L5 (p^{A_r} HL(src e) in HL(tgt e)) and the equivariance of the edge operators; the Weyl-module case M_G needs the analogous statement for Delta.

### P7_S7_i (pass 1)

- P7_S8.tex, proof of res:P7.S8.R08 (orbit lattice bounds bullet): "(HII) from (P4), \cref{res:P7.S7.R41.ledger}" should cite res:P7.S7.R41.L5 (with (Adm1) eventually, its own ledger item (L6)).
- reviews/label_index.tsv (editors): add res:P7.S7.R40.L20 to L30 (present in P7_S7_e.tex) and res:P7.S7.R41.L5.

### P7_S8 (pass 1)

- P7_S7_h.tex, res:P7.S7.R13a.rem (c): (H2) is the same open step as item (L4) of res:P7.S8.R08.ledger; the remark can cite that item. The P7_S7_h closure suggests that for M^na the step follows from res:P7.S7.R40.L5 and the equivariance of the edge operators; not checked here, and the Weyl-module case M_G would remain open.
- P3_S4 / P7_S7 (records of the gate components, (GC)): unfolding (GC) into printed definitions would allow items (L1)-(L3) of res:P7.S8.R08.ledger to be written; a statement-pass task, not done here.
- P16 ledger table (if it lists the P7_S8 ledger remarks): res:P7.S8.R09.ledger is no longer a Ledger remark; res:P7.S8.R08.ledger now has four items (L1)-(L4) instead of nine.

### P8_S2_a (pass 1)

- P14_S2_g.tex, res:P14.S2.R23.L5, Step 2 (rem:P14.S2.R23.ledger item (2)); used here by citation. The Lean argument (read for this closure): with kappa = (h x_u)^{-1} gamma_f (h x_u) in K_2, the definition of K_2 makes kappa unipotent modulo g on the sublattice of L_f orthogonal modulo g to e^0_a, f^0_a, z^0 (`GU.coreOfProj`: (kappa - 1)^k maps it into g L_f); hence gamma restricted to W = {e_a, f_a, z_u}^perp preserves the lattice Lambda(h) cap W and (gamma - 1)^k maps it into g times it (`GU.globStep_holds`, key step `hkey`); an automorphism of finite order of a lattice that is unipotent modulo a proper ideal containing a rational prime p has p-power order (`Col.UnipMod.exists_pow_eq_one`: (1+N)^{p^b} is congruent to 1, and a finite-order element of the principal congruence group of order prime to p is trivial); applying this at a prime over g_0 and at one over g_1 (g_0 different from g_1) gives gamma|_W = 1 (`LemmaN.lemmaNcGlob_of_exists`), and gamma fixes U pointwise, so gamma = 1.
- P6_S6_g.tex, rem:P6.S6.R43f.ledger item (2): the rational Levi decomposition `Formalism.L2.SG.Pf.Level.ratLevi_holds` used for res:P6.S6.R43f.L4 (a) is now res:P8.S2.R04.L7 (forward reference possible).
- P8_S6_a.tex, rem:P8.S6.R05.ledger item (6): the normal form of relevant degenerate pairs is also the remaining item of rem:P8.S2.R05.ledger; whichever file writes it should be cited by the other. Steps (1) and (5) of P8.S6.R05.L1 (b) concern flags congruent to F_u; res:P8.S2.R05.L2 (c) may help.
- P8_S6_d.tex (closure request recorded there): Step 1 of res:P8.S6.R12 may now cite res:P14.S2.R23.L5 directly, as the proof of res:P8.S2.R04.L3 (ii) does.

### P8_S2_b (pass 1)

- P8_S5_c.tex, proof of res:P8.S5.R06.L6 (ii): replace "the verification of these conditions for the orbital systems of the main line is the subject of \cref{res:P8.S2.R06.Ledger}, where it belongs" by a citation of res:P8.S2.R06.L4 (which proves (N1)-(N3) and the norm expansions for the generic and non-generic sets under the hypotheses of res:P8.S2.R04). The old label still resolves to the same proposition.
- P8_S6_a.tex, res:P8.S6.R05.L2 and rem:P8.S6.R05.ledger item (1): (N1), (N2) and the two actions for T_deg are now res:P8.S2.R06.L2, res:P8.S2.R06.L1 and res:P8.S2.R06.L3; res:P8.S2.R06.L4 states the norm expansion for T_deg as well (under the hypotheses of res:P8.S2.R04, which the concentration tie provides). The proof of P8.S6.R05.L2 can cite it.
- P8_S6_b.tex, (S2) in res:P8.S6.R06 (b): can cite res:P8.S2.R06.L4 directly.

### P8_S3_a (pass 1)

- P8_S5_d.tex, `rem:P8.S5.R07.ledger` and the proof of `res:P8.S5.R07`: the inputs (L1)-(L3) are now the only place in the paper where conjuncts 10-23 are stated; they must be written there (or kept as that file's Ledger). The sentence "They are items of \cref{rem:P8.S3.R05.ledger}" should no longer suggest that P8_S3_a carries them: rem:P8.S3.R05.ledger is now a pointer remark that sends them back to res:P8.S5.R07.
- P16_S13_a.tex (Appendix B): the row for `res:P8.S3.R05` (first root `globalCores (+20)`) may stay; if Appendix B counts Ledger remarks, `rem:P8.S3.R05.ledger` is no longer one.

### P8_S3_b (pass 1)

- P16_S13_a.tex (Appendix B, concordance table): the rows citing `res:P8.S3.R11.Ledger1`, `res:P8.S3.R11.Ledger2`, `res:P8.S3.R11.Ledger3`, `res:P8.S3.R11.Ledger4` refer to labels that no longer exist (the remarks were resolved and removed). Replace them by rows for the new lemmas `res:P8.S3.R11.L13` (`A5.TTStep`, `P.triple_form_recursion`), `res:P8.S3.R11.L14` (`P.A5x9.countId`), `res:P8.S3.R11.L15` (`P.A5x8.card_iso_big`), and drop the Ledger rows; the content of Ledger3 and Ledger4 is now in the proofs of L4(c),(d) and L5(h).
- label_index.tsv (regeneration): remove the four Ledger labels, add L13, L14, L15.

### P8_S4_b (pass 1)

- label_index.tsv (editors): add `res:P8.S4.R16.L7` (P8_S4_b, lemma, The words identity) and `res:P8.S4.R21.L19` (P8_S4_c, lemma, The frame theorem).
- P8_S4_a.tex, introduction of the start datum (line 7, "This starting datum is used for the frames of words of the algebraic model in \cref{res:P8.S4.R16}"): may add "the frame theorem for these frames is \cref{res:P8.S4.R21.L19}". Optional.

### P8_S4_c (pass 1)

- label_index.tsv (editors): add `res:P8.S4.R21.L19` (P8_S4_c, lemma, The frame theorem).
- P8_S4_b.tex is edited in the same job (cites L19 in res:P8.S4.R16.L4).

### P8_S4_d (pass 1)

- P8_S4_f, `res:P8.S4.R07.L6`: part (B) of `res:P8.S4.R27` now cites R07.L6 for its proof (same formal statement `KB.BuiltBounds2Cpt`); whatever remains open in that proof is the open part of R27(B). The recap in R27 uses the notation szD, szL, La, Lad of `res:P8.S4.R07.L1`(d) and the factors beta_g, Gamma_lev of `res:P8.S4.R07.L3`(f) and of the paragraph on built place data; please keep these labels and that notation.
- P8_S4_g, `res:P8.S4.R31`(A): the outline of `res:P8.S4.R27.L12` names the Xi-majorant of R31(A) as an input of the Bessel pairing lemma; R31 comes after R27 (no circularity). Whoever writes the proof of L12 may prefer to place it after R31.
- P8_S4_c, item (1) of `res:P8.S4.R21.ledger` (normal form of the actual transfer matrix, entry `Formalism.FourierDecayAlt.P.normal_form_actual`): the same theorem is Step 1 of `res:P8.S4.R27.L2`; if it is written there as a numbered result, Step 1 of L2 should cite it.

### P8_S4_f (pass 1)

- P8_S4_d.tex, `res:P8.S4.R27` part (B): its proof (Steps 1-3, and the "not reconstructed" local-to-global statements of `rem:P8.S4.R27.ledger`) duplicates the proof of `res:P8.S4.R07.L6`. The local-to-global steps (plane waves, lifts, top bounds) and the sum form are now written in `res:P8.S4.R07.L6` (Step 3) and `res:P8.S4.R07.L12`-`L14`; since P8_S4_d precedes this file, the editors may either point R27(B) to R07.L6 (forward reference) or move the built bounds to one place.
- P8_S3_a.tex, item (13) of `rem:P8.S3.R05.ledger` (`Formalism.SA.P.smoothedSumBound`): if it is written there as a numbered lemma, Ledger item (L5) of this file (lattice sum bound for the period lattices, via `GlobalTheory.sum_le` and `box_sum_lattice`) can cite it and shrinks to a box-counting step.
- P8_S5_c.tex, `res:P8.S5.R06.L3`: the remark `rem:P8.S4.R07.L3.energy` now cites the entry I_N of its table; keep that entry and its notation stable.

### P8_S4_g (pass 1)

- P8_S4_d.tex, res:P8.S4.R27.L12: the unfolding identity beta_D(F,F') = c_D * beta_infinity(F,F') (part of LemmaBAny, used by res:P8.S4.R31.L2 Step 4(i) and res:P8.S4.R31.L3 Step 3) is described only in the proof outline; adding it as a numbered part of the statement would let this file cite it, and its proof there would close Ledger item (L5) here.
- P8_S5_f.tex, rem:P8.S5.R14.ledger (L1): the derivation of (I2)(a) now also carries (C)(ii) and (W3) of res:P8.S4.R31 (previously ledgered here as (L6)); whoever closes it should know that two results of P8.S4.R31 rest on it.
- P8_S5_f.tex, res:P8.S5.R14.L6(a): (F2) of res:P8.S4.R31 now defines the one-Bessel-torus identity by reference to this statement (with 100 replaced by C_gf); keep the statement of L6(a) aligned with OneBesselTor (existence of F_1 and C != 0 for every kappa, tau > 0, two identities).
- P8_S5_f.tex, res:P8.S5.R14.L5 Step 1: it applies res:P8.S4.R31(F1); (F1) is unchanged in statement, but its step (W3) is now deduced from (D), so (F1) inherits Ledger items (L3), (L4) of rem:P8.S4.R31.ledger (as before, through the end bounds).
- P15_S6.tex (Appendix A.6): the two requests above.

### P8_S5_a (pass 1)

- P14_S4_g.tex, res:P14.S4.D01b clause (4) (row lattices are split): the formalization proves this splitting for every row lattice (`split_row_iso`, used here in res:P8.S5.R03.L9 (F2)); the clause could say so, so that it is not read as an extra assumption.
- P8_S5_c.tex: none required; res:P8.S5.R06.L11 concerns other finiteness statements (fibres of terms), not the terms at a point.

### P8_S5_b (pass 1)

- Appendix A (P15): add the two entries above (Witt's extension theorem for hermitian forms; restricted product of measures), so that the citations in res:P8.S5.R24.L8 can be made by label.

### P8_S5_c (pass 1)

- P8_S2_b.tex, res:P8.S2.R06.Ledger: the verification of (N1)-(N3) for the Levi-label data of the main line (entry point Formalism.L2.SG.RowsConc.normExpSatTied_holds) is now relied on by res:P8.S5.R06.L6 (ii); it should be resolved there (the item was removed from this file's Ledger as belonging to that remark).
- P8_S2_a.tex (res:P8.S2.R01, (O4)): the paper defines s_0 and the scalar condition for a triple (F', F'', beta) but not the pair conditions (P1)-(P3) of the formalization (IsPair, with IotaCompat); res:P8.S5.R06.L12 now defines them. It would be cleaner to add the definition of a pair of flags to (O4) and to cite it from P8_S5_a ("scalar pairs") and P8_S5_g ("a pair of flags").
- Appendix A (P15): add the entries requested above.

### P8_S5_d (pass 1)

- P8_S3_a.tex, `rem:P8.S3.R05.ledger`: the conjuncts it lists as not proved in the paper are now proved in P8_S5_d.tex. Poisson summation (its (10)) is `res:P8.S5.R07.L1`; the Poisson step ((11), (12)) is `res:P8.S5.R07.L2`; the smoothed box sum ((13)) is `res:P8.S5.R07.L3`; the ideal facts, threshold identities and lattice sums ((14) to (22)) are `res:P8.S5.R07.L4`; the size statement ((23)) is `res:P8.S5.R07.L5`. (24) and (25) are the routine steps of Step 1 of the proof of `res:P8.S5.R07`, with pointers, and (26), (27) are replaced by its Step 6. That remark can cite these labels and drop the items.
- P8_S5_h.tex (P8.S5.R26): it still writes RowBig, n_{0c}, sd_B and r for the size-configuration rank. These should be aligned with the notation of P8.S5.R07: the row bounds (R1), (R2), (R4) of P8.S3.R01, n_0, s_d, and sans-serif r (review of P8_S5_d, closing note).

### P8_S5_e (pass 1)

- P8_S5_c.tex, `res:P8.S5.R06.L4` and `res:P8.S5.R06.L5`: they are stated for distinct words u != u', while `res:P8.S5.R11.L9` uses them with u = u' allowed. The formal statements carry no hypothesis u != u'. Either drop u != u' there (after checking the proofs) or add the case (review of P8_S5_e, F4).
- P8_S6_b.tex (generic row): its Ledger shares components with items (2), (4), (5) here (local families, vanishing where J = 0, pinned Theorem B / uniform amplitude bounds). Any future write-up should be done once and cited from both files.
- Blueprint (results_part8.jsonl), for the blueprint editors: move P8.S5.R14 before P8.S5.R11 (review F5); make `Formalism.L2.SG.RowsPos.RowNGP` the first lean root of P8.S5.R11 (F14).

### P8_S5_f (pass 1)

- reviews/label_index.tsv (editors): add the new labels res:P8.S5.R14.L7 (lemma, P8_S5_f) and res:P8.S5.R18.L10 (lemma, P8_S5_g); P8_S5_g.tex cites res:P8.S5.R14.L7.
- P8_S4_g.tex, rem:P8.S4.R31.ledger (L9) and the proof of (F2): "the continuity of Capelli coefficients" is now proved as res:P8.S5.R14.L7 (b) with res:P8.S5.R14.L4 (b); the citation may be made precise. Entry (L5) of the same ledger (decay of all derivatives of K-finite coefficients at the rate a(h)-1) may follow from res:P8.S5.R14.L7 (a), (b) with theta = theta_0 (res:P8.S5.R14.L4 (c)), since a(h) + 43N^2 < h when h >= 120N^3; this is a forward reference in file order, for the editors to decide.
- P15_S6.tex, res:A.6.1 (b): say explicitly that the lowest K_epsilon-type occurs with multiplicity one (the phrase "unique K_epsilon-isotypic subspace" is ambiguous); P8_S5_g cites A.6.1 (b) for this.
- File order (editors): P8.S5.R11 (P8_S5_e) has a Lean root that uses the first root of P8.S5.R14 (evidence of P8_S5_f, ORDER-CHECK FINDING); the order check should place R14 before R11 or revise R11's roots.

### P8_S5_g (pass 1)

- P14_S4_g.tex: the predicate called "concentration tie of P8.S5.R18" there is the predicate "concretely tied" of this file (paragraph "Concrete ties and the ranks row"); one name should be used (evidence of P8_S5_g, editors' item).
- P8_S5_c.tex (L4): its list of the clauses of the concrete tie is partial; the full list (seven clauses, including the local tie of the point and the frame condition) is in this file.
- File order (editors): P14.S4.W19 applies res:P8.S5.R18 in the mass-ratio form (res:P8.S5.R18.rk), which needs P14.S4.W20.L1 (a), later in file order; either move P14.S4.W20.L1 before P14.S4.W19, or move the ranks lemma before P8.S5.R18.
- reviews/label_index.tsv: add res:P8.S5.R18.L10 and res:P8.S5.R14.L7 (cited here).
- P15_S6.tex, res:A.6.1 (b): state the multiplicity one of the lowest K-type explicitly (cited here for (G2)).

### P8_S5_h (pass 1)

- P8_S6_d.tex (line 94, proof of the unit there): it cites "item (2) of \cref{rem:P8.S5.R26.ledger}" for the frame condition from the rank formulas. After this closure the frame condition is item (1) of that remark (the old item (1), neatness, is resolved by res:P14.S2.R23.L5). Please change "item (2)" to "item (1)" (the entry point `tFrame_of_ranks` named there is unchanged).
- P14_S2_g.tex, res:P14.S2.R23.L5: this file now relies on that lemma for the neatness of the levels; its Step 2 (neatness of K_2 at the level primes, Lean `Formalism.L2.SG.PoincareInHH.Cut.gamUnipKu_holds`, dom 74) is still recorded in rem:P14.S2.R23.ledger, item (2). Closing that step closes the neatness used in Parts VIII and XIV.
- P8_S2_a.tex, rem:P8.S2.R04.ledger, item (1) (neatness): the same fact is res:P14.S2.R23.L5; it can be cited there in the same way (hypothesis (K) = the level conditions of the reduction data).

### P8_S6_a (pass 1)

- P8_S2_b.tex (res:P8.S2.R06 and its Ledger remark res:P8.S2.R06.Ledger): the verification of (N1)-(N3) of res:P8.S2.R06 (i) recorded there is needed here also for the degenerate set T_deg of the diagonal system (res:P8.S6.R05.L2). The formalization constructs the left and right actions once for the three sets T_gen, T_ng, T_deg (`left_action_three_families`, `right_action_three_families`). If that file writes the verification, please state the action part for any set S of terms stable under the actions (or explicitly for the three sets), so that res:P8.S6.R05.L2 can cite it; the stability of T_deg is proved in res:P8.S6.R05.L2.
- P14_S4 files (definition of the definite rows/hypothesis record using the type bound, res:P14.S4.R06): no change needed; the labels of this file are unchanged and four lemmas were added (res:P8.S6.R05.L8 to L11).

### P8_S6_b (pass 1)

- P8_S5_e (res:P8.S5.R11.Ledger): the open generic-row inputs here are the generic counterparts of its items (2) to (5); if that file writes the non-generic versions as numbered lemmas, the generic versions here should be reduced to them by \cref.
- P8_S2_b (res:P8.S2.R06.Ledger): (S2) in res:P8.S6.R06(b) now cites res:P8.S2.R06 and res:P8.S5.R06.L6(ii) only; it rests on the verification of (N1)-(N3) recorded there.

### P8_S6_d (pass 1)

- P14_S4_g: res:P14.S4.W20.L1 is now cited from res:P8.S6.R12 (b) (and already from P8_S5_g); its Ledger (rank formulas from the class number formula, frame from ranks) is the single place where this gap lives.
- P8_S2_a: Step 1 of res:P8.S6.R12 now cites the neatness of K_u as "used in the proof of res:P8.S2.R04.L3(ii) and justified there"; if that file states neatness as a separate numbered result, a direct \cref to it should replace the cross-reference.

### P8_S7 (pass 1)

- P15_S7 (Appendix A.7): add the entry above (or a part of res:A.7.1/res:A.7.3), so that res:P8.S7.R02.L4 Steps 3 and 4 can cite it by label.

### P9_S4_b (pass 1)

- P15 (Appendix A): add the two entries above, so that the citations in res:P9.S4.R12.L5 (Step 3) and in rem:P9.S4.R13.ledger (a) can be made by label. The citation of the smoothness fact (Hodge bundle of a smooth group scheme locally free; EGA IV_4 Sec. 17.2) in rem:P9.S4.R13.ledger (b) is elementary and needs no entry.

### P9_S6_c (pass 1)

- P15_S9.tex, res:A.9.11: the proof of res:P9.S6.R11.L5 uses part (a) with κ = ζ_p − 1 (where v(κ)^{p−1} = v(p)) and κ = 4 for p = 2; the entry already covers this (no change needed, noted for the auditor).
- None otherwise.

### P9_S6_d (pass 1)

- P16_S13_a.tex (Appendix D table), rows for `res:P9.S6.R12.Rem` and `res:P9.S6.R13.Rem`: these are no longer Ledger remarks (now "Inputs of R12" / "Inputs of R13"); the table should drop them from the ledger list or mark them closed. The row for `res:P9.S6.R12a.Rem` stays (rewritten, still open). New lemmas `res:P9.S6.R12.L1`--`L3` and `res:P9.S6.R13.L1` may need rows if the table lists all results.
- P15_S4.tex (A.4.3 / A.4.4) and P15_S1.tex (A.1.6), P15_S6.tex (A.6.3): see APPENDIX A REQUESTS (b), (c), (e), (f).
- P9_S6_a.tex (`res:P9.S6.R01.D2`): nothing required; the notion of Riemann lattice is defined locally in P9_S6_d before `res:P9.S6.R12.L1`. If the editors prefer, the paragraph could move to P9_S6_a.

### P9_S7_a (pass 1)

- reviews/label_index.tsv: add the new labels res:P9.S7.R06.L6, res:P9.S7.R06.D1, res:P9.S7.R06.L7, res:P9.S7.R06.L8 (file P9_S7_a) and the equation labels eq:P9.S7.R06.L6.values, eq:P9.S7.R06.L6.bil; P9_S7_b.tex already cites D1, L7, L8.
- P15_S9.tex (res:A.9.7): the Appendix A request above.
- P9_S6_a.tex (res:P9.S6.R01 (c)): optional — the definition of a root origin could point forward to res:P9.S7.R06.D1 (b), which packages a root origin without its fixed datum as a Hodge tie; no change of content needed.

### P9_S7_b (pass 1)

- reviews/label_index.tsv: add res:P9.S7.R08.L1 (file P9_S7_b).
- P15_S4.tex (res:A.4.3): the Appendix A request above.

### P9_S7_c (pass 1)

- P16_S13_a.tex (Appendix D index table, near lines 1955-1964): add rows for the new results res:P9.S7.R13.L10 (`GlobalTheory.T.arith_variety_dedekind_constants`), res:P9.S7.R13.L11 (`GlobalTheory.T.flag_pair_chart_bundle_compat`) and res:P9.S7.R13.L12 (`PositivityTheory.Xgn.t_flatten_many`); update the status of res:P9.S7.R13.L1 and res:P9.S7.R13.L5 (no Ledger) and of res:P9.S7.R13 (no Ledger).
- P16_S15.tex: the Ledger census for Part 9 should count 4 remarks in P9_S7_c instead of 7.
- Appendix A (P15_S9.tex): the three entries requested above.

### P9_S7_d (pass 1)

- P16_S13_a (Appendix D), row for `res:P9.S7.R16.L1` (line about 1974): the remark is no longer a Ledger; it is now "Local inputs of Step 1 of the proof of P9.S7.R16" and contains the justifications. The status column "PR/SR+L" should no longer mark an open Ledger.
- P16_S13_a, row for `res:P9.S7.R15.L6`: the Ledger is narrowed to three open steps (archimedean comparison, finite-place constancy, regularity of the reading section); the description, if any, should follow.
- reviews/ledger_index.md: update the two entries accordingly.

### P9_S8_d (pass 1)

- P16_S13_a (Appendix D), row for `res:P9.S8.R06c.R1` (line about 2017): the Ledger is narrowed to five groups of open subsystems (33 entry points); the classical inputs and the kernel count/descent are now on the page.
- reviews/ledger_index.md: update the entry accordingly.

### P9_S9_c (pass 1)

- Label index / blueprint maintainers: `rem:P9.S9.R10a.ledger` no longer exists (the Ledger remark was resolved and deleted; no other file cites it). New labels `res:P9.S9.R10a.L6`--`res:P9.S9.R10a.L10` (file P9_S9_c) should be added to `label_index.tsv`.
- P9_S8_b (res:P9.S8.R06a): no change needed; L8 uses part (a) as stated. If the editors of that file wish, a one-sentence remark that the degeneration datum attached to a cusp and a frame (`GlobalTheory.CuspFrom.exists_input`, `exists_model`) feeds part (a) would make the citation in L8 symmetric.

### P10_S3_a (pass 1)

- P15_S9.tex, `res:A.9.8`(b): the statement presupposes the scheme A_{g,1,l} without stating that it represents the moduli functor; the proposed entry above (or a sentence added to (b)) would supply the statement that `res:P10.S3.R04.L2` Step 2 and `res:P6.S4.R02a.L1` cite.
- P6_S4_a.tex, proof of `res:P6.S4.R02a.L1`: it cites Mumford with "theorem numbers to be verified"; it can cite the proposed entry.
- P16_S13_a.tex (Appendix D): if `res:P10.S3.R04.L2.ledger` is listed as a Ledger remark, it no longer is one.

### P10_S3_c (pass 1)

- P16_S13_a.tex (Appendix D): if `res:P10.S3.R09.ledger` or `res:P10.S3.R12.ledger` are listed as Ledger remarks, they no longer are; add rows for the new lemmas `res:P10.S3.R09.L2` (Lean `UpperTheory.Gal.FiniteEtaleModels.finCover_holds`) and `res:P10.S3.R12.L1` (Lean `UpperTheory.Gal.crystallineComparison.Mod.infW_holds`) if Appendix D lists every result.
- P10_S3_b.tex, `res:P10.S3.R11.L3`: no change needed; it is now cited by `res:P10.S3.R09`(c) and `res:P10.S3.R12`(b),(c).

### P10_S4_c (pass 1)

- P16_S13_a.tex (Appendix D), lines with `\cref{res:P10.S4.R13.L1.rem}` and `\cref{res:P10.S4.R13.L3.rem}` (marked "PR/SR+L"): these are no longer Ledger remarks (L1.rem: resolved by `res:P10.S4.R13.L5` and the classical derived-limit theory; L3.rem: classical comparison, Appendix A request); add a row for `res:P10.S4.R13.L5` (Lean `CrystallineSemistableComparison.RL.surj_pass` ... `RL.sec_add`) if Appendix D lists every result.
- P15_S10.tex, `res:A.10.3`: the integral A_cris form requested above could be added as a part (c) or a new entry.
- P10_S4_a.tex / P10_S4_b.tex: no change needed; MH_a is now defined in `res:P10.S4.R13.L1`.

### P10_S7_c (pass 1)

- P16_S13_a.tex (Appendix D table): add rows for the new lemmas res:P10.S7.R11.L7 (first Lean root GlobalTheory.T.exists_truncLog_gal_mod_filP, file ExistsTruncLogGalModFilStatement.lean:16-23) and res:P10.S7.R11.L8 (GlobalTheory.T.exists_frobenius_section_acris_breuilKisin, ExistsFrobeniusSectionAcrisBreuilKisinStatement.lean:11-13); the row of res:P10.S7.R11 (line 2220, status "PR/SR+L") should drop the Ledger marker and note that the result is classical (A.10.5 (b)) with five unwritten internal steps.
- P16_S15.tex line 58 (summary of open remarks per Part): "trace-limit ... sub-arguments (res:P10.S7.R11 ...) remain open" should say that res:P10.S7.R11 is the classical theorem A.10.5 (b), proved from scratch in the formalization, with five internal steps not written out (no longer a Ledger).
- P15_S10.tex (res:A.10.5): consider adding the classical references for (b) more precisely (Kisin, "Potentially semi-stable deformation rings", J. Amer. Math. Soc. 21 (2008)) since res:P10.S7.R11 and res:P10.S7.R13 now rest on (b) and (c).

### P10_S8_b (pass 1)

- P15_S12.tex (res:A.12.2 (b)): extend to all n >= 1 per Request 1 (or add a separate entry), so that the citation in R11 Step 1 can be a \cref.
- P16_S13_a.tex (Appendix D table): add a row for res:P10.S8.R11.L1 (first Lean root UpperTheory.V.Z.Tf.SR.splitRigid, SplitRigid.lean:12-14); in the row of res:P10.S8.R11 (line 2241, status "PR/SR+L") drop the Ledger marker.
- P16_S15.tex line 58: res:P10.S8.R11 no longer has open sub-arguments (Ledger removed); remove it from the list "remain open".

### P11_S1 (pass 1)

- P14_S2_k.tex, line 312: "By the eta-statement of \cref{res:P11.S1.R07}" should cite `res:P14.S2.R09.L5` (the eta-statement is stated there; `res:P11.S1.R07` is the localisation identity, and item (3) of `res:P11.S1.R07.ledger` says so).
- P14_S2_f.tex, `res:P14.S2.R09.ledger` item (c): the eta-equalities under (O) can cite `res:P11.S1.R07`(b) and `res:P11.S1.R06` as their algebraic core; the remaining steps are items (1), (2) of `res:P11.S1.R07.ledger`.
- P11_S5_e.tex (Galois preconditions, (GP13)) / the proof that the Galois preconditions hold at the members: hypothesis (D) of `res:P11.S1.R12` at built points can now cite `res:P11.S1.R12.L1` with `res:P11.S1.R12.ledger`.
- P16_S13_a.tex: the rows of `res:P11.S1.R07.ledger` / `res:P11.S1.R12.ledger` (if listed) are no longer Ledger remarks; add a row for `res:P11.S1.R12.L1` (Lean `GlobalTheory.LocSepTie.main`).

### P11_S2_a (pass 1)

- P11_S4_b/P11_S4_c (unit P11.S4.R04): the roots `GlobalTheory.JumpStatement.holds_all_alt` and `GlobalTheory.HTW.RecS.fam_jointBCD_closed_alt` listed on the Lean line of `res:P11.S2.R01` belong to that unit (review F4); the editors of the blueprint/Lean lines may move them.

### P11_S2_b (pass 1)

- P16_S13_a.tex, line 2300: the row for `res:P11.S2.R07.LedgerArc` should no longer describe a Ledger remark (it is now the remark "Where the window and word conditions are used"); add rows for `res:P11.S2.R07.L13` (Lean `Formalism.ExponentWindows.levels_mod_const_iff_of_no_down` and four siblings, `E.word_constants_holds`) and `res:P11.S2.R07.L14` (Lean `Formalism.ExponentWindows.E.Full.constLift_of_word`).

### P11_S2_d (pass 1)

- P14_S2_a, res:P14.S2.R05f and rem:P14.S2.R05f.ledger: res:P11.S2.R17.L1 has the same Lean root and now proves (BK1) to (BK5) in full (BK3 by the fundamental exact sequence, BK4 by the self-dual trace functional, BK5 by compact Tate duality and the double annihilator). P14.S2.R05f can cite res:P11.S2.R17.L1 for (BK3), (BK4), (BK5) and drop its Ledger remark.

### P11_S3_d (pass 1)

- P11_S3 file of res:P11.S3.R05 (from the evidence, disagreement item 5): in Lean the ring data at pi come from `adm51` through `design_normalized_of_admitted` and `normalized_ring_data`; the hypotheses of res:P11.S3.R05 should be aligned with `adm51` (res:P11.S3.R14.L4 cites res:P11.S3.R05 for the construction with input (N15)).

### P11_S4_a (pass 1)

- P14_S2_h.tex (`rem:P14.S2.R28.ledger`, item (1)): part (B) of res:P11.S4.R10 now cites res:P14.S2.R28.L1, res:P14.S2.R28.L2 and res:P14.S2.R28 for the real, series and Galois sides; the full unfolding of these records (25 fields each), still described only by components there, is what a reader of (B) needs. No label change requested.
- P14_S2_h.tex (proof of res:P14.S2.R28): it describes the twisting theorem "in the form in which it is used here (Ledger (7))"; the form is now printed as res:P11.S4.R10 (B) and can be cited directly.

### P11_S4_b (pass 1)

- P11_S2 (blueprint/editors): the local Theorems B (constant 320) and C (constant 25) of res:P11.S4.R04.L4 have no unit in Part XI, section 2; they are the main open items of this file (referee finding 10). A tracing pass from `GlobalTheory.theoremB_closing` and from `Formalism.MainNotions.RamifiedCoefficientChains.Asm.theorem_of_literature_hypotheses` is needed to write them.
- P11_S5_a.tex, P11_S5_e.tex: they cite rem:P11.S4.R04.ledger (3); that item is unchanged in number and content (hub theorem and (G2)); the tame generator conditions formerly also in (3) are now proved in res:P11.S4.R04.L1.

### P11_S4_c (pass 1)

- P11_S2_a.tex, the remark after res:P11.S2.R01 (it says that the jump conditions under the admissibility conditions of Link N are "stated and used" in res:P11.S4.R04): they are stated and proved in res:P11.S4.R04a.L7 (file P11_S4_c.tex); the remark should cite res:P11.S4.R04a.L7.
- P11_S4_b.tex, rem:P11.S4.R04.D1.ledger (statement-level gap in (U1)): the component "admissible jump statement" of the norm-choice facts is now unfolded, in the form used, as (AJ1)-(AJ3) before res:P11.S4.R04a.L7; the remark could point there for that component.
- label_index.tsv (when regenerated): new label res:P11.S4.R04a.L7 (P11_S4_c, lemma, "The jump conditions"); removed labels rem:P11.S4.R04a.L3.ledger and rem:P11.S4.R04a.ledger (no reference to them remains in the paper).

### P11_S5_a (pass 1)

- P11_S4_b.tex, rem:P11.S4.R04.ledger (3): the supply of the column data (`GlobalTheory.HubX.JointCond_H0Wall` of the hub theorem) is now reconstructed in the proof of res:P11.S5.R02.L2 (c), (alpha) to (gamma); the remark need not count this component.

### P11_S5_b (pass 1)

- P11_S4_b.tex, res:P11.S4.R04.L6: unfolding its split list (rem:P11.S4.R04.ledger, final paragraph) is the prerequisite for closing rem:P11S5R04-ledger; once unfolded, the split-shape bound at l = 2, 3 could be stated as a lemma of the form "split list at l_i outside {g0, g1} implies the split-shape Selmer bound" (Theorem N5 with the split row lengths), which this file would then cite.

### P11_S5_c (pass 1)

- P14_S4_b (rem:P14.S4.R12a.ledger) and P11_S5_e (res:P11.S5.R11): the linked form of R11 needs the four ties at the members of layer points, which no file proves (open item of res:P11.S5.R07.ledger). If a Part XIV file proves statements at members of layer points, this statement (GlobalTheory.T.tieChi_at_members_of_depthZero) belongs there.
- P11_S5_e (res:P11.S5.R11.D1) and P11_S4_b (res:P11.S4.R04.D1): the open step of res:P11.S5.R07b.ledger can only be written once the components G5, G6, the de Rham conditions, the admissible jump statement and the duties of the norm-choice facts are unfolded in those definitions.
- P11_S5_b (set-up of res:P11.S5.R03a): res:P11.S5.R07.L11 reuses the proofs of res:P11.S5.R03a.L2-L4 for good congruence objects; if that file is edited, the remark that these proofs use neither (U3) nor the unit property of delta(pi~) (except the final clause of L3) should remain true.

### P11_S5_d (pass 1)

- P11_S3 (res:P11.S3.R03): the letter nu is used both for the number nu(ell) of P11.S3.R03 and for the page exponent of the host (C.2); P11_S5_d separates them in its conventions, but the clash originates in P11.S3.R03.
- P14_S2_b (rem:P14.S2.R05i.ledger): it lists res:P11.S5.R10b as "Ready C"; the true status is that (e) is proved and (a)-(d) rest on the five open steps of res:P11.S5.R10b.Ledger.

### P12_S7 (pass 1)

- P15_S11.tex (res:A.11.6, "Comparison" line): it cites "Kato 2004, Asterisque 295, Thm 14.2 (1); citation from memory". Once the Kato entry above is added, cross-reference it there and drop the unverified theorem number (rule: never a theorem number one is not sure of).

### P12_S8_b (pass 1)

- P15_S12.tex, res:A.12.8: its proof says the theorem is "proved in full in Part XII, Section 8 (res:P12.S8.R18, ...)". Three internal arguments of res:P12.S8.R18 remain open (Ledger res:P12.S8.R18.R1); the attribution sentence should say so until they are closed.

### P12_S8_d (pass 1)

- P12_S8_f.tex, res:P12.S8.R32: the hypothesis on S_0 reads "contain a place above every prime dividing 2". The Lean (`UpperTheory.V.Z.Sym.Dict.HasTwo`) requires that every place of L above 2 share its place of L^+ with some member of S_0, i.e. S_0 contains a place above every place of L^+ dividing 2. Suggest "above every place of L^+ dividing 2" to remove the ambiguity of "prime".

### P12_S8_h (pass 1)

- label_index.tsv (editors): add the ten new labels `res:P12.S8.R40.L11` ... `res:P12.S8.R40.L20` (file P12_S8_h, environment lemma; titles: Irreducibility of induced mixed seeds; Anticyclotomic characters and dihedral families; A dual-number criterion for the containment of an ideal; Uniform frame bounds along cyclotomic layers; Base towers in Case II; Rank-4 residual chains in Case II; Framing points of the ordinary locus; Integral non-split cocycles; Non-split twists of block-diagonal framed lifts; A characteristic-l witness to an infinite weight-0 part).
- P16_S13_a.tex (appendix table of results): add rows for the ten new lemmas (Origin F, Lean roots as on their Lean lines); the row for `res:P12.S8.R40.R2` remains a Ledger remark but now concerns only L10.
- P16 (Appendix D, ledger list), if it lists the items of `res:P12.S8.R40.R2`: only the two L10 facts remain; the theta series, Mackey, tau-family, P1/regOfTan, Iwasawa/Case-II tower/chain, and universal-ring/framing/cocycle items are resolved.

### P13_S2_a (pass 1)

- A definition unit for the column datum is missing in the paper (Part VI or VII would be the natural place): the fields
  (F, E, LL) with the embeddings, the primes and words, the weights `Wts` (lamN, lamTrue, nuW), the characters, the level
  index, the local constants, the families `chF` with their decorated points and groups, the evaluation datum `evGSD`,
  the coupling set, the coset theta functions `Amb.thInd`, the kernels `kerOf`/`thDistC` with their finite data `XiEntry`,
  and the ties `HostTie`, `WeightTie`, `CharTie`, `AnalyticTie`, `FieldOfDefinition`. `res:P13.S2.R10` (and
  `res:P13.S2.R03`, `res:P13.S2.R07` in P13_S2_b) can be made fully precise only with such a unit. Reason: review F2 of
  P13_S2_a, Ledger item (g).
- P6_S2, `res:P6.S2.R03.rem`: the proof of `res:P13.S2.R10` now uses the notation of this remark (theta_B^{(N,N')}, the
  basic family B^chi, the intertwining operators); the label and these objects should be kept if the remark is edited.
  The statements (V), (N1), (Theta2), (Theta3) of the proof of `res:P13.S2.R10` are statements about these objects and
  would belong to Part VI (next to `res:P6.S2.R06b`, which is their one-variable case) if they are written later.
- P5_S2_a, `res:P5.S2.R15.rem`: the identity quoted there for the adjointness of row substitution is printed with
  (g^{-1})^* g^{-1}; with the substitution P(hX) the Fock adjoint gives <P(hX),Q(hX)> = <P,Q(h h^* X)> (Lean
  `GlobalTheory.JetBlock.fockF_rowAct`: `fockF (rowAct g f) (rowAct g f) = fockF f (rowAct (g * g^H) f)`). Harmless there
  (g unitary), reported for accuracy only.
- P5_S2_b, `res:P5.S2.R22`: Step 1 of the proof of `res:P13.S2.R10.L4` quotes the identity
  <S,S>_lambda = dim * int_{U(N)} |S(U)|^2 dU established inside the proof of `res:P5.S2.R22`; if that proof is edited
  the identity should stay displayed.
- P13_S2_b, `res:P13.S2.R03` (Step 1) cites `res:P13.S2.R10` for the kernel half: unchanged statement, no action needed;
  its Ledger may now refer to `rem:P13.S2.R10.ledger` items (a)-(g) for what remains open on the kernel side.

### P13_S2_b (pass 1)

- label_index.tsv: add `res:P13.S2.R12.L7`, `res:P13.S2.R12.L8`, `res:P13.S2.R12.L9`, `res:P13.S2.R03.L1` (lemmas);
  the titles of `res:P13.S2.R12.L6.ledger` and `res:P13.S2.R06.ledger` no longer contain "Ledger".
- P13_S2_c, `res:P13.S2.R13` (its item (T4) and the proof of (b)): they refer to `res:P13.S2.R03.rem` (1), (2) "items
  (a) to (d)". The remark now has (1) the bundle form with its reduction to the Proposition and (2) a Ledger with two
  items only, (K4) and (K5) at a bundle. The reference should read "\cref{res:P13.S2.R03.rem} (2): (K4) and (K5) at a
  bundle".
- P14_S2 (`res:P14.S2.R30ba`) or a definition unit for the column datum: the block data of the row-side family
  (class-sum data, good part, level pair, the matrix H_V and the map ev built from them) are not defined in the paper.
  With such a definition, (K4) and (K5) become provable in about 45 declarations (see STILL OPEN). The same unit would
  carry the record definitions listed in the Ledger of `res:P13.S2.R07.ledger`. This is the request already made by the
  closure report of P13_S2_a (missing definition unit for the column datum).
- P5_S2_b, `res:P5.S2.R18`: the proofs of `res:P13.S2.R12.L7` and `res:P13.S2.R12.L8` cite "Steps 2 to 5 of the proof of
  `res:P5.S2.R18`" by number (Step 2: column additions as exponentials; Step 3: the top last-row component; Step 4: the
  separation of the functions chi and the induction with the killing operator; Step 5: the top component of xi). If
  that proof is renumbered, these citations must follow. Also used there: the proof of `res:P5.S2.R19` (an interlaced
  exponent matrix is lower triangular).
- P13_S2_a, `rem:P13.S2.R10.ledger`: the Ledger of `res:P13.S2.R03.rem` now points to it for the open inputs of the
  kernel half; keep the label.
- Appendix D / the ledger counts of the paper: this file now has 2 Ledger remarks (`res:P13.S2.R03.rem`,
  `res:P13.S2.R07.ledger`).

### P13_S2_c (pass 1)

- P14_S4_f.tex, `res:P14.S4.O12`, proof item (C): the sentence "Clause (n1) at such points is not proved in this paper (\cref{res:P14.S4.O12.ledger})" is no longer true: (n1), (n2), (n3) are proved in `res:P13.S2.R13` (c) (Lean `CoreHt.famRowsSizes`, `RowsOfDesign.rows_of_design`, PROOF-READ by the drafter of P13_S2_c). Cite `\cref{res:P13.S2.R13}~(c)` and drop the (n1) item of `res:P14.S4.O12.ledger`; its first item ("(A) and (B) must appear in its printed statement") is also settled: they are parts (a) and (b) of `res:P13.S2.R13`, and (a) is now unconditional.
- P14_S4_d.tex, `res:P14.S4.R10a`, item (Op12): it cites `res:P13.S2.R13` for the linked form "holds at every parameter set"; the linked form is the statement of `res:P14.S4.O12` (cite that, or both). (Editorial item carried from the evidence of P13_S2_c.)
- P16_S13_a.tex (appendix table of results): add a row for the new lemma `res:P13.S2.R13.L1` (Lean `GlobalTheory.ColRows.kerTies_of_stdKer`, `GlobalTheory.ColRows.kerSizes_of_stdKer`).

### P13_S3_a (pass 1)

- P14_S7_b.tex, `res:P14.S7.R07d.Ledger`: when the division inputs at the selected points are written, the components (B2), (B4) and the second inequality of (B5) can be obtained from `res:P13.S3.R06` (a)-(d) once the concrete lifted-form records are defined and the hypotheses of R06 are verified for them (formal: fields `bi`, `biv`, `borderedMinorImage` of `DivInputsDef3.toDivInputs0R`).

### P13_S3_b (pass 1)

- P14_S4_c.tex, `res:P14.S4.R14e.L2` (ii) and its Ledger: the passage input at a summand can now be derived in the paper from `res:P13.S3.R10` (a)-(c), `rem:P13.S3.R10.family` and `res:P13.S3.R10.L12` (clause (i), from the primitivity conditions (P7), (P14) of `res:P14.S4.O01`); the one input still unwritten is the cuspidal-product property, `rem:P13.S3.R10.ledgerB`. The ledger of R14e.L2 (ii) (`passIn3_at_realT_alt`, 145 declarations) can be reduced to that item.
- P16_S13_a.tex (appendix table of results): add rows for the new lemmas `res:P13.S3.R10.L8` to `res:P13.S3.R10.L12` (Lean roots as on their \Lean lines).
- Appendix D (Ledger list), wherever it lists the Ledger remarks of P13_S3_b: `rem:P13.S3.R10.ledgerA` and item (2) of `rem:P13.S3.R10.ledgerB` are closed; `rem:P13.S3.R09.ledger` and `rem:P13.S3.R10.ledgerB` (cuspidal products) remain.

### P13_S4_a (pass 1)

- P13_S4_c, proof of res:P13.S4.R02.L6, Step 1: the sentence "the first two parts of the proof of \cref{res:P13.S4.R15}, which do not use its hypothesis (C)" must be updated: Theorem 0 no longer has a hypothesis (C); its hypothesis (VI) (size conditions) is used only in the third part of its proof ("The sum"), through res:P13.S4.R15.L19.
- P13_S4_c, res:P13.S4.R02.L6, Steps 2 to 4 (derivation of the summation bound), and the sentence after the lemmas "derives the summation hypothesis of \cref{res:P13.S4.R15}": the same derivation is now printed in P13_S4_a as res:P13.S4.R15.L18 (Gauss term) and res:P13.S4.R15.L19 (numerical bound). One of the two should become a cross-reference (the P13_S4_c editor made the same remark in its closure report). For j < m, R02.L6 (i) can cite res:P13.S4.R15 directly once its assumptions (Q1) to (Q5) are matched with (I) to (VI) (the size conditions (Z1) to (Z7) are clauses of (B1) to (B5), (I2) to (I4) of P13_S4_b, see the evidence file of P13_S4_a, section CLOSURE).
- P13_S4_a cites "the lemmas preceding \cref{res:P13.S4.R02}" in res:P13.S4.R15.Rem because the label res:P13.S4.R02.L6 is not yet in the label index; once it is indexed the citation can be made to res:P13.S4.R02.L6.
- P13_S4_b: the paragraphs "The hypotheses" ((PG1) to (PG7)) and "The conclusion clauses" have no label; a label would let res:P13.S4.R15.Ledger cite them directly (it now says "stated before \cref{res:P13.S4.R23.L1}"). The dictionary "with the notation of that section" given after (I5) should be extended by the new notation of P13_S4_a: P_2 for P = P(C_2,A_2), d_kappa for dim C_j(kappa) = rk M_j(kappa), the norms and mls, and the size conditions (Z1) to (Z7).
- Label index: add res:P13.S4.R15.L15 to res:P13.S4.R15.L19; the remark res:P13.S4.R15.Ledger is now titled "Relation with the formalized statement".
- P16_S13_a (table of Lean references) lists res:P13.S4.R15.Rem and the unit: the new lemmas L15 to L19 have Lean lines to add.

### P13_S4_b (pass 1)

- P13_S4_j (res:P13.S4.R43): R23 (file b) now cites R43(a) for the chart statement HT, which is printed later in the section. R43 uses nothing of R15 to R23, so the order is logically harmless; the editors may move R43 before R23 or leave a forward reference.
- P13_S4_d (res:P13.S4.R39.D1, res:P13.S4.R39.L4(g)): cited from file b for the definitions of situations over a place, algebraic integral framed points, local depth and depth nu_W, and for the bound nu_W <= e deg/(p-1). These are forward references to a later file; the definition (d) of R39.D1 could be moved to the place of first use (O10) or to Part IX.
- P13_S4_a (res:P13.S4.R15): file b now prints a dictionary between its own names for the local objects ((F8), (F11), (F12), (P2)) and the set-up of R15. The spans of (LB), (LZ), (LM) there are over K'_lambda; file b printed K_l before this pass and is now aligned.
- P13_S4_c, P13_S4_e: they refer to "the top datum and its laws as in res:P13.S4.R23"; these remain described and not unfolded (see STILL OPEN). The two laws stated in (O10) and the share laws (PAR1) are the only ones printed.

### P13_S4_c (pass 1)

- P13_S4_a, res:P13.S4.R15.Rem: the remark says that for j = m "nothing is proved there". This is true of `theorem_zero_of_refined_inputs`, but the conclusion clause which that theorem assumes at j = m is proved in the formalization by `theorem_zero_of_named_inputs` (via `GlobalTheory.FinalJoin.inputs4_of_inputsR`), i.e. by the same Theorem 0 valid for 1 ≤ j ≤ m, with the étale terms absent and v_𝔷 = 0. The remark should say so, and the data section of R15 ("1 ≤ j < m throughout") should state whether Lemmas L1 to L13 hold verbatim at j = m (the Lean `localBound`, `lenBase_all`, `lenPoleL_all` have no hypothesis j < m). res:P13.S4.R02.L6 (i) relies on this at j = m.
- P13_S4_a, res:P13.S4.R15 and its Ledger item (3): the derivation of the summation hypothesis (C) from the hypotheses of the formalized statement is now written in res:P13.S4.R02.L6 (Steps 2 to 4 of its proof). If the closing edit of P13_S4_a writes the same derivation, one of the two should be replaced by a cross-reference; if it does not, R15 can cite res:P13.S4.R02.L6. The present file no longer cites the label res:P13.S4.R15.Ledger.
- P13_S4_b (res:P13.S4.R23): none required. (The clauses (F8), (F12), (P1), (P2) of that file are used here by name in (Q5).)

### P13_S4_d (pass 1)

- P3_S4_b (res:P3.S4.R08a) or the file that prints the run data of the point: D2 of this file refers to res:P3.S4.R08a for the kappa-weights kappa_j and the derived families lambda_j, phi_j, but res:P3.S4.R08a prints only the identities (A4) for kappa^big, kappa^small; the definitions of the weight families (`Formalism.MainNotions.DIV.Cons.kaWt`, `lWt`, `fWt`, built from gaps with T_O, n_W, n_P) are printed nowhere. The proof of L4 (a) here describes lambda_j as read from `lWt`; a printed definition should be added where the run data are defined, and D2 then pointed to it.
- P9_S8_d (res:P9.S8.R06c.D1): integral charts are defined there; the existence of an integral chart at every algebraic integral framed point (the open item of R1 here) would sit naturally next to that definition.

### P13_S4_e (pass 1)

- P13_S4_c (res:P13.S4.R02, notation paragraph "Records"): the record is used here through explicit identities: Theta^K_{v,j} is the span of z_j^{-1}(1 ⊗ Theta^sh_j(kappa_j)); sigma_{v,j} is the image of the run scalar N_E(kappa)(g_0g_1)^{fr n(kappa_F)} Q_S^{T c_2(kappa_L)+c_2(kappa_F)} (qd)^{T hd(kappa_L)+hd(kappa_F)}; Theta^0_{v,j} is the span of the orbit sums of orbit families of short theta series; U is the preimage of P_0 in the mirror group and the restriction of varsigma to U is psi_0^{-1}; Theta^J_{v,j} is the preimage of the base theta lattice under the form isomorphism (z_j followed by the L-linear extension of c_j); e_j corresponds to the good idempotent and V°_j is its image. Chunk c names these as "seventeen identities" without listing them; listing them there (Lean `GlobalTheory.OnTies.OnTie`, `GlobalTheory.FormTies.FormTieK`) would let res:P13.S4.R03.L3, R04, R05 cite them precisely. Reason: statements of this file lean on them.
- P13_S4_c (res:P13.S4.R02 (c)): the base theta lattice named there ("the base theta lattice of (R,j,P_0,psi_0^{-1},1) at (v, varpi(v))") is now defined in res:P13.S4.R04; a cross-reference would be useful.
- P13_S4_d (res:P13.S4.R39.D2 (d)): the page condition there omits the clause 0 <= T of `LeafPage` (noted by the first writer; harmless for tied objects).
- P13_S4_j (res:P13.S4.R43): its note should record that the three statements are the hypotheses (HT_p), (Av_p), (Up_p) of res:P13.S4.R39.D4 and are used in res:P13.S4.R03 (G6) through `GlobalTheory.BigOn.leafDepth_all_record`.
- P13_S4_b (res:P13.S4.R23, (H1)): the last parameter condition (coefficient field algebraically closed in the function fields of the X_o(j)) is derived from the core ties only in res:P13.S4.R03 (I1), relative to the open theorem recorded in res:P13.S4.R03.ledger.

### P13_S4_f (pass 1)

- P16_S13_a (concordance table of Appendix B/D), row `res:P13.S4.R29.L2` (line about 2858): the status "PR/SR+L" should drop the ledger mark "+L" (the proof is now printed, PR); and rows should be added for the four new lemmas `res:P13.S4.R29.L11` (first root `Formalism.CohomologicalDescent.LR.EV_comm`), `res:P13.S4.R29.L12` (`Formalism.CohomologicalDescent.Symmetrization.coefficient_operators_hold`), `res:P13.S4.R29.L13` (`Formalism.CohomologicalDescent.LR.expL_real`), `res:P13.S4.R29.L14` (`Formalism.CohomologicalDescent.LPR.pieri_real_form`), all Origin F, PR.
- label_index.tsv (editors): add `res:P13.S4.R29.L11` to `res:P13.S4.R29.L14` (file P13_S4_f, lemma) and remove `res:P13.S4.R29.L2.ledger`, `res:P13.S4.R29.ledger`.

### P13_S4_g (pass 1)

- P13_S4_f (res:P13.S4.R29 and its conventions) and the editors: the symbol h_0 = floor(h) clashes with the Hodge exponent h_0 of C.3 (b) / C.4 level 7; this file keeps h_0 for consistency with Theorem W, which L12 applies verbatim. A joint renaming (e.g. h_floor) in both files would remove the clash.
- P10_S9 (res:P10.S9.R01, Theorem G): whether hypothesis (H4) of res:P13.S4.R47 follows from Theorem G as stated there (which carries the guard a = 1 or p > 16a^2) has not been checked; the formalization discharges (H4) at the literature layer (`UpperTheory.LiteratureTheorems.cusp_u_of_literature`).

### P13_S4_h (pass 1)

- P13_S4_d.tex, `res:P13.S4.R39.D2` (a) and its first paragraph: "its κ-weights κ_j (\cref{res:P3.S4.R08a})" and "the families λ_j and φ_j derived from κ_j, T_O, n_W and n_P=8fr+4 (\cref{res:P3.S4.R08a})": P3.S4.R08a gives only the identities (A4); the weights and the derivation are defined in `res:P13.S4.R08.D2` — cite it (it is in the same section, chunk h). The proof of `res:P13.S4.R39.L4` (a) ("By its definition in the run data, every entry of a part of λ_j is a sum of gaps ...") can cite `res:P13.S4.R08.D2` (c) and `res:P13.S4.R08.L4` (b).
- P13_S4_c.tex (`res:P13.S4.R02`): λ_j denotes there the automorphisms of a pair of runs, while R39.D2 and R08.D2 use λ_j for the λ-weights; a distinct letter for one of them would remove the clash inside Part XIII §4 (R08.D2 now warns of it).
- P16_S13_a.tex (catalogue of results), near line 2882: add rows for `res:P13.S4.R08.D2` (Lean `Formalism.MainNotions.WeightFamilies.Wt` (+20)) and `res:P13.S4.R08.L4` (Lean `GlobalTheory.TopDegLower.DF_ge` (+9)), both PR.
- Integrator (P13_S4_d, P13_S4_e, P13_S4_h): D1 (`res:P13.S4.R08.D1`) is cited by the earlier chunk d (R39.D2), a forward reference, and the field notation of index objects differs between chunks d, e and h (hats here; k^O, m^O in d; ς, V°_j in e).

### P13_S4_i (pass 1)

- P15_S5 (res:A.5.1): add the change-of-splitting-characters statement of Appendix A request 1 (cited at res:P13.S4.R10a.L5 (b) as part of A.5.1 (b)).
- P15_S4 (res:A.4.5): add the Weber-function form of request 2 (cited at res:P13.S4.R10a.L9 as a consequence of A.4.5 (a)).
- Chief editor (order of Parts): res:P13.S4.R10a and res:P13.S4.R01 use the components of the realisation defined in Part XIV (res:P14.S2.R30ba, res:P14.S4.O00b, res:P14.S4.D05, res:P14.S4.D06) and Minkowski's number (res:P14.S3.R01); the cross-references are correct, the dependence goes forward in the order of the paper.
- P13_S4_e (rem for `fnAlgClosed_of_pins`, res:P13.S4.R03 ledger): the field-of-definition theorem for the components left open there is the same theorem as the open step of res:P13.S4.R10a.L9 (`fnAlgClosed_of_curveOver_lcm`, `periodSpaces_fixed_by_cmCurveTorsionFixingAutomorphism`); the two Ledgers can cite each other or res:P13.S4.R10a.L9.

### P13_S4_j (pass 1)

- Blueprint / global order (not a section file): res:P13.S4.R03 lists among its Lean roots `GlobalTheory.ChF.unramified_companion_chart_characters` and `GlobalTheory.ChF.colength_bound_split_place_chart`, which are the provers of res:P13.S4.R43. In the assembled paper R43 should therefore precede R03, or R03 should cite R43 forward explicitly. Raised by the writer and as referee F8; not fixable inside P13_S4_j.
- Blueprint deps: res:P13.S4.R43 should list res:A.9.7 among its deps (used in L11).
- Assembly: res:P13.S4.R43.L11 has origin R (a reduction written for the exposition). The referee (F8) suggests listing it in Appendix B.2. Its label and position are kept here.

### P13_S5_a (pass 1)

- P6_S7_a (notation (N3) before res:P6.S7.R01): print the clauses of the definitions of level characters and grid data used in (V3), (V4) of the proof of res:P13.S5.R05 (v): every place of $Q(\mathfrak t)$ has prime absolute norm and does not lie above $v_0$; no place of $Q(\mathfrak t)$ is the complex conjugate of a place of $Q(\mathfrak t)$; the grid character $\nu_{\mathfrak t_0,i,j}$ has conductor exponent $c_v$ at the places above $v\in S_0$ and is unramified elsewhere (Lean: fields `Q_pl`, `Q_ram` of `Lc.Is`, `GlobalTheory.FunObj.SqNum.Model.isValChar_nu`, `levelPlace_ne_basePlace`); and state as a numbered result the field-data statement in grid form (E CM, $\Phi$ a CM type, $\prod_{v\in S_0}v^{c_v}$ a base conductor in the sense of res:P13.S5.R05.D1(d), $E/\mathbb Q$ abelian, an integral lattice of $d$ exists), Lean `GlobalTheory.SqTop.fieldDat` (thresholds 0). With these, (V0), (V3), (V4) can be cited and the Ledger remark rem:P13.S5.R05.ledger reduced to L8, L11, L12.
- P15_S4 (Appendix A): add the entry requested above (Hecke's weight-two Eisenstein series), and consider adding to res:A.4.6 the conductor property of the standard additive character (the local different is its conductor), now cited in res:P13.S5.R05.L14 to Tate's thesis.
- P16_S13_a (Appendix tables): add rows for the new lemmas res:P13.S5.R05.L15 (Lean `GlobalTheory.CMVal.LatEnt.order_entire`) and res:P13.S5.R05.L16 (Lean `GlobalTheory.T.exists_equiv_cmType_realEmbeddings_maxRealSubfield`, `GlobalTheory.T.orderLattice_eq_steinitzForm_cm`, `GlobalTheory.T.hasSum_deformedLatticeEisensteinSummand_weight_two`).

### P13_S5_b (pass 1)

- P6_S6_a.tex, res:P6.S6.R08 (b) / rem:P6.S6.R08.ledger: "the Weil datum lies over R" (Lean `ChiGrid.GridData.Weil.Over`) is now defined in words in the paragraph before res:P13.S5.R06.L1 (additive character, archimedean data, majorants and frames at column 0, Weil representations at the arrows down(mu,0,k)); the definition belongs in P6.S6.R08 (b), where admissibility uses it.
- P6_S9_c.tex, rem:P6.S9.R07.ledger item 4: the components shared with `RowEx.exists_extension_field_of_join` ((C2), (C3), (C5)-(C11), (C13)) are now written, as far as they go, in the proof of res:P13.S5.R06 and in res:P13.S5.R06.L1, L2 (open parts: items (1)-(3) of rem:P13.S5.R06.ledger); P6_S9_c may cite them (forward reference). Item 2 of that Ledger ((LB)) is Step 1 of the proof of res:P13.S5.R11.L6 (request already made by P13_S5_c).
- P6_S6_b.tex, res:P6.S6.R10c (d): state it for every base choice (its proof uses only the conditions of a base choice); res:P13.S5.R06.L2 and res:P13.S5.R11.L6 need that form.
- P13_S5_c.tex, rem:P13.S5.R11.L4.ledger: "toric value" (Lean `FunObj.SqNum.IsTor`) is now defined in the statement of res:P13.S5.R06; (Q7) may cite that definition. The request of P13_S5_c to this file about IsTor is thereby answered; IsDenom, IsTorVal, IsSqOf do not occur here.

### P13_S5_c (pass 1)

- P6_S7_a.tex, res:P6.S7.R01.rem: it says that (H2) (strip bounds) is proved in the formalization; it could cite the Appendix A entry requested above, so that P13.S5.R11.L4 and P6.S7.R01 use the same reference.
- P6_S9_c.tex (Ledger of P6.S9.R07): the linear bound (LB) of res:P6.S9.R07.L2 (Lean `GlobalTheory.RowEx.twisted_linear_bound`, from `twisted_base_change_lift_exists` and `besselPeriodCorank_converges_column`) is now argued in Step 1 of the proof of res:P13.S5.R11.L6 (via the argument of res:P6.S6.R10c (d) for base choices); P6_S9_c may cite it, but the order is the wrong way (P13 after P6): better to move that argument into the proof of res:P6.S9.R07.L2 or of res:P6.S6.R10c (d) ("for every base choice").
- P13_S5_b.tex, rem:P13.S5.R06.ledger (iii): the notions IsTor, IsDenom, IsTorVal, IsSqOf remain named only there and here; unfolding them is the prerequisite for closing the open items of rem:P13.S5.R11.L4.ledger.
- Editors (order of the paper): res:P14.S4.R14b (points and point conditions) and res:P14.S2.R05c (Galois equivariance of ratios of toric sums) are cited before they appear (remark rem:P13.S5.R11.order; no circularity); move them, or the definition of the point conditions, before P13.S5.R11.

### P13_S6 (pass 1)

- P7_S7_h.tex, res:P7.S7.R13b.L6 (optional): clause (i) holds under the standing hypotheses of the subsection alone (weights in the windows). Its proof uses only L4(a) and L2(b),(c). The editor of that file may state (i) separately, without the hypotheses on C, C_e, ep, N_m+1 <= w_flat and the star inequality. P13.S6.R04.L3 now carries this form, so nothing depends on the change.

### P14_S2_a (pass 1)

- P14_S4_e / P14_S4_a (res:P14.S4.O00b, res:P14.S4.D06) or P14_S2_i / P14_S2_j: unfold the notions "the frame of a real datum is pinned" (Lean GlobalTheory.IndefiniteRowSideFullHecke.OrthonormalLatticeThetaValues.FramePin) and "the Hecke operators are read off at (j, sigma_0) with weight kappa_j" (Lean ...ReadsAt), which the statement of res:P14.S2.R05a.L4 uses by name and which no file of the paper defines.
- P9_S6_a / P9_S8_* (Part IX): the notions frame point, integral frame, Hecke kernel and relation, section of weight (alpha, h) are now defined in P14_S2_a (paragraphs "Moduli data" to "Sections") over res:P9.S6.R01.D1; Part IX uses "integral framed points" and "sections" by name and may cite these paragraphs or move the definitions there (reason: one definition per notion).
- Appendix D (P16), if it lists open items of the former ledgers of R05, R05b, R05c, R05d, R05f: those items are resolved; only the three items of rem:P14.S2.R05a.ledger remain.

### P14_S2_b (pass 1)

- P11_S4_b / P11_S5_d (res:P11.S4.R04.D1 (U1), res:P11.S5.R10b.Scope): unfold provision 41, conclusion 42, conclusion Z, residual irreducibility at the good primes and linked inputs at least one level; P14.S2.R05i states its conclusions in these terms.
- P14_S2_i (res:P14.S2.R30ab (c)): print the defining conditions of mu_{0,j} and eta of a character frame in the definition itself (now only in its Ledger remark res:P14.S2.R30ab.ledger); res:P14.S2.R01.L2 (6e) uses unramifiedness off g_0g_1, tameness and the infinity types.
- P14_S2_d (res:P14.S2.R06.D1 (c)): name explicitly the "base-change record" whose classes appear in (G2), with its local parameters at split places, Satake multisets and sphericity at non-split places, weights and infinitesimal characters; this file now refers to it.

### P14_S2_c (pass 1)

- P14_S2_i and P14_S2_j (res:P14.S2.R30aa, R30ab, R30b, R30c, R31a, R31b): these definitions are used by every statement of P14_S2_c and must come before it in the assembled order (review item 15; cross-file order).
- P14_S2_i (res:P14.S2.R30ab.ledger, item (iii)): the column-condition predicates (two level conditions, seen data, τ, D_Γ and the Minkowski condition) are now explained in the proof of res:P14.S2.R26.L4, and "the gauge family is a gauge" is defined in res:P14.S2.R26.L3 (d); that ledger can cite them.
- P14_S2_j (rem:P14.S2.R31b.ledger): entire placements are now defined in the proof of res:P14.S2.R26.L2 ("Proof of (K2)"), and a half selection in the proof of res:P14.S2.R03.L1 ("Proof of (P4)"); that ledger can cite them.
- P14_S2_i, P14_S2_j: notation differs between files (character frames f / fraktur f, slot systems calligraphic S / script S, column data w / sans-serif w, twist data fraktur T in R30ab / T here); a global choice is for the editors.

### P14_S2_d (pass 1)

- res:P14.S4.R10ac.L2 (P14_S4_d.tex): cited here as input (i) of the proof of res:P14.S2.R06.L2; its own Ledger (res:P14.S4.R10ac.L2.ledger) still says its proof is not reconstructed. The closer of P14_S4_d should close it (entry point `GlobalTheory.Mem.HostFrames.hostHyp_frames_ev`, 49 lines, nine dominated declarations: `hostHyp_of_gaps`, `frames_of_over`, `stdLat_diag`).
- rem:P14.S2.R31d.vocab (P14_S2_k.tex): its part (c) is now cited by res:P14.S2.R06.D1 (S2) as the definition of a good realisation datum; it should stay a self-contained definition (it is the only place where the fields of `GlobalTheory.Mem.Top.Bl.DatGood` are rendered).
- Ordering (editors; P14_S2_i.tex, P14_S2_j.tex): res:P14.S2.R30aa, R30ab, R30c, R30d, R31a, R31b, used by the definitions and statements of this file, come after R06 in file order (referee report item 14; trace2/P14S2.md, section 3, item 11). They should be moved before P14.S2.R01.

### P14_S2_e (pass 1)

- P16_S13_a.tex (Appendix D, table of results): add rows for `res:P14.S2.R14.L9` (`GlobalTheory.TwChiGal.firstTwistCharacter_eq_ladic_heckeCharacter` +4) and `res:P14.S2.R14.L10` (`GlobalTheory.TameRecip.exists_ine_of_unit` +2); if Appendix D lists Ledger remarks, `rem:P14.S2.R14.L3.ledger`, `rem:P14.S2.R14.L6.ledger`, `rem:P14.S2.R14.L8.ledger` are no longer Ledger remarks.
- P14_S2_f.tex: it writes a state as \mathsf s, this file as \mathsf x (and refers to Stage B1 here, `res:P14.S2.R14`); unify the state letter if the editors want one letter across the chunks of P14.S2 (editors' item F5 of the review).
- P15_S4.tex (Appendix A.4): the two entries proposed above.
- P14_S2_i.tex, `res:P14.S2.R30ab` (c): this file cites it for "eta is unramified everywhere" and for the unramifiedness of delta_f, delta'_f off p_de, p'_de; the first condition is stated there only in the first-level reading inside its Ledger remark `rem:P14.S2.R30ab.ledger`; if that remark is rewritten, the conditions on eta should stay in the printed definition.

### P14_S2_f (pass 1)

- res:P14.S4.R10ag.L2.ledger (P14_S4_d.tex): its open items `goodStable_of_coeff` and `isotRank_of_multEq` are also open here (R09.L2); whoever closes them should close both.
- rem:P14.S2.R30.ledger (P14_S2_h.tex): the Stage C theorem (S6) is the same open statement as item (e) here.
- Order (editors; P14_S2_i.tex, P14_S2_j.tex, P14_S2_k.tex): the definitions R30ab, R30c, R31a, R31b, rem:P14.S2.R31d.vocab and P14.S4.D15, used by the statements of this file, come later in file order (referee m10).

### P14_S2_g (pass 1)

- Order (editors): res:P14.S4.D01b (P14_S4 file), used as a definition by L10, L11 and R23, comes later in file order (referee item 10).

### P14_S2_h (pass 1)

- P14_S2_m (res:P14.S2.R31l.L2, res:P14.S2.R31l.L3, rem:P14.S2.R31l.ledger): these duplicate R28.L1, R28.L2 of this file. The faithfulness of the readings is now res:P14.S2.R28.L3, the extremal vectors are res:P6.S4.R03.L3, the span of translates and the clause-theorem top level are in R28.L2; the closing editor of P14_S2_m may cite them instead of ledgering.
- P14_S2_l (rem:P14.S2.R31i.ledger items (2) F3, F4 and (3)): the decomposition of W_1, the agreement of forced weights and the transfer of readings are now written with pointers in R30.L2 (S1) and R30.L3 (d) of this file; (f) Stage A is res:P14.S2.R06.
- P14_S2_l (res:P14.S2.R31i.L4): its definition of a seed is the one used here; no change needed. Its paragraph "Twisted places" is cited by the proof of R30.
- Editors (order; review finding 14, evidence "Order issue"): R30 and R30.L1-L3 use notions defined in later units (R30aa, R30ab, R30c, R31a, R31b, R31g, R31h, rem:P14.S2.R31d.vocab), and res:P14.S2.R31i (ii) states the same theorem as R30 (b); R28 duplicates R31l. The units should be merged or reordered at the section level (not possible inside this file).
- P14_S2_f (res:P14.S2.R09.L7 (b), item (e) of res:P14.S2.R09.ledger): the Stage C theorem with prescribed twist indices is the same open statement as (S6) here (`stageCExists_of_casselmanWallach`); one entry in the final open list suffices.

### P14_S2_i (pass 1)

- P14_S2_b.tex (about line 373): the sentence "for mu_{0,j} and eta the conditions are those listed in \cref{res:P14.S2.R30ab.ledger}" should cite \cref{res:P14.S2.R30ab}~(c), (CF1) and (CF2), where the conditions are now part of the definition. (The label res:P14.S2.R30ab.ledger is kept, so the present citation still resolves and points to a remark that refers to (CF1) to (CF5).)

### P14_S2_j (pass 1)

- P14_S2_o.tex (res:P14.S2.R31n and its lemmas; rem:P14.S2.R31n.ledger): R31n has the same statement and Lean root as res:P14.S2.R34 (evidence note MERGE). Its lemmas whose proofs are "not reconstructed" have proofs in this file: res:P14.S2.R31n.L2 = res:P14.S2.R34.L3 (same notation now: sigma_0 of the unit of (R7), Q_mu as in P3.S4.R15); res:P14.S2.R31n.L3 (a), (b) = res:P14.S2.R34.L1 (movability defined there; R31n.L3 cites P14.S2.R31k (b) for "movable", to be compared) and res:P14.S2.R34.L2; res:P14.S2.R31n.L4 = res:P14.S2.R34.L5; res:P14.S2.R31n.L4b = res:P14.S2.R34.L4. Items (i) to (v) of rem:P14.S2.R31n.ledger can cite these and keep only what rem:P14.S2.R34.L3.ledger and rem:P14.S2.R34.L5.ledger keep open.
- P14_S2_i.tex (rem:P14.S2.R30ab.ledger, rem:P14.S2.R30ba.ledger): the records of (B1) to (B7) and of the row data used in this file are listed in rem:P14.S2.R31b.ledger; the two remarks can point there to avoid duplicate lists.
- Results order (chief editor; review M1 of P14_S2_j): the statements of res:P14.S2.R34 and its lemmas use res:P14.S2.R31a and res:P14.S2.R31b, which follow them in this file, and the proof of res:P14.S2.R31 uses res:P14.S2.R31c to res:P14.S2.R31o; moving R31a, R31b before R34 (and R31c to R31o before R31) in the results order would remove these forward references. Not done here (the closing pass keeps the order of results).
- Section-wide notation (chief editor; review m10): chunk P14_S2_i writes character frames, twist data, cores and ledger parts as \mathfrak f, \mathfrak T, \mathsf c, \mathsf l, while chunks h, j, k, l write f, T, c, p; slot systems are written \mathcal S, which C.2 uses for the scales of the host supply. Convention (1) of this file states the correspondence.

### P14_S2_k (pass 1)

- Editors / results order (review finding V3, evidence ORDER item): the definitions P14.S4.D15 (row test, rationality statement, realisation data and their conditions) and P14.S4.O01 (the 23 primitivity conditions, Holds) are used in the statements of R31d to R31h and come later in the results file; they should be moved before P14.S2.R31d (definitions only). Not repairable in this file.
- P14_S2_f (P14.S2.R09.L2, ledger item (a)): "the host hypotheses of the frames" is now printed as P14.S4.R10ac.L2 and can be cited there. Items (a) (isotypy theorem) and (d) (export-tie theorem) of that Ledger are the same gaps as K1, K3 here.
- P14_S2_h (Ledger (2c), `Rw.Second.exists_lt_of_stage`) and P14_S2_l (Ledger F2 of R31i.L5 (a)): the Green part of that 22-line construction is `GlobalTheory.Mem.Top.exists_nStage_grpTrue`, now written as the proof of P14.S2.R31d.L4; they may cite it.
- P14_S2_h (Ledger (3)): P14.S2.R30.L2 (S2) is now cited by P14.S2.R31e (input (vi)); its proof remains open there.
- P15_S7 (Appendix A.7): the APPENDIX A REQUEST above (series partition of Irr GL_n(F_g)).

### P14_S2_l (pass 1)

- P14_S2_h.tex, `res:P14.S2.R30.L3` (b), (c), (d) and `rem:P14.S2.R30.ledger` items (4) and (2d)-(2f): the seed lemma, the twisted lift, the transfer of readings and the goodness lemma are now proved here (`res:P14.S2.R31i.L7`, the proof of `res:P14.S2.R31i.L5` (c), the proof of `res:P14.S2.R31i.L6`, `res:P14.S2.R31i.L8`), and facts (2d), (2e) in the proof of `res:P14.S2.R31i.L5` (a); (S4) of `res:P14.S2.R30.L2` can be closed as L5 (f) here (`res:P14.S2.R06` plus Step 2 of its proof). The theorem `res:P14.S2.R30` and `res:P14.S2.R31i` (ii) are the same Lean theorem (the blueprint merges them); the editors may keep one proof.
- P14_S2_h.tex, P14_S2_f.tex, P14_S2_k.tex, P14_S2_c.tex: the items still open here are the same Lean statements as open items there ((S2), (S3), (S5), (S6) and the extension of pinned words in `rem:P14.S2.R30.ledger`; item (e) of `res:P14.S2.R09.ledger`; H6, H7 of `rem:P14.S2.R31e.ledger`; (P2) of `rem:P14.S2.R03.L1.ledger`). One resolution should serve all these files.
- P14_S2_j.tex, `res:P14.S2.R31b` (d): witnesses are written \mathsf x there, states are \mathsf x in rem:P14.S2.R31d.vocab; this file now writes witnesses \mathfrak w. Column data are \mathsf w in chunk j and w in chunks k and l. The editors may harmonise.
- P16 (Appendix D), if it lists Ledger remarks: `rem:P14.S2.R31k.ledger` no longer exists; `rem:P14.S2.R31i.ledger` now lists only F1, F2 and L5 (b), (d), (e), (g), (h).

### P14_S2_m (pass 1)

- P14_S2_h.tex (res:P14.S2.R28.L1, res:P14.S2.R28.L2, res:P14.S2.R28, rem:P14.S2.R28.ledger): these have the same first Lean roots as res:P14.S2.R31l.L2, L3, L5. P14_S2_m now proves L2 and L3 by citing R28.L1 and R28.L2, so P14_S2_h must NOT cite R31l.L2 or R31l.L3 back (circularity); the inner steps of these proofs are carried by its own Ledger items (2)-(6). Its clause theorem of step (6) (`hkSupAt_of_clauses`, which goes through `hkSupAt_of_readsCusp` and `readsCusp_of_clauses`) should be written so that its first half, the reading of the Hecke operators as coset sums (`readsCusp_of_clauses`), is a citable statement: res:P14.S2.R31l.L6, (P1) step (a), uses it. Its hypothesis (ii) "the Hodge-Tate condition of the Galois side" may cite res:P14.S2.R31l.L4 and res:P14.S2.R31l.L7, where the condition is now spelled out.
- P11_S4_a.tex (res:P11.S4.R10 (B), hypothesis (d)): "the Hodge-Tate condition of the Galois side" is the Galois-Hodge data of res:P14.S2.R31l.L4 (relations defined in res:P14.S2.R31l.L7); a citation would make (B) self-contained.
- P14_S2_a.tex (res:P14.S2.R05 (N2.8), (t1.8), (t1.9); res:P14.S2.R05b (d), (e)): the formalization uses (e22) and (e24) in the forms written in res:P14.S2.R31l.L7 (c): the away clause is agreement in the sense of L7 (a) with no restriction on the residue characteristic (stronger than res:P10.S9.R01 (2)(c)), the de Rham clause above ell is conditioned on a local component of type Nc, and the compatibility of (t1.9) is the clause dim x = dim y, N_x = 0, equal characteristic polynomials in degree 0 when y is trivial on commutators of inertia. R05 / R05b should print these forms or cite L7 (c).
- P14_S2_j.tex (rem:P14.S2.R31b.ledger): item (3) of rem:P14.S2.R31l.ledger is the same records obstacle; when the records of R31b are unfolded, L1 (d1)-(d3) here can cite them. Also the notation harmonisation of R31b with this file (R31b writes n for the norm-choice core and t for row data, letters reserved by C.1), forwarded from the review.

### P14_S2_n (pass 1)

- P14_S2_j.tex, rem:P14.S2.R31b.ledger: add to its list (c) the three records used by role in res:P14.S2.R31m.L1 (b)-(d) and not listed there: the gate numbers (`GlobalTheory.Mem.Top.GatNum`), the theta choices (`Formalism.BasicNotions.ThData`), the tie of the lattices M_j to a reading (`GlobalTheory.Mem.Top.Bl.MjAre`, `MjHTie`); then rem:P14.S2.R31m.L1.ledger could point there entirely.
- P14_S4_c.tex, res:P14.S4.R14d.L3: the proof of (b) establishes the general reversal criterion "if conj(e_h(f)) = e_h(f^vee) for h = 0,1 and all monic f with f(0) != 0, then e_0 is real-fixed" (Lean `GlobalTheory.GoodIdemReal.star_coeff_of_reverse`, already on its Lean line); stating it as a separate item (b0) would let res:P14.S2.R31m.L3 (I5) cite a statement instead of a proof.
- P14_S4_c.tex, res:P14.S4.R14d.L1 and res:P14.S4.R14d.L2: their content resembles the first two steps of the open saturation theorem (rem:P14.S2.R31m.L3.ledger: `exists_finiteAdelicPoint_carries_rowLevel`, `lowestVector_evaluation_identifies_levelRows_conj`); a comparison of the formal statements could shorten that open item.

### P14_S2_o (pass 1)

- P14_S2_j.tex: none required. For information: `res:P14.S2.R31n` and its lemmas L2-L4b are now proved by citing `res:P14.S2.R34`, `res:P14.S2.R34.L1` to `res:P14.S2.R34.L5`; the open steps of those lemmas (their Ledger remarks) therefore also bear on R31n.
- results_part14.jsonl (blueprint, not a paper file): the order R35a-R35e before R35, as printed (already reported by the first writer).

### P14_S3_a (pass 1)

- P15_S2.tex, proof of `res:A.2.4`: the parenthesis "(and from (b) if c_zd <= 100/3, whose verification from primary sources is pending; see rem:P14.S3.R02d.ledger)" is obsolete: `res:P14.S3.R02d` now derives (Z1) from part (a) alone and uses no value of c_zd.
- P15_S2.tex, proof of `res:A.2.6`: "Primary-text verification of the exact error shape in (c) is pending (rem:P14.S3.R02d.ledger)" should no longer point to that remark (the remark is now a comparison, not a pending item); the primary-text check of (c) is the entry's own.
- P14_S3_b.tex, Step 5 of the proof of `res:P14.S3.R10` and remark `rem:P14.S3.R10.status` (1): the sentences "granting the two inputs filed in rem:P14.S3.R07a.ledger ... established here conditionally" are obsolete: `res:P14.S3.R07a` is now proved from `res:P7.S7.R13`, `res:P7.S8.R08.L1`, `res:P7.S8.R08.L4`, `res:P7.S8.R08.L5` and `res:P7.S7.R13c`; what remains open behind it is the Ledger of `res:P7.S7.R13`.
- results_part14.jsonl (blueprint): order R00a, R01, R01a, R01b before R02 (reported by the first writer; forward references R02 -> R01, R02a -> R01 inside this file remain, since this pass keeps the order of the results).

### P14_S4_a (pass 1)

- P14_S4_g.tex (`res:P14.S4.D01a`, `res:P14.S4.D01b`, `res:P14.S4.D07a`, `res:P14.S4.D13a`, `res:P14.S4.D16a`): these definitions are used by D01, D02 (c), D07, D08, D10, D13, D15 (A), D16 of this file but stand after them in the Part (referee finding S1). The editors of the global order should move them before `res:P14.S4.D02` (or accept the forward references explicitly).
- P14_S2_k.tex, `rem:P14.S2.R31d.vocab` (c): it says a realisation datum "is the record of D15 (B)"; that record is now unfolded at its first level in (B2) of `res:P14.S4.D15`, and the CM conditions of the base are (B1) there; the vocabulary can cite (B1), (B2) precisely.
- P14_S2_i.tex, `res:P14.S2.R30ba.ledger` and `rem:P14.S2.R31b.ledger`: the geometric core and the geometric half named there are the records of `res:P14.S4.D06` (Setting) and of (B2) of `res:P14.S4.D15`; the PEL-type parameter is that of `res:P9.S6.R01.D1` and the chosen vectors are extremal vectors (`res:P14.S4.D05`), which those remarks can cite.
- P16_S15.tex (Appendix D, `res:D.1`): the entries for `rem:P14.S4.D06.ledger` and `rem:P14.S4.D15.ledger` should be replaced by the reduced lists printed in those remarks (items (h) of D06, and the stage objects of D15 other than the records listed, are closed).

### P14_S4_b (pass 1)

- P14_S2_j.tex, res:P14.S2.R31b (b): the display defines p_dep(c_dep) = (R^x, N_{c_dep}, empty, closure(any)) with N_{c_dep} the extension WITH ORIGIN. The formal definition `GlobalTheory.Mem.Top.Bl.parametersOfDependence` uses `extensionWithList` (the extension with list, without origin data); only p_ext(c, A) = parametersOfExtension (extensionWithAtProperty (extensionWithOrigin c) A) ... carries the origin data. P14.S4.R07 (3) follows the formal definition; R31b should print p_dep(c_dep) = (R^x, N^list_{c_dep}, empty, closure(any)).
- P14_S2_e.tex (Stage B1, the "first intermediate level"): it refers to "the full lambda-tie of P14.S4.R07 (2)"; that definition is now printed in R07 (2) (no change needed; the reference is now meaningful).
- P11_S5_c.tex, res:P11.S5.R07.ledger: it cites rem:P14.S4.R12a.ledger for the linked form; the label is kept, and the Ledger there now states (GT) and its three formal inputs, including the four ties at members (`tieChi_at_members_of_depthZero`) recorded in res:P11.S5.R07.ledger.
- P16_S13_a.tex (Appendix D): rows for res:P14.S4.R07, R06, R10 (marked "+L") no longer have Ledger remarks; rows for res:P14.S4.R12.L1 and R12a keep a Ledger (narrowed); add rows for res:P14.S4.R12.L2 (Lean `GlobalTheory.Plug.largeBaseProperty_rayProperty`) and res:P14.S4.R12a.L1 (Lean `UpperTheory.GalC.linkN_of_boundAtTwoThree_slot`).
- label_index.tsv: add res:P14.S4.R12.L2 (lemma, "The ray position on large bases") and res:P14.S4.R12a.L1 (lemma, "Link N along a selection, from the Galois preconditions").

### P14_S4_c (pass 1)

- P14_S4_f, res:P14.S4.W01.ledger: res:P14.S4.R09 (1) now cites res:P14.S4.W01 for the class number formula at every point; the proof of the formula (`classNumber_all`, 261) remains to be supplied there.
- P14_S4_f, res:P14.S4.W02.ledger and res:P14.S4.W03.ledger: res:P14.S4.R09 (2), (3) now rest on res:P14.S4.W02.L2 and res:P14.S4.W03; their open steps (injectivity of Theta-sharp; the replacement D to D' and the double coset system) are recorded there.
- P14_S4_f, res:P14.S4.W12: cites res:P14.S4.R14b.L1 (i), (ii), whose constituents remain in res:P14.S4.R14b.L1.ledger.
- P13_S3_b, rem:P13.S3.R10.ledgerB: res:P14.S4.R14e.L2 (ii) now rests on the application of res:P13.S3.R10 described in rem:P13.S3.R10.family.
- P14_S4_a, rem:P14.S4.D06.ledger: the geometric core and one-map data are needed to write the remaining firing conditions and the one-map row of res:P14.S4.R14b.L1.
- Label index: add res:P14.S4.R14b.L3 and res:P14.S4.R14d.L3; the remarks res:P14.S4.R14b.ledger, res:P14.S4.R14e.L2.ledger, res:P14.S4.R14f.ledger, res:P14.S4.R14g.L1.ledger, res:P14.S4.R09.ledger are no longer titled "Ledger".
- P16_S13_a (table of Lean references): new Lean lines of res:P14.S4.R14b.L3 and res:P14.S4.R14d.L3.

### P14_S4_d (pass 1)

- P14_S4_b, res:P14.S4.R07 (4): define the bundle witness, the twisted bundle and the twist input in ordinary mathematics (the components used in the paper are listed in res:P14.S4.R10a.L2 (W1)-(W3)); the remark res:P14.S4.R10a.L2.ledger may then cite that definition.
- P14_S4_b, res:P14.S4.R10: define the recursion datum of a comparison and the psi-tie (T1) in ordinary mathematics; res:P14.S4.R10ac.ledger lists the 27 components.
- P14_S2_d, res:P14.S2.R06.L2 (input (i) of its proof, ledger res:P14.S2.R06.ledger item 2): input (i) is now proved as res:P14.S4.R10ac.L2 and can be cited.
- P14_S4_e: res:P14.S4.O06.L1 (input `hostHyp_frames_ev`) can cite res:P14.S4.R10ac.L2; res:P14.S4.O03.L1 (base-tuple vanishing, `pairing_definite_base_vanish_of_miStar2`) can cite res:P14.S4.R10af.L1; res:P14.S4.O10.L3 (same content as res:P14.S4.R10ae.L5) can cite it; res:P14.S4.O10.L2 (b) can use the argument of res:P14.S4.R10ae.L4 (a), (b).
- P14_S4_e (rem:P14.S4.O05.L1.ledger): the transfer and transport of the three ties (`spectralStage_point_rowPlacement_transfer`, `move`) are bookkeeping steps, written in the proof of res:P14.S4.R10ad.

### P14_S4_e (pass 1)

- P14_S4_d, res:P14.S4.R10ag.L2 (ii): its Lean root GlobalTheory.T.finiteTypes_via_full_heckeAlgebra_eigensystems assumes only four classical statements (Weil representation of a unitary dual pair, existence of discrete series, Harish-Chandra finiteness, rapid decay of cusp forms); the lemma is printed under the twelve of R10ag. Res:P14.S4.O02.L2 (this file) cites it for its "moreover" with four.
- P14_S4_d, res:P14.S4.R10ae.ledger: the sentence that the family laws at a true package are "carried by no unit of the paper" should be corrected: they are res:P6.S6.R42 (root GlobalTheory.MiTop.famAllQ_of_allTrue_alt, of which GlobalTheory.T.true_geometry_family_row_data_alt is a wrapper). The chain of R10ae.L5 is written in res:P14.S4.O10.L3 (this file, steps (1)-(4): P6.S6.R42a (iv), P6.S6.R42, the served condition, P6.S6.R44); R10ae.L5 can follow it.
- P14_S4_b, rem:P14.S4.R10.ledger ("The results O01 to O12 carry their unfolding"): after this closure, O01 (clauses), O03 ((B), (D5)) and O05 ((J2)) carry the unfolding; the class-sum pin, the compatibility conditions, (More), the recursion datum and the Hida ties are printed in O06, O07, O09 at the level of named records with references (R14d, R10aj, P13.S4.R01, P6.S6.R43a), not to their last predicate.
- P6_S7_d, remark res:P6.S7.R22.use: the derivation of the square statements (S1)-(S3) from the published inputs, Theorem K and local matching is "statement-read" there and is the open item recorded in rem:P14.S4.R16.ledger; its natural place is Part VI, Section 7.
- P14_S8, rem:P14.S8.R03.ledger (1): among its eight unassigned statements, GlobalTheory.TwSys.Cheb is A.4.2 (b), GlobalTheory.Published.HeckeLAdicParameterAboveAlt is A.4.8 (c), GlobalTheory.Published.UnlinkedProductIrreducible is a case of A.7.1 (g), GlobalTheory.HeightCounting.HtCard is proved by GlobalTheory.HtCardProof.htCard, and GlobalTheory.Published.GKGlobalisation is the Appendix A request above.
- P16_S13_b, res:B.3, row GeomGal.ht ("ledger; unmapped App. A"): HtCard is proved in the formalization (GlobalTheory.HtCardProof.htCard = GlobalTheory.PhtCompare.phtCmp).

### P14_S4_f (pass 1)

- res:P14.S3.R02c (file P14_S3_a) and hypothesis (e) of res:P14.S3.R03: they assume the class number formula; they can now cite res:P14.S4.W01.L1 (or its statement can be moved before them by the order check).
- res:P14.S4.R09 (earlier in Section 4): its proof restates parts of W01-W13; it can point to these units (editors' item of the evidence file).
- rem:P3.S4.R22c.ledger (file P3_S4_c): its open item is the same step as the one left open in res:P14.S4.O12.ledger; a closure of either closes both.
- res:P7.S6.R15.Ledger and res:P14.S3.R02b.L2: the system of tied symmetric column forms should be defined once (one definition for all three users).
- label_index.tsv: add res:P14.S4.W01.L1 (lemma, P14_S4_f). File g refers to it in words through res:P14.S4.W01 until then.

### P14_S4_g (pass 1)

- label_index.tsv: add res:P14.S4.W01.L1 (lemma, file P14_S4_f); the proof of W20.L1 (a) then can cite it by label (it now names it in words with \cref{res:P14.S4.W01}).
- rem:P8.S5.R26.ledger (file P8_S5_h): its item (1) and res:P14.S4.W20.L1.ledger are the same open step; a closure of either closes both.
- Order check: W19 and W20 refer forward to res:P14.S4.D01b (review item m10); the order of results was kept.

### P14_S4_h (pass 1)

- res:P14.S2.R30ab (c) (file P14_S2_i): state the two axioms used in the proof of L2 (frame axiom: the local components of δ_f, δ'_f on the local units at every v | p_de, p'_de have order exactly 15; an admissible twist is ramified only at primes of prime norm outside the excluded set, which contains p_de, p'_de) — referee item 5 of this file.
- Order check: R03a/R03b come after their user P14.S4.R04, and R03a should precede P14.S2.R31; R03a (c) duplicates P14.S2.R31a (g) (merge recommended). The order of results was kept.
- P14.S2.R30aa/R30ab: the letters a, b denote both the top-weight functions and the scale numbers a = xb, b = e^{L_x}, and c both the word bits and a core; L4 (iii) now says which is meant, but the renaming belongs to those units.

### P14_S7_a (pass 1)

- label_index.tsv: add `res:P6.S10.R08.L1` (lemma "The data constraints at the points of a family", file P6_S10_a), now cited by P14.S7.R02a.
- P14_S7_b, res:P14.S7.R00a: it defines the pointwise clauses used by P14.S7.R01, R01a, R02 and stands after them in the order; editors should move it before P14.S7.R01 (review F1; also requested by the P14_S7_b closure).
- P3_S4_c, rem:P3.S4.R22c.ledger: the same five theorems as res:P14.S7.R06b (now with condition (b) settled by res:P14.S7.R06c.Ledger); the two Ledger remarks should be merged or cross-referenced (keep one), and the hypotheses (F1)-(F3) of res:P3.S4.R22c can cite res:P14.S7.R06b for their derivation from "tied at level zero".
- P14_S4_f, res:P14.S4.W11.ledger (and P14_S3_a, res:P14.S3.R02b): define the record of tied symmetric column forms in ordinary mathematics; it is the prerequisite of every proof left open in rem:P14.S7.R06b.ledger.
- P13_S5_c, rem:P13.S5.R11.L3.ledger: when the passage from the primitivity rows to the row data of the base side is written, state it for an indefinite realisation over a row-side family (the form `IndefiniteRealisation.rowsHold0`), so that Step 2 of res:P14.S7.R06a can cite it and rem:P14.S7.R06a.ledger can be dropped.

### P14_S7_b (pass 1)

- P14_S4_b, res:P14.S4.R06 (R26): "the whole ambient space of mu_0" should read "the whole row space E": Lean `JoinSISel.BaseVectorImageFull D := (V0 mu0).map (iota mu0) = top` with `iota mu : Amb mu ->l EE` (R07c prints the Lean form).
- P14_S2_i, res:P14.S2.R30ba: the components (B3) (division compatibility data of the row-side family), (B6) (three-sided column record) and (B7) (indefinite realisation with its rows) are needed in ordinary mathematics to prove R07d (b) (res:P14.S7.R07d.Ledger).
- P13_S6, res:P13.S6.R06 (c) and res:P13.S6.R07.rem: the second complement (adm11) from the inputs (R34) is now proved as res:P14.S7.R08.L1 and can be cited; (T1), (T2) are supplied by the kernel data of the selection (res:P14.S7.R07a, res:P14.S7.R07a.Ledger) and res:P14.S7.R07d (b).
- P14_S7_a, res:P14.S7.R06b: condition (b) of "tied at level zero" (the stabiliser condition (S) of res:P14.S7.R06c.Ledger) holds at every point P_{x,i} with x > x_F (proved there); this can be said where (S) is used.
- P14_S7_a, res:P14.S7.R01: uses res:P14.S7.R00a, defined later (in P14_S7_b); order check for the editors.

### P14_S8 (pass 1)

- P0_S1 (Introduction), three sentences cite rem:P14.S8.R03.ledger as an open Ledger:
  - line 20: "... among them one on Step 4 of the top-level assembly (rem:P14.S8.R03.ledger)";
  - line 408: "eight statements ... which Part XIV, in a Ledger remark (rem:P14.S8.R03.ledger), reports as neither assigned to a published theorem nor proved in a numbered result of this paper";
  - line 476: "Part XIV reports (rem:P14.S8.R03.ledger) that the assignment to published theorems was made from the formal statements ... and that eight are not assigned at all".

  After this closure, Step 4 of res:P14.S8.R03 has no Ledger, and each of the eight statements is cited or proved:
  - A.4.2 (b): the twist-system Chebotarev statement;
  - A.7.1 (b): finite length;
  - A.11.1 (d): unramified orthogonality;
  - res:P14.S2.R05b (g): the l-adic parameter above l;
  - res:P14.S2.R05b (b): unlinked products;
  - rem:P14.S4.R16.hyps: the (g,K)-globalisation, stated with references, and the Hodge-Tate count, proved;
  - multiplicity one: named with references, proved in the formalization, and used only in a formal proof of A.7.2 (d).

  The assignment of the other statements is printed in rem:P14.S4.R16.hyps and res:B.3. These three sentences should be rewritten to match.
- P16_S13_a:
  - line 3548 ("the eight unassigned statements of rem:P14.S8.R03.ledger");
  - line 3579 ("eight statements entering (H1) and (H2) remain proved in the archive without Appendix A assignment or numbered proof in the paper").

  Both should say that the eight statements are matched with their entries, or with a statement and proof, in rem:P14.S8.R03.ledger.
- P16_S13_b (res:B.3), the rows marked "(ledger; unmapped ...)" or "ledger (prove)" should be updated:
  - `cheb_of_literature`, P.`cheb`, `Layer3.cheb`: A.4.2 (b) (cite);
  - `ht_card_of_literature`, `GeomGal.ht`: proved, `GlobalTheory.HtCardProof.htCard`, stated in rem:P14.S4.R16.hyps;
  - `gk_globalisation_of_literature`, F.`gKGlobalisation`: rem:P14.S4.R16.hyps (statement with references; Appendix A request to A.6.2);
  - `hecke_l_adic_parameter_above_of_literature`, P.`heckeLAdicParameterAbove`, `TLIAlt.chP`: res:P14.S2.R05b (g) (A.4.8 (c) with the law (one) of res:P10.S1.R02 (f));
  - `cuspidal_multiplicity_one_of_literature`: rem:P14.S8.R03.ledger (2) (classical, Appendix A request);
  - `standard_functors_finite_length_of_literature` (both rows): A.7.1 (b) (cite);
  - `unlinked_product_irreducible_of_literature`, P.`unlinkedProductIrreducible`, `TLIAlt.unl`: res:P14.S2.R05b (b), a case of A.7.1 (g);
  - `unramified_orthogonality_of_literature` (both rows), `LitCoh.uo`: A.11.1 (d) (cite).

  The sentence at line 172 ("Eight statements proved in the archive without Appendix A assignment in the exposition are recorded in rem:P14.S8.R03.ledger") should read that they are matched with their entries there.
- P16_S15 (Appendix D) speaks of "eight unassigned statements together with the polarisation-twist comparison in the top-level assembly (res:P14.S8.R03)". Both are resolved: the comparison is the proof of res:P14.S2.R05b (d), and the eight statements are treated in rem:P14.S8.R03.ledger. The sentence should be removed or rewritten.
- P15_S12 (A.12.10) or P15_S7 (A.7.2): the multiplicity one entry of APPENDIX A REQUESTS 1.

### P15_S6 (pass 1)

- P16_S13_a.tex (Appendix D table): rem:A65-ledger is no longer a Ledger remark (now "Where the ingredients of res:A.6.5(b) are proved"); drop it from the ledger list or mark it closed.
- P6_S8_c.tex, res:P6.S8.R04.L5 (optional): the formalization proves compactness of [T_P] from scratch by a packing argument (`GlobalTheory.RegSS.normOnePacking`: multiplication by a norm-one adele preserves Haar measure, Blichfeldt), not by Ono's theorem; a one-sentence remark there could say so.

### P15_S11 (pass 1)

- P16_S13_a.tex (Appendix D table): rem:A.11.4.ledger, rem:A.11.5.ledger and rem:A.11.6.ledger are no longer Ledger remarks; drop them from the ledger list or mark them closed. New lemmas res:A.11.6.L1, res:A.11.6.L2, res:A.11.6.L3, res:A.11.6.L4 may need rows (Lean roots as on their \Lean lines).
- P12_S7.tex: if the Kato Appendix A entry requested in reviews/closure/P12_S7.closure.md is created, the Comparison line of res:A.11.6 could cite it.

### P3_S4_a (pass 2)

- `P7_S1.tex`, `res:P7.S1.R03` (8) (carried forward from Pass 1): points to `res:P7.S7.R13a.L1` for `M_G`, whereas `M_G` is defined in `P7_S7_i.tex` before `res:P7.S7.R13d.L1`.
- `P11_S1.tex` (`L. 389`), `P14_S2_e.tex` (`L. 10, 329`), `P14_S2_i.tex` (`L. 381`), and `P16_S15.tex` (`L. 53`) / Appendix D tables: `res:P3.S4.R01e` (`(X6)`) is now completely unfolded in `P3_S4_a.tex`, and `res:P3.S4.R01e.ledger` is an ordinary completeness remark. Remove `res:P3.S4.R01e.ledger` (and all other resolved Part III rows) from the Ledger tables and update prose stating that `(X6)` is not unfolded here (Part III now has 0 Ledger remarks).

### P3_S4_b (pass 2)

- `P11_S4_b.tex`, `res:P11.S4.R05.D1` (b) (carried forward from Pass 1): cite `res:P3.S4.R09a` (b) for the avoided places `V_D` and the norm-choice comparison maps `c_{w,j}`.
- `P6_S10_a.tex`, `res:P6.S10.R04` (c) (carried forward from Pass 1): its reference to `res:P3.S4.R08a` (A1)(e) remains exact.
- `P14_S2_i.tex` (`L. 386`), `P16_S15.tex` (`L. 54`), and Appendix D tables: `res:P3.S4.R08a` is now completely unfolded in `P3_S4_b.tex`, and `res:P3.S4.R08a.ledger` is an ordinary completeness remark; Part III now has 0 Ledger remarks, so remove `res:P3.S4.R08a.ledger` from Appendix D's Ledger tables and update status prose accordingly.

### P4_S3_b (pass 2)

- `P15_S5.tex`, `res:A.5.7` (b) (carried forward from Pass 1): verify cited theorems vs. the formalized open-level Schwartz--Bruhat form (`PositivityTheory.Rg.Rsw.resCore`, now assembled in `P4_S3_b.tex` up to the deeper sub-inputs of `res:P4.S3.R14.ledger`).
- `P15_S5.tex`, `res:A.5.1` (carried forward from Pass 1): Appendix A requests 1 and 2 above naturally become new parts of this entry.
- `P16_S15.tex` / Appendix D: update the row for `res:P4.S3.R14.ledger` so it reflects that `res:P4.S3.R14.L2`--`L7` are now written and only the lower-level inputs (A)--(C) remain open.

### P6_S2 (pass 2)

- P7_S5_f.tex, proof of `res:P7.S5.R20.L7` (line ~129): it cites "the fourfold product identity theta_B^{(x)4} = kappa_B K_B of res:P6.S2.R08.ledger (I)". (Theta2) for theta_B is now proved in `res:P6.S2.R08.L7`; cite that lemma (and `res:P6.S2.R08.L6` for the base data) instead of the remark.
- P14_S4_c.tex, `res:P14.S4.R14f.L1.ledger` item (1): "Input (I) of res:P6.S2.R08.ledger (stdOK, thMM_spec)" is no longer open; it is `res:P6.S2.R08.L6`, `res:P6.S2.R08.L7`. Only the other inputs listed there (e.g. `Formalism.L2.Th1.H.localStandard`) remain for that file to judge.
- P16_S15.tex (table of Ledger remarks, line ~56): remove the row of `res:P6.S2.R08.ledger` (no longer a Ledger remark).
- P16_S13_a.tex (table of results): add rows for `res:P6.S2.R08.L2` (GlobalTheory.ThetaInter.inter_mem_fixedBy), `res:P6.S2.R08.L3` (GlobalTheory.Mem.Col2.ThetaVec.std_line), `res:P6.S2.R08.L4` (GlobalTheory.Mem.Col2.ThetaVec.fourthRoot), `res:P6.S2.R08.L5` (GlobalTheory.Mem.Col2.ThetaVec.thetaVector), `res:P6.S2.R08.L6` (GlobalTheory.FourthRootStd.stdOK), `res:P6.S2.R08.L7` (GlobalTheory.Mem.Col2.WeilVac.thMM_spec).
- label_index.tsv (editors): add the six new labels `res:P6.S2.R08.L2` to `res:P6.S2.R08.L7` (file P6_S2, lemma) and retitle `res:P6.S2.R08.ledger` "Inputs of the proof of (iii)".
- P7_S2.tex (line ~338) and P7_S5_b.tex (note (1) after res:P7.S5.R05): they rely on `res:P6.S2.R08` (iii), whose proof is now complete; any wording there that calls it open can be dropped.

### P6_S3 (pass 2)

- P16_S15.tex (table of Ledger remarks, lines 57 to 59): the rows for res:P6.S3.R03.ledger, res:P6.S3.R04.ledger, res:P6.S3.R05.ledger should be removed; these labels are now ordinary remarks and nothing is open in P6_S3.
- P15_S5.tex, res:A.5.11: its last sentence says that the non-stable-range tower steps of res:P6.S3.R03 "are proved internally from A.6.1, A.6.2"; it can now cite res:P6.S3.R03.L3. Appendix A requests 1 to 3 above.
- P14_S4_c.tex (lines 91, 185) cites res:P6.S3.R03.ledger for inner-step theta lifts: the citation can be replaced by res:P6.S3.R03 (d) and res:P6.S3.R03.L3.
- P6_S5_a.tex, P6_S6_f.tex: results that cite res:P6.S3.R04.ledger or res:P6.S3.R05.ledger as open inputs (if any) can cite res:P6.S3.R04.L1 to L3 and res:P6.S3.R05.L1 instead.
- P6_S8_b.tex, res:P6.S8.R02.L16 and P8_S6_c.tex, res:P8.S6.R11.L3, res:P8.S6.R11.L16: now cited from P6_S3 (proofs of res:P6.S3.R03.L1 and res:P6.S3.R03.L3, Step 2) for the mathematical argument; the formal declarations behind P6_S3 are different ones (covers of U(a,b)), named there.

### P6_S4_a (pass 2)

- P6_S6_a (res:P6.S6.R08 (b), rem:P6.S6.R08.ledger) or a new definition unit: list all axioms of grid data, of their Weil data and of volume data (Lean `GlobalTheory.ChiGrid.GridData`, `GridData.Weil`, `GlobalTheory.FunObj.Vol`, `Vol.IsRow`), including the construction of the top coefficient system `GlobalTheory.IndefiniteRowSideFullHecke.LevelPlusSubgroup.coefPlus`; res:P6.S4.R02 and res:P6.S9.R06 quantify over these records.
- Editors / a definition unit for real data: the full model laws (`Formalism.IndefR.Links.RealDat.IsModels`, 21 clauses) and theta-pair laws (`RealDat.IsThP`, 7 clauses); used by res:P6.S4.R03, res:P6.S6.R08, res:P6.S9.R06.D1.
- P6_S3 (res:P6.S3.R03 and rem res:P6.S3.R03.ledger): the archimedean inputs (A1)-(A3) of rem:P6.S4.R02.ledger are the up-pair analogues of res:P6.S3.R03 (b)-(d); whoever closes res:P6.S3.R03 should state the lift and zeta laws for models in the up-pair relation (`GlobalTheory.EvenOnto.UpPair`) as well, so that (A1)-(A3) can be cited.
- P6_S6_f (N12 and res:P6.S6.R42a.L2, L3): these are stated for untwisted stages; res:P6.S4.R02.L10 uses them for even stages "with the same proofs" (open level group, trivial character). A one-line remark there that L2, L3 hold for any stage whose level group is open in the product of the lattice stabilisers would make the citation direct.
- Blueprint (editors), unchanged from the first pass: the Lean root `GlobalTheory.SW.level_theta_span` belongs to P6.S4.R03 (res:P6.S4.R03.L5), not to P6.S4.R02a.

### P6_S4_b (pass 2)

- P6_S4_a (rem:P6.S4.R03.ledger (ii)): a defining unit for real data with all laws (chain laws, all model laws, the theta-type shape of the test vector, all clauses of the group law, the (W3) formula); res:P6.S4.R05.ledger is the same gap seen from this file.
- P4_S5 (res:P4.S5.R01): state (a) also for the rho-cyclic span of a lattice vacuum in a module satisfying (i)-(iii) (the form `GlobalTheory.Hk3.howe_on_span` already in its Lean line); res:P6.S4.R05.L9 Step 4 (D) uses it in this form.
- P6_S5_a (realisation hypotheses paragraph and rem:P6S5a.ledgerR05) and P6_S8_d (conditions (S4), (S5) and rem:P6.S8.R09.ledger (3)): the good types and the guard are now stated in full as (G5), (G6) in the Standing conditions of P6_S4_b; those files can cite them instead of recording them as not unfolded.
- audit_FA6_01 item 12 (report, not a section): the reference added to res:P6.S4.R05.L5 should be res:P4.S5.R01 (a) (Lean `Hk3.HoweUnram`), not (b); corrected in the section.

### P6_S5_a (pass 2)

- P6_S4_a (paragraph Real data before res:P6.S4.R03.L1; rem:P6.S4.R03.ledger (ii)) and P6_S4_b (standing conditions (G1)-(G7) before res:P6.S4.R05.L1; res:P6.S4.R05.ledger (iii)): complete the clause lists of the laws of a real datum (`Formalism.IndefR.Links.RealDat` with `IsModels` 21 clauses, `IsChain` 11, `IsThP`, `IsFam` 8, `IsGrp`) and of (G1) (the axioms of the level-and-twist datum `R.toLevCh.Is A.mu0`), the parameter choice, the good types and the guard (`GlobalTheory.LiftRows.Given`, `GlobalTheory.Hk3.Core`). res:P6.S5.R05 to res:P6.S5.R07 quantify over these records; the chain laws and the model laws used by this file are now spelled out in the paragraph "Realisation data" of P6_S5_a and may be cited from there.
- P15_S6 (res:A.6.7), kept from the first pass: if the compact Schur orthogonality entry does not cover the unfolding over a definite unitary group used in res:P6.S5.R05 (i), add a sentence (Lean `GlobalTheory.T.unfolding_schur_orthogonality_definite_coefficients`).

### P6_S5_b (pass 2)

- Part XIV (P14_S4_e res:P14.S4.O00b, P14_S4_g res:P14.S4.D07a, or P14_S2_i res:P14.S2.R30ba): a defining unit for the real datum of the indefinite realisation and its six core conditions; the clause list now printed in rem:P6.S5.R11.ledger can serve as its outline. It would close rem:P6.S5.R11.ledger here and the corresponding ledger of P6_S5_a.
- Part XIV, near res:P14.S4.D06 (the one-map row): a unit proving the Galois output (G1)-(G3), as stated in Step (O2) of the proof of res:P6.S5.R12 (GlobalTheory.ConjRatLiftFive.conjRatLift5); it would close rem:P6.S5.R12.ledger. The same Galois transport of the one-map row is also an open sub-engine of rem:P14.S2.R31e.L1.ledger (4).

### P6_S6_a (pass 2)

- `P6_S4_a.tex` (paragraph "Real data" before res:P6.S4.R03.L1, Ledger rem:P6.S4.R03.ledger (ii)): define the realisation data in full in one unit (family datum, real datum with its level-character datum and the condition "based at μ_0", face, and the core laws IsGrp/IsFam/IsModels/IsChain/IsThP). Then rem:P6.S6.R08.ledger items (1), (2) and rem:P6S5a.ledgerR05 can cite it. The level-character datum's components (characters agreeing with the character frame, twist characters of finite order, tame, trivial at μ_0 and on A_{E+}^×, ramified exactly at Q_μ and its conjugates, P_g = places above the primes of the character frame, Q_μ twist places, residue conditions, self-dual base frames) are summarised in rem:P6.S6.R08.ledger (2).
- `P6_S7_c.tex` (Setting): "Fin(t, X)" should be the whole condition SumOK of res:P6.S6.R10a (d), whose eleven clauses are now labelled (flat), (flatA), (fin), (ex), (vec), (indep), (cls), (gam), (wts), (br), (read). The description of the local unfolding model in the same Setting (row groups, coset families, staircases, cell weights) is the natural place to complete rem:P6.S6.R08.ledger item (3) as a definition.
- `P6_S7_a.tex` ((N3)): "the vertices of the grid (hermitian spaces V_ij of rank rk_ij with lattices)" can cite res:P6.S6.R08.D1 (c); the places datum of (N3) can cite res:P6.S6.R08.D1 (a), including the depth and the modulus.
- `P6_S9_b.tex` (res:P6.S9.R06.D1 (c)): the coset vectors and the Weil datum vocabulary ("the indicator of κ at the places of the places datum, applied to the vacuum vector") can cite res:P6.S6.R08.D1 (d) (W5), (W6); "row conditions" of volume data can cite res:P6.S6.R08.D1 (e).

### P6_S6_b (pass 2)

- P6_S3.tex (`res:P6.S3.R03.ledger`): the archimedean Rallis package recorded there (`GlobalTheory.T.exists_provA_discreteSeries_archimedeanRallis`) is also the open input of `res:P6.S6.R10b.L10` (Step 2), for the parameters of the grid arrows (block rule), together with the no-lower-occurrence clause `GlobalTheory.T.no_thetaLift_discreteSeries_smaller_tower_member`; if that ledger is closed, it should state the package for parameters related by the block rule (`GlobalTheory.PairLift.PairPar`) so that L10 can cite it.
- P6_S6_a.tex (`rem:P6.S6.R08.ledger`, `rem:P6.S6.R10a.ledger`): unchanged request of the first pass: define the objects of `res:P6.S6.R10c.Ledger` (grid-choice classes, expansions, flat integrability and vectors; v_K; matched pairs, big and small kernels; j_X, theta_down, e_0 and the chain relations) so that its items can be written; and, if P6_S6_a defines the grids of a real datum, `res:P6.S6.R10b.Ledger` (i) can cite it.
- P16_S13_a.tex (Appendix B table): add rows for `res:P6.S6.R10b.L10` (`GlobalTheory.PairLift.RuleLift.exists_local`), `.L11` (`GlobalTheory.LowerMembersRule.lowFock`), `.L12` (`GlobalTheory.PairLift.lowAll_of_lowFock`), `.L13` (`GlobalTheory.PairLift.cuspAll_of_lowAll`), `.L14` (`GlobalTheory.PairLift.RuleLift.pairLifts`), `.L15` (`GlobalTheory.T.twisted_thetaLift_cuspidal`).
- P16 (Appendix D, if it lists the derivation of (LC) as open): only the two steps of L10 recorded in `res:P6.S6.R10b.Ledger` (ii) remain open.
- P6_S7_b.tex: it uses (LC); it may now cite `res:P6.S6.R10b.L15` for it.

### P6_S6_c (pass 2)

- P6_S6_d.tex, lines about 1237 and 1317 (proof of res:P6.S6.R32.L11 and the remark after it): they cite "the law (i) of \cref{res:P6.S6.R26.ledger}" for the commutation of the Weil bi-action. That Ledger no longer exists; cite \cref{res:P6.S6.R26.L2}~(b) (commutation) and (c) (joint continuity), (a) (bi-theta preserved). The label res:P6.S6.R26.ledger is removed, so these \cref become undefined until changed.
- P16_S15.tex, table rows at about lines 71-72: `res:P6.S6.R19.ledger` and `res:P6.S6.R26.ledger` no longer exist (both resolved in this pass); remove the two rows (and adjust any totals).
- P6_S6_d.tex, proof of res:P6.S6.R30 (input (1)): the first-pass request said that the remaining open item of R26 was R26.L1; R26.L1 is now proved (from res:P6.S6.R26.L2 to res:P6.S6.R26.L7), so any sentence there calling R26 conditional or ledgered should be removed.
- The first-pass requests to P6_S7_c (local-model flattening laws in (E7), (E4)) and to P15_S5 (explicit existence clause in res:A.5.1 (c)) stand.

### P6_S6_e (pass 2)

- P16_S13_a.tex (appendix table of results): add rows for res:P6.S6.R42.L20 (`GlobalTheory.LevNorm.setting_normaliser`), res:P6.S6.R42.L21 (`GlobalTheory.Fam.CommutingVectorTie`), res:P6.S6.R42.L22 (`GlobalTheory.T.weilOK_of_rank_one_gram'`), res:P6.S6.R42.L23 (`GlobalTheory.T.realEq_of_colOK'`).
- reviews/label_index.tsv: the four new labels res:P6.S6.R42.L20 to L23 (lemma, definition, lemma, lemma) are not in the index yet.
- P6_S6_g.tex, rem:P6.S6.R44.ledger (a): it says the bottom hypotheses and the level hypothesis are "recorded only by their role (res:P6.S6.R42.L1 (h))"; the first-level unfolding it prints agrees with the one now given in res:P6.S6.R42.Ledger, which it may cite; its attribution of (R1)-(R3)-type clauses is unaffected.
- P6_S6_f.tex, res:P6.S6.R43a (C): res:P6.S6.R42.L20 uses that the unitary group datum of the Hida setting is the one attached to the point (Lean hypothesis `X.B.I = instOf D`); (C) says "a rows datum whose field is identified with E" and (C1) fixes the coordinates; if (C) is meant to include this identity it could say so explicitly.

### P6_S6_f (pass 2)

- P16_S15 (Appendix D, generated by paper/tex/appendix_BD.py): it cites rem:P6.S6.R42a.ledger in its table of remaining remarks; this remark is removed (resolved). Rerun the script so that the row disappears (otherwise an undefined reference).
- P6_S5_a, res:P6.S5.R05.L1 (repeated from the first pass, now with a complete source): its input (F) rests on the one-place identity, which is now fully proved here as res:P6.S6.R42a.L11 (with L15 to L18), and on the induction of res:P6.S6.R42a.L12; it can cite them. Its input (B) is proved in the formalization by the doubling route of res:P6.S6.R42a.L13, not by "a direct estimate of the Gaussian integral".
- P6_S3, res:P6.S3.R03.ledger (suggestion only): the argument of L15 to L18 (comparison of matrix coefficients over Fock vectors by analytic continuation along one-parameter subgroups) is the same one the formalization uses in `GlobalTheory.ArchRec.FockCoef.coef_of_side`, which also enters the archimedean theta correspondence there; the lemmas are stated for arbitrary hermitian spaces, frame pairs and Weil data and may be cited.

### P6_S6_g (pass 2)

- P14_S2_g, rem:P14.S2.R23.ledger: its open item ("the same open input recorded in rem:P6.S6.R43e.ledger") is now proved: res:P6.S6.R43e.L15 (model form), transported to the real place as in Step 5 of the proof of res:P6.S6.R43e.L4(d). The H_z x N_r operator-valued integral of L15 composed with the projection onto the pi-isotypic component gives the N-integral used there. Cite it and remove the Ledger remark (check that its hypotheses (Gap) imply (GB), as (GH) does here via `gapBig_of_gapHyp`).
- P16_S15 (table of open items, line with rem:P6.S6.R43e.ledger, "1,936"): remove that row; the remark is no longer a Ledger. rem:P6.S6.R44.ledger stays open.
- P15_S6, res:A.6.8(b): it restates res:P6.S6.R43e as a theorem of the literature; R43e is now proved in the paper without open items (P6_S6_g). A.6.8(b) should cite res:P6.S6.R43e (and res:P6.S6.R43e.L15 for the non-vanishing) instead of the literature.
- P6_S6_e, res:P6.S6.R42.L1 (h), (e) (repeated from the first pass, still needed for R44): define in ordinary mathematics the bottom hypotheses (B1)-(B7) and the level hypothesis, and the column forms and pairings at z t_S used by the bottom relation; then the bottom relation can become a numbered result and the hypotheses of res:P6.S6.R44 complete.

### P6_S7_a (pass 2)

- `P6_S7_b.tex`, `P6_S7_c.tex`, `P6_S7_d.tex`, `P6_S9_a.tex` (all results using definite theta pairs, adelic realisations, exactness or dictionaries of (N5), (N6)): (N6) now defines "exact with scale r_X" WITHOUT the dictionary conditions, as `GlobalTheory.NormExact.IsExact` does; a result that needs both must say "exact dictionary". (N5) now contains all clauses of `GlobalTheory.NormSum.Pair`; the parenthesis "(with definite theta pairs as in res:P6.S7.R02)" used elsewhere is now redundant but correct.
- Whoever audits (N5): the clause `HeckeU.unr` was printed inverted in the 1 Dec patch of `res:P6.S7.R02` ("equal to 1 at every conjugation-inert prime"); it is corrected in (N5)(P4). No other section file contains the inverted wording (checked by grep).
- `P13_S5_b.tex` (remark on `SquareLM.twisted_square_local_matching`, `SquareAgree.twisted_theta_integrals_agree`): the open transport is now recorded in one place, item (3) of `res:P6.S7.R05.ledger`; cite it.

### P6_S7_b (pass 2)

- `P16_S15.tex`, line 85: the table row `\cref{res:P6.S7.R13.Ledger}` (P6_S7_b, 3,623) must go, because that remark no longer exists (all three items resolved); line 86 (`res:P6.S7.R15.Ledger`) stays, its open content is now only (KF) (about 31 declarations plus the 135 of `RowShape.shapeAt_big`).
- `label_index.tsv` (not a section file): remove `res:P6.S7.R13.Ledger`; add `res:P6.S7.R13.L7`, `res:P6.S7.R13.L8`, `res:P6.S7.R15.L1`, `res:P6.S7.R15.L2` (all P6_S7_b, lemma). The index also lacks `res:P6.S6.R08.D1` of `P6_S6_a.tex`; this file now cites `res:P6.S6.R08` instead.
- `P6_S6_a.tex`, `res:P6.S6.R10a` and its Ledger (the flipped local datum and the given local tensor named but not defined): the definitions are now written in (N12) of `P6_S7_b.tex` (paragraphs "Local data at a place", "The given local tensor", "The local square flip"); that file can cite them. The description of lift_t(y) used in the proof of `res:P6.S7.R13.L7` (iterated chain lifts) can also be cited there.
- `P6_S6_c.tex`, `res:P6.S6.R19` Ledger item on the FB flattening equivariance: the FB analogues of `res:P6.S6.R18.L1` used in the proof of `res:P6.S7.R15.L1` are short in the formalization (`GlobalTheory.Unf.FB.UnipAct.flatFB_flagN`, proof read; `GlobalTheory.T.jacobiToBesselFlat_intertwines_weilAction`, `GlobalTheory.T.flatSchwartz_targetUnipotent_conj_besselCharacter`, statements read); this file states and uses them in (E1).

### P6_S7_c (pass 2)

- `P6_S6_a.tex`, `res:P6.S6.R08` and `rem:P6.S6.R08.ledger` item (4): the local grid model (local unfolding terms, flattening at a place,
  tensors along the opposite path, `FunObj.unfTerm`, `flatTensor`, `moved`, `Tflip`, `stair`) is still named only; the open items (E2) and
  (E4) of `res:P6.S7.R18.Ledger` cannot be written before it is defined. The standard and normal data (standard points, the vacua of the
  normal datum and the vector attached to a finite datum) are used in `res:P6.S7.R18.L16` through the properties (N1)-(N4) listed in its
  proof; R08(b) should state them among the axioms of a grid choice.
- `P6_S6_a.tex`, `res:P6.S6.R10a`(d): the levels levTop(mu, Phi, beta, j) and the inverse volumes of conjugated levels are now defined
  explicitly in the setting of `P6_S7_c` (K^top_j(beta) and iv_{w,j}(beta)); R10a could take over these definitions.
- `P6_S6_c.tex`, `res:P6.S6.R26.ledger`: `res:P6.S7.R18.L17` now rests on the first statement of `res:P6.S6.R26.L1`, which is open there;
  closing it closes the last dependency of L17.

### P6_S7_d (pass 2)

- P6_S6_a, res:P6.S6.R08 (b), (c) / res:P6.S6.R10a: define the local unfolding terms (coefficient, flat tensor of the moved flipped local datum, local levels; `GlobalTheory.FunObj.unfTerm`), the place models and vacua of the normal datum (`GlobalTheory.FunObj.Normal`: `vac`, `vec`, the local functions of finite data and the place-model clause of `FinDatum.IsTheta`), and the edge characters of the unfolding data. These are the objects needed to write the product identities of Ledger items (B), (C) of res:P6.S7.R21.Ledger (repeated from the first pass; still needed).
- P6_S6_a, res:P6.S6.R08 (b): the standard datum of a grid choice carries two systems of frames (real frames `fr`, used for the coefficient actions, and complex frames `frC`, used for the Fock compositions); stating this would let this file cite it instead of describing it in its recall paragraph.
- P6_S6_a, res:P6.S6.R10a (pairAt): as in the first pass, state that pairAt is the pairing attached to the tensor product of the standard branching maps (Lean `GlobalTheory.FunObj.brPair`) and that the column map is built from the normalised Fock compositions T^d_j = sigma_j C_d now written in this file (`GlobalTheory.FunObj.GridChoice.colMap`, `GlobalTheory.FunObj.Normal.kkMap`).

### P6_S8_d (pass 2)

- P16_S15.tex (table of remaining Ledger remarks): remove the rows of rem:P6.S8.R09.L2.ledger and rem:P6.S8.R09.ledger; these labels now carry the remarks "Sources in the formalization" and "The Lean statements", which record no gap.
- P16_S13_a.tex / P16_S13_c.tex (Appendix D tables): add rows for res:P6.S8.R09.L5 (first Lean root GlobalTheory.GoodNoFixed.fixedVectorBlocks), res:P6.S8.R09.L6 (GlobalTheory.GLq.Label.squarefree_series), res:P6.S8.R09.L7 (GlobalTheory.GoodProjHypH.hypH_of_goodProj), res:P6.S8.R09.L8 (GlobalTheory.ProjectedLift.liftsExist_rows); the status of res:P6.S8.R09 and res:P6.S8.R09.L2 is no longer "with ledger".
- P14_S2_k.tex (Step 5 of the proof of res:P14.S2.R31d.L2; rem:P14.S2.R31d.L2.ledger if it still cites an open bridge) and P14_S4_d.tex (proof of res:P14.S4.R10ah): they apply res:P6.S8.R09 to the real datum and face of a realisation datum by listing the eight top-level hypotheses. This is correct as it stands; the precise reference is now res:P6.S8.R09 (b) together with Remark rem:P6.S8.R09.standing (3) (weak characterisation gives (C1), (C2), (C3), (H1); good types give (C4); host hypothesis gives (H3); (H2) holds for every real datum). Any sentence there saying that the bridge from the top-level hypotheses is open (rem:P6.S8.R09.ledger (2)) should be removed.
- P14_S4_a.tex, rem:P14.S4.D05.names: "the parameter sets prescribed for (W_j, sigma_0, tau)" are still used by name there; the only property of them used in Part VI is that their first coordinates are the numbers lambda_tau(alpha) (GlobalTheory.ParamMatch.parAt_fst), now recorded in Remark rem:P6.S8.R09.standing (2).
- P6_S8_a.tex, Remark rem:P6.S8.R01.notes (3): no change needed; it may add a pointer to the paragraph "Level conditions on a multiplicity datum" of P6_S8_d.

### P6_S9_a (pass 2)

- P13_S5_c.tex, lines 175, 193, 243, 264, 297, 345 (as of 2 Dec): "the CM-theta inputs (\cref{res:P6.S9.R01})" and "the CM-theta inputs \cref{res:P6.S9.R01}, which hold at every point": `res:P6.S9.R01` does not state or prove the CM-theta inputs (the 22 fields of Lean `GlobalTheory.NormSum.Inp`, proved by `GlobalTheory.NormSum.inp_all`). The parts used in Part VI Section 9 are proved in P6_S9_a (L2, L5-L11) except (I2), (V_in) and (I4deg) in the cases p | N0 and p = 3, d = 1 mod 3 (`res:P6.S9.R01.ledger`). The citation should say this (e.g. "the CM-theta inputs (formalized as `inp_all`; see `res:P6.S9.R01.ledger`)"). Repeated from the first pass; still present.
- P6_S7_a.tex, (N5) (P4)/(P7): the letter varsigma denotes the signs of the characters in (P4) and an embedding Qbar -> C in (P7) (and in (V), (P5)-type statements elsewhere). P6_S9_a writes the signs eta, eta'. Suggest renaming the signs in (N5) (one letter, one meaning).
- P16_S13_a.tex (Appendix D table, rows near lines 1087-1091): rows for the new lemmas `res:P6.S9.R01.L5` to `res:P6.S9.R01.L11` are missing (L5-L7 added by the first pass, L8-L11 by this pass): roots `GlobalTheory.NormSum.RepInv.test_mem`, `GlobalTheory.ProductJets.jets_translate_product`, `GlobalTheory.NormSum.kernel_eq_sum_translates`, `GlobalTheory.T.torsionTranslate_theta_jets_denominator_bound` (case p not dividing N0), `GlobalTheory.NormSum.VacMove.exists_scalar` + `GlobalTheory.VacuumScalar.scalar_mul`, `GlobalTheory.T.unitaryHeckeCharacter_values`, `GlobalTheory.T.vacuum_under_adelic_pair_modulus_one`.
- P16_S15.tex (gap ledger D.1, row for `res:P6.S9.R01.ledger`, line 91): the ledgered content is now (I2), (V_in) and (I4deg) for p | N0 and p = 3, d = 1 mod 3 only; the size column (5,256) should be recomputed for these three subtrees (about 116 + 174 + roughly 400 dominated declarations).

### P6_S9_b (pass 2)

- P6_S6_b: this file now cites `res:P6.S6.R10b.L10`, `.L11`, `.L13`, `.L14` (added there on 2 Dec). They must keep these labels and enter `label_index.tsv`. L3 uses (AR1), (AR2) for parameters in the block relation by pointing to "Steps 2 and 3 of the proof of `res:P6.S6.R10b.L10`"; a numbered statement there, for an arbitrary pair whose parameters are in the block relation of `res:P6.S9.R06.L15`, would let L3 cite a statement instead of proof steps. The block relation itself (Lean ThetaPar, PairPar) is now defined in `res:P6.S9.R06.L15` of this file; P6_S6_b may cite it instead of the Lean names.
- P6_S6_c: (1) `res:P6.S6.R13` (f), (g) require H and W_0 cocompact; the Lean structures `BesL`, `JacL` used for the ascent do not, and the unfolding is used for rapidly decreasing phi without cocompactness (Lean `GlobalTheory.T.thetaLift_unfolding_integrated_over_family`). This file says "in the wide sense" and delegates the variant by a pointer; a remark after `res:P6.S6.R18` and `res:P6.S6.R19` stating the variant would be the right home. (2) The existence of Weil data for admissible characters is an emphasised sentence inside the proof of `res:P6.S6.R15`; this file cites it as "`res:A.5.1` (c), as in the proof of `res:P6.S6.R15`". A numbered statement would be better.
- P6_S4_a (conventions of the section of `res:P6.S4.R02`): (1) the dependence lattice and the congruence levels are defined there for the core pairs only; `res:P6.S9.R06.L21` defines them for the row pairs (i,0) in the same words (Lean `depLat`, `lev` cover both). (2) The convention "dependent = fixed by the Heisenberg translations by the dependence lattice" is shorter than the Lean definition `SepRows.Dep` = `IsLatVac`: fixed by H(2u) for all u in the lattice, and by H(u) for the u with e u = u for a split idempotent e. `res:P6.S9.R06.L21` uses the Lean form ("the two conditions defining the vacua"). Please check which of the two the conventions mean and align the sentence. (3) Referee finding F14 (the index range of (Gap), "1 <= l+1 < m" for "1 <= l < m") is carried over from the first pass; I did not re-check whether it has been repaired.
- P6_S3 (`res:P6.S3.R03.ledger`): the L3 Ledger of this file now consists of that item alone, applied to parameters in the block relation of `res:P6.S9.R06.L15` (first alternative excluded: alpha and gamma empty, second alternative of (B3)). When the archimedean package is written, it should cover this case explicitly.
- P16_S15 (table of Ledger remarks): the four labels of this file are unchanged; the sizes printed there for them are out of date after this pass.

### P6_S9_c (pass 2)

- P6_S6_b.tex, definition of the field condition before res:P6.S6.R10c: it says "the bottom norms of the squares lie in sigma_0(L)"; the formal clause (`NumbersIn.bottom` = `BottomIn`) is: if a bottom triangle for (i,j) exists, some bottom triangle for (i,j) has rational sums (theta integrals of monomials at finite-adelic points in Omega sigma_0(L), Omega' sigma_0(L)). res:P6.S9.R07.L3/L5 state and use this form (paragraph before res:P6.S9.R07.L5); the definition should print it.
- P6_S6_a.tex, res:P6.S6.R08 (H5) / rem:P6.S6.R08.ledger: the model laws of H_E, of the action g_E, of j_X and the chain law of Theta_mu are stated in the proof of res:P6.S9.R07.L4 ((L_E), (L_Gamma), (L_Theta), (L_X)); they could be printed in the definition of a real datum.
- P6_S6_e.tex, res:P6.S6.R42.L18: (d) is used in res:P6.S9.R07.L4 for a real datum satisfying the chain, level and model laws of (H5) (its Lean, `GlobalTheory.ChainLiftEquiv.thDn_shift`, has exactly these hypotheses and the Schur relation); the statement could say that (W1) enters only through these laws.
- P6_S7_d.tex, res:P6.S7.R22.use: the square statements are now supplied by res:P14.S4.R16.L3, res:P14.S4.R16.L4, res:P14.S4.R16.L5 (cited in Step 1 of res:P6.S9.R07); the existence of bottom triangles named there enters through res:P6.S7.R06 (a).
- P13_S5_c.tex, rem:P13.S5.R11.L4.ledger (Q11): at a grid choice with numbers in sigma_0(L), a bottom triangle with a constant is obtained from `exists_bottomTri`, res:P6.S7.R06 (a) and (F2), as in the proof of res:P6.S9.R07.L3, without the first-occurrence non-vanishing.
- A file of Part VI, Section 7 or P13_S5_b.tex (near res:P13.S5.R06): a lemma "grid data with constants (1, C_F, b) exist over every level-character datum satisfying the level conditions" would close the last item of res:P6.S9.R07.ledger.

### P6_S10_a (pass 2)

- P14_S4_f.tex, res:P14.S4.O12.D1 (TF3): state the level-zero ties in the precise form used by res:P6.S10.R09.L3, namely (T1) forms = restrictions to the representatives y_c of chi_0-equivariant functions F(gamma g kappa, sigma(gamma) theta) = chi_0(kappa) F(g, theta) that are ev_1 of Delta_u tensor C in the frame variable; (T2) emb_0(V_0(u)) = forms with coordinate polynomials in sigma_0(Delta_u); (T3) L_0(u) = vectors whose forms at c equal ev_{sigma(B^{-1})} of an element of sigma_0(Delta_{u,w}) for every finite place w and every p_w-local basis B of Lambda_0^#(c), with sigma(B^{-1}) = (sigma_tau(B^{-1}))_tau; (T4) the majorant norm at v equals sum_c |Gamma_{0,c}|^{-1} prod_tau |det o_tau|^{2 lambda_{tau,k-1}} nf_lambda(p_c(oz), p_c(oz)) for frames o with o_tau^* sigma^v_tau(G) o_tau = +-1 (Lean `ValTied` fields `Fi`, `rat`, `lat`; `NormTie`).
- P14_S4_f.tex, res:P14.S4.O12.D1 (II): the hermitian part should list the discriminant tie at T: for every word, step l and class c, an O_E-module isomorphism Lambda_l^#(c)/Lambda_l(c) = O_E/T O_E (Lean field `disc` of `Formalism.L2.Herm.AtT`); res:P6.S10.R09.L1 uses it for (C5).
- P14_S7_b.tex, proof of res:P14.S7.R06c (E6): "(the interface statement of \cref{res:P6.S10.R09})" can now read "\cref{res:P6.S10.R09.L1}" (the lemma is proved).
- P16_S15.tex (line 97): remove the entry for res:P6.S10.R09.Ledger (resolved; the label now sits on the remark "Route of the formalization").
- P16_S13_a.tex (line 1128): the status of res:P6.S10.R09.L1 should change from "PR+L" to "PR"; add rows for res:P6.S10.R09.L2 and res:P6.S10.R09.L3 if the table lists every numbered result.

### P7_S5_c (pass 2)

- `P7_S5_d` (`res:P7.S5.R13.L2`, `res:P7.S5.R13`), `P16_S13_a`, `P16_S15`: `res:P7.S5.R11.LG` is now resolved and removed; references to `res:P7.S5.R11.LG` should be updated to `res:P7.S5.R11.L16` (and `res:P7.S5.R11.D1` for the definition of `(Hyp)`).
- Carried forward from Pass 1: `P7_S5_f` (`res:P7.S5.R20.L1` (5) and `res:P7.S5.R20.L1.ledger` — note `res:P7.S5.R11.L15` cites Steps 2, 5, 7 and fact (R3) of the proof of `res:P7.S5.R20.L5`); `P7_S5_a` (`res:P7.S5.R08.L7`, `L8`).

### P7_S5_d (pass 2)

- `P16_S15.tex` (lines 99–103, open-ledger summary table): please remove the resolved rows `\cref{res:P7.S5.R13.L5.ledger}`, `\cref{res:P7.S5.R13.L7.ledger}`, `\cref{res:P7.S5.R13.L8.ledger}`, and add `\cref{res:P7.S5.R13.L20.ledger}` (`Part~VII`, `\texttt{P7\_S5\_d}`, reachcount `1{,}601` for `GlobalTheory.ThLoc.LocMM.locNormMM`, or `1{,}601` + `136` if `TripleEighth_proof` is counted separately). Keep `\cref{res:P7.S5.R13.L9.ledger}` and `\cref{res:P7.S5.R13.ledger}`.
- `P16_S13_*.tex` / `label_index.tsv` regeneration: new labels `res:P7.S5.R13.L14` through `res:P7.S5.R13.L24` and `res:P7.S5.R13.L20.ledger` were added in `P7_S5_d.tex`.

### P7_S5_e (pass 2)

*(Carried forward and updated from Pass 1.)*

- `P16_S13_a.tex` (table of results and Lean roots, Appendix B): add `res:P7.S5.R19.L12` (`GlobalTheory.T.local_model_bound_place_over_second_embedding`) and the 12 new intermediate lemmas `res:P7.S5.R19.L13` to `res:P7.S5.R19.L24` with their first Lean roots.
- `P7_S7_j.tex`, `res:P7.S7.R41a.D3`: the preamble says "In (A2) to (A11)" while the clauses are labelled (A1) to (A9) (with (A2b), (A2c), (A3b), (A5b)); it should read "In (A2) to (A9)".
- `P6_S2.tex`, `res:P6.S2.R08.ledger` item (2): the injections for the twisted chains are written in `res:P7.S5.R19.L3` (unchanged from Pass 1).
- `P7_S5_f.tex`, `res:P7.S5.R20.L2.ledger`: the shape verification references `P7.S5.R20.L2` directly from `P7.S5.R19`. Note also that `P7.S5.R19.L20` uses only `P7.S5.R20.D1` (`CurveDict`, `(Int)`) to avoid any circular dependency with `P7.S5.R20.L1`.
- `P14_S2_j.tex`, `res:P14.S2.R31b` and `rem:P14.S2.R31b.ledger`: the records of column inputs (`Ok`, `TC.Laws`, pins, `ColT`, `ColPin`) remain used by `P7.S5.R19.D4`, `L2`, `L3`, `L13` and are not unfolded in `P7_S5_e.tex`.

### P7_S5_f (pass 2)

- `P7_S5_e.tex` (lines 401, 455) and `P16_S15.tex` (line 110): update/remove citations to `res:P7.S5.R20.L1.ledger`, which is now resolved and removed; cite `res:P7.S5.R20.L6`, `res:P7.S5.R20.L5`, and `res:P7.S5.R20.L7`--`res:P7.S5.R20.L10` instead.
- `P7_S2` (`res:P7.S2.R10`), `P7_S5_c` (`res:P7.S5.R11.P1`), `P7_S5_e` (`res:P7.S5.R19`), `P6_S2` (`res:P6.S2.R03.rem`): pass-1 coordination notes on shared statements (`(CD)`, `(Int)`, `(CE)`, `(I-d)`/`eq22`) remain unchanged from `reviews/closure_pass1/P7_S5_f.closure.md`.

### P7_S6_b (pass 2)

- `P16_S15.tex` (line 111): update/remove the citation to `res:P7.S6.R12.Ledger`, which is now resolved and removed.
- Carried forward from Pass 1: `P14_S2_j.tex` (`rem:P14.S2.R31b.ledger`) regarding step-0 properties of twisted column chains; `P15` Appendix A regarding `GlobalTheory.Published.InducedSimpleLowestAlcove`.

### P7_S6_c (pass 2)

- `label_index.tsv`: add `res:P7.S6.R15.L9`, `res:P7.S6.R15.L10`, `res:P7.S6.R15.L11`, `res:P7.S6.R15.L12` (placed after `L8` and before `res:P7.S6.R15`).
- `P16_S15` (Appendix D ledger table): `res:P7.S6.R15.Ledger` now has 3 items instead of 5.
- Carried forward from Pass 1: `P7_S6_b.tex` (`res:P7.S6.R12.Ledger` item (5) can cite `res:P7.S6.R15.L8`), `P14_S4_f.tex` (`P7.S6.R15` is now proved modulo the 3 remaining `TC` items in `res:P7.S6.R15.Ledger`), `P5_S2_b.tex` (optional: `res:P5.S2.R28` raising map identification in `L7`).

### P7_S7_b (pass 2)

- `P15` (Appendix A): carried forward from Pass 1 — add the complete reducibility and highest-weight entry above so `res:P7.S7.R38.L17` can cite it by `\cref` instead of textbooks.
- `P16_S15.tex` (Appendix D): remove or update the Ledger table entry for `res:P7.S7.R38.Ledger`; it is no longer an open Ledger remark.

### P7_S7_e (pass 2)

- `P16_S13_a` and `label_index.tsv`: register new labels `res:P7.S7.R40.D1`, `res:P7.S7.R40.D2`, `res:P7.S7.R40.L33`–`res:P7.S7.R40.L38` (placed between `res:P7.S7.R40.L32` and `res:P7.S7.R40` in `P7_S7_e.tex`).
- `P7_S7_g` (`res:P7.S7.R13.L24` and Ledger): `res:P7.S7.R40.D1`, `res:P7.S7.R40.D2`, `res:P7.S7.R40.L33` now provide the exact unfolded statement of `ExtendedClosedForm` (10 conclusions and 20 admissions) referenced in the proof of Local Theorem I; the three deep internal sub-cones remain open in `res:P7.S7.R40.R2`.
- `P7_S7_f` (cross-check): verified Pass-2 request from `P7_S7_f.closure.md` regarding `L4` (`Model.ten_basis`) and `L5` (`DualHeightBasis`); neither Lean declaration includes a lower bound $\pi_I \ge \rho \sum \lambda_{s,m}$, and `L4`/`L5` remain untouched.

### P7_S7_f (pass 2)

- `label_index.tsv`: add new Pass-2 labels `res:P7.S7.R33.L23` to `res:P7.S7.R33.L32` (placed in order: `L23`, `L24` before `L14`; `L25` before `L15`; `L26`–`L29` before `L20`; `L30`–`L32` before `L21`).
- Carried forward from Pass 1 for `P7_S7_e.tex` (noting `P7_S7_e` Pass 2 confirmed `Model.ten_basis` / `L4`, `L5` do not assert the lower bound in their statement, so `L19` (ii) continues to cite the construction in the proof of `res:P7.S7.R40.L4`): `res:P7.S7.R40.R2` item (L2) and `res:P7.S7.R40.R1`.

### P7_S7_g (pass 2)

- `paper/tex/reviews/label_index.tsv`: register the new Pass 2 labels `res:P7.S7.R13.L25`--`res:P7.S7.R13.L31` (as well as `res:P7.S7.R40.D1`, `res:P7.S7.R40.D2`, `res:P7.S7.R40.L33` from `P7_S7_e.tex` Pass 2 referenced here).
- `P7_S7_e.tex` (`res:P7.S7.R40.R2`): item `(L3)` of `res:P7.S7.R13.Ledger` continues to depend on the three open internal sub-cones of `ExtendedClosedForm` (`res:P7.S7.R40.L33`) recorded in `res:P7.S7.R40.R2`.
- Global appendices / summary tables (`P16_S13_*`, `P16_S15.tex`): update ledger inventories for the narrowed status of `res:P7.S7.R13.Ledger`.

### P7_S8 (pass 2)

- `P7_S7_h.tex`, `res:P7.S7.R13a.rem` (c): `(H2)` of `res:P7.S7.R13a` is now fully proved in `res:P7.S8.R08.L7`; `res:P7.S7.R13a.rem` (c) can cite `\cref{res:P7.S8.R08.L7}` directly as discharged.
- `P14_S2_h.tex` and `P14_S7_a.tex`: existing citations to `res:P7.S8.R08` and `res:P7.S8.R08.gc` remain valid and are now backed by `res:P7.S8.R08.D1`.
- `P16_S15.tex` (and any P16 ledger table / index): `P7_S8.tex` now has 0 Ledger remarks (`res:P7.S8.R08.ledger` at `P16_S15.tex:117` is now resolved and converted into an ordinary non-ledger remark `"On the inputs of the gain link"`).
- `label_index.tsv` (P16 index pass): five new labels added in `P7_S8.tex`: `res:P7.S8.R08.D1`, `res:P7.S8.R08.L7`, `res:P7.S8.R08.L8`, `res:P7.S8.R08.L9`, `res:P7.S8.R08.L10`.

### P8_S2_a (pass 2)

- `label_index.tsv` (editors): add `res:P8.S2.R05.L5` (`P8_S2_a`, `lemma`, `Normal position of relevant degenerate pairs`).
- `P8_S6_a.tex`, `rem:P8.S6.R05.ledger` item (6): the normal form of relevant degenerate pairs (`exists_nfFull_of_relevant_of_G_eq_zero` / `S6.normalForm`, including $D_j\ne0$, $X(F)=X_j(F)\oplus I$, $X(F')=X_j(F')\oplus I$, $\gamma_{\mathfrak t}z_{u'}-cz_u\in X(F)+X(F')$, and $c\bar c\,\Tu u=\Tu{u'}$) is now proved in `res:P8.S2.R05.L5` (the first step of `P8_S6_a` item (6) can cite `res:P8.S2.R05.L5` directly).

### P8_S4_b (pass 2)

- `label_index.tsv` (editors): add `res:P8.S4.R16.L8` (P8_S4_b, lemma, Normal form and adjointness in $\mathcal A_P$), `res:P8.S4.R16.L9` (P8_S4_b, lemma, Pointwise bounds, cut-off integrability and (H8)), `res:P8.S4.R16.L10` (P8_S4_b, lemma, Residue entry bounds and partial-fraction estimate for (H10)), `res:P8.S4.R16.L11` (P8_S4_b, lemma, Recursive factorisation of $\mathcal X_{\mathbf Y}$), and remove `res:P8.S4.R16.ledger` (and carry forward Pass 1 request to add `res:P8.S4.R16.L7` and `res:P8.S4.R21.L19`).

### P8_S4_c (pass 2)

- `label_index.tsv` (editors): add `res:P8.S4.R21.L20` through `res:P8.S4.R21.L26` (all `P8_S4_c`, lemma), remove `res:P8.S4.R21.ledger` (and carry forward Pass 1 request to add `res:P8.S4.R21.L19`).

### P8_S4_d (pass 2)

- `label_index.tsv` (editors): add `res:P8.S4.R27.L13`, `res:P8.S4.R27.L14`, `res:P8.S4.R27.L15`, `res:P8.S4.R27.L16`.
- `P8_S4_g.tex`, `rem:P8.S4.R31.ledger` item (L5): the unfolding identity $\beta_{\mathcal D}(F,F')=c_{\mathcal D}\beta_\infty(F,F')$ requested by `P8_S4_g.closure.md` is now stated as `res:P8.S4.R27.L12`(d) (with $c_{\mathcal D}>0$ and $\beta_\infty$ defined in `rem:P8.S4.R27.anconv`); `P8_S4_g.tex` can cite `res:P8.S4.R27.L12`(d) directly.
- `P16_S15.tex`: `rem:P8.S4.R27.ledger` is no longer a Ledger remark (its label is preserved on a status remark; open items live in `rem:P8.S4.R27.L2.ledger`, `rem:P8.S4.R27.L4.ledger`, `rem:P8.S4.R27.L12.ledger`).
- Carried forward from Pass 1: `P8_S4_f.tex` `res:P8.S4.R07.L6` (part (B) cites it); `P8_S4_c.tex` `res:P8.S4.R21.ledger`(1) (`normal_form_actual` shared with `L2` Step 1).

### P8_S4_f (pass 2)

- `label_index.tsv` (editors): add `res:P8.S4.R07.L15`, `res:P8.S4.R07.L16`, `res:P8.S4.R07.L17`, `res:P8.S4.R07.L18`.
- `P8_S5_d.tex` / `P8_S3_a.tex`: `Formalism.SA.P.smoothedSumBound` is now proved in `res:P8.S4.R07.L15` (Step 2), which `P8_S5_d.tex` (`rem:P8.S5.R07.ledger` item (L2)) may cite if helpful.
- Carried forward from Pass 1: `P8_S4_d.tex` `res:P8.S4.R27`(B) cites `res:P8.S4.R07.L6`; `P8_S5_c.tex` `res:P8.S5.R06.L3`.

### P8_S4_g (pass 2)

- Carried forward from Pass 1: P8_S4_d.tex (`res:P8.S4.R27.L12`, unfolding identity in `LemmaBAny`), P8_S5_f.tex (`rem:P8.S5.R14.ledger (L1)`, `res:P8.S5.R14.L6(a)`, `res:P8.S5.R14.L5 Step 1`), P15_S6.tex (Appendix A.6 requests).

### P8_S5_a (pass 2)

- Carried forward from Pass 1: `P14_S4_g.tex`, `res:P14.S4.D01b` clause (4) (`split_row_iso`).

### P8_S5_b (pass 2)

- Carried forward from Pass 1: Appendix A (`P15`), add the two entries above so `res:P8.S5.R24.L8` can cite them by label.

### P8_S5_c (pass 2)

Carried forward from Pass 1:
- `P8_S2_b.tex`, `res:P8.S2.R06.Ledger`: verification of (N1)-(N3) for the Levi-label data of the main line (`Formalism.L2.SG.RowsConc.normExpSatTied_holds`) is relied on by `res:P8.S5.R06.L6` (ii).
- `P8_S2_a.tex` (`res:P8.S2.R01`, (O4)): consider moving the definition of a pair of flags (P1)-(P3) from `res:P8.S5.R06.L12` into (O4).
- `reviews/label_index.tsv` (editors): add the new labels `res:P8.S5.R06.L13` to `res:P8.S5.R06.L17` (all `lemma`, `P8_S5_c`).
- Appendix A (`P15`): add the entries requested above.

### P8_S5_e (pass 2)

Carried forward / updated from Pass 1:
- `P8_S6_b.tex` (generic row): its Ledger shares components with items (2), (4), (5) now proved in `res:P8.S5.R11.L12, res:P8.S5.R11.L13, res:P8.S5.R11.L14` and may cite them.
- `P16_S15.tex` (Appendix D): remove the obsolete row citing `res:P8.S5.R11.Ledger`.
- `reviews/label_index.tsv` (editors): add the new labels `res:P8.S5.R11.L10` to `res:P8.S5.R11.L15` (all `lemma`, `P8_S5_e`).
- Blueprint (`results_part8.jsonl`), for the blueprint editors: move `P8.S5.R14` before `P8.S5.R11`; make `Formalism.L2.SG.RowsPos.RowNGP` the first Lean root of `P8.S5.R11`.

### P8_S5_f (pass 2)

Carried forward / updated from Pass 1:
- `reviews/label_index.tsv` (editors): add the new labels `res:P8.S5.R14.L7` (Pass 1) and `res:P8.S5.R14.L8` to `res:P8.S5.R14.L11` (Pass 2, all `lemma`, `P8_S5_f`), as well as `res:P8.S5.R18.L10` (`P8_S5_g`).
- `P8_S5_g.tex`: update the citation of `rem:P8.S5.R14.ledger` (item (L1)) to cite `res:P8.S5.R14.L9` (since `rem:P8.S5.R14.ledger` has been removed).
- `P16_S15.tex` (Appendix D): remove the obsolete row citing `rem:P8.S5.R14.ledger`.
- `P8_S4_g.tex`, `rem:P8.S4.R31.ledger` (L9) and (L5): may cite `res:P8.S5.R14.L7` and `res:P8.S5.R14.L4` (b) (noting forward reference in file order).
- `P15_S6.tex`, `res:A.6.1` (b): clarify multiplicity one of the lowest $K_\epsilon$-type.
- Blueprint (`results_part8.jsonl`) / File order: place `P8.S5.R14` before `P8.S5.R11` (or revise `P8.S5.R11`'s roots).

### P8_S5_g (pass 2)

- `reviews/label_index.tsv`: add `res:P8.S5.R18.L11`, `res:P8.S5.R18.L12`, `res:P8.S5.R18.L13` (lemmas, `P8_S5_g`), in addition to Pass 1's `res:P8.S5.R18.L10` and `res:P8.S5.R14.L7`.
- Carried forward from Pass 1: `P14_S4_g.tex` / `P8_S5_c.tex` naming alignment ("concretely tied"); `P14.S4.W19` / `P14.S4.W20.L1` file order; `P15_S6.tex` (`res:A.6.1 (b)` multiplicity one).

### P8_S5_h (pass 2)

- `label_index.tsv`: add new labels `res:P8.S5.R26.L3` (`lemma`, *Size conditions at the selected points*) and `res:P8.S5.R26.L4` (`lemma`, *Word ratio bounds from the critical-level comparison*).
- `P14_S4_g.tex` (line 163) and `P16_S15.tex` (line 133): update prose mentioning `\cref{rem:P8.S5.R26.ledger}` as an open Ledger remark — it is now completely resolved (0 open items).

### P8_S6_a (pass 2)

- `label_index.tsv`: register new labels `res:P8.S6.R05.L12`, `res:P8.S6.R05.L13`, `res:P8.S6.R05.L14`, `res:P8.S6.R05.L15`, `res:P8.S6.R05.L16`, `res:P8.S6.R05.L17` (all `lemma`).
- `P16_S15.tex` (line 134): `rem:P8.S6.R05.ledger` now contains 3 remaining open items (previously 6; 3.5 resolved items removed).

### P8_S6_b (pass 2)

- `reviews/label_index.tsv` (editors): add the new labels `res:P8.S6.R06.L3`, `res:P8.S6.R06.L4`, `res:P8.S6.R06.L5`, `res:P8.S6.R06.L6` (all `lemma`, `P8_S6_b`), and remove `rem:P8.S6.R06.ledger` if present.
- `P8_S5_e.tex` (`res:P8.S5.R11.Ledger`): items (4) and (5) in `P8_S5_e` share `ampUnif_holds`, `uniform_restriction_bound`, `ties_coreN` with `res:P8.S6.R06.L5` and `res:P8.S6.R06.L6` (which can be cited from `P8_S5_e` if desired, or vice versa).

### P8_S6_c (pass 2)

- `reviews/label_index.tsv` (editors): add the new labels `res:P8.S6.R11.L16` through `res:P8.S6.R11.L23` (all `lemma`, `P8_S6_c`), and remove `res:P8.S6.R11.ledger`.

### P9_S4_b (pass 2)

- P15 (Appendix A): add the two entries above (carried forward from Pass 1; no new Appendix A requests in Pass 2).

### P9_S6_c (pass 2)

- `P15_S9.tex`, `res:A.9.11`: noted in Pass 1 for auditor completeness (no change needed).
- `P16_S13_a.tex`, `P16_S15.tex`: reference tables citing `res:P9.S6.R09.Rem` and `res:P9.S6.R11.Rem` can now note the refined declaration counts/roles of the shortened remarks after Pass 2.
- None otherwise.

### P9_S6_d (pass 2)

- `reviews/label_index.tsv`: add the new labels `res:P9.S6.R12a.L5`--`res:P9.S6.R12a.L10` (file `P9_S6_d`).
- `P16_S13_a.tex` (Appendix D table): `res:P9.S6.R12a.Rem` is no longer a Ledger remark (now "Inputs of \cref{res:P9.S6.R12a}"), alongside `res:P9.S6.R12.Rem` and `res:P9.S6.R13.Rem`. New lemmas `res:P9.S6.R12a.L5`--`L10` may need rows if the table lists all results.
- `P16_S15.tex`: the Ledger census for Part 9 should count 0 Ledger remarks in `P9_S6_d`.
- `P15_S4.tex`, `P15_S1.tex`, `P15_S6.tex`: see APPENDIX A REQUESTS (b), (c), (e), (f).

### P9_S7_a (pass 2)

- `reviews/label_index.tsv`: add the new labels `res:P9.S7.R06.L9` and `res:P9.S7.R06.L10` (file `P9_S7_a`).
- `P16_S13_a.tex`: `res:P9.S7.R06.rem` is no longer a Ledger remark (now "Inputs of \cref{res:P9.S7.R06}").
- `P16_S15.tex`: the Ledger census for Part 9 should count 0 Ledger remarks in `P9_S7_a`.
- `P15_S9.tex` (`res:A.9.7`): see APPENDIX A REQUESTS above.

### P9_S7_c (pass 2)

- `P16_S13_a.tex`: add rows for `res:P9.S7.R13.L13` through `res:P9.S7.R13.L21`, and update `res:P9.S7.R13.L2`, `L7`, `L8`, `L9` to reflect no remaining Ledger remarks.
- `P16_S15.tex`: the Ledger census for Part 9 now has `0` `[Ledger]` remarks in `P9_S7_c.tex` (down from 4 after Pass 1; the former labels `rem:P9.S7.R13.L2/L7/L8/L9.ledger` are now `Inputs of ...` remarks).
- `P15_S9.tex`: the three Pass 1 Appendix A entries listed above.

### P9_S7_d (pass 2)

- P16_S13_a (Appendix D), row for `res:P9.S7.R15.L6` (line about 1972): the remark is no longer a Ledger; its contents are now proved in `res:P9.S7.R15.L7`--`L9`. The status column should no longer mark an open Ledger. Also add rows for `res:P9.S7.R15.L7`--`L9` if Appendix D indexes Pass 2 lemmas.
- P16_S15 / reviews/ledger_index.md: remove `res:P9.S7.R15.L6` from the open Ledger list.

### P9_S8_d (pass 2)

- `P16_S13_a` (Appendix D), rows around line 2017: update `res:P9.S8.R06c.R1` (now narrowed to 3 groups of foundational $>1{,}500$-declaration packages and deep chain links) and add rows for `res:P9.S8.R06c.L9`--`L17` if Appendix D indexes Pass 2 lemmas.
- `P16_S15` (line 149) / `reviews/ledger_index.md`: update `res:P9.S8.R06c.R1` summary and cone description to match the narrowed 3-group Ledger.

### P11_S2_a (pass 2)

- `P11_S4_b`/`P11_S4_c` (unit `P11.S4.R04`, carried forward from Pass 1): the roots `GlobalTheory.JumpStatement.holds_all_alt` and `GlobalTheory.HTW.RecS.fam_jointBCD_closed_alt` listed on the `\Lean` line of `res:P11.S2.R01` belong to that unit (review F4); editors of the blueprint/Lean lines may move them.
- `P16_S15.tex`: remove the resolved Ledger entries for `rem:P11.S2.R01.ledger`, `rem:P11.S2.R01a.ledger`, and `rem:P11.S2.R01b.ledger` (now resolved by `res:P11.S2.R01.L1`--`L10`, `res:P11.S2.R01a.L1`--`L4`, and `res:P11.S2.R01b.L1`--`L4`), and add rows to the label index / cross-reference tables if generated from source.

### P11_S2_b (pass 2)

- `P16_S13_a.tex` (carried forward from Pass 1 and updated): the row for `res:P11.S2.R07.LedgerArc` is now the ordinary remark "Where the window and word conditions are used", with `L13` (`Formalism.ExponentWindows.levels_mod_const_iff_of_no_down` and siblings, `E.word_constants_holds`) and `L14` (`Formalism.ExponentWindows.E.Full.constLift_of_word`); moreover, the entries previously pointing to `res:P11.S2.R07.LedgerReal` and `res:P11.S2.R07.LedgerInputs` are now resolved by `res:P11.S2.R07.L15`--`L19` and by `P11_S2_a` (`res:P11.S2.R01.L1`--`L10`, `res:P11.S2.R01b.L1`--`L4`).
- `P16_S15.tex`: remove the resolved Ledger entries for `res:P11.S2.R07.LedgerReal` and `res:P11.S2.R07.LedgerInputs`, and add `res:P11.S2.R07.L15`--`L19` to cross-reference / label tables if generated from source.

### P11_S2_d (pass 2)

- Carried forward from Pass 1: P14_S2_a (`res:P14.S2.R05f` and `rem:P14.S2.R05f.ledger`) can cite `res:P11.S2.R17.L1` for (BK3), (BK4), (BK5) and drop its Ledger remark.

### P11_S4_a (pass 2)

(Carried forward from Pass 1:)
- `P14_S2_h.tex` (`rem:P14.S2.R28.ledger`, item (1)): part (B) of `res:P11.S4.R10` cites `res:P14.S2.R28.L1`, `res:P14.S2.R28.L2` and `res:P14.S2.R28` for the real, series and Galois sides; the full unfolding of these records (25 fields each), still described only by components there, is what a reader of (B) needs before the remaining two Ledger items of `P11_S4_a` can be written.
- `P14_S2_h.tex` (proof of `res:P14.S2.R28`): it describes the twisting theorem "in the form in which it is used here (Ledger (7))"; the form is now printed as `res:P11.S4.R10`~(B) and can be cited directly.

### P11_S4_b (pass 2)

- `P11_S2` (blueprint/editors, updated from Pass 1): `res:P11.S4.R04.L7`--`L10` and `res:P11.S4.R04.L4` now decompose Local Theorems B and C on the page; only the inner Wach-arc admissibility (`admissible_ranks_of_CMDatum`), alternating arc lifting (`arc_proposition_alternative`), and inner Wach-lattice analytic Steps I--III (`local_lemmas_of_literature`, `frobenius_lift_lemmas_of_admitted`, `lemmaGs_rec`, `dual_lemma_of_admitted`, `lemmaDN0_L`, `steps6_of`, `rhoLift_of_Adm`) remain for any deeper Pass 3 / Part XI section 2 reconstruction.
- `P11_S5_b.tex`, `P11_S5_e.tex`: their citations of `rem:P11.S4.R04.ledger (3)` (hub theorem) and `(4)` (split components) remain valid without change.

### P11_S5_a (pass 2)

- `P16_S15.tex` (Appendix D gap ledger, line 164): remove the entry for `res:P11.S5.R02.Ledger` (now resolved).

### P11_S5_b (pass 2)

- `P16_S15.tex` (Appendix D, line 165): references `rem:P11S5R04-ledger`, which is now resolved and removed from `P11_S5_b.tex`. Update `P16_S15.tex` accordingly.
- `P11_S4_b.tex` (`rem:P11.S4.R04.ledger`~(3)--(4)): `res:P11.S5.R04.L3` still relies on items (3) and (4) of `rem:P11.S4.R04.ledger` for the hub theorem and split `(G2)`/`(G5)` (`conclusion_split_alt` consumes them); once `P11_S4_b.tex` resolves those two items, `res:P11.S5.R04.L3` can cite the resulting lemmas directly instead of `rem:P11.S4.R04.ledger`~(3)--(4).

### P11_S5_c (pass 2)

- `P14_S4_b.tex` (`rem:P14.S4.R12a.ledger`, line 541): still mentions `res:P11.S5.R07.ledger`, which has now been resolved via `res:P14.S4.R12a.L3` and removed from `P11_S5_c.tex`. Update `P14_S4_b.tex` line 541 accordingly if another pass touches it.
- `P16_S15.tex` (Appendix D, lines 166--167): references `res:P11.S5.R07.ledger` and `res:P11.S5.R07b.ledger`, both of which are now resolved and removed from `P11_S5_c.tex`. Update `P16_S15.tex` accordingly.

### P11_S5_d (pass 2)

- P14_S2_b (rem:P14.S2.R05i.ledger): the sentence "(whose conclusions (a) to (d) rest in Part XI on the steps recorded in res:P11.S5.R10b.Ledger)" can now read: conclusions (a)-(d) of res:P11.S5.R10b are proved in res:P11.S5.R10b.L1-L5 up to the sub-links listed in res:P11.S5.R10b.Ledger (a)-(e). Also: res:P14.S2.R05i.L2 is now cited by the proof of res:P11.S5.R10b (Step 5); its proof must not come to use res:P11.S5.R10b.
- P11_S3 (res:P11.S3.R03): the clash nu(ell) / page exponent nu (pass-1 request) stands.

### P12_S8_b (pass 2)

- `paper/tex/reviews/label_index.tsv`:
  - Remove `res:P12.S8.R18.R1` (Ledger deleted).
  - Add new labels `res:P12.S8.R18.L13`, `res:P12.S8.R18.L14`, `res:P12.S8.R18.L15`, `res:P12.S8.R18.L16`, `res:P12.S8.R18.L17`, `res:P12.S8.R18.L18` under `P12_S8_b` (`lemma`).
- `paper/tex/sections/P15_S12.tex` (`res:A.12.8`): update any provisional attribution note saying `res:P12.S8.R18.R1` had open items; `res:P12.S8.R18` now has `0` open Ledger items.
- `paper/tex/sections/P16_S13_a.tex` and `paper/tex/sections/P16_S15.tex`: remove/update any Ledger-index rows referencing `res:P12.S8.R18.R1` (and index `L13`--`L18` if appropriate).

### P12_S8_h (pass 2)

- `paper/tex/reviews/label_index.tsv`:
  - Add new labels `res:P12.S8.R40.L21`, `res:P12.S8.R40.L22`, `res:P12.S8.R40.L23` under `P12_S8_h` (`lemma`). (Also ensure Pass 1 labels `res:P12.S8.R40.L11`--`L20` remain indexed.)
- `paper/tex/sections/P16_S13_a.tex` and `paper/tex/sections/P16_S15.tex`:
  - Update rows for `res:P12.S8.R40.R2` to reflect that Fact~(i) of `L10` is closed in `L21` and only the ~1,210 `GlobalTheory.T` leaf sub-cones inside `L22`--`L23` remain open; add rows for `L21`--`L23`.

### P13_S2_a (pass 2)

- `label_index.tsv`: add `res:P13.S2.R10.L8`, `res:P13.S2.R10.L9`, `res:P13.S2.R10.L10`, `res:P13.S2.R10.L11`, `res:P13.S2.R10.L12` (lemmas in `P13_S2_a`).
- Definition unit for the column datum (as in Pass 1): still needed for items (a)-(d) of `rem:P13.S2.R10.ledger` (and `res:P13.S2.R03`, `res:P13.S2.R07`).

### P13_S2_b (pass 2)

- `label_index.tsv`: add new labels `res:P13.S2.R03.L2` (lemma), `res:P13.S2.R03.L3` (lemma), `res:P13.S2.R07.D1` (definition).
- Keep carrying forward Pass 1's requests for `P13_S2_c` (`res:P13.S2.R13`, referring to `res:P13.S2.R03.rem` (2)), `P14_S2_i` (`res:P14.S2.R30ba`, defining the bundle records and column evaluation wiring needed for the narrowed bundle Ledgers), `P5_S2_b` (`res:P5.S2.R18`), and `P13_S2_a` (`rem:P13.S2.R10.ledger`).

### P13_S3_a (pass 2)

- `label_index.tsv`: add `res:P13.S3.R06.D1` (definition), `res:P13.S3.R06.L1`--`L3` (lemmas), `res:P13.S3.R06.C1` (corollary), and `res:P13.S2.R03.L2` (referenced from `res:P13.S3.R06.D1`); update the title of `res:P13.S3.R06.ledger` (no longer a Ledger).
- `P14_S7_b.tex` (`res:P14.S7.R07d.Ledger`) and `P16_S15.tex` (Ledger table): `res:P13.S3.R06` together with `res:P13.S3.R06.D1`, `L1`--`L3`, `C1` now completely proves the concrete lifted-form inputs (`gram_valuation_le_extended`, `lift_index_bound_extended`, `twisted_place_eta_sum_le_extended` feeding `DivInputsDef3.toDivInputs0R`), so `res:P13.S3.R06.ledger` is resolved.

### P13_S3_b (pass 2)

- `P14_S4_c.tex`, `res:P14.S4.R14e.L2` (ii) and its Ledger: both `rem:P13.S3.R09.ledger` and `rem:P13.S3.R10.ledgerB` are now closed by `res:P13.S3.R09.L4` and `res:P13.S3.R10.L13`; any remaining dependence on them in `P14_S4_c.tex` is closed.
- `P16_S13_a.tex` (appendix table of results): add rows for `res:P13.S3.R09.L4` and `res:P13.S3.R10.L13` (in addition to Pass 1's `res:P13.S3.R10.L8` to `L12`).
- `P16_S15.tex` (Appendix D Ledger list): both `rem:P13.S3.R09.ledger` and `rem:P13.S3.R10.ledgerB` are now closed (`0` Ledger remarks remain in `P13_S3_b.tex`).

### P13_S4_b (pass 2)

- `P13_S4_j` (`res:P13.S4.R43`): R23 (file b) cites `res:P13.S4.R43(a)` for HT, which is printed later in the section (unchanged from Pass 1).
- `P13_S4_d` (`res:P13.S4.R39.D1`, `res:P13.S4.R39.L14`): Pass 2 now cites `res:P13.S4.R39.L14` (`nuW_le_crude`) inside `res:P13.S4.R23.L20(a)` in addition to `R39.D1(d)` (forward references to file d). Note that in `P13_S4_d.tex`, `R39.L14` assumes `intChart_exists` (whose proof remains open in `R39.R1`), matching `L6.ledger`.
- `P9_S8_c` (`res:P9.S8.R06c.L8`): Pass 2 cites `res:P9.S8.R06c.L8` (power-germ depth bound) inside `res:P13.S4.R23.L27`.
- `P13_S4_a` (`res:P13.S4.R15`): dictionary maintained as in Pass 1.
- `P13_S4_c`, `P13_S4_e`: `(O8)` now unfolds `Top`, `Core`, `LawsP`, `LawsCore`, `recB`, `recPJ` and defines `GamAt`; downstream files referencing `res:P13.S4.R23` for the top datum inherit this fuller description.

### P13_S4_c (pass 2)

- `P16_S13_a.tex` (appendix table of results): add rows for the new lemmas `res:P13.S4.R02.L7` to `res:P13.S4.R02.L12` (Lean roots as on their `\Lean` lines).
- `P13_S4_a.tex`, `res:P13.S4.R15.Rem`: the remark cites "the lemmas preceding `\cref{res:P13.S4.R02}`" for the $j=m$ index bound; once `res:P13.S4.R02.L6` is in `label_index.tsv`, that reference can point directly to `res:P13.S4.R02.L6`. (The requests from `P13_S4_a.closure.md` to update `L6` Step 1 and the prose regarding hypothesis (C) of `R15` have been applied here.)

### P13_S4_d (pass 2)

- Carried forward from Pass 1:
  - `P3_S4_b` (`res:P3.S4.R08a`) or the run-data section: add printed definitions of `Formalism.MainNotions.DIV.Cons.{kaWt, lWt, fWt}` and point `res:P13.S4.R39.D2` to them.
  - `P9_S8_d` (`res:P9.S8.R06c.D1`): natural home if the deep scheme/cube-frame transport inputs of `res:P13.S4.R39.R1` are later closed alongside integral charts.
- `P16_S13_a.tex` (appendix table of results): add rows for `res:P13.S4.R39.D5` and `res:P13.S4.R39.L15` to `res:P13.S4.R39.L21`, and update `res:P13.S4.R39.R2` status to non-Ledger remark.
- `P16_S15.tex` (Appendix D Ledger list): remove `res:P13.S4.R39.R2` (now closed); update summaries for `res:P13.S4.R39.R1` and `res:P13.S4.R39.R3`.

### P13_S4_e (pass 2)

Carried forward from Pass 1:
- `P13_S4_c` (`res:P13.S4.R02`): list the seventeen record-tie identities explicitly; cross-reference `res:P13.S4.R04` for the base theta lattice.
- `P13_S4_d` (`res:P13.S4.R39.D2` (d)): `0 <= T` clause of `LeafPage`.
- `P13_S4_j` (`res:P13.S4.R43`): note that (a)–(c) are (HT_p), (Av_p), (Up_p) of `res:P13.S4.R39.D4`.
- `P13_S4_b` (`res:P13.S4.R23`, (H1)): coefficient field algebraically closed in function fields derived in `res:P13.S4.R03` (I1) via `res:P13.S4.R03.L5`.

New in Pass 2:
- `P13_S4_i` (`res:P13.S4.R10a.L9`): `res:P13.S4.R03.L5` in this file now proves both `CompRat.fnAlgClosed_of_curveOver` and `CompRat.fnAlgClosed_of_curveOver_lcm`, so `res:P13.S4.R10a.L9` can cite `res:P13.S4.R03.L5` directly.

### P13_S4_g (pass 2)

Carried forward from Pass 1:
- `P13_S4_f` (`res:P13.S4.R29` and conventions): the symbol $h_0 = \lfloor \mathsf h\rfloor$ clashes with the Hodge exponent $h_0$ of C.3 (b) / C.4 level 7; kept here for consistency with `P13_S4_f`.
- `P10_S9` (`res:P10.S9.R01`, Theorem G): whether hypothesis (H4) follows from Theorem G (which carries the guard $a = 1$ or $p > 16a^2$) remains unchecked.

### P13_S4_i (pass 2)

Carried forward from Pass 1 (with `P13_S4_e` note resolved):
- `P15_S5` (`res:A.5.1`): add the change-of-splitting-characters statement of Appendix A request 1.
- `P15_S4` (`res:A.4.5`): add the Weber-function form of request 2.
- Chief editor (order of Parts): `res:P13.S4.R10a` and `res:P13.S4.R01` use components defined in Part XIV (`res:P14.S2.R30ba`, `res:P14.S4.O00b`, `res:P14.S4.D05`, `res:P14.S4.D06`) and `res:P14.S3.R01`.
- `P13_S4_e` (`res:P13.S4.R03.L5`): now cross-referenced from `res:P13.S4.R10a.L9`, resolving the `fnAlgClosed_of_curveOver_lcm` step.

### P13_S4_j (pass 2)

Carried forward from Pass 1:
- Blueprint / global order (not a section file): `res:P13.S4.R03` lists among its Lean roots `GlobalTheory.ChF.unramified_companion_chart_characters` and `GlobalTheory.ChF.colength_bound_split_place_chart`, which are the provers of `res:P13.S4.R43`. In the assembled paper R43 should therefore precede R03, or R03 should cite R43 forward explicitly.
- Blueprint deps: `res:P13.S4.R43` should list `res:A.9.7` among its deps (used in L11).
- Assembly: `res:P13.S4.R43.L11` has origin R (a reduction written for the exposition). The referee (F8) suggests listing it in Appendix B.2. Its label and position are kept here.

### P13_S5_a (pass 2)

- `P6_S7_a` (notation (N3) before `res:P6.S7.R01`, and field-data statement): print the clauses of level characters and grid data used in (V3), (V4) of `res:P13.S5.R05` (v) (`Lc.Is`: `Q_pl`, `Q_ram`, `Model.isValChar_nu`, `levelPlace_ne_basePlace`), and state the grid-form field-data lemma (`GlobalTheory.SqTop.fieldDat`, thresholds 0) so `rem:P13.S5.R05.ledger` can be closed.
- `P15_S4` (Appendix A): add the Hecke weight-two Eisenstein entry requested above, and consider adding the different-conductor property of the standard additive character (`GlobalTheory.HeckeEps.psiAt_conductor`) to `res:A.4.6`.
- `P16_S13_a` (Appendix tables): add rows for `res:P13.S5.R05.D6`, `L15`–`L21` and note the closed proofs of `L8`, `L11`, `L12`.

### P13_S5_b (pass 2)

- `P6_S6_a.tex`, `res:P6.S6.R08` (b) / `rem:P6.S6.R08.ledger` (carried forward from Pass 1): `"the Weil datum lies over \mathcal R"` (Lean `ChiGrid.GridData.Weil.Over`) is defined in words before `res:P13.S5.R06.L1`; the definition belongs in `P6.S6.R08` (b).
- `P6_S9_c.tex`, `rem:P6.S9.R07.ledger` item 4 (carried forward from Pass 1): components shared with `RowEx.exists_extension_field_of_join` (`(C2)`, `(C3)`, `(C5)`--`(C11)`, `(C13)`) appear in `res:P13.S5.R06` and `res:P13.S5.R06.L1`, `L2`, `L4` (`(C3)(v)` now completely closed; open parts are `rem:P13.S5.R06.ledger` items `(1)`--`(3)`). Item 2 of that Ledger (`(LB)`) is Step 1 of `res:P13.S5.R11.L6`.
- `P6_S6_b.tex`, `res:P6.S6.R10c` (d) (carried forward from Pass 1): state it for every base choice, as needed by `res:P13.S5.R06.L2` and `res:P13.S5.R11.L6`.
- `P13_S5_c.tex`, `rem:P13.S5.R11.L4.ledger`: note that `GlobalTheory.ToricSumValue.toricSum_eq` (listed in `rem:P13.S5.R11.L4.ledger`) is now proved in full as `res:P13.S5.R06.L4` (in `P13_S5_b.tex`).

### P13_S5_c (pass 2)

- Carried forward from Pass 1: `P6_S7_a.tex`, `res:P6.S7.R01.rem`: it says that (H2) (strip bounds) is proved in the formalization; it could cite the Appendix A entry requested above, so that `P13.S5.R11.L4` and `P6.S7.R01` use the same reference.
- Carried forward from Pass 1: `P6_S9_c.tex` (Ledger of `P6.S9.R07`): the linear bound (LB) of `res:P6.S9.R07.L2` (`GlobalTheory.RowEx.twisted_linear_bound`) is argued in Step~1 of `res:P13.S5.R11.L6` (via the argument of `res:P6.S6.R10c`~(d) for base choices); better to move that argument into `P6.S9.R07.L2` or `P6.S6.R10c`~(d) ("for every base choice").
- Carried forward from Pass 1 (updated): `P13_S5_b.tex`, `rem:P13.S5.R06.ledger`~(iii): the predicates `IsTor`, `IsDenom`, `IsTorVal`, `IsSqOf` are now unfolded explicitly in Convention (V4) of `P13_S5_c.tex`; `P13_S5_b.tex` may cross-reference `P13_S5_c.tex` (or share the definitions).
- Carried forward from Pass 1: Editors (order of the paper): `res:P14.S4.R14b` (points and point conditions) and `res:P14.S2.R05c` (Galois equivariance of ratios of toric sums) are cited before they appear (`rem:P13.S5.R11.order`; no circularity); move them, or the definition of the point conditions, before `P13.S5.R11`.

### P14_S2_a (pass 2)

- `P9_S6_a` / `P9_S8_*` (Part IX; carried forward from Pass 1): the notions frame point, integral frame, Hecke kernel and relation, section of weight $(\alpha,\mathsf h)$ are defined in `P14_S2_a` (paragraphs "Moduli data" to "Sections") over `res:P9.S6.R01.D1` (alongside `res:P9.S8.R06a.D2`); Part IX uses "integral framed points" and "sections" by name where not locally repeated and may cite these paragraphs if desired.
- `P14_S2_h` (`res:P14.S2.R28.L1`, `res:P14.S2.R28.L2`): "the frame of its core is pinned at $(j,\sigma_0)$" and "the Hecke operators are read off at $(j,\sigma_0)$ with weight $\kappa_j$" are now defined in `P14_S2_a` (paragraph "Pinned frames and reading of Hecke operators" preceding `res:P14.S2.R05a.L4`), and the Hecke point laws are now the numbered lemma `res:P14.S2.R05a.L5` (step (ii) of `res:P14.S2.R05a.L3` is retained so `P14_S2_h`'s existing citation remains valid).
- Appendix B / D (`P16_S13_a.tex`, `P16_S15.tex`): `rem:P14.S2.R05a.ledger` is resolved and is no longer a Ledger remark (remove its open-ledger row at `P16_S15.tex:209` and drop `+L` at `P16_S13_a.tex:2988`); add concordance rows for the two new lemmas `res:P14.S2.R05a.L5` (`GlobalTheory.ThetaTransport.heckePointLaws`) and `res:P14.S2.R05a.L6` (`GlobalTheory.T.periodic_theta_norm_mean_factor_le`).

### P14_S2_b (pass 2)

- `P14_S2_d` (`res:P14.S2.R06.D1` (c); carried forward from Pass 1): name explicitly the "base-change record" whose classes appear in (G2), with its local parameters at split places, Satake multisets and sphericity at non-split places, weights and infinitesimal characters; `P14_S2_b` refers to it.
- `P11_S5_d` (`res:P11.S5.R10b.Scope` (ii) and `res:P11.S5.R10b.Ledger` Step 5): `Scope` (ii) currently remarks that linked inputs at points are not established in `rem:P14.S2.R05i.ledger`, and `Ledger` Step 5 lists `UpperTheory.GalS.Parts.main_alt_alt` (42) as not proved in another part of the paper; linked inputs are now proved in `res:P14.S2.R05i.L1` (1), and `UpperTheory.GalS.Parts.main_alt_alt` is now proved as `res:P14.S2.R05i.L2`.
- `P14_S4_d` (`res:P14.S4.R10ag.L2.ledger`) and `P14_S2_f` (`res:P14.S2.R09.ledger` item (a)): the dual-stability of the good idempotent (`idemTie`, `goodStable_of_coeff`), the isotypic rank statement from equal multiplicities (`cuspDecomp`, `isotRank_of_multEq`), and the rational-label/isotypic-sum/surjectivity/metric steps (`hasLab_exists`, `span_jW_wp`, `isot_iSupIndep`, `finrank_liftLabel_eq_finrank_face3`, `LabCount.L0.cnt`, `finiteTypes_of_full_heckeAlgebra_eigensystems`, `span_all`, `thetaMap_surjective`, `inner_theta_eq_lam`) are now written out in the proof of `res:P14.S2.R05i.L1` (4).
- (Resolved since Pass 1: `P14_S2_i` `res:P14.S2.R30ab` (c) now prints (CF1)–(CF5) directly, and `P11_S5_e` `res:P11.S5.R11.D1` now unfolds (GP3)–(GP5), (GP12) and (T4); both are now cited in `P14_S2_b.tex`.)

### P14_S2_c (pass 2)

- P14_S2_i and P14_S2_j (`res:P14.S2.R30aa`, `R30ab`, `R30b`, `R30c`, `R31a`, `R31b`): these definitions are used by every statement of `P14_S2_c` and must come before it in the assembled order (Pass 1 cross-file order request).
- P14_S2_i (`rem:P14.S2.R30ab.ledger`, item (iii)): the column-condition predicates (two level conditions, seen data, $\tau$, $D_\Gamma$, the Minkowski condition, and commensurability of $\Mram u$ with $N^\lambda_v(u)$) are now proved in `res:P14.S2.R26.L4`, `L12`, `L13`, and "the gauge family is a gauge" is defined and proved in `res:P14.S2.R26.L3`, `L8`–`L11`; that ledger can cite them.
- P14_S2_j (`rem:P14.S2.R31b.ledger`): entire placements, place-matrix families, kernel-entirety hypotheses, service by $E$, symmetric compatibility and Iwasawa positivity are defined in the proof of `res:P14.S2.R26.L2`; pre-extensions are defined and constructed in `res:P14.S2.R03.L5`; basic CM theta inputs over $\cO_\Kd$ in `res:P14.S2.R03.L6`; pins and jet conditions of a column input, half selections and laws at level zero in `res:P14.S2.R03.L1`; that ledger can cite them.
- P14_S2_h and P14_S2_l: `exists_ambIn_ok` (`res:P14.S2.R03.L6`), `ev_preX_frame` (`res:P14.S2.R03.L5`) and `StepZero.law0` (proof of `res:P14.S2.R03.L1`) are now proved on the page in `P14_S2_c.tex` and can be cited where needed; `Formalism.L2.Col.twIdx_ok_closed` (287 declarations) remains shared between `rem:P14.S2.R03.L1.ledger` (a) and the re-twisting stage.
- P14_S4_h (`res:P14.S4.R03b.L4`): the window lower bound `GlobalTheory.EX.WinLow.window_lower` is now proved earlier in file order in `res:P14.S2.R03.L5` (Step 1).
- P4_S3_a (`res:P4.S3.R11d` (a)): Step 3 of `res:P14.S2.R03.L5` shows how the `res:A.4.1,res:A.4.3` premises of `res:P4.S3.R11d` (a) are eliminated unconditionally in the formalization (`GlobalTheory.nonempty_hFrame`).
- P14_S2_i, P14_S2_j: notation differs between files (character frames `f` / `\mathfrak f`, slot systems `\mathcal S` / `\mathscr S`, column data `w` / `\mathsf w`, twist data `\mathfrak T` in `R30ab` / `T` here); a global choice is for the editors (carried forward from Pass 1).

### P14_S2_d (pass 2)

- res:P14.S4.R10ac.L2 (P14_S4_d.tex): cited in `res:P14.S2.R06.L2` as input (i); its own Ledger (if not yet closed in Pass 2 of P14_S4_d) concerns `GlobalTheory.Mem.HostFrames.hostHyp_frames_ev`.
- rem:P14.S2.R31d.vocab (P14_S2_k.tex): its part (c) is cited by `res:P14.S2.R06.D1` (S2) as the definition of a good realisation datum; it should remain self-contained.
- Ordering (editors; P14_S2_i.tex, P14_S2_j.tex): `res:P14.S2.R30aa`, `R30ab`, `R30c`, `R30d`, `R31a`, `R31b`, used by the definitions and statements of this file, come after R06 in file order (referee report item 14; trace2/P14S2.md, section 3, item 11) and should be placed before `P14.S2.R01`.
- P16_S15.tex / `appendix_BD.py` (Appendix D): `res:P14.S2.R06.ledger` is no longer a Ledger remark (its label is preserved on an ordinary remark).

### P14_S2_e (pass 2)

- P16_S13_a.tex (Appendix D, table of results): add rows for `res:P14.S2.R14.L9` (`GlobalTheory.TwChiGal.firstTwistCharacter_eq_ladic_heckeCharacter` +4), `res:P14.S2.R14.L10` (`GlobalTheory.TameRecip.exists_ine_of_unit` +2), `res:P14.S2.R14.L11` (`GlobalTheory.T.irreducible_weight_descends_to_polynomial_module` +6) and `res:P14.S2.R14.L12` (`GlobalTheory.T.exists_weightEmbedding_harmonicPolynomials_lattices` +6).
- P16_S15.tex (Appendix D, index of open Ledger items, lines 218-219): remove the open-ledger entry for `rem:P14.S2.R14.L7.ledger` (the weight map (6c) is now proved in full and `rem:P14.S2.R14.L7.ledger` is an ordinary remark, though its label is preserved); update the summary of `rem:P14.S2.R14.ledger` to note that only `NTh`, the inner predicates of `Setup`/`Setup.Good`/`RealPin`/`Comparison₂`, and the inner constituent records of `Mem.R3.Dat`/`RowPk`/`St` remain at one-level description.
- P14_S2_f.tex (carried forward from Pass 1): it writes a state as `\mathsf s`, this file as `\mathsf x` (and refers to Stage B1 here, `res:P14.S2.R14`); unify the state letter if the editors want one letter across the chunks of P14.S2 (editors' item F5 of the review).
- P15_S3.tex / P15_S4.tex (Appendix A): the three entries proposed under `## APPENDIX A REQUESTS`. (Note: Pass 1's request to `P14_S2_i.tex` on `res:P14.S2.R30ab` (c) is already satisfied in `P14_S2_i.tex`, where clauses (CF1)-(CF5) appear in the printed definition.)

### P14_S2_f (pass 2)

- `P11_S1.tex` (`res:P11.S1.R07.ledger` item (3)): `GlobalTheory.etaJ_join`, `GlobalTheory.etaJ_join_closed` and `GlobalTheory.T.etaJ_local_compatibility_alt` (deferred from `P11_S1.closure.md` to `P14_S2_f`) are now proved in `res:P14.S2.R09.L10` from `res:P11.S1.R06` and `res:P11.S1.R07`.
- `P14_S2_h.tex` (`rem:P14.S2.R30.ledger` (S6)): the Stage C theorem `GlobalTheory.T.stageCExists_of_casselmanWallach` = `GlobalTheory.LevCmp.stageCExists_of_harishChandra_serN` is now proved as standalone Lemma `res:P14.S2.R09.L11` in `P14_S2_f.tex` and can be cited there directly.
- `P14_S2_k.tex` (`rem:P14.S2.R31e.ledger` H7; `rem:P14.S2.R31h.L3.ledger` K1, K3): `GlobalTheory.ExportType.type_of_exportTie` is proved in `res:P14.S2.R09.L6`~(a), and `GlobalTheory.LinksInputs.inputs_of_hypotheses` and `GlobalTheory.T.exists_reading_of_rowLiftFamily_movedData` (`Mem.R3.Rw.readPk_pin_exists`) are proved in `res:P14.S2.R19.L3`~(2),~(4).
- `P14_S2_l.tex` (`rem:P14.S2.R31i.ledger` (2)(h)) and `P14_S4_d.tex` (`res:P14.S4.R10ag.L2.ledger`): `goodStable_of_coeff`, `isotRank_of_multEq` and `parts_positive_scalars_without_congruence_lengths` are now proved in `res:P14.S2.R09.L2`~(a).
- `P16_S13_a.tex` (Appendix D, table of results): add rows for `res:P14.S2.R09.L9` (`GlobalTheory.GaloisDescent.complex_mem_range_of_forall_algEquiv` +2), `res:P14.S2.R09.L10` (`GlobalTheory.T.eventually_etaJ_eq_eta_of_levelC` +7) and `res:P14.S2.R09.L11` (`GlobalTheory.T.stageCExists_of_casselmanWallach` +8).
- `P16_S15.tex` (Appendix D, index of open Ledger items): remove the open-ledger entries for `res:P14.S2.R19.ledger` and `res:P14.S2.R09.ledger` (both are now closed and retitled as ordinary remarks preserving their labels).
- Order (carried forward from Pass 1; editors, `P14_S2_i.tex`, `P14_S2_j.tex`, `P14_S2_k.tex`): the definitions `res:P14.S2.R30ab`, `res:P14.S2.R30c`, `res:P14.S2.R31a`, `res:P14.S2.R31b`, `rem:P14.S2.R31d.vocab` and `res:P14.S4.D15`, used by the statements of this file, come later in file order (referee m10).

### P14_S2_g (pass 2)

- **Order (carried forward from Pass 1)**: `res:P14.S4.D01b` (and `res:P14.S4.D01a`, in `P14_S4_g.tex`), used as definitions by `res:P14.S2.R23.L10`, `res:P14.S2.R23.L11`, `res:P14.S2.R23.L18` and `res:P14.S2.R23`, appear later in file order (referee finding 10).
- **Concordance / Appendix D (`P16_S*.tex`)**: register the seven new labels `res:P14.S2.R23.L12` to `res:P14.S2.R23.L18` in `label_index.tsv` and Appendix B, and update Appendix D for `rem:P14.S2.R23.ledger` so it reflects that only `BesselNVGap` / `besselNVG` (shared with `rem:P6.S6.R43e.ledger`) remains open.

### P14_S2_h (pass 2)

- `P14_S2_m` (`res:P14.S2.R31l.L2`, `res:P14.S2.R31l.L3`, `res:P14.S2.R31l.L6`, `rem:P14.S2.R31l.ledger`): carried forward from Pass 1 and updated. `res:P14.S2.R28.L1` and `res:P14.S2.R28.L2` are now proved in full here (modulo `rem:P14.S2.R28.ledger` (1)–(3)), and the new lemma `res:P14.S2.R28.L7` proves `GlobalTheory.HeckeSupReal.readsCusp_realSide` and `GlobalTheory.HeckeSup.readsCusp_of_clauses`, directly fulfilling item `(P1)(a)` requested for `P14_S2_h` in `P14_S2_m.tex`.
- `P14_S2_l` (`rem:P14.S2.R31i.ledger` and `res:P14.S2.R31i`): carried forward from Pass 1 and updated. Data extension `(S0)`, growth and completion stages `(S1)`, starting choices `(S2)`, bare states `(S3)`, move to the base `(S5)`, and extension of pinned column words (`res:P14.S2.R30.L5`, `extend_pinned`) are now written out in `res:P14.S2.R30.L2` and `res:P14.S2.R30.L5` of this file; conversely, `res:P14.S2.R30.L3` (b), (d) now cite `res:P14.S2.R31i.L4`, `res:P14.S2.R31i.L5` (c), `res:P14.S2.R31i.L7` and `res:P14.S2.R31i.L8` of `P14_S2_l`.
- `P14_S2_k` (`rem:P14.S2.R31d.L3.ledger` item H6): `GlobalTheory.Mem.SProv.exists_sStage_true` is now written in `(S1)` of `res:P14.S2.R30.L2`.
- `P14_S2_f` (`res:P14.S2.R09.L11` and `res:P14.S2.R09.L7` (b)): carried forward from Pass 1 and updated. `P14_S2_f.tex` now proves `stageCExists_of_casselmanWallach` as `res:P14.S2.R09.L11` (added after `label_index.tsv` was generated); `(S6)` of `res:P14.S2.R30.L2` cites it via `\cref{res:P14.S2.R09.L7}~(b)` so all `\cref`s lie in `label_index.tsv`, and can be switched to `\cref{res:P14.S2.R09.L11}` once `label_index.tsv` is regenerated.
- Editors (section-level order and merge; carried forward from Pass 1): `res:P14.S2.R30` and `res:P14.S2.R30.L1`–`L5` use definitions from later chunks (`R30aa`, `R30ab`, `R30c`, `R31a`, `R31b`, `R31g`, `R31h`, `rem:P14.S2.R31d.vocab`), `res:P14.S2.R30` (b) overlaps `res:P14.S2.R31i` (ii), and `res:P14.S2.R28` overlaps `res:P14.S2.R31l`. Reordering or merging belongs to section-level assembly.

### P14_S2_i (pass 2)

- P14_S2_b.tex (carried forward from Pass 1, about line 373): cite `\cref{res:P14.S2.R30ab}~(c)` (clauses (CF1) and (CF2)) instead of `\cref{res:P14.S2.R30ab.ledger}` (the label `res:P14.S2.R30ab.ledger` is kept on an ordinary remark, and Pass 2 of `P14_S2_b` already updated its citation).
- P16_S15.tex (Appendix D, index of open Ledger items, `P14.S2.R30ba`): update the summary of `res:P14.S2.R30ba.ledger` to drop the sub-records now unfolded or cited in `res:P14.S2.R30ba` (`RowPinMinAlt`, `HostDatumWithTies`, `TiedDataSKAlt` coordinates, `LocCP.LocTied`, `SIso`/`colPin`, `DivisionCompatibilityDataThreeSided`, `AmbTie`, `MjHTie`, `CenTie`, `faces`, `ColTie3`, `ColumnRecordCompatible`, `WeightFamilies.Wt`, `zsc`, `CTie`, `PhaseTie`). (Note: the incoming requests from `P14_S4_a.closure.md` and `P14_S2_j.closure.md` to cross-reference `res:P14.S4.D06`, `rem:P14.S4.D06.ledger`, `rem:P14.S4.D15.ledger` and `rem:P14.S2.R31b.ledger` are satisfied in `res:P14.S2.R30ba` and `res:P14.S2.R30ba.ledger`.)

### P14_S2_j (pass 2)

- `P16_S15.tex` (Appendix D open-ledger index): remove `rem:P14.S2.R34.L3.ledger` and `rem:P14.S2.R34.L5.ledger`, which are now completely resolved and deleted in `P14_S2_j.tex`; update the description of `rem:P14.S2.R31b.ledger`.
- `P14_S2_o.tex` (`res:P14.S2.R31n` and its lemmas; `rem:P14.S2.R31n.ledger`): `R31n` has the same statement and Lean root as `res:P14.S2.R34`. With `res:P14.S2.R34.L8`, `res:P14.S2.R34.L9` and `res:P14.S2.R34.L10` now proved in `P14_S2_j.tex`, all proof steps of `R34` (including the row-side identity, selected realisations and realisation of the side) are now proved in `P14_S2_j.tex` and can be cited directly by `P14_S2_o.tex`.
- `P14_S2_i.tex` (`rem:P14.S2.R30ab.ledger`, `rem:P14.S2.R30ba.ledger`): the unopened deep component records of `(B1)` to `(B7)` and of row data are consolidated in `rem:P14.S2.R31b.ledger`.
- Results order and section-wide notation (chief editor; carried forward from Pass 1): moving `R31a`, `R31b` before `R34` (and `R31c`..`R31o` before `R31`) in the global assembly would remove forward `\cref`s; unifying `f, T, c, p` with `\mathfrak f, \mathfrak T, \mathsf c, \mathsf l` of `P14_S2_i` is noted in Convention (1).

### P14_S2_k (pass 2)

- `P16_S15` (`P16_S15.tex`, lines 229–233, open-ledger summary): `rem:P14.S2.R31d.L3.ledger` and `rem:P14.S2.R31h.L3.ledger` are now completely resolved and retitled as ordinary source remarks (no longer `[Ledger]` remarks), and `rem:P14.S2.R31e.L1.ledger`, `rem:P14.S2.R31e.L3.ledger`, `rem:P14.S2.R31e.ledger` should be updated to reflect that G1–G3, G5–G7, H1, H2, H4, H6, H7 are now proved in `res:P14.S2.R31e.L4`–`L11` modulo the unopened-record constructors listed under `STILL OPEN`.
- `P14_S2_h` (`rem:P14.S2.R30.ledger`~(1)): `GlobalTheory.T.valsIn_and_fam3_ok_of_coefficientField` (formerly fact F6 of `rem:P14.S2.R31d.L3.ledger`) and the outer construction `GlobalTheory.Mem.R3.FrameCaseLifts.exists_realDat_keep` of `exists_analyticData_kept_clauses_columnChoices` are now proved in `res:P14.S2.R31d.L5` and `res:P14.S2.R31e.L10` of this file (`exists_sStage_true` is likewise proved in `res:P14.S2.R31e.L9`).
- `P14_S2_l` (`P14_S2_l.tex`, line 192): H4 (`Bare.stepW_bare`), H6 (`exists_sStage_true`) and H7 (`st_of_fits`) previously cited via `rem:P14.S2.R31e.ledger` are now proved in `res:P14.S2.R31e.L8`, `res:P14.S2.R31e.L9` and Step 4 of `res:P14.S2.R31e`.
- `P15_S7` (Appendix A.7; carried forward from Pass 1): the Appendix A request above (series partition of $\operatorname{Irr}\mathrm{GL}_n(\mathbb F_g)$).
- Editors / results order (carried forward from Pass 1, review finding V3): the definitions `P14.S4.D15` (row test, rationality statement, realisation data and their conditions) and `P14.S4.O01` (the 23 primitivity conditions, `Holds`) are used in the statements of `R31d` to `R31h` and come later in the results file; they should be moved before `P14.S2.R31d` (definitions only).

### P14_S2_l (pass 2)

- `P16_S15.tex` (Appendix D open-ledger index): remove `rem:P14.S2.R31i.ledger` (as well as `rem:P14.S2.R31k.ledger` from Pass 1); `P14_S2_l.tex` now has 0 Ledger remarks.
- Cross-chunk deduplication and notation (chief editor; carried forward from Pass 1): `res:P14.S2.R30` (`P14_S2_h.tex`) and `res:P14.S2.R31i`~(ii) (`P14_S2_l.tex`) prove the same Lean theorem; witnesses are `\mathfrak w` here vs `\mathsf x` in `P14_S2_j.tex`, and column data are `w` here vs `\mathsf w` in `P14_S2_j.tex`.

### P14_S2_m (pass 2)

- `P16_S15.tex` (Appendix D open-ledger index): update `rem:P14.S2.R31l.ledger` to reflect that items (1) (`exists_galSide_cf_eq_cgTrue_at_members`, 158 decls) and (2) (`exists_halfChar`, 80 decls) are now proved on the page in `res:P14.S2.R31l.L10` and `res:P14.S2.R31l.L9`, leaving only the deep component records of `RealSide`, `SerSide` and `GalSideAlt`.
- Carried forward from Pass 1: `P14_S2_h.tex` (`res:P14.S2.R28.L1`, `res:P14.S2.R28.L2`, `res:P14.S2.R28`), `P11_S4_a.tex` (`res:P11.S4.R10`~(B)), `P14_S2_a.tex` (`res:P14.S2.R05` `(N2.8)`, `(t1.8)`, `(t1.9)`), and `P14_S2_j.tex` (`rem:P14.S2.R31b.ledger` and cross-chunk symbol harmonisation).

### P14_S2_n (pass 2)

- `P14_S4_c.tex`, `res:P14.S4.R14d.L3`: Carried forward from Pass 1 (optional): stating the general reversal criterion "if $\overline{e_h(f)}=e_h(f^\vee)$ for $h=0,1$ and all monic $f$ with $f(0)\ne0$, then $e_0$ is real-fixed" (`GlobalTheory.GoodIdemReal.star_coeff_of_reverse`) as a sub-item of `res:P14.S4.R14d.L3` would let `res:P14.S2.R31m.L3` (I5) cite a statement rather than its proof. (Note: Pass 1's requests regarding `GatNum`/`ThData`/`MjAre` in `P14_S2_j` and comparison of `R14d.L1, L2` with `(I1)` are now superseded, as all of those items are written out directly in `P14_S2_n.tex`.)

### P14_S4_a (pass 2)

- P14_S4_g.tex (`res:P14.S4.D01a`, `res:P14.S4.D01b`, `res:P14.S4.D07a`, `res:P14.S4.D13a`, `res:P14.S4.D16a`): carried forward from Pass 1 — these definitions stand after their consumers in `P14_S4_a.tex` and should be ordered before `res:P14.S4.D02` (or forward references accepted).
- P16_S15.tex (Appendix D, `res:D.1`): update entries for `rem:P14.S4.D06.ledger` and `rem:P14.S4.D15.ledger` to the narrowed lists.

### P14_S4_b (pass 2)

- Carried forward from Pass 1:
  - `P14_S2_j.tex` (`res:P14.S2.R31b` (b)): print `p_dep(c_dep)` with the extension with list rather than the extension with origin (`parametersOfDependence` uses `extensionWithList`).
  - `P14_S2_e.tex`: full $\lambda$-tie reference is resolved by `P14.S4.R07` (2).
- Updated / new for Pass 2:
  - `P11_S5_c.tex` (`res:P11.S5.R07.ledger`): cites `rem:P14.S4.R12a.ledger`; the four ties at members of layer points (`tieChi_at_members_of_depthZero`) are now proved in `res:P14.S4.R12a.L3`, and `(GT)` is now proved unconditionally from the inputs of `R12a` (b).
  - `P16_S13_a.tex` / `P16_S15.tex` (Appendix D): remove `+L` / Ledger entries for `rem:P14.S4.R12.L1.ledger` and `rem:P14.S4.R12a.ledger` (both resolved in Pass 2); add rows for `res:P14.S4.R12.L2`, `R12.L3`, `R12.L4`, `R12.L5`, `res:P14.S4.R12a.L1`, `R12a.L2`, `R12a.L3`, `R12a.L4`.
  - `label_index.tsv`: add Pass 1 lemmas `res:P14.S4.R12.L2`, `res:P14.S4.R12a.L1` and Pass 2 lemmas `res:P14.S4.R12.L3`, `res:P14.S4.R12.L4`, `res:P14.S4.R12.L5`, `res:P14.S4.R12a.L2`, `res:P14.S4.R12a.L3`, `res:P14.S4.R12a.L4`.

### P14_S4_c (pass 2)

- `P6_S3` (`res:P6.S3.R03.ledger`): `res:P14.S4.R14b.L4`~(4) reduces `ExIoY.ex_ioY_holds` directly to `res:P6.S3.R03`~(a),~(b), whose archimedean Rallis package (`exists_provA_discreteSeries_archimedeanRallis`) is recorded there.
- `P6_S2` (`res:P6.S2.R08.ledger`): `res:P14.S4.R14f.L3` reduces the Weil-representation bridge of `Ker.kerStdEx` to Input (I) of `res:P6.S2.R08.ledger`.
- `P14_S4_a` (`rem:P14.S4.D06.ledger`) and `P14_S2_h` (`rem:P14.S2.R28.ledger`): `res:P14.S4.R14b.L5` isolates the exact six sub-record unpacking lemmas needed once the geometric-core and one-map records are unfolded in prose.
- `P14_S2_j` (`rem:P14.S2.R31b.ledger`): `res:P14.S4.R14f.L4` Step (1) isolates the three true-column unpacking lemmas (`kernelsOver_of_ok`, `ramCols_true`, `rowForm_baseChange`) over the true-column predicate.
- `P14_S4_d` (`res:P14.S4.R10ae.ledger`): `framesEx_of_realisation_alt` is the thin wrapper around `selfDual_frames_normal_at_level_places_of_charFrame`, which is now proved completely in `res:P14.S4.R14b.L6` of this file.
- `P14_S4_f` (`res:P14.S4.W01.ledger`, `res:P14.S4.W02.ledger`, `res:P14.S4.W03.ledger`, `res:P14.S4.W12`) and `P13_S3_b` (`rem:P13.S3.R10.ledgerB`): carried forward from Pass 1 (`R09`~(1)--(3) and `R14e.L2`~(ii) cite those results; `W12` cites `R14b.L1`~(i),~(ii)).
- Label index (`label_index.tsv`): add the 14 Pass-2 lemmas `res:P14.S4.R14b.L4`--`L8`, `res:P14.S4.R14d.L4`--`L9`, `res:P14.S4.R14f.L2`--`L4` (in addition to Pass 1's `res:P14.S4.R14b.L3` and `res:P14.S4.R14d.L3`); update remark titles for `res:P14.S4.R14b.L2.ledger`, `res:P14.S4.R14d.L2.ledger` and `res:P14.S4.R14d.ledger` (no longer titled `Ledger`).
- `P16_S13_a` (table of Lean references): add the `\Lean` lines of `res:P14.S4.R14b.L4`--`L8`, `res:P14.S4.R14d.L4`--`L9`, `res:P14.S4.R14f.L2`--`L4` and the 7 new `\LeanRef` pointers.

### P14_S4_d (pass 2)

- Carried forward from Pass 1:
  - `P14_S4_b`, `res:P14.S4.R07` (4): define the bundle witness, the twisted bundle and the twist input in ordinary mathematics (the components used in the paper are listed in `res:P14.S4.R10a.L2` (W1)–(W3)).
  - `P14_S4_b`, `res:P14.S4.R10`: define the recursion datum of a comparison and the psi-tie (T1) in ordinary mathematics (`res:P14.S4.R10ac.ledger` lists the 27 components).
  - `P14_S2_d`, `res:P14.S2.R06.L2` (input (i) of its proof, ledger `res:P14.S2.R06.ledger` item 2): input (i) is proved as `res:P14.S4.R10ac.L2` and can be cited.
- New from Pass 2:
  - `P14_S4_c`, `res:P14.S4.R14b.L1.ledger` item (4) (`GlobalTheory.FramesExistLev.selfDual_frames_normal_at_level_places_of_charFrame`): now proved as `res:P14.S4.R10ae.L6` in `P14_S4_d.tex` and can be cited there.
  - `P14_S4_e`: all ten sibling helper lemmas (`O02.L1`, `O02.L2`, `O03.L1`, `O05.L1`, `O06.L1`, `O07.L1`, `O08.L1`, `O10.L1`, `O10.L2`, `O11.L1`) that cite `P14_S4_d` now rest on complete proofs in `P14_S4_d.tex` with zero open `Ledger` remarks; `res:P14.S4.R10ag.L2.ledger` also explicitly records that `res:P14.S4.R10ag.L2` (ii) uses only four of the twelve classical hypotheses (answering the Pass 1 request from `P14_S4_e`).
  - `label_index.tsv` and `P16_S13_a` (Appendix D): add the 8 new lemma labels (`res:P14.S4.R10ad.L2`, `res:P14.S4.R10ae.L6`, `res:P14.S4.R10ae.L7`, `res:P14.S4.R10ag.L3`, `res:P14.S4.R10ai.L2`, `res:P14.S4.R10ai.L3`, `res:P14.S4.R10aj.L2`, `res:P14.S4.R10aj.L3`), update the titles of the 7 retitled `.ledger` remarks in `label_index.tsv`, and remove the resolved `P14_S4_d` ledger entries from Appendix D.

### P14_S4_e (pass 2)

- `label_index.tsv`: add `res:P14.S4.R16.L3`, `res:P14.S4.R16.L4`, `res:P14.S4.R16.L5` (lemmas, `P14_S4_e`), and update `rem:P14.S4.R16.ledger` title to `The square statements (S1) to (S3)`.
- `P6_S9_c`, Step 1 of `res:P6.S9.R07` and item 1 of `res:P6.S9.R07.ledger`: the square statements (S1)-(S3) of `res:P6.S7.R22` are now proved in `res:P14.S4.R16.L3`, `res:P14.S4.R16.L4`, `res:P14.S4.R16.L5` (a forward reference if cited from Part VI, or movable to Part VI, Section 7 by the editors).
- `P13_S5_b`, note after `res:P13.S5.R06` (line 55): its reference `\cref{rem:P14.S4.R16.ledger}` continues to work and now points to the remark recording `res:P14.S4.R16.L3`--`L5`.
- `P16_S15` (Appendix D ledger table, line 256): remove the row for `rem:P14.S4.R16.ledger` (resolved).
- Carried forward from Pass 1: `P14_S4_d` (`res:P14.S4.R10ag.L2` (ii) classical hypotheses; `res:P14.S4.R10ae.ledger` citation of `res:P6.S6.R42`), `P14_S8` (`rem:P14.S8.R03.ledger` (1) assignments), `P16_S13_b` (`res:B.3` row `GeomGal.ht`).

### P14_S4_f (pass 2)

- `label_index.tsv`: add `res:P14.S4.O12.D1` (definition, `P14_S4_f`), `res:P14.S4.O12.L1` (lemma, `P14_S4_f`), `res:P14.S4.O12.L2` (lemma, `P14_S4_f`), and update the titles of `res:P14.S4.O12.ledger` and `res:P14.S4.W11.ledger`.
- `P14_S7_a` (`res:P14.S7.R06b` and `rem:P14.S7.R06b.ledger`): both prerequisites and all five proofs (i)--(v) of `res:P14.S7.R06b` are now given earlier in the paper in `res:P14.S4.O12.D1` and `res:P14.S4.O12.L1`; `res:P14.S7.R06b` can cite `res:P14.S4.O12.D1` and `res:P14.S4.O12.L1` directly and drop `rem:P14.S7.R06b.ledger`.
- `P3_S4_c` (`rem:P3.S4.R22c.ledger`), `P7_S6_c` (`res:P7.S6.R15.Ledger`), and `P14_S3_a` (`res:P14.S3.R02b.L2`): can additionally cite `res:P14.S4.O12.D1` and `res:P14.S4.O12.L1` for the definition of tied symmetric column forms and the five level-zero theorems.
- `P14_S2_h` (line 323), `P14_S2_i` (line 381): their `\cref{res:P14.S4.W11.ledger}` continues to resolve and can point directly to `\cref{res:P14.S4.O12.D1}` if updated.
- `P16_S15` (Appendix D ledger table, lines 257--258): remove the rows for `res:P14.S4.O12.ledger` and `res:P14.S4.W11.ledger` (both resolved).
- Carried forward from Pass 1: `res:P14.S3.R02c` and `res:P14.S3.R03`~(e) (can cite `res:P14.S4.W01.L1`), `res:P14.S4.R09` (can point to `W01`--`W13`).

### P14_S4_g (pass 2)

- `label_index.tsv`: add `res:P14.S4.W20.L2`, `res:P14.S4.W20.L3`, `res:P14.S4.W20.L4` (lemmas, `P14_S4_g`), and update `res:P14.S4.W20.L1.ledger` title to `The frame condition in Parts VIII and XIV`. Once `res:P14.S4.O12.D1` (`P14_S4_f`) is added to `label_index.tsv`, step (4) of `res:P14.S4.W20.L1`~(a) can cite `\cref{res:P14.S4.O12.D1}` directly in place of `(defined before \cref{res:P14.S4.O12})`.
- `P8_S5_h` (`res:P8.S5.R26.C1` proof (a) and `rem:P8.S5.R26.ledger` item (1)): item (1) ("the frame condition from the rank formulas", `Formalism.L2.SG.Pf.SzHypFam.tFrame_of_ranks`) is now proved in full in `res:P14.S4.W20.L2`, `res:P14.S4.W20.L3`, `res:P14.S4.W20.L4` (which can be cited from Part VIII or moved to Part VIII, Section 5 by the editors).
- `P16_S15` (Appendix D ledger table, line 259): remove the row for `res:P14.S4.W20.L1.ledger` (resolved).
- Carried forward from Pass 1: order check on forward reference to `res:P14.S4.D01b` from `W19`, `W20`.

### P14_S7_a (pass 2)

- `label_index.tsv`: add `res:P14.S7.R06a.L1` (`lemma`, `P14_S7_a`, "The rows of level zero at a primitive indefinite realisation"), and update the titles of `rem:P14.S7.R06a.ledger` ("The rows of level zero") and `rem:P14.S7.R06b.ledger` ("Hypotheses at the points of a family and `\cref{res:P3.S4.R22c}`").
- `P13_S5_c.tex`, `rem:P13.S5.R11.L3.ledger`: the passage from the primitivity rows, separation of types, admissibility of degree $\mathsf s$ and the weak characterisation to the base-level row data (`IndefiniteRealisation.rowsHold0` / `complex_data_conditions_base_level_of_primitive_links` / `primRows3` / `indefiniteDataAtBaseLevel`) is now proved in full in `res:P14.S7.R06a.L1`, in the general form requested in Pass 1.
- `P16_S15.tex` (Appendix D ledger table): remove the rows for `rem:P14.S7.R06a.ledger` and `rem:P14.S7.R06b.ledger` (both resolved).
- Carried forward from Pass 1: `P14_S7_b`, `res:P14.S7.R00a` defines the pointwise clauses used by `P14.S7.R01`, `R01a`, `R02` and stands after them in file order; editors may move it before `P14.S7.R01` (review F1).

### P14_S7_b (pass 2)

- `P14_S4_b`, `res:P14.S4.R06` (R26): "the whole ambient space of mu_0" should read "the whole row space E": Lean `JoinSISel.BaseVectorImageFull D := (V0 mu0).map (iota mu0) = top` with `iota mu : Amb mu ->l EE` (R07c prints the Lean form). (Carried forward from Pass 1.)
- `P14_S2_i`, `res:P14.S2.R30ba`: (B3), (B6), (B7) are now sufficient as referenced by `res:P14.S7.R07d.D1` and `res:P14.S7.R07d.L1`--`L4`; any separate ledger cross-reference in `P14_S2_i` to `res:P14.S7.R07d.Ledger` as open can be updated.
- `P13_S6`, `res:P13.S6.R06` (c) and `res:P13.S6.R07.rem`: the second complement (adm11) from the inputs (R34) is proved as `res:P14.S7.R08.L1` and can be cited; `(T1)`, `(T2)` are supplied by `res:P14.S7.R07a`, `res:P14.S7.R07a.Ledger`, and `res:P14.S7.R07d`~(b) (now proved).
- `P14_S7_a`, `res:P14.S7.R06b`: condition (b) of "tied at level zero" (the stabiliser condition (S) of `res:P14.S7.R06c.Ledger`) holds at every point `P_{x,i}` with `x > x_F`. (Carried forward from Pass 1.)
- `P14_S7_a`, `res:P14.S7.R01`: uses `res:P14.S7.R00a`, defined later (in `P14_S7_b`); order check for the editors. (Carried forward from Pass 1.)

### P3_S4_a (referee 2)

- `P11_S4_a.tex`, `res:P11.S4.R10.L1` (a): "complete discrete valuation rings O^0_iota ⊆ O_iota ⊆ O_{iota,c}, each injective and finite over the previous one" is wrong for O_iota over O^0_iota (Lean `NTw` has only `O_inj` and `O_l`; O_iota has algebraically closed residue field, so it cannot be finite over O^0_iota); (b) the character varkappa_iota has open kernel (`delta_open`), not merely continuous. The fields of `NTw`/`NExp` missing from (a)-(e) are now listed in `res:P3.S4.R01e` (X6)(i); (a)-(e) may cite that item instead of being extended.
- `P11_S5_c.tex`, `res:P11.S5.R07.D1` (c): the relation "P is a base change of Pi" is used but never defined; it is now defined in `res:P3.S4.R01e` (X6)(vii) (from `N.IsBCV`): cite it. The lemma `res:P11.S5.R07.L2` says "the defining conditions of a base change only involve the multiset of its parts"; this is true of that definition. (b) omits `locPar_dim`, `AmbPar` and the other `NTypes` fields now in (X6)(iv).
- `P11_S1.tex` (proof of `res:P11.S1.R12.L1`, paragraph "The automorphic record", line 389), `P14_S2_e.tex`, `P14_S2_i.tex`, `P16_S15.tex` / Appendix D: as already requested by the Pass-2 report, drop the statement that the records of (X6) "are not unfolded there" and the Ledger rows for `res:P3.S4.R01e.ledger`.
- Carried forward from the Pass-2 report: `P7_S1.tex`, `res:P7.S1.R03` (8) points to `res:P7.S7.R13a.L1` for M_G; M_G is defined before `res:P7.S7.R13d.L1`.

### P3_S4_b (referee 2)

- `P6_S2.tex`, res:P6.S2.R08 (ii) (for its editor; not changed here): the hermitian form ⟨y,y'⟩ = ȳᵀJ_0y' is introduced only in the proof; R08a (A8) now defines ⟨x,y⟩_{J_0} itself, so nothing is required, but a definition in the statement of R08 (ii) would make the reference "the notation of res:P6.S2.R08 (ii)" cover it.
- Appendix D (`P16_S15.tex`) and `P14_S2_i.tex`: the Pass-2 request stands (res:P3.S4.R08a.ledger is no longer a Ledger remark; Part III has no Ledger remark in this file).

### P4_S3_b (referee 2)

- `P16_S15.tex` / Appendix D: the row for `res:P4.S3.R14.ledger` should include `GlobalTheory.CompanionTheory.QKAvg.qk` (about 123) and `PositivityTheory.Rg.Rsw.L.geng` (about 6) among the open inputs of item (C).
- `P15_S5.tex`, `res:A.5.7`(b) (carried forward from the closing passes): attribution of the formalization's Schwartz–Bruhat form of the first-term identity; `res:P4.S3.R14` still rests on items (A)–(C) of its Ledger.
- No other section file quotes `res:P4.S3.R14.L2`--`L7` (only `P16_S13_c.tex` quotes `res:P4.S3.R14.L1`, whose statement is unchanged), so the statement changes need no follow-up elsewhere.

### P9_S7_d (referee 2)

- P16_S13_a (Appendix D) and `reviews/ledger_index.md`: the closing pass asked to drop `res:P9.S7.R15.L6` from the open Ledgers. Instead list the two new Ledger remarks `res:P9.S7.R15.L7.Rem` (boundary Hodge--Gram estimate; same item as `res:P9.S6.R11.Rem`(ii)) and `res:P9.S7.R15.L8.Rem` (finite-place constancy: Hodge lattice, numerical triviality, CM-type constant). `res:P9.S7.R15.L6` is a cross-reference remark.
- P9_S6_c: `res:P9.S6.R11.L10`--`L13` and `res:P9.S7.R15.L7` prove the same chain; the editors may keep one copy. In paragraph (b) of the definitions block before `res:P9.S7.R15.L2` (this file, not touched by the pass), "a uniformisation chart covering $U$ (meaning every complex point ... over $u_i(P)$ lands in $U$)" omits "over the inclusion $F_{c_0}\subset\C$" and "$P$ a period map", as in `IsFlatGen.mem`; left unchanged here.
- P15_S9 (Appendix A): `res:A.9.2`(d) is stated for projective complex varieties; the formal hypothesis `GagaSections` used by `res:P9.S7.R15.L7`, `res:P9.S7.R15` and `res:P9.S6.R11.L12` is GAGA for sections of line bundles on proper smooth complex schemes (Grothendieck, SGA 1, Exp. XII). Consider stating (d) for proper schemes.

### P9_S8_d (referee 2)

- `P16_S13_a` (Appendix D, row for res:P9.S8.R06c.R1) and `reviews/ledger_index.md`: replace the editor's narrowed three-group description with the six groups above. The row should not say that all cones under 1,500 declarations are reconstructed.
- Whichever file defines "valued point datum", "Tate isometry", `Transl_P` and `Germ_P` (P9.S8.R06c.D2 only glosses them): these notions are used in the statements of L6, L7, L15-L17. A precise definition would let those statements be checked against `FamGerm.Pt1`, `Pt1.Transl`, `Pt1.Germ` and `TateIso`.

### P11_S5_a (referee 2)

- `P16_S15.tex` (Appendix D gap ledger): the editor's request stands. Remove the entry for res:P11.S5.R02.Ledger; the item is resolved on the page.
- None otherwise. Editors' note: the header comment on line 1 of `P11_S5_a.tex` still says "with lemmas L1 to L5 and a Ledger remark". It is a TeX comment and was left unchanged.

### P11_S5_b (referee 2)

- `P16_S15.tex` (Appendix D, line 165): the closing editor asked for the reference to `rem:P11S5R04-ledger` to be removed. Withdraw that request: the label is restored. The item is now smaller, 11 + 6 declarations (split (G2), split (G5)), the same entry points as item (4) of `rem:P11.S4.R04.ledger`. Update the size entry (3,050) and avoid counting these declarations twice.
- `P11_S4_b.tex` (`rem:P11.S4.R04.ledger` (4), `res:P11.S4.R04.L6`): when split (G2) and split (G5) are written out, state them as lemmas for every local index with l outside {g_0, g_1} (as `admG2_of_setup_jumps`, `admG5_of_setup` are), not only in the range A--D. `res:P11.S5.R04.L3` needs them at l = 2 and l = 3 not dividing Q_S; this file would then cite them and drop `rem:P11S5R04-ledger`.
- `P11_S2_d.tex` (`res:P11.S2.R17.L6`): optional. The lemma is stated for a good triple, but its proof and the formalization (`UpperTheory.N.TwistK.tbe_all`) give it for all finite extensions. Stating it in that generality would let `res:P11.S5.R04.L2` (c) cite it directly.

### P11_S5_c (referee 2)

- `P16_S15.tex` (Appendix D, line 167): `res:P11.S5.R07b.ledger` exists again, but its content is now only the duties construction (~95 declarations), not 2,556; update the size and description.
- `P14_S4_b.tex` (`rem:P14.S4.R12a.ledger`, line 541): it cites `res:P11.S5.R07.ledger`, which no longer exists (legitimately resolved); cite `res:P11.S5.R07.rem` (c) instead.
- `P11_S5_e.tex` (`res:P11.S5.R11.D1.rem` and the proof of `res:P11.S5.R11`): the inner notions of (GP2), (GP14) are now unfolded in `res:P11.S5.R07b.D2`; and R11 depends, through R07b (ii), on the open step `res:P11.S5.R07b.ledger`.
- `P11_S4_b.tex` (`res:P11.S4.R04.D1` (h)): "(G2a)" is used in `res:P11.S5.R07.L5` (this file, line 172, not touched by this pass) as a condition of R04.D1 (h), where it is not defined; it is defined now in `res:P11.S5.R07b.D2` (c) (crystallinity at w | l_i not in {g_0,g_1} with level-zero jumps). Either define it in R04.D1 (h) or have a later pass of this file point L5 to R07b.D2.
- `P11_S3_c.tex` (`res:P11.S3.R05.L7`): (J4) there includes chi_cyc(gamma_0) in 1 + l^{s_0} Z_l; the Lean `IdempotentChoiceProperties` used in (G5) has only "gamma_0 in an inertia group above l"; R07b.D2 now says so explicitly.

### P12_S8_b (referee 2)

- `paper/tex/reviews/label_index.tsv`: keep `res:P12.S8.R18.R1` (remark, restored, title "Ledger"); add `res:P12.S8.R18.L13`-`L18` (lemmas) if not yet present. The closer's request to remove R1 is withdrawn.
- `paper/tex/sections/P15_S12.tex` (`res:A.12.8`): the attribution should continue to say that internal arguments of `res:P12.S8.R18` remain open (Ledger `res:P12.S8.R18.R1`, seven items); the closer's request to say "0 open Ledger items" is withdrawn.
- `paper/tex/sections/P16_S13_a.tex`, `P16_S15.tex`: Ledger index rows for `res:P12.S8.R18.R1` stay, updated to the seven items above.
- Appendix A (P15_S7, P15_S12): the closer's two proposed entries are not adequate as written. A types entry would have to state the N = 0 condition (Schneider-Zink K-types refining Bushnell-Kutzko), and a multiplicity entry needs a checked reference for the constant a(E, n, lambda); until then the items stay in the Ledger.
- `paper/tex/sections/P10_S1.tex`: none (P10.S1.R02 is now cited by L15, L17, L18 for admissible local maps).

### P12_S8_h (referee 2)

- `paper/tex/reviews/label_index.tsv` (editors): add `res:P12.S8.R40.D3` (P12_S8_h, definition, "Lefschetz modules, core modules, highest-weight spaces and harmonic weights", placed before L21) and `res:P12.S8.R40.R3` (P12_S8_h, remark, "Ledger", placed after L21).
- `paper/tex/sections/P16_S13_a.tex` (table of results): add rows for D3 (Origin F; Lean roots as on its Lean line, first `PositivityTheory.RgBcC.Real.IsLefK`) and R3 (no Lean line); the L23 row's first root is `PositivityTheory.RgBcC.RealD.multiplicity_formula_holds` (statement now MultFor only).
- `paper/tex/sections/P16_S15.tex` (ledger list): R2 now about 1,258 declarations (449 + 809, counted separately; not the 1,210 of the closure report); add R3 (about 17 declarations, entry `GlobalTheory.CompanionTheory.RealCountG.LemmaHG.step1`).
- Closing editor's report `reviews/closure/P12_S8_h.closure.md`: its claim that Fact (i) of L10 is "resolved completely" in L21 is not correct (see R3).
- Optional Appendix A (A.6 or A.12): a citation entry for the theorem of the highest weight / Frobenius reciprocity for locally finite unitary U(n)-modules and for the PRV lemma with Parthasarathy's Dirac inequality would let L21 Steps (1) and (3) cite an entry instead of books (the closure report's Appendix A request 2 covers PRV and Dirac).
