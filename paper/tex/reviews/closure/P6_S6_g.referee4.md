# Referee 4 report: `P6_S6_g` (independent check of the third closing pass), 9 Dec 2026

Scope: the 15 results listed (`res:P6.S6.R44.L1`-`L12`, `res:P6.S6.R44`, `rem:P6.S6.R43g.ledger`, `rem:P6.S6.R44.ledger`). Blind Lean notes: `paper/tex/build/scratch_ref4_P6_S6_g/notes.md`. Evidence: section "REFEREE 4" of `sections/P6_S6_g.evidence.md`.
Build `P6_S6_g_ref4`: OK, 55 pages, 0 undefined control sequences, 0 multiply defined labels; CRLF kept (989 of 989 lines); every `\cref` target is in the file or in `label_index.tsv` (the equation labels `eq:P14.S2.R23.Jeqv`, `eq:P6S6R42-pin` were checked in `P14_S2_g.tex`, `P6_S6_e.tex`). The two raw non-ASCII characters (`Poincaré` in the title of `res:P6.S6.R43f` and in Step 1 of the proof of `res:P6.S6.R43g`) predate the third pass and lie outside the listed results; left as they were (see requests).

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P6.S6.R44.L1 | `GlobalTheory.MiTop.BottomHypotheses` | DEVIATION | All 7 fields of `BottomHypotheses`, the 5 conjuncts of `HypothesisAtPackage`, the 14 fields of `Char3` (by citation: 5 core clauses, strict chain clause, 6 bullets of `res:P14.S4.D15.L1`(b)), the 13 fields of `IndefiniteRealisationNormalisation`, `FinX` (= (i)-(vi) of `res:P14.S2.R23.L11`), `LevelHypothesis` (Ok3, RatZ, GUnit3, GEquiv3, PrincipalLevelBijectivity, two LevType3) and the 7 auxiliary predicates of `FormsAtZero.lean` agree. Fault: one letter with two meanings. (B4) used $\mu_0,\mu_w$ for tuples of the point (`Used0 D (W.P.I.tup t)`: `μ = D.what₂.mu0 ∨ ∃ w, μ = D.what₂.muAt w`), while (L3)(iii),(iv) of the same definition use $\mu_0$ for the base twist (`X.iC (...) false A3.A.fam.μ0`, an element of the twist type) and `res:P6.S6.R44` uses $\mu_0,\mu_w$ for twists (`Bs.μ0`, `X.μ w = W.Q.Rl.mu w` of type `W.P.T`). | (B4) rewritten without the letters ("used in the sense of `res:P14.S4.D16a`: the base tuple of $\mathsf D$ or the tuple of $\mathsf D$ of some place"); Notation paragraph introduces $\mu_0,\mu_w\in\mathfrak T$ as base and place twists and identifies them with $s_0$, $s(w)$ of `res:P6.S6.R43` (checked: `UnitCoefficients` uses `c (W.Q.Rl.mu w) / c W.P.A3.A.μ0`, `FamilyServedCondition` uses `W.Q.Rl.mu w`, and `X.μ := R.mu` in `RealDat3.toCx3`). |
| res:P6.S6.R44.L2 | `GlobalTheory.MiTop.descent_eV_mem_level_alt` | EXACT | none | none |
| res:P6.S6.R44.L3 | `GlobalTheory.MiTop.exists_isShift_of_center_alt` | EXACT | none (`z ∈ GfC ∩ center`, `IsShiftOperator` field by field) | none |
| res:P6.S6.R44.L4 | `GlobalTheory.MiTop.botHyp_match_alt` | EXACT | none (`Matches` = `GfC` and `ConjLevel w⁻¹`, i.e. conjugation $g\mapsto wgw^{-1}$; `rowJ`, `rowChi` as printed) | none |
| res:P6.S6.R44.L5 | `GlobalTheory.Core.Mi.evalAll_rows` | EXACT | none (`ConjVec`, `EvalAll` with `=ᵐ[muX X]`; the row-function clause is `rowFun_evS`, which needs only `res:A.6.3`: printed under more hypotheses, harmless) | none |
| res:P6.S6.R44.L6 | `GlobalTheory.MiTop.PairingL2.pairForm_alt` | EXACT | none | none |
| res:P6.S6.R44.L7 | `GlobalTheory.MiTop.exists_linear_isometry_colForm_rTrans_of_pin` | EXACT | none (`rTrans d.a⁻¹`, $z$ arbitrary) | none |
| res:P6.S6.R44.L8 | `GlobalTheory.Core.Mi.colDict_rd_eq_colForm` | EXACT | printed "the level conditions" for the Lean `hK : X.LevelSubgroupCharacter`; the level conditions hold for every Hida setting (`level_subgroup_is_group`, `res:P14.S2.R23.L17`), so the statements are equivalent | none |
| res:P6.S6.R44.L9 | `GlobalTheory.MiTop.botRel_of_pin_of_mem_center` | EXACT | none | none |
| res:P6.S6.R44.L10 | `GlobalTheory.MiTop.anchor_pairs_alt` | EXACT | none (`PuNZ D` printed as the non-vanishing hypothesis) | none |
| res:P6.S6.R44.L11 | `GlobalTheory.MiTop.AtReal.anchor_word_alt` | EXACT | none | none |
| res:P6.S6.R44.L12 | `GlobalTheory.MiTop.colCrd_of_real_pack` | EXACT | correctly proved stronger form: the Lean statement gives some $r'_u>0$, the printed statement and proof (and the Lean proof, `refine ⟨..., 1, one_pos, ...⟩`) give $r'_u=1$ | none |
| res:P6.S6.R44 | `GlobalTheory.MiTop.miStar2_of_bot_lev_fam_served_puNZ` | EXACT | `MIstar2` = `MIUnit2` (4 clauses), `MIid`, `AuNZ`, with `fnorm` (nonsingular-inverse convention stated) and `vw w k = 0` (unit at $w$; $k\ne0$ since $\zeta\ne0$). The Lean indexes by column members `m`; the printed form indexes by words $u$ and is equivalent because every member is $y_u$ (`exists_word_heq_of_mem_dc`) and the member data are those of $P_{\mathrm{row}}$ at $y_u$ (`dc_heq_alt`). The pre-text called the twists $\mu_0,\mu_w$ "base tuple" and "tuple map"; consistent with the Lean but clashing with (B4) (row L1). | pre-text wording: "base twist", "place twists", "$t$ runs over the twists $\mathfrak T$" (no change of content) |
| rem:P6.S6.R43g.ledger | (remark) | EXACT | accurate: `botRel_of_pin_of_mem_center` is proved as `res:P6.S6.R44.L9` | none |
| rem:P6.S6.R44.ledger | (remark, now "Sources of \cref{res:P6.S6.R44}") | EXACT | accurate list of sources; the three published inputs enter as stated | none |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P6.S6.R44.L9 | REPAIRED | major | Step 1 justified bijectivity of $\mathcal D_{\operatorname{tr}_u}$ by "(B1)(ii) and (B7)". In the Lean it is the spectral-ties field `W.S.bij u` (`STiesRAlt.bij`), used through `Formalism.L2.SG.ColDict.colDict W.S.X (W.S.tr u) W.S.Y.hK (W.S.into u) (W.S.bij u)`; `FinX` (B7) is not used for it, and the only derivation from level matching, `GlobalTheory.St.colDict_bij_of_levelMatch`, needs an extra Galois compatibility of the transport. Also (minor) the application of `res:P6.S6.R43g` did not name the standard character (`hψ` from `botHyp_match_alt`) nor the source of the level conditions. Otherwise sound: Steps 1-3 match the Lean body (`per_rTrans`, `lev_multT`, `perSum_all`, `rTrans_eq_map`, `shift_swap`, `comb_integral`); computations redone. | wrong citation replaced by the clause of the spectral ties (`res:P14.S2.R30ba`); inputs of `res:P6.S6.R43g` named (`res:P6.S6.R43a`, `res:P14.S2.R23.L17`, `res:P6.S6.R44.L4`~(1)) |
| res:P6.S6.R44.L10 | REPAIRED | major | (1) had the same wrong citation "(B1)(ii) and (B7)" for surjectivity of $\mathcal D_{\operatorname{tr}_u}$ (Lean: `(W.S.bij u).2`). (3) (minor) asserted vaguely that the spectral ties "intertwine the Bessel--Poincar\'e map"; the Lean uses `(W.S.hI hF).eCu`, `W.S.colPin hF`, `(W.S.hI hF).Pu_eq` for the finiteness datum `hF = hB.fin` (B7). | (1) cites the spectral ties; (3) now states $\Pu{u}(e_{Cu}(u)\xi)=e_{HH}(P^{\mathsf D}_u\xi)$, the column pin, and derives $C_0=e_{Cu}(u)\xi$ by bijectivity |
| res:P6.S6.R44 | SOUND | minor | Step 1 used $\gamma_u(\mu_w)/\gamma_u(\mu_0)$ for conclusion (a) of `res:P6.S6.R43` (stated with $s(w)$, $s_0$) without the identification; Step 4 used the face's $a_m,X^c_m,\mathrm{Pt}_{m,t}$ as those of $P_{\mathrm{row}}$ at $y_u$ without saying so (Lean: `cols_heq` with `dc_heq_alt`, `df1_fc_eq_side3`). Assembly checked line by line against `miStar2_at_realisation_alt` (matrix $f'$, `hnorm` twice, `hvec`, pairing transfer by centrality, `linear_combination κ * hid'`) and `miStar2_of_anchored`. | identification $s(w)=\mu_w$, $s_0=\mu_0$ stated; one sentence with the two pointers added in Step 4 |
| res:P6.S6.R44.L5 | SOUND | minor | (a) cited `res:P14.S4.R14d.L7`, whose hypotheses ((a),(c) of `res:P14.S4.R14d.L1`) are not those of the lemma; `exists_conjVec` needs only `res:A.6.1`, $\iota_E=\mathrm{id}$, $\theta$ and the instance identification. (b) The integrability step did not say $n=r$ (`X.n_eq`) nor why the conclusion of `res:P6.S6.R43e.L7` is integrability of $\mathrm{ph}_v$ (Lean `phLoc g = d * star ⟪w, σ g w⟫`). Surjectivity and injectivity rest on the constructions of `res:P14.S4.R14d.L9` (a), (b), written out there for $\mathfrak t_S$ and using only level matching; acceptable as a citation of an argument on the page. | qualification and pointer `exists_conjVec` added; integrability sentence made exact |
| res:P6.S6.R44.L2 | SOUND | minor | sketch follows `descent_at_level_of_ok3_hyp` (decomposition by `Hyp.dn`, `rationality_at_level`, `range_opF_goodAt_le_range_opF_goodAt_bot`, principal-level bijectivity, `typeSp3`); $E_1$ should be $\rho_t$ of $e_{\mathrm{good},1}$ with coefficients through $\sigma_{v_0}$ (semilinearity of $j^R_t$), left as is | none |
| res:P6.S6.R44.L3 | SOUND | none | matches the Lean (`postOn_rTrL_mem_EEat_of_mem_center`, dom 4; `isMultiplicityInner_of_unit_twist_shift` at $z$ and $z^{-1}$, `ipM_eq_of_iff`) | none |
| res:P6.S6.R44.L4 | SOUND | none | matches (`tSpin` applied to `see.1`, `tSfin`, `level_subgroup_is_group`, `goodPart_le`) | none |
| res:P6.S6.R44.L6 | SOUND | none | Step 1 dichotomy and Schur argument match `pairForm_alt`, `unit_vector_line_conjugate_alt`, `LineV.line_of_eq`; Step 2 matches `inner_join`, `bR_read` (N13), `pwOf_op_ramCrd_eq_puFun`, `seeDef`, constant $\kappa_{\mathrm P}=\overline{u_S\kappa_S}\,l$ | none |
| res:P6.S6.R44.L7 | SOUND | none | matches (`toH_snd_comm`, `ram_rtr` via `exists_rtr_dia` and norm operators, `ipC_colDictL_rtr_eq`, `isometryOfInner`); final computation redone | none |
| res:P6.S6.R44.L8 | SOUND | none | Riesz vectors `rieszJ`, `span_rieszJ`, computation of `colForm_of_dec` written out | none |
| res:P6.S6.R44.L11 | SOUND | none | identical to `anchor_word_alt` (injectivity of $U$, choice of $\varphi_0$, $p\ne0$ by contradiction, final `linear_combination`) | none |
| res:P6.S6.R44.L12 | SOUND | none | matches `colCrd_of_real_pack` and `fnorm_cjv_eq_norm` (density of $\sigma_0(\LL)$, `HLatTie.metric`, `colNorm_normAt_column`) | none |

No outline was found: every step of the twelve proofs is on the page, an earlier numbered result, or a pointer to a small declaration (dominated subtrees 1 to 19) whose statement says what the sentence says.

## LEDGER REMARKS

No remark titled "Ledger" is in the file before or after this review. The former `rem:P6.S6.R44.ledger` (retitled "Sources of \cref{res:P6.S6.R44}" by the third pass) listed (a) the bottom and level hypotheses named, not defined, and (b) Steps 2-4 not reconstructed. (a) is now on the page in `res:P6.S6.R44.L1` (field by field, with citations to Parts XIII-XIV definitions); (b) is on the page in `res:P6.S6.R44.L2`-`L12` and the proof of `res:P6.S6.R44`, all checked against the Lean above. Nothing was restored. Inherited items resolved: 0 (none open on arrival).

## CHANGED BY THE REFEREE

res:P6.S6.R44.L1
res:P6.S6.R44

## REQUESTS TO OTHER FILES

- `P14_S2_g.tex`, proof of `res:P14.S2.R23.L11` (iii): it writes $\mathrm{ph}_v(g_v)=d_v\abs{\langle\xi_{0,v},\sigma_v(g_v)\xi_{0,v}\rangle}^2$; the phase function of `res:P6.S6.R43a` and the Lean `Formalism.L2.SG.ProjRows.phLoc` (`d * star ⟪w, σ (umat g) w⟫`) have no square. Please check that proof.
- `P6_S6_f.tex` / `P6_S6_e.tex`: the row form is called $\varrho_s(F)$ in `res:P6.S6.R43` and $\mathrm{rw}_s(F)$ in `res:P6.S6.R42.L1`; `res:P6.S6.R44.L11` bridges the two names. A single name would help.
- `P6_S6_g.tex` outside this scope (editors): the raw characters `Poincaré` in the title of `res:P6.S6.R43f` and in Step 1 of the proof of `res:P6.S6.R43g` should be `Poincar\'e` (ASCII rule).
