# Statement audit W2D13_a

Scope: 16 results of Parts XIII and XIV, checked against the Lean source (`lean-archive/lean/src`, read only). Each printed statement was compared with its first Lean root, with the structures unfolded. Verdicts: EXACT 13, DEVIATION 3, WRONG 0, NOT CHECKED 0. Three statements were corrected. Two proofs need repair, and each has a Ledger remark.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| res:P13.S6.R06 | `GlobalTheory.Top.closed_family_admissible_twist_link_alt` | EXACT | none | none |
| res:P14.S2.R05 | `GlobalTheory.MemberClose.exists_hyp_n_of_geometric_galois_compat` | EXACT | none; (N2.8) is the Theorem G datum of res:P14.S2.R31l.L7 (c), as in Lean | none |
| res:P14.S2.R26.L13 | `GlobalTheory.LevelHecke.commensurable_of_tied` | EXACT (stronger form, proved) | the printed form is a correctly proved strengthening | none |
| res:P14.S2.R06.D1 | `GlobalTheory.Mem.Top.Bl.Start` | EXACT | none | none |
| res:P14.S2.R28.L4 | `GlobalTheory.UnramifiedEmbedding.range_le_range_of_isUnramifiedAt` | EXACT | none | none |
| res:P14.S2.R31b | `GlobalTheory.Mem.Top.Bl.Parameters` | EXACT | none | none |
| res:P14.S2.R31i.L5 | item (i): `GlobalTheory.T.standardReading_transport_and_extension_trans` (the other items: the earlier `\Lean` names in order, starting with `GlobalTheory.Mem.R3.Rw.Second.exists_ext_twisted_places`) | DEVIATION | item (i) stated only the second conjunct of its root (transitivity of extension) and left out the first conjunct (standardness passes to a copy of a realisation datum on another completion) | added the transport of standardness to (i); Ledger remark `rem:P14.S2.R31i.L5.ledger` |
| res:P14.S4.D06 | `Formalism.IndefR.FWT.OneMapRowR` | EXACT | none | none |
| res:P14.S4.D15 | `GlobalTheory.Fc.S0.RowRat` | EXACT | none | none |
| res:P14.S4.R06 | `GlobalTheory.Fc.HypsAlt` | EXACT | none | none |
| res:P14.S4.R12a.L2 | `GlobalTheory.Mem.AtPtTransport.atMem_at_wit_alt` | EXACT | the printed form is the instance at p_dep(c) of the second conjunct, the only one used | none |
| res:P14.S4.R14d.L3 | `GlobalTheory.T.star_coeff_eisenstein_series_reverse_poly` | EXACT (item (a) is a proved stronger form) | none | none |
| res:P14.S4.O12.D1 | `Formalism.L2.Forms.ColsTiedSym` (through `Forms0`, `ValTied`, `GSplit`) | DEVIATION | (TF3) said only "compatible with determinant shifts", but Lean's `ValTied.de` is a precise condition. (TF2) left out the three splitting clauses `sp_sig`, `sp_alg` and `sp_pi` | spelled out the `de` condition in (TF3) and the three splitting conditions in (TF2) |
| res:P14.S4.W19 | `GlobalTheory.LocalRows.lg1_sLp_sO_hTF` | EXACT | none | none |
| res:P14.S4.D01b | `Formalism.L2.SG.Full.Full` | EXACT | none | none |
| res:P14.S7.R07d.L3 | `Formalism.L2.DIV.DivInputsDef3.toDivInputs0R` (applied as in `Formalism.L2.RowDataTransport.inpAt_of_alt`) | DEVIATION | (b) assumed as an extra hypothesis that floor(e_w sg(u,w)) = 0 outside a finite set of places. Lean does not assume it: it proves it with `Formalism.L2.DIV.Cons.sgRec_fin` | removed the redundant hypothesis from (b); Ledger remark `rem:P14.S7.R07d.L3.ledger` |

Fault kinds found: (c), a neighbouring or partial statement in place of the whole first root (R31i.L5 (i)); vague paraphrase in place of a precise Lean field (O12.D1); an extra hypothesis that Lean discharges (R07d.L3 (b)). There were no faults from totality conventions, none from the blueprint sketch, and no letters with two meanings in these units.

## Details

### res:P14.S2.R31i.L5 (P14_S2_l.tex), item (i): DEVIATION, corrected

Lean (`Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/StandardReadingTransportAndExtensionTransStatement.lean:20`). `GlobalTheory.T.standardReading_transport_and_extension_trans` is the conjunction of two statements:

1. For `w : ColW B f T`, completions `Z Z' : w.Lt`, and `z : Dat (w.st Z) w.I hX T Wt`, `z' : Dat (w.st Z') w.I hX T Wt` (same twisted set `Wt`): if `z'.Xg = z.Xg`, `z'.tr = z.tr`, `z'.R` is `real3 ⟨Z…⟩ ⟨Z'…⟩ z.R` and `z'.core` is `coreJ ⟨Z…⟩ ⟨Z'…⟩ z.core`, then `z.Std → z'.Std`.
2. `Enl B₁ B₂ → Enl B₂ B₃ → Ext z₁ z₂ → Ext z₂ z₃ → Ext z₁ z₃`.

Before the fix, the paper stated only (2). `Dat.Std` is `BrgStd X I hX (usedOf I T Wt) z.Xg z.tr z.R.toRealDat`: this is "(Std) z is standard" of rem:P14.S2.R31d.vocab (c). Both conjuncts are proved in `GlobalTheory.Mem.R3.Rw.StdTr.std_copy_and_ext_trans`.

Change: (i) now also says that if Z, Z' are completions of w, and z, z' are realisation data on (w,Z) and (w,Z') with the same twisted set, the class functions X_g and the trace datum of z, and the real datum and core of z carried from the stages of Z to those of Z', then z standard implies z' standard. The proof of (i) on the page covers only transitivity, so the Ledger remark `rem:P14.S2.R31i.L5.ledger` records what is still needed.

### res:P14.S4.O12.D1 (P14_S4_f.tex): DEVIATION, corrected

Lean (`Formalism/LocalToGlobal/HermitianForms/TiedStep.lean:93-100`), structure `Formalism.L2.Forms.ValTied`, field `de`:

```
de : ∃ C : GL (Fin (D.R.N i)) D.host.E,
  cT (sigD D) C.1 * C.1 = gramN D i hi ∧
  (∀ x, x ∈ selfDualLatticeCoords D i hi ↔ ∀ a, (C.1 *ᵥ x) a ∈ (algebraMap (𝓞 D.host.E) D.host.E).range) ∧
  ∀ τ z, (D.mem u).C.de i z τ = embT D τ C.1.det * ((eY z).1 τ).det
```

Here `selfDualLatticeCoords` is the image of the unimodular lattice `L0` of `D.sp.X i` in frame coordinates (`Formalism/LocalToGlobal/Columns/TiedCF.lean:36`). The paper's (TF3) said only "compatible with determinant shifts". It now gives the condition in full at level 0: C ∈ GL_k(E) with C̄ᵀC equal to the Gram matrix of h_0, the unimodular lattice of X_0 (res:P4.S4.R00a (b)) equal to {x : Cx ∈ O_E^k}, and de_0(y,τ) = τ(det C)·det(e_Y(y)_τ), where de_0 is the determinant function of res:P3.S4.R01c.

Lean (`Formalism/LocalToGlobal/Columns/TiedGlPl.lean:89-94`), structure `GSplit`:

```
sp : … → X.E ⊗[X.F] v.adicCompletion X.F ≃+* v.adicCompletion X.F × v.adicCompletion X.F
sp_sig : sp (sigR hc.sig _ x) = swapR _ (sp x)
sp_alg : sp ((1 : X.E) ⊗ₜ a) = (a, a)
sp_pi  : Valued.v (sp (inclE _ (hc.sig (Pr.piG i)))).1 < 1
```

The paper's (TF2) gave only the bare isomorphisms. It now says that the splittings are ring isomorphisms carrying 1⊗a to (a,a) and the involution to the exchange of factors, and that the first component of the image of π̄_{G,ı} lies in the maximal ideal. The definition has no proof, so there is no Ledger. Any result of the paper that constructs this datum (for example the growth-stage records cited in P14_S2_h) must now also supply these clauses. In Lean they are fields of the same records, so this changes what those constructions must state, not whether they are true.

### res:P14.S7.R07d.L3 (P14_S7_b.tex), item (b): DEVIATION, corrected

Lean: `Formalism.L2.RowDataTransport.inpAt_of_alt` builds the division inputs as
`(DivisionInputsWithoutNorm.ofRows … (Formalism.L2.DIV.Cons.sgRec_fin L u) …).toDef hN).toDivInputs0R hOk hsep`.
The field `sg_fin` of `DivInputsDef3`, which `toDivInputs0R` passes on as `sg_fin := I.sg_fin`, is therefore discharged by

```
theorem sgRec_fin (L : SizeData₂ D) (u : D.what₂.Word) : (Function.support (shiftZ (sgRec L u))).Finite
```

(`Formalism/LocalToGlobal/Divisibility/DivisibilityConstruction/ShiftOfColTie.lean:90`). It is not a hypothesis of the statement. The paper's (b) assumed it as an extra hypothesis. The statement was true but weaker than the Lean one. The hypothesis is removed. The caller (proof of res:P14.S7.R07d (b)) already derives the fact from (S4) of res:P3.S4.R03; that proof is outside this audit and was not changed. The proof of (b) previously used the hypothesis for this clause of (DP5), so the Ledger remark `rem:P14.S7.R07d.L3.ledger` records that it must cite (S4): sg(u,w) vanishes outside the finite support S.

## Builds

All three changed files compile with 0 undefined control sequences and 0 multiply defined labels. The remaining undefined references point to other sections, as expected.

- P14_S4_f: `build/P14_S4_f_audit/main.pdf`, 25 pages.
- P14_S2_l: `build/P14_S2_l_audit/main.pdf`, 27 pages.
- P14_S7_b: `build/P14_S7_b_audit/main.pdf`, 34 pages.
