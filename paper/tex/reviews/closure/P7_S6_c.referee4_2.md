# Referee 4 report (independent referee, 9 Dec 2026): P7_S6_c, referee number 2 of 2

File: `paper/tex/sections/P7_S6_c.tex`. Results checked (13 distinct; the list had 15 entries): res:P7.S6.R15.L27 to res:P7.S6.R15.L37 and res:P7.S6.R15.L15, res:P7.S6.R15.L17 (statement and proof), all from the fourth closing pass. Referee number 1 (report `P7_S6_c.referee4.md`) covered L2, L10, L13, L14, L16, L18 to L26, res:P7.S6.R15 and rem:P7.S6.R15.cmp; not redone here.

Build: `python build_section.py .../P7_S6_c.tex --name P7_S6_c_ref4`: OK, 69 pages, 0 undefined control sequences, 0 multiply defined labels, 1 overfull box (14pt, pre-existing). Every `\cref` label is defined in the file or listed in `reviews/label_index.tsv` (94 distinct labels checked); the remaining undefined references are labels of other files. ASCII only, LF line ends. Evidence: section "REFEREE 4 (run 2)" of `sections/P7_S6_c.evidence.md` (with pasted Lean).

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P7.S6.R15.L27 | GlobalTheory.Mem.Col2.ChartLevel.chart_gLevH | DEVIATION | (a) "L_b(u,i)_q corresponds under phi_q to the vectors with integral first component" is false read literally (phi_q(L_b,q) has both components integral); `GLevH.fr_lat` says: the vectors of first components of elements of L_b,q are exactly the integral vectors. (b), (c) = `mem`, `red`, `chi_eq`, `chi_unit` with fr = 1; "bad consists of places dividing g0g1" is the `hbad` of `reads_gLevH` (general form) | (a) restated as in the Lean |
| res:P7.S6.R15.L28 | GlobalTheory.Mem.Col2.TC.GLev0.glev_zero | DEVIATION | lattice clause "L_b(u,0)_q corresponds to the integral vectors" vague (same field `fr_lat`); membership = `InJ k t N_0 false` = upper unitriangular since N_0 = k (`Ranks.N`); character = `lamJ ψ χ k t 0 k` = psi(theta_0) | lattice clause restated |
| res:P7.S6.R15.L29 | GlobalTheory.Mem.Col2.TC.clsP_tie | DEVIATION | field `ValPTied.sg` (weights of the point space = sgHC - rho, i.e. sg(τ) = σ(P^u(τ)) + m(t+1)/2 (1,...,1)) not rendered; lattice field uses local bases of Λ_pt(c) itself, not of a dual as "as in L21" said; Petersson (`ipP`) and norm (`NormPTie`) clauses only described in words | weight formula added; lattice, Petersson and norm clauses made precise (norm as (T4) of res:P14.S4.O12.D1 (TF3)) |
| res:P7.S6.R15.L30 | GlobalTheory.Mem.Col2.TC.til_ties | EXACT (stronger (d)) | `TilTied`, `TilAd`, `TilBaseLat`, `EvzTie` field by field; (d) also states the character identity of `TilX.exists_ka` | none |
| res:P7.S6.R15.L31 | GlobalTheory.Mem.Col2.TC.hermColsCh_of_forms | EXACT | `CarH` field by field (eV, fv, car0, carC, carM, sp, fr0); the paper assumes full standardness, the Lean only `StdF` (printed statement is a special case) | none |
| res:P7.S6.R15.L32 | GlobalTheory.Mem.LastGrp.levG_le_JSymG | EXACT | `JSymG`/`InJSym`/`lvSym`/`posSym`/`rSym`/`lamSym` match (J1)-(J4), lv_S, theta_S, blk_s; Lean for every embedding σ, paper for σ_0 | none |
| res:P7.S6.R15.L33 | GlobalTheory.MemXSym.memX | EXACT | `levGTop_eq` (HPar ⊓ fixCol) equals {diag(M',1)}; groups and characters via `mem_HJsym_iff_JSymG`, `lamJsym_read` | none |
| res:P7.S6.R15.L34 | GlobalTheory.Mem.Col2.OneLevel.exists_gLevH | DEVIATION | (a) lattice clause with the wording of L27 (a); otherwise `GLevH` with `HSym` groups, `lamSym` characters, `VP.fr = 1`, `FrExtFr` (which forces fr^(m) = diag(1,...,1,phi_q(pi_u)_1)) | lattice clause of (a) restated |
| res:P7.S6.R15.L35 | GlobalTheory.T.stepZeroLevel_typePrimeOrientation_frames_functionals | EXACT | `ColLevelX` field by field (piG, piG_K, piG_norm, splitG_pi, splitG_alg, frG_lat, fM_pi, fMe, fv0), for the datum at T built from pi_u and the projections of L18 | none |
| res:P7.S6.R15.L36 | GlobalTheory.T.host_primes_over_level_place | EXACT | (b) = `sameoff_gen`, (c) = `levelFunctional_eq_of_classes_related_at_place` with `AdC` (same chart for 1 <= i < m) | none |
| res:P7.S6.R15.L37 | GlobalTheory.Mem.Col2.TC.hermitian_data_at_level_prime | EXACT | `AtT` field by field ((T1) seen, (T2) disc, (T3) pr/prk/te, (T4) up/dn/dil ties with `SameOff`, (T5) levP/clsP/z0/tilG); (C1) = `Ad0S`/`AdIS`; (C3) = `SymmetricStabilizerMapCompatibility` | none |
| res:P7.S6.R15.L15 | GlobalTheory.Mem.FormSym.formsTiedSym_std | EXACT (stronger: Ch(u,0) a singleton) | (a) = shared `gl` + `CharacterCompatible` (dist, same, pow); (S1)-(S4) = `StdF` + `StdLvC` (with `StdLvPr`); (c) = level fields `glev0`, `glevM`, `lamM_eq` of `FormsTiedSym` | none |
| res:P7.S6.R15.L17 | GlobalTheory.Mem.Col2.TC.colsTiedSym_std | EXACT | `∃ C : ColsTiedSym, StdC C ∧ ∀ u, StdLvC (C.forms u)` | none |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P7.S6.R15.L27 | REPAIRED | major | (a) was justified by "the second component of a vector is determined by the first through the hermitian form", false for vectors; `exists_gLevH` proves `fr_lat` with y = `(G.sp j v h).symm (x b, 0)`. Also "(v), (vi)" of R26.L14 cited where (v) alone gives membership and character (minor). Rest checked: `val_emb_lt`, `isPtOf_mul`, `exists_lift`, `chi_eq_prod`, finite image | correct argument for (a) written; citation corrected |
| res:P7.S6.R15.L28 | REPAIRED | major | character step cited "(vi) of R26.L14" (the stabiliser clause); the character formula is in (v) (`hR.chr`, `chi_prod`). The residue isomorphism rho had no pointer (minor; `GLev0.exists_w`, dom 10). theta_0(M^{-1}) = -theta_0(M), bijection v_Gs <-> places over g0g1 checked | citation corrected; pointer added |
| res:P7.S6.R15.L29 | REPAIRED | minor | the added weight clause needed a proof sentence (`RowPar.sg_eq`, `RowTie.sgHC_eq`, `RowTie.rowPar_eq`; the three index ranges computed); "the construction of R26.L14 applies" referred to a lemma whose statement is for the steps of I, the argument being Step 1 of its proof (`RowTie.exists_cls`, dom 6) | sentence added; reference made precise |
| res:P7.S6.R15.L30 | SOUND | - | (a)-(e) checked against `til_ties`, `TilX.til_lat_eq`, `til_fv_eq`, `exists_ka`; L22 applies with ỹ_c in place of y_c δ; h(z0, γ_c x) is integral | none |
| res:P7.S6.R15.L31 | REPAIRED | minor | existence of s with rho(s) res_v(conj pi_u) = 1 asserted; Lean: `((A.eV v).1.isMaximal).exists_inv htp` | maximality of e_V(v) = ker rho now stated |
| res:P7.S6.R15.L32 | SOUND | - | Unwinding of J_sym at c = 0, (J1)-(J3) necessity and sufficiency, S_sup = theta_S checked | none |
| res:P7.S6.R15.L33 | SOUND | - | block-parabolic description, (J4) on the top family, character reading checked | none |
| res:P7.S6.R15.L34 | REPAIRED | minor | "(v), (vi)" cited for the character (it is in (v)); (b), (c): reduction to elements supported at g0g1 and character triviality off bad checked; frame commutation via (J4) checked | citation corrected |
| res:P7.S6.R15.L35 | SOUND | - | Steps 1-4 redone (pi_u annihilates B; every s in O_p acts by one integer, d o = c_o + (o - conj o) pi_u; cyclicity; comparison of kernels) | none |
| res:P7.S6.R15.L36 | SOUND | - | (a) quadratic extension; (b) local computation; (c) U_p' fixes the functional and L20 (a) | none |
| res:P7.S6.R15.L37 | REPAIRED | minor | (T5), the step the fourth pass marked INFERRED, checked against `HAt.tie_of_forms` (`Uloc_hyp` from T = 1, bad = badG; `Uloc_g` from `mem_Uloc_of_princ` with frames 1): sound, but the printed reason invoked "the congruence subgroup of the type-prime datum of F_u on Xlast", which is the level of U_pt only for the forms of L15. Diamond element s = ã^{-1}e + ã(1-e) redone; (C3) via `ga_eq_gam_mv`, `gam_ext` | (T5) now cites L34 (b) with the type-prime datum of F_u |
| res:P7.S6.R15.L15 | REPAIRED | major | Step 4 at step m-1 asserted "J = U_{β0} contains every U_β with compatible character" and "the kernel of reduction lies in every U_β" with only a pointer to `OneLevel.stepBefore_oneLevel` (dom 27), whose proof argues by `read_of_mem` at c, uniqueness of the index b, `cosetIn_of_zero_mem`, `mem_of_read` at c_0 (`hle`, `hchi`, `hker`). Not an outline otherwise: each other step cites L18-L34 or a small pointer (`ipV_norm_tie` dom 3, `bw_tie` dom 5, `exists_gLoc` dom 5) | the argument written in Step 4 |
| res:P7.S6.R15.L17 | REPAIRED | minor | Step 1 used "Step 2 of L15" (a property of the construction inside the proof of L15, not of its statement) for the pi_u-annihilation of the step-0 target module; the Lean proves it for any forms (`pi_kills` with `F.fMe`, `F.fv`), the argument of Step 1 of the proof of L35. Steps 2-4: `hermitian_data_at_level_prime`, `herm_rest_tied` (cofactor pin, base self-duality, `fvTie_of_car` from the forms' own chart ties), L35 | Step 1 now cites that argument |

No outline presented as a proof was found; no blocker. The fourth pass's L18-L37 together with the repairs above leave the proofs of L15 and L17 complete on the page.

## LEDGER REMARKS

- No remark titled "Ledger" is in the file, before or after this review. The remark carrying the label res:P7.S6.R15.Ledger (title "Where the sub-engines of L15 and L17 are proved") lists no open item; for my list (L15, L17, L27 to L37) its claim "complete on the page" is accurate after the repairs above (the step-m-1 containment in L15 was the one point not on the page). Nothing restored.
- Inherited items: none; the file cites no Ledger label of another file.

## CHANGED BY THE REFEREE

res:P7.S6.R15.L27
res:P7.S6.R15.L28
res:P7.S6.R15.L29
res:P7.S6.R15.L34

(Proofs changed without a change of statement: res:P7.S6.R15.L31, res:P7.S6.R15.L37, res:P7.S6.R15.L15, res:P7.S6.R15.L17; the proofs of L27, L28, L29, L34 were also edited.)

## REQUESTS TO OTHER FILES

- `P14_S4_f.tex`, res:P14.S4.O12.D1 (TF2): the parenthesis "with L_{b,p} corresponding, through the splitting, to the vectors with integral fr_p^{-1}-coordinates" has the same imprecision as the old L27 (a); the Lean field `fr_lat` says that the vectors of FIRST components of elements of L_{b,p} are exactly those with integral fr_p^{-1}-coordinates. Please align the wording.
- `reviews/label_index.tsv`: add res:P7.S6.R15.L18 to res:P7.S6.R15.L37 (same request as the fourth-pass editor and referee 1).
- Video check (project practice): any finished video built from Part VII should be checked against this revision. The statement changes are a corrected lattice clause (L27, L28, L34) and an added weight clause and sharper Petersson/norm clauses (L29); no statement of res:P7.S6.R15 or of L1-L26 changed.
