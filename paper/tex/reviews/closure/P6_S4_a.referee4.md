# Referee 4 report: P6_S4_a (units P6.S4.R02, P6.S4.R02a, P6.S4.R03, P6.S4.R04)

Independent referee (Claude), 9 Dec 2026. Scope: the 18 results listed for this file. Statements were audited blind (Lean unfolded first, then compared with the printed text); proofs were read against the Lean proof bodies with the outline test. Lean evidence is in `sections/P6_S4_a.evidence.md`, section "REFEREE 4". Build `P6_S4_a_ref4`: OK, 62 pages, 0 undefined control sequences, 0 multiply defined labels, 223 undefined references (all to labels of other files present in `label_index.tsv`; 0 dangling `\cref` targets), 0 non-ASCII characters, 861/861 CRLF line ends.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S4.R02.L12` | `GlobalTheory.T.realThetaCorrespondence_upwardPair_both_directions` | DEVIATION | (a) gave the zeta law only for covolume-one inner products; Lean `ZetaSource` gives it for every Haar measure and every fundamental domain (weaker printed form, still true). (b) matches `RulePar`/`Rule` (`pos`, `pos'`, `IsParam`, `down`, `line`, `NoLow`) under `ArchimedeanRallisUpDownLine`, `Fourth`, `Fifth`. | (a) now states the zeta law for $\int_{\mathcal F}\varphi\overline{\varphi'}\,d\mu$, every Haar $\mu$ on $\mathbb W(\A_F)$ and every measurable fundamental domain $\mathcal F$ of $\mathbb W(F)$. |
| `res:P6.S4.R02.L13` | `GlobalTheory.T.exists_realIntertwiners_upwardThetaPair` | EXACT | -- | none |
| `res:P6.S4.R02.L14` | `GlobalTheory.T.evenThetaStep_realZeta_nonvanishing` | EXACT | Correctly proved stronger form: "smooth" $K$-finite vectors and the integrability of $z$ (implied by the non-zero Bochner integral) are proved in the proof. | none |
| `res:P6.S4.R02.L15` | `GlobalTheory.EvenOnto.UpLift.upSpan` | EXACT | -- | none |
| `res:P6.S4.R02.L16` | `GlobalTheory.T.evenRankThetaChain_weilDatum_extends_to_step` | EXACT | -- | none |
| `res:P6.S4.R03.L6` | `GlobalTheory.SW.kernel_identity` | EXACT | Checked against `IsSystem` (S1)--(S9), `InvFam`, `kern`, `thP`, `thA`, `classSum`, `Vset`, `DH`, `wt`, `rowHighest`, `wtOf`, `Data`. | none |
| `res:P6.S4.R03.L7` | `GlobalTheory.SW.kern_reproducing` | EXACT | Correct combination of `kern_reproducing` (b) with `thin_slab` and `kern_integrableOn_slab` (a) under one $\delta_1$ (minimum of the three). | none |
| `res:P6.S4.R03.L8` | `GlobalTheory.SW.SpanMain.theta_span` | EXACT | `IsForm`, `InSpan` match. | none |
| `res:P6.S4.R03.L9` | `GlobalTheory.SW.level_theta_span` | EXACT | `Level`, `Level.grp`, `lats`, `sh`, `Red`, `phi`, `dat`, `IsVac`, `projA`, `unitv` match (requiring $v_0(L)\in\mathrm{SB}$ for all $L$ rather than for $L\in\mathcal L_{\mathcal D}$ only is immaterial). | none |
| `res:P6.S4.R03.L10` | `GlobalTheory.T.mem_span_thetaSeries_of_boundedHolomorphic` | WRONG | The matching frame context required "$\kappa_0=2\xi_0$" with $\xi_0$ read as the field of $\mathsf X$; Lean `Match.ka : X.κ0 = 2 * D.host.xi0` uses the host's imaginary element (one letter with two meanings; the printed hypothesis is a different one). All other hypotheses match. | Context paragraph: $\kappa_0=2\xi_0^{\mathsf P}$, $\xi_0^{\mathsf P}$ the host's imaginary element (as in `res:P4.S3.R11`), not the $\xi_0$ of $\mathsf X$. |
| `res:P6.S4.R03.L11` | `GlobalTheory.AdSpan.span_std` | WRONG | Same context defect as L10; otherwise exact (`ContT`, `IsAA`, `IsThPVecOf`, `LowKilled` with $d<c$, `torAt`, `revB`). | Same fix. |
| `res:P6.S4.R02.L10` | `GlobalTheory.T.even_theta_step_adjoint_nonzero_transferred_params` | EXACT | Main statement = `StepUp` under the Appendix A hypotheses (combination as in `GlobalTheory.EvenOnto.even_surjective_of_representatives`); the parenthetical abstract form is the first root, stated informally. | none |
| `res:P6.S4.R02.L7` | `GlobalTheory.T.core_chain_pre_steps_exist_of_depth_congruence` | EXACT | Root assumes `DepFixed`, which `GlobalTheory.T.dependence_fixed` proves unconditionally; (i)--(v) match `PreStep`, `Exch`, `Dep`. | none |
| `res:P6.S4.R02.L5` | `GlobalTheory.T.core_chain_composites_exist_lift_combinations` | EXACT | `DepFixed` proved; `CoreModels` from `res:A.6.1` (`coreModels_of_upq`); `ChainEx`, `Below` match. | none |
| `rem:P6.S4.R02a.ledger` | -- (remark) | EXACT | Users of `level_theta_span` and of the three roots of `res:P6.S4.R02a` confirmed with `rhx.py users`. | none |
| `rem:P6.S4.R03.ledger` | -- (remark) | WRONG | Claimed item (i) (the proof of `res:P6.S4.R03.L5`) fully resolved; Step 1 of the proof of `res:P6.S4.R03.L11` is not on the page (see PROOF REVIEW). | Rewritten: resolved with one exception, recorded in `rem:P6.S4.R03.L11.ledger`. |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| `res:P6.S4.R02.L12` | SOUND | -- | (a) is the dual-parameter case of the proof of `res:P6.S3.R03`~(b) (`upPair_down`); (b) `pairPar_of_upPair`, `rulePar_of_pairPar`, exchange `realThetaRule_exchange_pair_members` (17 decls). | none |
| `res:P6.S4.R02.L13` | SOUND | minor | Adjoint step points to `localFockIntertwiner_adjoint_exchangedPair` (56 decls); the phrase "the isometry being symmetric in its two arguments" is loose (the adjoint exists by the clause `adj` of `LocIt`). | none |
| `res:P6.S4.R02.L14` | SOUND | -- | Follows `realZeta` line by line ($s_1=0$, factorisation, Haar product, bound by `realMatrixCoeff_fockVectors_le_doublingHeight_pow`). | none |
| `res:P6.S4.R02.L15` | SOUND | -- | Follows `upSpan` / `liftUp_stage_span`; Steps 3--5 of `res:P6.S3.R05.L1` are general given the rules of L12 (b) (`PairLifts` takes `RulePar` as hypothesis). | none |
| `res:P6.S4.R02.L16` | SOUND | -- | Follows `stepEx`. | none |
| `res:P6.S4.R03.L6` | SOUND | minor | Step 3 cites `res:A.5.4` (adelic Siegel--Weil) for the class-sum form $D(Z,0,0)=0$; the translation to class sums is standard but not written. | none |
| `res:P6.S4.R03.L7` | SOUND | minor | Integrability on a thin slab for $\mathsf N\ge2\mathsf r$ asserted with pointer `kern_integrableOn_slab` (40 decls) and its reason named. | none |
| `res:P6.S4.R03.L8` | SOUND | -- | Neumann inversion, reproducing formula, unfolding and the finite-dimensional dualisation (no termwise integrability needed) checked; $\Delta$ acts freely on frames. | none |
| `res:P6.S4.R03.L9` | SOUND | -- | (S5): overlap $[L':L\cap L']^{-\mathsf N/2}$, count $\le d_0^{2\varrho_0}$ (`card_selfDual_le`), tail $\pi^2/6-1<0.65$ re-checked; (S7)--(S9) sketched with pointers of 7 to 27 decls. | none |
| `res:P6.S4.R03.L10` | SOUND | -- | Steps follow `mem_span_thetaSet_of_holUpTo`; pointers of 2 to 54 decls, each step described. | none (statement fixed, see above) |
| `res:P6.S4.R03.L11` | OPEN | blocker | Step 1 (the theta-pair finite vector is $\omega(k_0,1)\,\mathrm{uVec}(\mathcal D,f')$ for a level datum $\mathcal D$ with $J\equiv1$ at $P_g$, and level reduction in $J$ gives the level of (iv)) is asserted with pointer `thetaLiftFiniteVector_eq_translate_levelDatum` (309 decls, through `lift_level_datum`, 250); $J$, $\lambda_{\mathcal D}$, $\beta$, $w$ are not given and the coset-sum identity for the function of `res:P6.S6.R08.D2`~(j), (P2) is not argued. Steps 2--4 are sound. | Sentence added at the end of Step 1; `rem:P6.S4.R03.L11.ledger` added directly after the proof (items (a)--(e), entry points and sizes). |
| `res:P6.S4.R02.L10` | SOUND | minor | Adjoint, adjointness, non-vanishing (Rallis inner product formula `res:P4.S4.R03`~(c), hypotheses as in `upNe_of_heckeForm`), value, parameter all on the page; `res:P6.S6.R42a.L2`--`L4` applied "by the same proofs" (short, generic proofs; the needed stage properties are named). Parenthetical abstract form informal. | none |
| `res:P6.S4.R02.L7` | SOUND | -- | Unchanged proof; follows `preOK`; pointers 6 to 55 decls with the key reasons stated; (iv) eigencharacter argument written. | none |
| `res:P6.S4.R02.L5` | SOUND | -- | (C1)--(C7) and the induction checked against `chainEx`; $\mathrm{io}_p(y)(\mathrm{It}(\phi)w)=\mathrm{dn}_\kappa(\tilde\vartheta_\phi,y(w))$ re-derived. | none |
| `res:P6.S4.R02.L11` | SOUND | minor | Steps 1--5 follow `kfinSpan_le_span_it`; the irreducibility used in Step 5 is under the Lie algebra alone (fine since $K_\tau$ is connected). | none |
| `res:P6.S4.R03.L5` | SOUND | -- | Reduction to L11 follows `value_mem_span` / `span_any`; inherits the open Step 1 of L11. | none |
| `rem:P6.S4.R02a.ledger` | SOUND | -- | Accurate. | none |
| `rem:P6.S4.R03.ledger` | REPAIRED | major | Claimed complete resolution of item (i). | Rewritten (see STATEMENT AUDIT). |

## LEDGER REMARKS

- Before this review the file had 0 remarks titled "Ledger". After it: 1, `rem:P6.S4.R03.L11.ledger`, directly after the proof of `res:P6.S4.R03.L11`.
- Restored: the open part of the former item (i) of `rem:P6.S4.R03.ledger` (which the third pass had converted into a "Note" claiming full resolution). What remains: Step 1 of the proof of `res:P6.S4.R03.L11`, i.e. the construction of a level datum $\mathcal D$ (ideal $\prod_{\mathfrak P\in P_g\cup Q}\bar{\mathfrak P}$, group $J\equiv1$ modulo $\bar{\mathfrak P}$ for $\mathfrak P\in P_g$, weights $\mathrm{dat}_{\mathcal D}$ equal to the character weights of `res:P6.S6.R08.D2`~(j), (P2)), of $k_0$, the $\bar e$-lattice and the base vacuum $f'$, the coset-sum identity giving $f=\omega(k_0,1)\,\mathrm{uVec}(\mathcal D,f')$, and the level compatibility (e). Entry points: `GlobalTheory.T.thetaLiftFiniteVector_eq_translate_levelDatum` (about 309 dominated declarations), `GlobalTheory.LiftLevel.lift_level_datum` (250), `GlobalTheory.T.conjugatePlaces_liftLevelDatum_eq` (68), `GlobalTheory.T.liftVectorDatum_eq_sum_levelClassIndicators` (44), `GlobalTheory.T.hermitianThetaLevelGroup_stabilizes_selfDualLatticeFrame` (41). Why open: it is adelic lattice bookkeeping of about 250 declarations that could not be written out and checked in this run.
- `rem:P6.S4.R03.ledger` (Note) corrected to point to the new Ledger; its label is kept (cited by `P14_S2_k.tex`, `P6_S5_a.tex`).
- `rem:P6.S4.R02a.ledger`: not a Ledger remark; accurate.
- Inherited items resolved in this run: none.

## CHANGED BY THE REFEREE

res:P6.S4.R02.L12
res:P6.S4.R03.L10
res:P6.S4.R03.L11
rem:P6.S4.R03.ledger
rem:P6.S4.R03.L11.ledger

(L10 and L11 through the paragraph "Adelic matching context", which defines their hypotheses; their own text is unchanged except one sentence added to Step 1 of the proof of L11.)

## REQUESTS TO OTHER FILES

- `P14_S2_k.tex` (cites `rem:P6.S4.R03.ledger`) and `P6_S5_a.tex`: the proof of `res:P6.S4.R03.L5`, hence of `res:P6.S4.R03`, still has one open step, now recorded in `rem:P6.S4.R03.L11.ledger`; citations that describe the theta-span theorem as completely proved on the page should mention it.
- Whoever writes Step 1 of `res:P6.S4.R03.L11` will need the definitions of $\omega_K$, $\omega_Q^{(-1)}$, $\mathrm{frAdj}$ and of the $\bar e$-place model from `res:P6.S6.R08.D2`~(j); a short lemma there stating the coset-sum form of the (P2) function would make the step direct.
