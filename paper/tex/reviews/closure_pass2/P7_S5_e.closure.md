# Closure report (Pass 2): P7_S5_e (unit P7.S5.R19, "Local models for twisted tuples")

Build: `OK P7_S5_e_g pages=44` (post-referee; Pass 1 baseline: 29; `+15` pages), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 9pt); every `\cref`/`\Cref` (85 unique targets) resolves to this file (34 local labels) or to `label_index.tsv` (`Missing refs: []`). Ledger remarks: 6 before, 5 after (`res:P7.S5.R19.L12.ledger` removed; `L2.ledger`, `L5.ledger`, `L6.ledger`, `L11.ledger`, and `res:P7.S5.R19.ledger` narrowed to what remains open).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| `res:P7.S5.R19.L2.ledger` | chain-chart input & site joints assembly (`trueColumn_exists_chainCharts_kernelData_forms`, `jointsAtSplitUnramifiedPlaces_of_chainCharts`) | 4 + 5 | intermediate lemma `res:P7.S5.R19.L13` added showing exact chain (good charts, adelic tie, site data, labels, twists, sharp forms, frame spans); leaf chart/site proofs kept in `L2.ledger` |
| `res:P7.S5.R19.L5.ledger` | adelic character laws (iv) (`adelicChainDatum_characterLaws_jointKernel` / `adLawAt_xiAd`) | 4 + 5 | intermediate lemma `res:P7.S5.R19.L14` added decomposing the 13 laws across the three step regimes `i < m-2`, `i = m-2`, `i = m-1`; leaf constructions (`xiAd`, `muOf`) and (1)–(4) proofs kept in `L5.ledger` |
| `res:P7.S5.R19.L6.ledger` | unfolding frame datum & `(Pair)`, `(Move)`, `(Away)`, `(Scal)`, `(Law)`, `(LawIn)`, `(Xi)` in `D2`~(c) | 4 | unfolded `fd`, `xi^{mov}`, `ex`, `sc_0`, `sc_G`, `(Pair)`, `(Move)`, `(Away)`, `(Scal)`, `(Law)`, `(LawIn)`, `(Xi)` cleanly in `res:P7.S5.R19.D2`~(c) |
| `res:P7.S5.R19.L6.ledger` | `(Pair)` & `(Scal)` (`kernelSite_latticeTuplePairs_admissible`, `kernelSite_seriesScalar_pow_integral`) | 4 | fully proved in `res:P7.S5.R19.L15` (removed from `L6.ledger`) |
| `res:P7.S5.R19.L6.ledger` | `(Move)` (`kernelSite_arithmeticGroup_moves_frames`) | 4 + 5 | assembly proved in `res:P7.S5.R19.L16`; leaf rational-move lemmas (`moveBy_zero/succ/scal`, 21 decls) kept in `L6.ledger` |
| `res:P7.S5.R19.L6.ledger` | `(Away)` (`kernelSite_series_independent_away_from_place_over_p`) | 4 + 5 | assembly proved in `res:P7.S5.R19.L17`; leaf unit/congruence/scalar lemmas kept in `L6.ledger` |
| `res:P7.S5.R19.L6.ledger` | `(Law)`, `(LawIn)` & `(Xi)` (`kernelSite_law_and_fixedCoordinateStabiliserLaw`) | 4 + 5 | `(Law)` and `(LawIn)` fully proved and `(Xi)` assembled in `res:P7.S5.R19.L18`; leaf split-place volume/theta lemmas kept in `L6.ledger` |
| `res:P7.S5.R19.L6.ledger` | `(Del_j)` (`kernelSite_frameValues_all_steps_lt_m`) | 4 + 5 | 4-step chain proved in `res:P7.S5.R19.L19`; leaf frame-degree/transport/contraction lemmas kept in `L6.ledger` |
| `res:P7.S5.R19.L11.ledger` | `(A2)`, `(A2b)`, `(A3)` from `(CM2)` (`first_kernel_law_global_small`) | 4 + 5 | 3-step chain proved in `res:P7.S5.R19.L20` (citing `P7.S5.R20.D1`, `P7.S5.R20.L6`, `P7.S5.R20.L5,L7--L10`, and `P7.S5.R11.L15`); hyperbolic/frame leaves kept in `L11.ledger` |
| `res:P7.S5.R19.L11.ledger` | `(A3b)`, `(A4)`, `(A5)`, `(A5b)`, `(A6)`, `(A8)` | 4 | fully proved in `res:P7.S5.R19.L21` (removed from `L11.ledger`) |
| `res:P7.S5.R19.L11.ledger` | `(A2c)` and `(A9)` | 4 + 5 | assembled in `res:P7.S5.R19.L21`; leaf curve-series & vanishing bound (`beProp_ofA`, `adm11OfBeProp`) kept in `L11.ledger` |
| `res:P7.S5.R19.L11.ledger` | `(A7)` (`pending_tuple_admissible`) | 4 + 5 | assembly from shape/branching/span proved in `res:P7.S5.R19.L22`; 9 leaf shape/branching/span identities kept in `L11.ledger` |
| `res:P7.S5.R19.L12.ledger` | Steps 1–2 of `L12` (`lowAt_of_placeCofactorValuationLowerBound`, `exists_letterCoordinates_series_onePlace`) | 4 | **RESOLVED IN FULL** via `res:P7.S5.R19.L23` and `res:P7.S5.R19.L24`; `res:P7.S5.R19.L12.ledger` **REMOVED** |
| `res:P7.S5.R19.ledger` | theorem summary Ledger | 4 + 5 | updated: (b)(1) and (b)(2) now proved in full; (a) and (c) narrowed to the remaining leaf items of `L2`, `L5`, `L6`, `L11` |

## CHANGED OR ADDED RESULTS

- `res:P7.S5.R19.D2` — changed: unfolded part `(c)` completely (frame datum `fd`, `xi^{mov}`, `ex`, `sc_0`, `sc_G`, `(Pair)`, `(Move)`, `(Away)`, `(Scal)`, `(Law)`, `(LawIn)`, `(Xi)`).
- `res:P7.S5.R19.L13` — added: Chain-chart inputs and joints from chain charts at true columns (intermediate chain for Step 3 of `L2`; first Lean roots `GlobalTheory.T.trueColumn_exists_chainCharts_kernelData_forms`, `GlobalTheory.Port.jIn_nonempty_true`, `GlobalTheory.T.jointsAtSplitUnramifiedPlaces_of_chainCharts`).
- `res:P7.S5.R19.L2` — changed: Step 3 rewritten to invoke `res:P7.S5.R19.L13`.
- `res:P7.S5.R19.L2.ledger` — changed: narrowed to the 5 leaf chart/site constructors (`trueColumnChoice_goodCharts_every_stage`, `trueColumn_kernelData_compatible_stepCharts`, `comparison_data_statements_at_site`, `step_zero_level_statements_of_joint`, `formsSharpAt_of_pins`).
- `res:P7.S5.R19.L14` — added: Adelic character laws of a joint kernel (intermediate chain for `(iv)` of `L5`; first Lean root `GlobalTheory.T.adelicChainDatum_characterLaws_jointKernel`).
- `res:P7.S5.R19.L5` — changed: part `(iv)` proof rewritten to invoke `res:P7.S5.R19.L14`.
- `res:P7.S5.R19.L5.ledger` — changed: narrowed to the constructions of `\xi_{ad}` and `\mu_T` and the 10 intermediate theorems in `L14`~(1)–(4).
- `res:P7.S5.R19.L15` — added: The conditions `(Pair)` and `(Scal)` at a kernel site (proved in full; Lean roots `GlobalTheory.T.kernelSite_latticeTuplePairs_admissible`, `GlobalTheory.T.kernelSite_seriesScalar_pow_integral`).
- `res:P7.S5.R19.L16` — added: The condition `(Move)` at a kernel site (assembly proved; Lean root `GlobalTheory.T.kernelSite_arithmeticGroup_moves_frames`).
- `res:P7.S5.R19.L17` — added: The condition `(Away)` at a kernel site (assembly proved; Lean root `GlobalTheory.T.kernelSite_series_independent_away_from_place_over_p`).
- `res:P7.S5.R19.L18` — added: The laws `(Law)`, `(LawIn)` and `(Xi)` at a kernel site (`(Law)`, `(LawIn)` proved in full, `(Xi)` assembled; Lean root `GlobalTheory.T.kernelSite_law_and_fixedCoordinateStabiliserLaw`).
- `res:P7.S5.R19.L19` — added: The kernel difference identity `(Del_j)` at a kernel site (4-step chain; Lean root `GlobalTheory.T.kernelSite_frameValues_all_steps_lt_m`).
- `res:P7.S5.R19.L6` — changed: proofs of `(2)`, `(4)`, `(5)` rewritten to invoke `L15`–`L19`.
- `res:P7.S5.R19.L6.ledger` — changed: narrowed strictly to the remaining leaf theorems in `L16`–`L19`.
- `res:P7.S5.R19.L20` — added: The first kernel law at small inert primes under `(CM2)` (3-step chain for `(A2)`, `(A2b)`, `(A3)`; Lean root `Formalism.L2.KerInert.KGLt.first_kernel_law_global_small`).
- `res:P7.S5.R19.L21` — added: The admissibility clauses `(A2c)`, `(A3b)`, `(A4)`, `(A5)`, `(A5b)`, `(A6)`, `(A8)` and `(A9)` (`(A3b)`, `(A4)`, `(A5)`, `(A5b)`, `(A6)`, `(A8)` proved in full).
- `res:P7.S5.R19.L22` — added: Tuple admissibility `(A7)` from the shape and branching identities (assembly proved; Lean root `Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible`).
- `res:P7.S5.R19.L11` — changed: proof rewritten to invoke `L20`–`L22`.
- `res:P7.S5.R19.L11.ledger` — changed: narrowed to the remaining leaf theorems for `(A2)/(A2b)/(A3)`, `(A2c)/(A9)`, and `(A7)`.
- `res:P7.S5.R19.L23` — added: From one-place jet valuations to `Low` (proved in full; Lean root `GlobalTheory.T.lowAt_of_placeCofactorValuationLowerBound`).
- `res:P7.S5.R19.L24` — added: Orbit theta expansions in letter coordinates at a single place (proved in full; Lean root `GlobalTheory.T.exists_letterCoordinates_series_onePlace_alt`).
- `res:P7.S5.R19.L12` — changed: Steps 1 and 2 rewritten to prove the full lower bound via `L23` and `L24`; `res:P7.S5.R19.L12.ledger` **removed**.
- `res:P7.S5.R19.ledger` — changed: updated status (`(b)` now completely proved; `(a)` and `(c)` relative only to the narrowed leaf Ledgers of `L2`, `L5`, `L6`, `L11`).

## STILL OPEN

- `res:P7.S5.R19.L2.ledger`: 5 leaf chart/site theorems inside Step 3 of `L2` (`L13`): `trueColumnChoice_goodCharts_every_stage` (36), `trueColumn_kernelData_compatible_stepCharts` (70), `comparison_data_statements_at_site` (171), `step_zero_level_statements_of_joint` (25), `formsSharpAt_of_pins` (22); entry point `GlobalTheory.Svd.jointsAt_all_std`.
- `res:P7.S5.R19.L5.ledger`: constructions of `\xi_{ad}`, `\mu_T` and 10 leaf theorems inside `L5`~(iv) (`L14`): `chartPoints_exist_and_classPoints_representatives` (95), `finiteDatum_dependsOnlyAtBadPlaces_firstCoupledStep` (81), `stepCharacterLaws_normOneIdeles_of_kernelChain` (64), `finiteDatum_dependsOnlyAtBadPlaces_matrixStep` (58), `lastStep_adelicDatum_level_equivariance` (54), `ptAway_top` (52), `adelicDatum_level_equivariance_first_coupled_step` (46), `adelicDatum_invariance_support_kernelChain` (46), `finiteAdelicDatum_rationalInvariance_of_kernelChain` (44), `finiteDatum_levelEquivariance_at_matrixSteps` (28); entry point `GlobalTheory.T.exists_adelicDatum_with_laws_at_joint`.
- `res:P7.S5.R19.L6.ledger`: leaf theorems in `L16`–`L19`: `(Move)` `moveBy_zero/succ/scal` (21); `(Away)` `two_units_at_place_uniformizing_idele` (31), `eqOffPrime_kernelLattices_of_agreeAway` (22), `kernelSite_scalars_agree_awayFromPlace` (35); `(Xi)` `homLattice_volume_completion_splitPlace` (72), `kernelTheta_relation_of_indicator_relation_split` (39), `model_at_split_places_holds` (56); `(Del_j)` `movedForms_operator_degrees_at_kernelSource` (98), `transportedFramePolynomial_complex_values_at_point` (23), `equiv_frame_b` (41), `kernelSite_contractionIdentity_operatorHalf` (204); entry point `GlobalTheory.TwV.admissible_at_each_site`.
- `res:P7.S5.R19.L11.ledger`: leaf theorems in `L20`–`L22`: `(A2)/(A2b)/(A3)` `frameHypLt_of_lat` (84), `hyperbolic_of_orthogonal` (30), `admissible_second_of_variant` (19), `admissible_third_of_second_eleventh` (28) (curve dictionary and inert integrality under `(CM2)` are proved in `res:P7.S5.R20.L6` and `res:P7.S5.R20.L5,L7--L10`); `(A2c)/(A9)` `beProp_ofA`, `adm11OfBeProp` (33); `(A7)` 9 shape/branching/span identities (`frame_edge_identity_holds`, `branching_target_identity`, `frame_shape_identity_holds`, `lattice_shape_middle_holds`, `lattice_shape_unit_holds`, `lattice_span_normal_holds`, `xSpan`, `xPair`, `tgt_bidet`); entry point `GlobalTheory.TwV.Lt.inert_theta_admissibility_of_complex_multiplication`.
- `res:P7.S5.R19.ledger`: theorem summary Ledger — `(b)` (`(1)` and `(2)`) is now proved in full; `(a)` and `(c)` remain relative to the narrowed leaf items of `L2`, `L5`, `L6`, `L11`.

## APPENDIX A REQUESTS

*(Carried forward from Pass 1; no new Appendix A requests in Pass 2.)*

1. **Extension of embeddings into algebraically closed fields; the complex and p-adic complex fields.** (a) Let $L/K$ be an algebraic extension of fields and $\sigma\colon K\to\Omega$ a field embedding into an algebraically closed field $\Omega$. Then $\sigma$ extends to a field embedding $L\to\Omega$. (b) Let $p$ be a prime, $\Qbar$ the algebraic closure of $\Q$ in $\C$ and $\C_p$ the completion of an algebraic closure of $\Q_p$. Every field embedding $\lambda\colon\Qbar\to\C_p$ extends to a field isomorphism $\iota\colon\C\to\C_p$. (Proof of (b): $\C$ and $\C_p$ are algebraically closed of characteristic $0$ and of transcendence degree $2^{\aleph_0}$ over $\Qbar$ and over $\lambda(\Qbar)$; a bijection of transcendence bases extends $\lambda$ to the purely transcendental extensions, and (a) extends this to the algebraic closures.) Reference: S. Lang, *Algebra*, Chapter V, section 2 (extension of embeddings) and Chapter VIII, section 1 (transcendence bases). Used in `P7.S5.R19.L5` (i) and `P7.S5.R19.L6` (6).
2. **Unramified complete discrete valuation rings in C_p.** Let $p$ be a prime and $W$ a complete discrete valuation ring with uniformiser $p$ and finite residue field with $p^n$ elements (so $W$ is isomorphic to the Witt vectors $W(\F_{p^n})$). Then: every element $x$ of $W$ is uniquely $\sum_{i\ge0}p^i\tau(x_i)$ with Teichm\"uller representatives $\tau(y)=\lim_k y^{p^{kn}}$ ($\tau(y)^{p^n}=\tau(y)$); every ring homomorphism $\phi\colon W\to\C_p$ with $\abs{\phi(x)}\le 1$ for all $x$ takes values in the closure $W(\overline\F_p)$ of the ring of integers of the maximal unramified extension of $\Q_p$ in $\C_p$; and $\phi$ carries the Frobenius automorphism of $W$ (the lift of $y\mapsto y^p$) to the Frobenius automorphism of $W(\overline\F_p)$. Reference: J.-P. Serre, *Local Fields*, Chapter II, sections 4 (multiplicative representatives) and 5 (Witt vectors). Used in `P7.S5.R19.L5` (i).

## REQUESTS TO OTHER FILES

*(Carried forward and updated from Pass 1.)*

- `P16_S13_a.tex` (table of results and Lean roots, Appendix B): add `res:P7.S5.R19.L12` (`GlobalTheory.T.local_model_bound_place_over_second_embedding`) and the 12 new intermediate lemmas `res:P7.S5.R19.L13` to `res:P7.S5.R19.L24` with their first Lean roots.
- `P7_S7_j.tex`, `res:P7.S7.R41a.D3`: the preamble says "In (A2) to (A11)" while the clauses are labelled (A1) to (A9) (with (A2b), (A2c), (A3b), (A5b)); it should read "In (A2) to (A9)".
- `P6_S2.tex`, `res:P6.S2.R08.ledger` item (2): the injections for the twisted chains are written in `res:P7.S5.R19.L3` (unchanged from Pass 1).
- `P7_S5_f.tex`, `res:P7.S5.R20.L2.ledger`: the shape verification references `P7.S5.R20.L2` directly from `P7.S5.R19`. Note also that `P7.S5.R19.L20` uses only `P7.S5.R20.D1` (`CurveDict`, `(Int)`) to avoid any circular dependency with `P7.S5.R20.L1`.
- `P14_S2_j.tex`, `res:P14.S2.R31b` and `rem:P14.S2.R31b.ledger`: the records of column inputs (`Ok`, `TC.Laws`, pins, `ColT`, `ColPin`) remain used by `P7.S5.R19.D4`, `L2`, `L3`, `L13` and are not unfolded in `P7_S5_e.tex`.

## EDITORS' ITEMS

- Carried forward from Pass 1: Disagreements 4 / review finding 5 (forward references) dismissed for this file (all 80 `\cref`/`\Cref` calls resolve); review finding 21 (W9 process) dismissed.
- Review finding 4 (unfinished proof, ledgered subtrees): substantially resolved in Pass 2 — `L12.ledger` completely eliminated (`L23`, `L24`); `(Pair)` and `(Scal)` (`L15`), `(Law)` and `(LawIn)` (`L18`), `(A3b)`, `(A4)`, `(A5)`, `(A5b)`, `(A6)`, `(A8)` (`L21`) proved in full; assemblies and intermediate chains written for `L2` Step 3 (`L13`), `L5`~(iv) (`L14`), `(Move)` (`L16`), `(Away)` (`L17`), `(Xi)` (`L18`), `(Del_j)` (`L19`), `(A2)/(A2b)/(A3)` (`L20`), `(A7)` (`L22`), leaving only leaf items in 4 Ledgers plus the theorem summary Ledger.
- Review finding 6 (statement pass of `D2`~(c) records): partially repaired in Pass 2 — unfolded `fd` (`kerN`, `trG`, `dt`, `frM`), `xi^{mov}`, `ex`, `sc_0`, `sc_G`, `(Pair)`, `(Move)`, `(Away)`, `(Scal)`, `(Law)`, `(LawIn)` and `(Xi)` in `res:P7.S5.R19.D2`~(c); column-input records of `P14.S2.R31b` remain requested there.
- Strict Statement Rule & Style Hygiene (Pass 2): audited all added/changed statements (`D2`~(c), `L13`–`L24`) against `rhq.py sig`/`src`, replaced raw Lean syntax (`\mathrm{Fin}`) with mathematical notation in `L24`, made truncated-to-0 Young-diagram lengths explicit in `L23`, eliminated all local symbol collisions with `macros.tex` fixed letters, removed `\LeanRef` from all non-routine/open leaf claims (keeping `\LeanRef` strictly on verified routine declarations), and resolved all 22 overfull boxes > 10pt down to `0` (`max 9pt`).
