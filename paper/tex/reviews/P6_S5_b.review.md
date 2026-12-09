# Referee report: P6_S5_b (units P6.S5.R08, P6.S5.R11 with lemmas L1 to L15, P6.S5.R12)

The findings below describe the writer's draft as submitted. Repairs were then made in place (see the end of this report, and "REVIEW RESPONSES" in the evidence file).

## STATEMENT AUDIT

| id | first Lean root (own \Lean line) | verdict | what differed |
|---|---|---|---|
| P6.S5.R08 | Formalism.BasicNotions.DV.nuRow | DEVIATION | (a), (b) are exactly nuRow, srcPar, wSz, kerPlace and SizeData₂.MAIN, after the shift to 1-based indexing (checked: srcPar else-branch never reached since q ≤ j-2 < m; hcW_e gives e of the word = e of the point). But the Lean convention for `phF y = y*log y - y` (Real.log: log\|y\| for y ≠ 0, log 0 = 0) was not stated (fault a). In (c), the \Lean line named `SZbK`, which belongs to `hExpl` (term La + d^C, no hook, no L' term). The printed Lf_j is `kernelPlaceMeanBound − L6lo` of `hExpl6` = P3.S4.R15 (H). The regrouping itself is correct. |
| P6.S5.R11.L1 | GlobalTheory.AdelicScalar.scalar_of_form | EXACT | Adds the conclusion Λ = \|Λ\|, which it proves. The second part = scalar_adjLev (N = Nat.card P.H ≥ 1). |
| P6.S5.R11.L2 | GlobalTheory.AdelicScalar.integral_eq_classSum | DEVIATION | Has an extra hypothesis that Φ is measurable, which Lean does not require and which holds automatically (Φ is locally constant). Lean assumes I finite (Fintype); the text derives this from P5.S2.R08a. Lean has Nat.card(stab) = \|Γ_l\|, and the text proves Γ_l finite. |
| P6.S5.R11.L3 | GlobalTheory.AdelicScalar.form_of_classSums | DEVIATION | Has an extra hypothesis that κ is linear in its third variable, which is not in Lean and not used. Inside one statement, κ meant both the kernel and the basis index (Θ_κ(U)(h) = (κ(h,·,b_κ)\|F(U))): fault d. |
| P6.S5.R11.L4 | GlobalTheory.LowRow.LiftIsCuspC | EXACT | Exact relative to the lift-datum notions (ForLiftDataC ⇒ ∀ ν 𝓕 IsMeasDef, ∀ φ ∈ AdForms, ∃ U ∈ Wall with the thetaPInt values). The hypothesis CuspRapidDecay is correct. |
| P6.S5.R11.L5 | GlobalTheory.LiftRows.SourceLevelLawC | EXACT | No classical hypotheses: localIntegralSingleBlock and placeModels are proved. |
| P6.S5.R11.L6 | GlobalTheory.LiftRows.InnerProductFormulaC | EXACT | (a) to (d) match. The hypotheses (CuspRapidDecay, WeilSiegelFormulaUnitary, sec_of_dm DoublingMethod, ParameterChoice') match the prover twistedThetaLift_innerProductFormula_of_hypotheses. |
| P6.S5.R11.L7 | GlobalTheory.LiftRows.FockCoefficientC | EXACT | The Fock form is `Formalism.E.fock`, the sum of f_m · conj(g_m) · m!, as printed. |
| P6.S5.R11.L8 | GlobalTheory.AdelicScalar.DeltaNorm | EXACT | — |
| P6.S5.R11.L9 | GlobalTheory.LowRow.FiniteZetaC | DEVIATION | U_1 was restricted to e_W(H_W(σ)[c]), whereas Lean allows all U_1 ∈ partFull (the Hecke part of the multiplicity maps): a special case (fault c). z is indexed only off S (harmless). HasSum ⇔ "converges and equals" holds as printed. |
| P6.S5.R11.L10 | GlobalTheory.LiftRows.LevelIndexNormC | EXACT | latLev is the image of latStab, so it is K_0 as in L11. |
| P6.S5.R11.L11 | GlobalTheory.AdelicScalar.MassLower | EXACT | The positivity of V_j comes from the setting. massLower_of_stdV uses StdV only at index j. torsionOrder ≤ 8f² is host_torsionOrder_le. |
| P6.S5.R11.L12 | GlobalTheory.LowRow.FormalDegreeUpperC | EXACT | ∀ mR with IsMinf corresponds to the "standard Haar measure" (a Haar measure with a fixed density, hence unique). The constant 2 + r² log(2√2 r² n_V (deg+2)) matches. |
| P6.S5.R11.L13 | GlobalTheory.AdelicScalar.dOff_bound | EXACT | The text also proves the convergence that Lean's tprod leaves implicit (junk value 1). quadSign = 1 if split, −1 otherwise, as printed. |
| P6.S5.R11.L14 | GlobalTheory.AdelicScalar.SizeBounds.sizes | EXACT | The text has b ≥ 1 (one_le_b), stronger than Lean's 0 ≤ b. |
| P6.S5.R11.L15 | UpperTheory.Mu.numeric_bound | EXACT | Statement exact. Notation: E (the host field) was used for a real number, and n next to f, although f = 2n globally. The second root lamLow_numerical_end is a different statement (mass ≥ 1/(2^n n!), constant 2fn²L'). |
| P6.S5.R11 | GlobalTheory.LowRow.AdelC | DEVIATION | The quantifier structure, the constant 8 and the two-part conclusion (∃ th IsLift) ∧ ∀ th IsLift → ∀ ev ≠ ⊥ → ∃ l>0 … match. Sizes / Lp / mainTerm / lab / aPl / aMi / hookOf / IsEmbOverK / PrimeToHost / IsConjChars / CoefA.Is / IsIoW / IsMeasDef / HMod.Is / ipAt (factor N(σ)) were all checked. Deviations: (D8) is imprecise (IsLevelVec: the frame transform β_V⁻¹G_V⁻¹x̄ᵗG_Wβ_W and the place-model characterisation IsThetaAt were omitted); in (R4) the Petersson product presumed existence, whereas Lean's ipM is 0 when no c exists (fault a); the wording of (D5) was ambiguous. NOT CHECKED (not unfolded, by me either): Hk3.Core (lev, grp, fam, models, chain, thP), Datum.IsWeilDatumO, IsONBasis, PtTheta, IsVacO internals, R.Wall, Hecke₂. These are forward Part XIV bundles (fault e). The unused hypothesis SiegelWeilUnitaryConvergent is dropped correctly. |
| P6.S5.R12 | GlobalTheory.BigTop.LambdaLowerBound₂ | DEVIATION | Closed FamHyp of EventuallyAtPoints(∀ C, L6 (p.N C CH)) matches, as do ℓ_j = l6 = l6m − C·0, l6m = hookPlus − C_sz f n_V² Lp(b) with b = L.sc.b, and the thresholds. Deviations: (Λ1) and (Λ2) were attributed to the "point conditions", whereas they are consequences of the weak characterisation (IsScal: lam0, abs0, off, abs) together with PrimRows3; inside the statement, x denoted both the scale and a rational vector (fault d). The text adds ℓ_j ≤ lowB_j, which is not in Lean but is proved. NOT CHECKED: the Part XIV bundles (Pt, PointConditions', the λ field). |

## Unit P6.S5.R08 (remark): verdict minor

- Evidence: I read nuRow, srcPar, wSz, kerPlace, SZbK, SZbP, hExpl (DataDIVDefs.lean 56-92), kernelPlaceMeanBound, L6lo, Lprime, logHook and hExpl6 (KernelPlaceMeanBound.lean), and SizeData₂.MAIN. The formulas (a) and (b) are exact. The regrouping in (c) agrees with P3.S4.R15 (H) = hExpl6.
- m1: the \Lean line named SZbK, which is the wrong object. Fix: name kernelPlaceMeanBound, L6lo and hExpl6.
- m2: the log convention of phF was left implicit. Fix: state log y = log\|y\|, log 0 = 0.

## Unit P6.S5.R11 (theorem, with lemmas L1 to L15): verdict major

Statement: see the table.

Proof: I read the assembly adelC_of_siegelWeil_of_doubling_alt and the provers scalar_bound_lowC, exists_isLift_lowC, exists_linear_lift, inner_HW_lowC, pet_eq / inner_eq_pet / isMultiplicityInner_of_model, scalar_of_form / scalar_adjLev, form_of_classSums, integral_eq_classSum, massLower_of_stdV, dOff_bound / dLoc_bound / quad_bound / eulerOff_lower, SizeBounds.sizes / one_le_b / aMi_le, numeric_bound (statement), lift_rows_antitone and deltaNorm_all. I redid every computation in Steps 2 to 5 and L13 to L15: the Parseval and adjoint identities, the class-sum unfolding, the invariance laws (iii) and (vi), the Fubini factorisation, λ = N(σ) dim𝒞 · idx·mass · H_σ · ‖φ‖²/d^S · J · \|E^S\|, and the bracket ≤ (7/4) f n² L'. All are correct.

- M1 (major, statement): the hypotheses "realisation datum with a face whose core conditions hold" (Hk3.Core = six bundled predicates on RealDat) are not defined at this point of the paper (fault e). Fix: say explicitly that these are forward Part XIV notions, name the six conditions, and state that the theorem is precise only relative to them. A full unfolding needs the RealDat statement pass of Part XIV and could not be done here.
- M2 (major, statement): (D8) misdescribed the level vector. Fix: rewrite it through the lattice vacuum and the 𝖾-place models of P6.S3.R01 (9), with h(Z) = 1[𝖾Z = Z, Z^♮ integral]·ω_G·ω_Q of the reduction of Z^♮ = β_V⁻¹G_V⁻¹ ᵗZ̄ G_W β_W.
- M3 (major, proof, Step 1): "U_x = e_W(y_x) for a unique y_x … so e_W(y_{x+x'}) = e_W(y_x) + e_W(y_{x'})" is not valid. L4 prescribes U only on lowest-K-type vectors, so U_x is not unique and additivity does not follow. Fix: choose y for each vector of a basis and extend linearly, then use the linearity of x ↦ I_x(v,g). This follows exists_linear_lift / exists_linear_section.
- M4 (major, L8): the proof was sent to the ledger, but the statement is P5.S2.R06, an earlier numbered result whose first Lean root is fockForm_minorProduct_eq_prod_hookProducts. The antitonicity of a^± (liftRows_antitone_signature_rank) was asserted without proof. Fix: cite P5.S2.R06, prove antitonicity from P3.S4.R01 (a) (ς⁺ is a strictly decreasing sequence of integers), and remove ledger entry (L8).
- M5 (major, proof completeness): the proof is complete only relative to L4 to L7, L9 and L10, whose proofs are ledgered. This includes the harmonic module theorem (197 declarations) with the blueprint's TRACING QUEUE (lowestKType_of_irreducible_generated_module, exists_lowest), which was not traced (W9). Could not be repaired in this review.
- m3: the existence of the Petersson product was presumed in (R4). Fix: state the 0-convention and the x + y argument showing that c always exists on H_W(σ).
- m4: ℓ_{σ0}(ρ) = ρ was asserted without proof. Fix: add the argument (labE_base, injectivity of the g_τ, Im τ_E(τ)(ξ_0) > 0).
- m5: the hook formula was cited to Macdonald, which is neither Appendix A nor an earlier result. Fix: cite P5.S2.R06 (Frobenius form, hookOf_pos_log).
- m6: the wording of (D5) was ambiguous. Fix: give the explicit identity μ'^{[0]}_𝔓(y) = α((μ_{0,j}ξ_ξ)^{[0]}_𝔓(y)), and the same for η with w = 1/2.
- m7: letters with a fixed meaning were reused (W6, C.1). Fix: renamed E in L1 → z_0; a in L1 and Step 4 → λ_0; E, n in L15 → 𝒵, 𝗇; Euler product E^S → 𝓔^S; the variable on U(s⁺,s⁻) b → υ; the basis b_κ → w_ι; the divisor list d → 𝐝; Euler factors d_v → 𝔡_v; group elements k, u → ϰ. Left as is: x for vectors and coset representatives (follows Lean throughout).
- m8: κ had a double meaning in L3 (fault d). Fix: the basis index is now ι.
- m9: L3 had an extra linearity hypothesis. Fix: removed.
- m10: L2 had an extra measurability hypothesis. Fix: removed, and measurability is shown in the proof.
- m11: L9 was a special case of FiniteZetaC. Fix: introduce Mult_j(σ)[c], quantify U_1 over it, and define the type part as its pullback.
- m12: L15's \Lean line named the mismatched lamLow_numerical_end. Fix: removed.
- Density: adequate. L2, L11 and L13 to L15 are short elementary proofs that follow the Lean; there is no textbook re-derivation to cut.

## Unit P6.S5.R12 (theorem): verdict minor

- Evidence: I read LambdaLowerBound₂, EventuallyAtPoints, IndefData.L6, lamLow_of_hypotheses_alt_alt, lamLow_closing_alt, lamLow_of_weak, closed_Csz_ge, weightSizes_along, hookLogSum_sub_sizeTerm_le_lowerBound / main_le_lowB / sum_logHook_eq / hook_term, aPl_eq_aPlusQ, rows_sizes (statement), lowB, hookPlus, lowTop_ofCore, the WeakCharacterisation / IsScal clauses and partAt_iff. The proof follows the Lean, and the linear algebra at the base place is correct.
- m13: the source of (Λ1) and (Λ2) was misattributed. Fix: rephrase to say they are supplied by the scalar clauses of the characterisation carried by p and by the primitivity rows.
- m14: x had two meanings in the statement. Fix: the rational vector is now z.
- m15: the identification a⁺_{j,τ} = a⁺_j(τ) needed positivity, and non-increase was asserted without proof. Fix: an explicit computation; the last entry is e_j − b_j − (t+1)/2 ≥ 1.
- m16: θ_j = ε∘θ^# was stated without a source, and ε clashed with the fixed exponent ε. Fix: ϖ, plus a ledger entry (P) pointing to lowTop_ofCore.
- Ledger (R12), the off-base-place transport through ConjRatLift5 (618 declarations), is justified: it is not reconstructible within this chunk.

## Completeness

All three units are present in file order (R08, R11 with L1 to L15 placed before it, R12), each with the label res:<id>, \Origin{F} and a \Lean line. The \Lean lines of R11 and R12 put the statement roots (AdelC, LambdaLowerBound₂) first, whereas the blueprint's first roots are harmonicModule_of and conjugatesOfRationalThetaLift_from_characterisation; the writer flagged this for the editors, and it is correct. The ledger entries (L4) to (L7), (L9), (L10), (L12), (S1), (R12), (P) and (F) are justified as non-reconstructible here; (L8) was not justified and has been removed.

## Build

Before repair: `build_section.py … --name P6_S5_b_ref` gave OK, 21 pages, 0 undefined control sequences. After repair: `--name P6_S5_b` gives OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels, 58 undefined references, all to other sections (now also P5.S2.R06), and the largest overfull box is 24pt.
