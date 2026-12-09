# Statement audit C2P11_b

Scope: 31 results in `P11_S2_d`, `P11_S2_e`, `P11_S2_f`, `P11_S4_a`, `P11_S4_b`. Each printed statement was compared with the first Lean root on its `\Lean` line (signature and source read with `analysis/rhq.py`; structures unfolded where the verdict depends on them). Verdicts: EXACT (same, or a correctly proved stronger form), DEVIATION (differs but true), WRONG (false, ill-defined, or not what Lean proves), NOT CHECKED.

Totals: 21 EXACT, 3 DEVIATION, 5 WRONG, 2 NOT CHECKED. 8 statements corrected. 4 Ledger remarks added (3 in `P11_S2_e`, 1 in `P11_S4_a`; none needed in `P11_S4_b`, see below).

Convention used for "standing" hypotheses: a printed statement that carries extra global hypotheses not used by the Lean root (for example (LTD)/(LEC), period-datum properties, or "assume K unramified" where Lean allows any K) counts as EXACT when it includes everything the Lean proof needs. A dropped hypothesis or a claim stronger than what Lean proves is a fault.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| R17.L8 | `GlobalTheory.T.ses_lattice_trivial_quotient` | EXACT | (LTD), (LEC) are not used by the root (standing) | none |
| R17.L9 | `GlobalTheory.PushCob.push_coboundary` | DEVIATION | `ι(A_inf)` in (a) is not defined anywhere before; in this file `ι` already names a map of lattice pairs. Lean: `ιB (ιA a)`, the image of `A_inf` under `ι_A` followed by `inc`. (b): Lean also bounds the cocycle, which follows from compactness | (a): sentence defining `ι(A_inf)` as `inc(ι_A(A_inf)) ⊆ B_dR` (`res:P0.S1.R09.D2` (2)) |
| R17.L10 | `GlobalTheory.ExpDef.expStar_existsUnique` | EXACT | standing period-datum properties are superfluous | none |
| R17.L11 | `GlobalTheory.T.coboundary_bcris_of_dualExponential_zero` | EXACT | – | none |
| R17.L5 | `GlobalTheory.T.crystalline_extension_class_bound` | EXACT | `admitted` follows from LTD+LEC (`ties_and_inputs_of_duality_euler`) | none |
| R25.L10 | `Formalism.MainNotions.N.Ln34.frame_pf` | EXACT | – | none |
| R25.L11 | `Formalism.MainNotions.N.Ln34.modell_pf` | DEVIATION | in the exponent recursion the letter `k` is bound twice ("for some k" and "every k with Q^k y ∈ N(T)") | first one renamed `k_0` |
| R25.L12 | `Formalism.MainNotions.N.Ln34.modelflink_pf` | EXACT | statement matches; proof uses (S3) of R25.L6 (needs (A8), (E)) | Ledger added after the proof |
| R25.L13 | `Formalism.MainNotions.N.Ln34.u1link_pf` | EXACT | – | none |
| R25.L14 | `Formalism.MainNotions.N.Ln34.RankLink.rank_link_holds` | EXACT | – | none |
| R25.L15 | `Formalism.MainNotions.N.Ln34.DescentValuation.down_of_models` | EXACT | statement matches; proof uses (S1), (S6) of R25.L6 (need (E)) | Ledger added after the proof |
| R25.L8 | `Formalism.MainNotions.N.Ln34.univlink_pf` | EXACT | statement matches Lean ((A1)–(A4), (A7), (dR), (Di)); proof applies results needing (A5), (A8), (E) and wrongly says the hypotheses of R25.L9 include (A5) | Ledger added after the proof |
| R26.L8 | `GlobalTheory.T.obj_and_abc_of_model` | EXACT | – | none |
| R26.L9 | `GlobalTheory.T.hom_to_characterLine_eq_zero` | EXACT | – | none |
| R26.L10 | `GlobalTheory.T.twistedPhiGammaModel_character_eq_standard` | EXACT | – | none |
| R26.L11 | `GlobalTheory.T.exists_phiGammaModel_extension_cocycle_pair` | EXACT | – | none |
| R26.L12 | `GlobalTheory.T.twistedPhiGammaModel_sen_weight_count` | EXACT | – | none |
| R26.L13 | `GlobalTheory.T.admissibleCocycles_neg_char_pow_mem_cob` | EXACT | – | none |
| R26.L3 | `GlobalTheory.TopSteps.TopSit.Real` | WRONG | (a) "more generally" clause: submodule `A_1 ⊆ T̄` taken with an arbitrary residual realisation; Lean (and R26.L9) quantify over subobjects `A_1 ⊆ T` of the model datum `T` of that realisation | clause now reads "any residual realisation … with model datum T and character ω and every subobject A_1 ⊆ T" |
| R26 (Theorem TOP) | `GlobalTheory.T.blochKatoTop_of_localTateDuality_eulerChar` | DEVIATION | the root assumes `LocalTateDualityK` and `LocalEulerCharK` (also `BlochKatoLocal`, which is not used by the proof); the printed theorem assumed neither | hypothesis sentence added: local Tate duality and the local Euler characteristic formula (`res:A.11.1`) |
| R10.L15 | `GlobalTheory.ChooseForms.chooseH` | EXACT | – | none |
| R10.L16 | `GlobalTheory.Growth.grow` | EXACT | printed with fixed presentations Z, Z'; Lean quantifies over all presentations (same content) | none |
| R10.L17 | `GlobalTheory.NewPrime.step` | WRONG | printed: arbitrary open normal `H'` and conclusion "P'_{(n+1,II)} has Frobenius in H'" (not in Lean); given family only "restriction of (a)–(b)", yet the extension must avoid `V` (false if some `P_α ∈ V`); Lean needs the family to avoid `V` and to carry the admissible family's characters | `H'` removed; hypothesis and conclusion now name an auxiliary family at level M avoiding V with the characters `φ_{P_α}` of the admissible family; Ledger added (proof still uses `H'`) |
| R10.L3 | `GlobalTheory.TwSys.galois_twisted_selmer_auxprimes_of_matrix_and_bounds` | EXACT | – | none |
| R10 | `GlobalTheory.ExportClose.exportAt_of_bundles_alt` | NOT CHECKED | (B) agrees with the root; (A) has 21 Lean hypotheses against (S1)–(S20), not matched one by one | none |
| R04.L1 | `GlobalTheory.T.set_pt_of_setup_not_twisted` | EXACT | – | none |
| R04.L7 | `Formalism.MainNotions.N.Ln17.colLeR_of_exponent` | WRONG | (a): Lean concludes `ColLeR`, i.e. raw `col(F) ≤ (g_1e+|Z|e')·len_O(O/ℓ)`; the printed `col(F) ≤ g_1e+|Z|e'` for an arbitrary morphism reads `col` as the raw length of `res:P11.S2.R07.D1`, which is false in general (λ>1). (b) (root 2, `exists_liftF_le_sg_of_thick`) omits `Alt` but the Lean proof never uses `hAlt`, so (b) is a correctly proved stronger form | (a): states finiteness of the raw length and λ, and the bound in units of λ, i.e. `col(F) ≤_ℓ g_1e+|Z|e'` |
| R04.L8 | `Formalism.MainNotions.N.Ln17.coresAt` | NOT CHECKED | the root is a bundle (`CoresW`), not unfolded; (c) matches `sum_alt` / `sum_one` (with any `Cb ≥ 2`, so β with `C ≥ 320` is covered) and the κ-bounds of (a) match `kappa_le_of_alternating` / `kappa_le_of_single_thick`; the cut-system, σ, r_0 claims of (a) and (b) were not unfolded | none |
| R04.L9 | `Formalism.MainNotions.RamifiedCoefficientChains.S9.lattice_bounds_of_local` | WRONG | (a)(II): "(with F_out = F_in if m_W = 0)" is not in `WachVectorSubmoduleChainBound` (with m=0 the length-bounded steps still allow quotients of length ≤ r'S·λ); Lean instead gives the `+3S` statement for every `f ∈ F_in`. (b): `col` again normalised by λ (`ColLeR`). Inner notions (IsTrunc, InI, pullJ) were not unfolded | (II): clause deleted and the m=0 statement made to range over `F_in`; (b): "measured in units of λ, i.e. ≤_ℓ" |
| R04.L10 | `Formalism.MainNotions.RamifiedCoefficientChains.S9.expC_of` | EXACT | s_C = `cocyclesToWachVectorsExponent`, e_C = `wachVectorSubmoduleChainExponent`, bound = `eBd 32 4 10 25` (via `e0_le_eBd_of_ExpC`) | none |
| R04.L4 | `GlobalTheory.T.localLiftingTheoremB_of_blochKato_tateDuality_eulerChar` | WRONG | (a) and (b) (`ThmB`, `ConclC`) conclude `ColLeR`, raw col ≤ x·λ; the printed `col(F) ≤ x` for general crystalline lattices reads as the raw bound of R07.D1, stronger than proved. Rest matches (HidaSetting, Band, eLift, the R-clause; (b): SetCS, JumpWinS, aR, MiW/hiW, eBd, colBd). (b) assumes K unramified, which Lean does not need (harmless) | sentence added to the preamble: every `col(F) ≤ x` means `col(F) ≤_ℓ x` (units of λ) |

## Details for DEVIATION and WRONG

### R17.L9 (P11_S2_d), DEVIATION
Lean `push_coboundary` concludes that for each σ there is `a : Ainf l` with
`ℓ^N c σ − (χ^{−e}(σ)·σb − b) − ιB(ιA a) ∈ Fil^{e+1}`, so the paper's set `ι(A_inf)` is the image of `A_inf` under `ι_A : A_inf → B` (the A_inf-structure of `res:P0.S1.R09.D2` (2)) composed with `inc : B → B_dR`. The printed statement used `ι(A_inf)` with no definition, and `ι` is used in the same file for the map of a short exact sequence of lattice pairs. Fix: one sentence defining it. (b) Lean states boundedness of the cocycle as well. It follows from continuity on the compact group, so the omission is not a fault.

### R25.L11 (P11_S2_e), DEVIATION
In the exponent recursion "If y … satisfies Q^k y ∈ N(T) for some k ∈ N, and ev(Q^k y)(i) ∈ FilC(k−i) for … every k ∈ N with Q^k y ∈ N(T) …" the letter `k` was bound twice. The Lean form (`ModelL` through `modell_pf`) is: if there is some k₀ with Q^{k₀} y ∈ N, and for all k with Q^k y ∈ N the filtration condition holds, then y ∈ N. Fix: rename the first one `k_0`.

### R26.L3 (P11_S2_f), WRONG
In `TopSit.Real` (and R26.L9, `hom_to_characterLine_eq_zero`) the vanishing of G-maps `A_1 → F_λ(ω^{−e})` is for subobjects `A_1` of the model datum `T` of the given residual realisation. The printed clause took `A_1 ⊆ T̄ = T°(ϑ_1^{−1})/λ` and an unrelated arbitrary realisation with model datum T. For a realisation not attached to the top datum, T̄ and T need not be related. So the clause was ill-formed and not what Lean proves. The proof (which identifies T with T̄ for the realisation attached to the top datum and cites R26.L9) proves the corrected form.

### Theorem TOP, R26 (P11_S2_f), DEVIATION
`blochKatoTop_of_localTateDuality_eulerChar : BlochKatoLocal → LocalTateDualityK → LocalEulerCharK → ∀ D HW F Cm, tableLineDegreeTwo.aux₃ D HW F`. The printed theorem had no hypotheses about local duality. The two inputs LTD and LEC (`res:A.11.1`) are now assumed explicitly. BlochKatoLocal is not used in the root's proof, so it was not added.

### R10.L17 (P11_S4_a), WRONG
`NewPrime.step` proves `StepTwo.Step`: given `AdmFam X i M H S d`, `L ≤ H`, `Small2 i s M L z`, `PiLocalization₂ i M d A L z P`, `NFit … P (w+1)` and the degree bound `2(e+1)w+2+2r ≤ ℓ^{M−ν−1}`, there is `P'` with `Ext P P'`, `PiLocalization₂ i M d A L z P'` and `NF … P' (2(e+1)w+2+2r)`. Here `PiLocalization₂` contains `SlopeTestRemainingChoices X i M A P (d∘P)`: every place of the family avoids `A` (= V) and carries the character `d(P q)` of the admissible family. There is no `H'`.

The printed lemma had three faults:
- It claimed `Frob_{P'_{(n+1,II)}} ∈ H'` for an arbitrary open normal `H'`, which is not proved in Lean.
- It required of the given family only the restriction of (a)–(b). In the setting of R10.L16 that family avoids only ∅, yet the extension must avoid V. That is impossible if some `P_α ∈ V`.
- It did not tie the characters to the admissible family.

Ledger: the proof still picks Frobenius in `L∩H'` and modulo `U ≤ L'∩H'`. It must be read with H' = G_E, and it must record that the new place carries the admissible family's character. R10.L3, the only user of R10.L17 in this batch, does not need the H' clause, because its "steps for (H',z)" concern type-I places from the initial family.

### R04.L7 (a), R04.L9, R04.L4 (P11_S4_b), WRONG (normalisation of col)
`res:P11.S2.R07.D1` defines `col(F)` as the raw length `len_O(Z^1_f(T_2)/(F∘Z^1_f(T_1)+B^1(T_2)))`, and `col(F) ≤_p x` as "col(F), len_O(O/pO) finite and col(F) ≤ x·len_O(O/pO)". The Lean conclusions are all `ColLeR PD F x := ∃ mm k, F.col = mm ∧ lenOl = k ∧ mm ≤ x·k` with `F.col` the raw length and `lenOl = length(O/p)`:
- `colLeR_of_exponent` gives `ColLeR … (g₁e + |Z|e')`.
- `ThmB` gives `ColLeR` in both branches.
- `ConclC` gives `ColLeR (colBd …)`.

The R04 "Word data" paragraph redefines `col(F)` "in units of the length of O/ℓ", but only for surjections between the specific lattices there. R04.L7 (a) (any morphism), R04.L9 (b) and R04.L4 (general crystalline lattices) fall outside that paragraph, so they read with the raw `col` and claimed more than Lean proves. For R04.L7 (a) the claim is false in general: F = 0, Z = ∅, e = e' = 1, H_f(T_2) ≅ O/ℓO cyclic with λ = len(O/ℓ) > 1 gives raw col = λ > 1 = g₁e. Each statement now says explicitly that `col(F)` is measured in units of λ, that is `≤_ℓ` of R07.D1. The proofs already argue in these units (`col(F) = len/λ`, `col(F) ≤ len(G_0/P)/λ`), so no Ledger is needed.

R04.L9 (II), the second fault: Lean's `WachVectorSubmoduleChainBound` gives F' with `PChain … Fs F' 6 3` (≤ 6 generator steps, ≤ 3 length steps with quotient length ≤ `lenC·lenOl`, `lenC = r'S + 2m·c_D`). For m = 0 it adds only the separate clause `∀ f ∈ Fs, ∀ j, ∃ u ∈ I-space, InPN(ℓ^{j+e+3S} w f − D(F)u)`. Since `lenC = r'S ≠ 0` when m = 0, nothing forces F' = Fs, so the printed "(with F_out = F_in if m_W = 0)" was stronger than Lean. The corrected (II) states the m = 0 clause for every f ∈ F_in, which is exactly what the proof of (b) uses.

## Ledger remarks added

- `rem:P11.S2.R25.L12.ledger`: N_c ⊆ L_c is taken from (S3), which needs (A8) and (E); these are not hypotheses of R25.L12.
- `rem:P11.S2.R25.L15.ledger`: (S1) and (S6) need (E), which is not a hypothesis of R25.L15.
- `rem:P11.S2.R25.L8.ledger`: the proof applies R25.L10/L12/L13/L15 and (S3)–(S5), which need (A5), (A8) and (E). Its claim that the hypotheses of R25.L9 include (A5) is false, and R25.L8 assumes neither (A5) nor (A8).
- `rem:P11.S4.R10.L17.ledger`: the proof still uses `H'`, and the character at the new place must be recorded.

## Not checked

- R10 (`exportAt_of_bundles_alt`): part (A) was not matched hypothesis by hypothesis.
- R04.L8 (`coresAt`, a `CoresW` bundle): the cut-system, σ, r_0 and Δ-killing claims of (a), and the arc-lifting bounds of (b).

## Builds (0 undefined control sequences each)

- `P11_S2_d_audit`: 40 undefined refs (other files), 0 overfull.
- `P11_S2_e_audit`: 3 undefined refs, 14 overfull boxes. These were already there; the count did not change after the Ledger `\texttt` names were given break points.
- `P11_S2_f_audit`: 14 undefined refs.
- `P11_S4_a_audit`: 48 undefined refs, 0 overfull.
- `P11_S4_b_audit`: 83 undefined refs.
