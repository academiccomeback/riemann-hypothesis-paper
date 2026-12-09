# Referee report: P6_S6_f (Part VI, Section 6, chunk 6 of 8; units P6.S6.R42a to P6.S6.R43d)

Files reviewed: `paper/tex/sections/P6_S6_f.tex` (writer's draft, 388 lines; backed up unchanged at
`paper/tex/build/scratch_P6_S6_f_referee/P6_S6_f.orig.tex`) and `P6_S6_f.evidence.md`.
All verdicts below describe the WRITER'S DRAFT. Repairs are listed at the end and in the evidence file
("REVIEW RESPONSES").

## STATEMENT AUDIT

Verdicts: EXACT / DEVIATION / WRONG / NOT CHECKED. "Ledger-conditional" means the printed statement assumes
facts that the Lean proves but that the text records in a Ledger remark (rule W3); this is declared, not silent.

| id | first Lean root (own \Lean line) | verdict | what differed |
|---|---|---|---|
| P6.S6.R42a.L1 | `GlobalTheory.ChainOnto.CoefSupp` | EXACT (ledger-conditional) | Lean is a `ForStep` (node gap, admissible c, stages at levels k,k+1, admissible step); the text drops the node gap, which the proof does not use (stronger statement, fine). Letter k for the level clashes with the rank k of the same subsection (see N1). |
| P6.S6.R42a.L2 | `GlobalTheory.T.pushforward_haar_realPoints_times_level` | EXACT | Lean also asserts measurability and the decomposition g = bκ; the text asserts openness instead (proved). Uses LevFacts (P6.S3.R02 (a)), cited. |
| P6.S6.R42a.L3 | `GlobalTheory.T.thetaChainStage_petersson_value_realLevelTranslate` | DEVIATION (minor) | Lean (`ForStage`) assumes admissible common data c (`c.Is`, used through `hc.inf`) and a stage at level j ≤ m; the text says only "a stage with a metric". |
| P6.S6.R42a.L4 | `GlobalTheory.ChainOnto.ZetaNe` | DEVIATION (minor) | "majorant adapted to the model" is used but never defined (Lean: `IsMaj a` and a_τ^* (G_τ s_τ) a_τ = 1 at every τ, s_τ the Cartan involution of the model); fault (e). Quantifiers (∀(m,X) ∃φ,v ∀u≠0) correct. |
| P6.S6.R42a.L5 | `GlobalTheory.ChainOnto.UpNe` | EXACT (ledger-conditional) | |
| P6.S6.R42a.L6 | `GlobalTheory.T.mem_range_adjoint_of_mem_span_evaluation_values` | EXACT | |
| P6.S6.R42a.L7 | `GlobalTheory.ChainOnto.StepUp` | EXACT (ledger-conditional) | |
| P6.S6.R42a.L8 | `GlobalTheory.T.surjective_of_adjoint_separates_labelled_parts` | DEVIATION (minor) | Special case: Lean needs only a hermitian positive form on A and a positive form on C (no hermitian symmetry on C). The letter J denotes both the label set and the labels J_i inside (5) (fault (d)). |
| P6.S6.R42a | `GlobalTheory.ChainOnto.OntoAll` | EXACT (ledger-conditional) | (i) to (iv) match `UpNe`, `StepUp`, `ChainUp`, `OntoAll`. The blueprint's first root `GlobalTheory.T.true_geometry_family_row_data_alt` concludes `FamilyAllConditions W` (statement of P6.S6.R42) with `OntoAll` as hypothesis: correctly not used as this unit's root (ROOT-CHECK confirmed). Level letter k clashes with rank k (N1). |
| P6.S6.R43 | `GlobalTheory.MiTop.joint_of_famAllQ_alt` | DEVIATION (major) | Mathematical content (z central in U(Y_0)(A_f), ∀u ∃ pinned bottom datum, similitude U of ratio r>0, coefficients c with unit ratios, relation (b) with the HEq-identified F,F') matches `JointCondition`, `UnitCoefficients`, `BottomData.Rel`. But: the Lean hypotheses `CuspRapidDecay`, `HarishChandraModules` (A.6.3, A.6.2) are silently dropped; the statement and its data paragraph use objects not defined at that point under these names (perCol_{u,t}(φ,F), row_t(F), lead_t, c_t, Q(t), (L1)-(L6), per_d), whereas P6.S6.R42 (chunk e) defines them as perCol_{u,μ(s)}(φ,α_s(F)), ϱ_s(F), λ_s(F), col^0_s, Q(s), (LV),(LT),(LD),(LS),(LC),(FR), P_𝖽 (fault (e)); letters with fixed meaning reused: t (twist), n (m=2n+2 and m=2n in the same paragraph: two meanings), r (norm ratio), f (family character), d (bottom datum), 𝒯=\Top (twists), r_S (ratio of S in (L5), but r_S is the number of hyperbolic pairs), M_u (reserved for the bottom lattice; P3.S4.R02 writes 𝖢_u). |
| P6.S6.R43a | `Formalism.MainNotions.S.AutInst` (and `RowsAut`, `HidaSetting`) | DEVIATION (major) | Checked field by field (AutInst, RowsAut, HidaSetting lines 179-329, helpers 20-178, Sinf/Ninf/Sfin/Nfin, HinfS/HfinS, Gam, Srat, Ku, psiK, IsDS, IsLowUnit, IsRepS, IsWu, IsQuotMeasS, FixedHyp/IsLift/IsFixedConv/XLam/Lsub). Differences: (1) (B) and (C2) write ⟨x,R_e y⟩=∫e(h)⟨x,R(1,h)y⟩ and ⟨x,T_∞y⟩=∫ph(h)⟨x,R(h,1)y⟩; Lean (`IsRConvF`, `IsOpInt`) has these with Mathlib's inner product (conjugate-linear in x), i.e. R_e=∫e(h)R(1,h)dh weakly; under the convention "linear in the first variable" that the chunk declares, the printed formulas define the operators of ē and of the conjugate ph: wrong by a conjugation, or at best ambiguous since R43a states no convention. (2) (B) "integers g,g_0 ≥ 1": Lean `g g₀ : ℕ` unconstrained. (3) (B) "a unitary representation σ_v": in `RowsAut` σ_v is only a map from matrices to bounded operators (unitarity enters in (C1) via `IsDS`). (4) (C4) "z_u primitive in L_0": Lean `IsFixedConv` says: c z_u ∈ (L_0∩X^⊥)+X (X the span of the e_a) implies c ∈ 𝒪_E, which is stronger; also z_u ∈ L_0 (`IsLift`) and c_a ≠ 0 were omitted; this reading was marked INFERRED in the evidence but printed as fact. (5) (C12) `MeasG.IsTextNorm`, `MeasW.IsTextNorm`: NOT CHECKED (writer summarised; I did not unfold). Everything else EXACT. |
| P6.S6.R43b | `Formalism.L2.SG.PoincareInHH.PoincareSetting.Cu` | DEVIATION (major) | (i)-(iii) EXACT against `Cols`/`Forms`, `ColsDecomp`, `ColsDim`, `TermOp.ColSys`, `TermOp.sharp` (conjugate-linearity and the Riesz convention ⟨ξ,T^♯_ϱ⟩=T(ξ)(1,h_ϱ) correct). (iv): `iotaC` maps into the column space of the abstract record of the point (`D.s.Cu u`, via `(D.s_Cu u).symm`), not into the concrete C_u defined in the same statement: one letter, two meanings (fault (d)). Source space written M_u (reserved letter; P3.S4.R02 (P8) calls it 𝖢_u). `RamRank_at` correctly a condition, du = finrank 𝖬^ram (checked: `ColumnsAtT.du`). Γ_f(u) not defined (minor). |
| P6.S6.R43c | `CompanionTheory.D.gk.RF.automorphic_forms_finite_dimensional` (= `RowsFinDim`) | DEVIATION (minor) | Hypotheses match `RowsFinDim` (e locally constant, supported in K, R_e by `IsRConvF`; σ_v unitary irreducible with `IsFdeg`; unit w_v; integrable `phLoc`; T by `IsOpInt`). The measure of the formal-degree identity is not named (Lean: the fixed Haar measure `muG` of U(J_{ε_v}), the factor of μ_∞); inherits the R_e/T_∞ convention issue of R43a. The `IsFdeg` identity was correctly converted. |
| P6.S6.R43d | `CompanionTheory.Lime.BM.uniqGap_holds` (= `UniqGap`), and `BesselOfW` | DEVIATION (minor) | Unfolded `Hpk`, `inWb`, `Tz`, `UWset`, `Nset`, `ellA`, `psiGen`, `psi`, `ell`, `IsHCParam`, `GapAtLeast`, `IsDSHpk`, `IsCayleyU`, `IsCayley`, `IsDS`, `IsHCTypeW`, `IsFrameW`, `blockW`, `IsHCTypeU`, `IsBesselMapSm`, `IsCWCont`, `smoothVecs`, `GapOK`, `aOf`, `AG`, `AS`, `dN`, `Mexp`, `IsLowUnitH`, `IsSPsiEquiv`, `eFun`, `rconv`, `l2SG`, `IsQuotMeas`, `muS`, `IsHaarOn`: all agree (form, signature, N_r, generic character, constants of the two inequalities). Differences: "for a unitary P" must be "for some unitary P" (∃ in `IsDSHpk`, `IsLowUnitH`); in (i) the scalars (a,b) reuse the index letter a and the fixed letter b; in (ii) the letter a is both the function a(h) and the summation index of Σ_a ℓ_a (fault (d)). The writer's INFERRED transcription of `IsSPsiEquiv`, `eFun`, `rconv`, `l2SG` is confirmed by my reading. |

## PER-UNIT VERDICTS

### P6.S6.R42a with lemmas L1-L8: major
Evidence: `ontoAll_of_classicalTheorems` (assembly read), `coefSupp`, `coef_zero_of_heis_relations`,
`pushforward_haar_real`, `petco`, `zetaNe_of_real` (+ `coefW_mul_lev`, `hgtS_mul_lev`), `realZeta`,
`upNe_of_heckeForm`, `HeckeForm`, `value_of_adjoint_of_mem_span`, `stepUp`, `pet_val_sum`, `chainUp_of`,
`thetaChain_upward_induction_fixed_metric`, `ip_unique`, `reach_is`, `ontoAll_of_chainUp`,
`surjective_of_adjoint_separates`, all read by me. Computations of L2, L3, L6, L7, L8, (iii), (iv) redone: correct.

- F1 (major, L1 proof). Three facts on theta functions are attributed to P6.S3.R01, which does not state them:
  (1) the Heisenberg operators ρ_H(y) map theta functions to theta functions; (2) the X-pairing satisfies
  ∫_X Φ_1 \overline{ρ_H(y)Φ_2} = ∫_X ρ_H(−y)Φ_1 \overline{Φ_2}; (3) absolute convergence of the X-pairing of two
  theta functions. P6.S3.R01 (8) states only the commutation ω(g,h)ρ(Z_0)=ρ((g,h)·Z_0)ω(g,h). Lean:
  `GlobalTheory.HeisThetaLaws.heis_theta_laws`, `GlobalTheory.ThetaPairingLaws.ipO_laws` (used in
  `coef_zero_of_heis_relations`). Fix: record them in the Ledger remark as part of (c) with these entry points,
  cite (c) in the proof. Also "(b) gives n ≥ 1": Lean gives n : ℕ (n=0 allowed); harmless, delete "n ≥ 1".
- F2 (major, L4 proof, first step). The archimedean non-vanishing (Lean `RealZeta`, proved by
  `GlobalTheory.RealZetaProof.realZeta`, 110 lines: product of joint harmonics, highest unit vectors of the
  lowest K-types, factorisation of the theta pairing over τ (`thetaInner_fockProduct_eq_prod_realPlaces`),
  Haar measure on G_∞ as a multiple of the product (`integral_realUnitary_haar_eq_prod_Upq_haar`), the zeta law
  at each τ, and for (b) the bound by the doubling height (`realMatrixCoeff_fockVectors_le_doublingHeight_pow`)
  with s_1=0) is cited to P6.S3.R03; the written P6.S3.R03 (a)-(d) does not contain this clause (the blueprint
  sketch of P6.S3.R03 has it as "Consequence"; the writer of P6.S3 omitted it). Fix: Ledger item (z) with the
  Lean entry points and the route; make L4, L5, L7 and the theorem conditional on (z); editors must either add
  the consequence to P6.S3.R03 or keep the ledger entry.
- F3 (minor, notation N1). The level of a stage and the length of a reach are called k throughout L1-L7 and the
  theorem, while the same subsection fixes the ranks (k,m,t) and r=k+m−1 (C.1: k is the rank of X_0). Fix:
  rename the level/length to j (C.1: j is the lift index), and the basis index k of the proof of L6.
- F4 (minor, L3). Add "c admissible" and "at level j ≤ m" (Lean `ForStage`, `hc.inf` used).
- F5 (minor, L4, (N9)). Define "adapted majorant"; also (N9) writes the archimedean places as w while (N7)
  uses w for finite places of E. Fix: define, and index archimedean places by τ.
- F6 (minor, L8). State the hypotheses as in Lean (positive form on C suffices; hermitian positive on A) or keep
  the special case explicitly; rename the labels in (5) (J is the label set).
- F7 (minor, Ledger (e)). The Witt-index half of (e) can be reconstructed from the Lean proof
  (`WittTwo.wittIndex_lt_and_two_split`): an isotropic E-subspace of V_{s'} gives at a real place an isotropic
  subspace of a hermitian space of signature σ_Y(j+1) (P6.S3.R01 (5)), so its dimension is at most
  ⌊(m−j−1)/2⌋ < 3m < t (P2.S4.R01b). Fix: prove it in the text; only the splitting of the places above 2 stays in
  the ledger. The other ledger entries are justified: (a) `finE_mem_lev` calls about ten local lattice lemmas;
  (b) depends on `halfWaves_span`; (c) and (d), (f), (g) are archive lemmas read at statement level; their
  reconstruction is outside the scope of a writer.
- F8 (minor, L5 proof). "unfolding over the fundamental domain" is a misnomer: it is the identification of the
  integral over the quotient with the integral over 𝔉_s (ledger (g)).
- F9 (minor, cross-reference, not repairable here). P6.S3.R05 (span, adjointness, level law) is printed only for
  stages of (𝔠,𝔴) (twisted); L4 and L7 use it for untwisted stages (Lean `UpSpan`, `UpAdj`, `LevelLaw`). The fix
  belongs to P6.S3.R05 ("for (𝔠,𝔴) (or for 𝔠)", as in P6.S3.R04).
- F10 (minor, cross-reference). The form of the Rallis inner product formula used (Lean
  `GlobalTheory.Core.Rk.IP.HeckeForm`: partial L-value, partial normalising factor d^S, doubling height, the
  value 1 of the local height on lattice stabilisers) must be the statement of P4.S4.R03, whose blueprint sketch
  shows a different form; P4 is not yet written. Editors: check when P4.S4.R03 is written.
- False dependencies reported by the writer confirmed: P6.S6.R42 (reverse), A.8.5; P6.S3.R01 missing from deps.

### P6.S6.R43: major (statement notation; proof correct)
Evidence: `joint_of_famAllQ_alt`, `rel_of_links_alt` (lines 22-90), `valuation_eq_zero_of_rootOfSUnitRatio`
read by me; `FamAllQ.lean` 23-31, `NotMemQBase.lean` 22-42, `FormsAtZero.lean` 30-69, `UnitRatio` unfolded. The
proof follows Lean line by line; I redid the two-element transport computation and the valuation argument
(κ^N=q, v_w(q)=0 by the served condition): correct.
- F11 (major, statement). Rewrite the data paragraph, the statement and the proof in the notation of P6.S6.R42
  (chunk e): twists s∈𝔗 with reference twist s_0, Q(s), 𝒮(s), the twist s(w) of a finite place w of 𝕃,
  𝖢_u, λ_s(F), ϱ_s(F), α_s(F), perCol_{u,μ(s)}, col^0_s, dsc_s, c_Top, c_Bot, bottom datum 𝖽 with period
  P_𝖽, links (LV),(LT),(LD),(LS),(LC),(FR) and ∼_𝒮; avoid t, n, r, f, d, 𝒯, r_S, M_u; m=2r_S+2. Add the
  assumption of A.6.2, A.6.3 (Lean hypotheses `HarishChandraModules`, `CuspRapidDecay`).
- F12 (minor). G^♮ is defined only for G∈CT but is applied to level-0 elements; P6.S6.R42 identifies elements of
  the level-0 spaces with their underlying maps; follow it.

### P6.S6.R43a: major (statement)
- F13 (major). Fix the convention of R_e and T_∞: write them as weak integrals ⟨R_e y,x⟩=∫e(h)⟨R(1,h)y,x⟩,
  ⟨T_∞y,x⟩=∫ph(h)⟨R(h,1)y,x⟩ (inner products linear in the first variable), i.e. R_e=∫e(h)R(1,h)dμ_f(h).
- F14 (major). (C4): print the Lean condition `FixedHyp`: L_0 a unimodular lattice, z_u∈L_0, for every prime 𝔓
  non-zero c_a∈E, equal to 1 when 𝔓|g, with (L_0∩X)_𝔓=(Σ𝒪_E c_ae_a)_𝔓, and c∈E, c z_u∈(L_0∩X^⊥)+X ⇒ c∈𝒪_E.
- F15 (minor). (B): g,g_0 natural numbers (no ≥1); σ_v a map to bounded operators (a unitary representation
  in the Hida setting).
- F16 (minor). (C12) not checked (`IsTextNorm`); the measure tie is correctly kept as a separate condition.
- Notation (minor, editors): a (index), f_a, d_v, g_0 reuse fixed letters; kept, since P6_S6_g refers to them.

### P6.S6.R43b: major (statement (iv)); proof correct
Steps 1-3 redone (Γ-invariance, K_u-type, equivariance; uniqueness of the decomposition γ_f h_c κ; dimension
count): correct, and follow `colsEquiv`, `decEquiv`, `equi_dim`.
- F17 (major). (iv): ι_C lands in the column space C^{rec}_u of the abstract record (rem:P6.S6.R43a.abstract),
  not in the C_u of this proposition; source is 𝖢_u of P3.S4.R02 (P8). Rename.
- F18 (minor). Define Γ_f(u) (finite components of Γ(u)).

### P6.S6.R43c: minor
Steps 1-5 checked. Step 1 (bi-invariance under an open compact K'), Step 2 (commutation), Step 3 (class
numbers) correct.
- F19 (minor). Step 5: Harish-Chandra's finiteness theorem is A.6.2 (Appendix A list), not A.6.3; the
  statement that square-integrable, K-finite, Z-finite functions on Γ\G_∞ are automorphic forms (moderate
  growth) is asserted without citation; the projection property of Step 4 is cited to a book outside Appendix A
  (Schur orthogonality is A.6.7, formal degree A.6.1). Fix the citations.
- F20 (minor). Name the measure of the formal degree (the fixed Haar measure μ_v of U(J_{ε_v})).

### P6.S6.R43d: major (proof of (ii))
(i): the reduction to Jiang-Sun-Zhu (A.6.4) is correct: R=H_z⋉N_r is the Bessel subgroup of (U(V),U(W_0)),
ψ_c generic and H_z-invariant (checked: H_z fixes e_a, z), π|_{H_z} irreducible by the HC-type hypothesis
(conjugation by g_0 maps the block U(k) onto H_z), smooth Bessel maps = continuous R-equivariant maps.
- F21 (major, (ii)). The reduction applies the projection property (stated in R43c for an integrable
  coefficient) to ρ(d\overline{⟨σ(·)w,w⟩}) on 𝓘, but integrability of this coefficient is neither a hypothesis
  of (ii) (Lean assumes only integrability of g↦e(g)W(xg)) nor proved; so the claim "the gap is not needed" is
  unjustified for (ii). Fix: obtain integrability from the gap hypothesis by A.6.8 (decay of matrix coefficients
  of discrete series far from the walls; in deps), and say so.
- F22 (minor, (ii)). Smoothness of A(v) and the bound of |A(v)(1)| by Sobolev norms carry no reference;
  "finite-dimensional unitary character" should be "finite-dimensional unitary representation π⊗ψ"; the equality
  W(x)=A(w)(x) everywhere needs the continuity of W. Fix.
- F23 (minor, statement). "for some unitary P"; rename (a,b) to (α,β) (as P6_S6_g already does); in (ii) write
  ψ(g)=exp(i Re(c ℓ(g))) with ℓ=Σ_aℓ_a defined in the setting, so that a is not both index and function.

## COMPLETENESS
All 6 units present in file order (R42a, R43, R43a, R43b, R43c, R43d), labelled `res:<id>`, the split lemmas
`res:P6.S6.R42a.L1`-`L8` before the theorem, each with origin mark and \Lean line whose first entry is the
audited root. Ledger remarks: two (L1 ledger, R42a ledger), justified except as in F1, F2 (missing items) and F7
(partly reconstructible).

## RULES W1-W12, DENSITY
W3: F1, F2, F19, F22. W5: F14 (inference printed as fact). W6: F3, F11, F17 and the minor letter reuse noted.
W7: Lean names appear only in \Lean lines and Ledger remarks (accepted practice). W10/W11: no footnotes, no em
dashes, British spelling, no voice of the authors. Density: adequate; L2 is a short measure-theoretic argument
(acceptable; the Lean push-forward route would be shorter), no textbook re-derivation to cut; no proof too thin
apart from the cited gaps.

## BUILD
`build_section.py ... --name P6_S6_f_ref`: OK, 19 pages, 0 undefined control sequences, 0 multiply defined
labels, 52 undefined references (other sections), 11 overfull boxes > 10pt.

## REPAIRS MADE (see evidence file, REVIEW RESPONSES)
All findings F1-F8, F11-F23 repaired in `P6_S6_f.tex`; F9, F10 are cross-references to other sections and are
left to the editors (noted in the text where relevant: none printed; listed here and in the evidence file).
