# Referee report: chunk P6_S6_b (units P6.S6.R10b, P6.S6.R10c, P6.S6.R11, P6.S6.R12)

File refereed: `paper/tex/sections/P6_S6_b.tex` (writer's draft kept at
`paper/tex/build/scratch_P6_S6_b_referee/P6_S6_b.writer.tex`). Notation of the preceding chunk
(`P6_S6_a.tex`: R08, R09, R10, R10a) taken as binding for the objects defined there.

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| res:P6.S6.R10b.D1 | (no \Lean line in draft) `...CuspAlongSmoothLifts.IsCuspOfType`, `Formalism.L2.Theta.{IsAutFun, IsAutFunSm, IsCuspFun, IsTypeAt}`, `Formalism.IndefR.Datum.{IsThetaFunO, IsWeilDatumO, thetaKO}` | DEVIATION (minor) | no \Lean line; theta kernel claimed continuous and left invariant without saying that this follows from the Weil-datum axioms `om_pres`, `om_aut`, `om_cont`; letter psi used for the additive character (fixed letter: primitive character); theta used both for the infinite family and the theta kernel; "real embeddings" (they are the archimedean homomorphisms of `IsInfFam`); the height ht, used in "rapidly decreasing", is not defined (`GlobalTheory.Grow.height` = product over places of max(1, norm g_v, norm g_v^-1), `AdelicU.heightGL`, `htOf`); Bochner convention of the constant-term integral not stated; unreferenced claim that the Gelfand operators generate the centre. Unfolded: IsAutFun, IsAutFunSm, gelf, normInf, Rder, IsCuspFun, IsIsoFrame, NI, IsTypeAt, SmoothVec, IsThetaFunO, symplOH, heisO, IsWeilDatumO, thetaKO: otherwise EXACT. |
| res:P6.S6.R10b.L1 | `GlobalTheory.Chain.LiftConv.integrableOn_of_rapidDec` | EXACT | hypothesis `ThetaGrowth D` of the Lean statement is discharged by `KernelSeminorm.thetaGrowth` (Ledger (iii)); typo sob(f) for sob(Psi) in (eq. kb). |
| res:P6.S6.R10b.L2 | `GlobalTheory.T.cusp_type_approximation_by_fock_lift` | DEVIATION (major) | Lean hypotheses missing from the print: `LiftsCuspidal`, `ThetaLocalInputs`, `Sizes D`, `RowBase R`, `G.Is`, and the integrability hypothesis `hint`; the fundamental pair of the source is `G.meas t i j` (depends on the twist t), not mentioned; "cusp form of type on $A$" ($A$ undefined at that point; Lean source node `G.V i j`). |
| res:P6.S6.R10b.L3 | `GlobalTheory.CuspLocApprox.isCuspFun_of_locApprox` | DEVIATION (minor) | print adds the hypotheses "f continuous and left invariant"; Lean assumes only `LocApprox V f` (left invariance is derived: `leftInv_of_locApprox`); special case printed. |
| res:P6.S6.R10b | `GlobalTheory.T.cuspidal_lift_smooth_at_cusps` (and `FlipRun.cuspStep_of_large_flipRun` for (b)) | DEVIATION (major) | (1) (Sz): Lean `(D.hc τ).b ⟨j+1⟩ - (D.hc τ).b ⟨j⟩ > 2 bigN^3` for `j+1<m` is 0-indexed; the paper's list $\mathbf b(\tau)=(b_1,\dots,b_m)$ (P3.S4.R01(a)) is 1-indexed, so the printed range "$b_\tau(j+1)-b_\tau(j)$, $j+1<m$" names $b_0$ and drops $b_m-b_{m-1}$; correct: $b_{l+1}(\tau)-b_l(\tau)>2N^3$ for $1\le l\le m-1$; (2) $s$ not given: `sLen D = r+6`, so $N=k+m(t+r+7)$; (3) the letter $t$ means the rank $t$ in (Sz) and the twist in (b) inside one statement; the letter $b$ is the fixed $b=e^{x^\varepsilon}$; (4) (b) says "for every grid choice": `Big` quantifies over choices `ch : Choice R`, and a grid choice (R10a(c)) is a different object; (5) the pairs of the arrows (`neg (G.V (i+1) j)`, ... ) and the dependence of the fundamental pairs at $V_{i,j}$ on the twist (`G.meas t i j`) are not stated; (6) (b) is printed inside the scope "Let D be a point with (Sz), R, G ..." although it is a separate eventual statement independent of D, R, G; (7) "local vector w for e" omits "relative to the vacuum of the real match at the arrow" (`IsLocVec W a.pair e (vacOf ρ a) φ f`); (8) the grid (`GlobalTheory.Grid.GridPre` with axioms `GridPre.Is`), its nodes, prescribed parameters and multiplicity maps are not defined at this point of the paper (constructed in P6.S6.R43a / P9.S6.R01; the draft cites R10a, which defines grid choices, not grids); the row base was glossed as "measures are fundamental pairs" (Lean: level-normalised measures with fundamental domains, `models_νY` etc.). The second hypothesis `LiftsCuspidal` of the Lean root is discharged from the published inputs (`twisted_thetaLift_cuspidal : ThetaLocalInputs → LiftsCuspidal`, statement read): correct. |
| res:P6.S6.R10c | `GlobalTheory.RowTest.sumRatK_of_sumOKK` (further roots for (a), (c), (d), (e)) | DEVIATION (major) | (1) first root is the implication `SumOKK → SumRatK` with no published inputs; printed as a consequence of the published inputs; (2) `SumRatK` quantifies over all `x : A.fam.amb.FR t` (all rational points), printed "good rational x" (goodness occurs only in `ProjAt`, `FormulaAt`); (3) the letter x (fixed: the scale, which occurs in the eventual quantifier of the same statement) used for the rational point; t, a, u, d fixed letters used for twist, index, form; (4) (c) drops the conjunct `SquareConv` (integrability of the big kernel and of the translated small kernel) of `SquareNonzero` and states the rest vaguely; (5) "the field condition of ch" undefined (`Choice.FieldOK` = `NumbersIn`: eight families of numbers in $\sigma_0(\mathbb L)$); (6) "for every grid choice ch" instead of the choice; (7) row local matching should be cited as P4.S6.R07. (a), (d), (e) otherwise EXACT (constants 0, 0 confirmed in `rowSum_of_hypotheses_alt`, `twist_linear_independence_test`, `twisted_period_identity_local`). |
| res:P6.S6.R11 | `GlobalTheory.RowReal.genPer_multilinear` | WRONG | the draft re-defines genPer and GenConv before the lemma with Fock vectors $\mathrm{fock}(d_{1,j},Q)$ of the pure datum itself; Lean `genPer`/`GenConv`/`defPer` use the moved vectors `movedVec t S (d.1 j)` (as R08(c) does); the printed (iii) is then about a different object, for which R09 does not apply. Further deviations: (ii) is pointwise in Lean (any choice, any t a M d y, hypothesis `∀ Q ξ η, GenConv`), printed only inside the eventual quantifier under SumOK etc.; (iii) (`genPer_move`) is pointwise with explicit hypotheses (`hL`, `hMr`, `hMc`, `hd1`, `hd2`, `hξ`, `hη`, `h1`, `h2`) and no convergence hypothesis (Bochner convention), printed inside the eventual scope; (iv) (`gen_left`) holds for all a, ξ, t, y, η, printed only for the data of the support range; $\rho$ used for both $\rho^+$ and $\rho_X$; $\tau$ used for expansions and for places in one unit. |
| res:P6.S6.R12 | `GlobalTheory.RowReal.invLine_big` | DEVIATION (major) | the first root `Big InvLine` (finite set, sizes, good entries P, a map e into OM(P) chosen before the data, and for every datum an invariant form l with defPer = l∘e) is not printed; the print states only `PeriodsOnLine` and `RealLine`; "for every grid choice" instead of the choice; defTot printed without its arguments; Lean-like names weylSub, hw, n_R in OM; P used for Fock pairs while P denotes entries in R07 to R10. PeriodsOnLine and RealLine otherwise EXACT (`periodsOnLine_of_invLine`, `realLine_of_periodsOnLine` proof-read). |

Every Lean declaration named above was read by me with `rhq.py src`/`sig` (definitions unfolded as listed).
Not unfolded (NOT CHECKED beyond name level): `GridPre`, `GridPre.Is`, `Node.Cusp`, `IsMatched`, `kerBig`,
`kerSmall`, `IsLocVec`, `IsGridArrow`, `IsCuspListed`, the eleven field predicates of `SumOK` beyond R10a.

## PER UNIT

### P6.S6.R10b: verdict major
Evidence: `cuspidal_lift_smooth_at_cusps : LiftsCuspidal → ThetaLocalInputs → ∀ D, LiftsCuspidalSmoothAt D`;
`LiftsCuspidalSmoothAt D := Sizes D → ∀ ... R G, RowBase R → G.Is → CuspAlongSmooth G`; `Sizes`, `bigN`, `sLen`
(file `.../NodeYPredEqChainVertexAtRowZeroLast.lean` 25-30); assembly `cuspidal_lift_smooth_at_of_cuspidal_lift`
(5 arrows x 4 properties) proof-read; (X) leaves `XArrowCusp.theta_lift_isCuspidal`, `ThetaLiftTypeX.theta_lift_hasKType`
proof-read and match the text; (th) leaf `ThLiftCusp.theta_lift_of_cusp_form_isCuspidal` proof-read: it does NOT follow
the pattern L2 + L3 that the draft asserts (weighted global approximation `twist_thetaLift_approx_fockSpace`,
`twist_cuspForm_approx_thetaLift`, conclusion by `ThLiftCusp.isCuspFun_of_approx`); (b) `cuspStep_of_large_flipRun`
(Big.and of `cusp_transition_rightward` and `flipRun_descending_cusp_transition`), rightward half
`RightArrowCusp.cuspStep_rightward` proof-read (constants 0, 0; `exists_gridPre`, `sizes_of_sizeRows`, part (a) for the
(X) arrows of the realising grid, transfer `lift_right_of_smooth`).
Findings:
1. (major, statement) (Sz) indexing/range, value of s, letters t and b, "grid choice", arrow pairs and twist-dependent
   fundamental pairs, scope of (b), local vector clause, forward reference of the grid (see table). Fix: state (Sz) as
   $b_{l+1}(\tau)-b_l(\tau)>2N_{\mathsf P}^3$ ($1\le l\le m-1$), $N_{\mathsf P}=k+m(t+r+7)$; twist $\mu$; "the choice";
   arrows listed with their pairs; fundamental pairs at $V_{i,j}$ per twist; (b) as a separate item under the published
   inputs; Ledger entry (x) for the grid with the forward reference.
2. (major, statement) L2 missing hypotheses. Fix: add published inputs, (Sz), row base, grid, twist, integrability.
3. (minor, statement) L3 special case. Fix: drop the extra hypotheses; derive left invariance from the approximation.
4. (major, proof) L3: "$\mu(\mathcal F_I)<\infty$ (apply this to the constant $1$)" is not an argument. Fix: covering
   argument $\mu(\mathcal F_I)\le\sum_\gamma\mu(\mathcal F_I\cap\gamma\mathcal K)=\mu(\mathcal K)$; also show that
   $n\mapsto f(ng)$ is integrable (uniform limit of continuous invariant functions).
5. (major, proof) (th), (up), (dn): the draft presents an inferred proof pattern as the proof; for (th) the Lean proof
   is different. Fix: these properties are Ledger input (ix), with the (th) mechanism described as read.
6. (major, proof) (b): the draft attributes listedness to Ledger (vi); Lean uses part (a) for the (X) arrows of a grid
   realising the choice and the transfer `lift_right_of_smooth` (not ledgered). Fix: rewrite following
   `cuspStep_rightward`; add the transfer and `flipRun_descending_cusp_transition` to Ledger (viii).
7. (minor) D1 issues (table); typo sob(f); Ledger (i) "a ∈ ℕ" for $\varrho$; Ledger (viii) name typo
   `cuspStep_down_ow_large_flipRun` (correct: `cuspStep_down_of_large_flipRun`); height comparison stated without
   its one-line reason; letters K (field), m (lifts) reused as constants in the proof of L2.
Ledger remark justified: (i) dominates 202 declarations, (iii) calls `kernelBound`, (iv) 563, (vi) 114: not
reconstructable at this length. AssemblyLedger accurate.

### P6.S6.R10c: verdict major
Evidence: `sumRatK_of_sumOKK : SumOKK → SumRatK` (proof: `SumRat.vK_mem` with SumOK at all t a); `SumRatK := Big (FieldOK →
∀ t x a, vK ch t x a ∈ range embLL)`, `x : A.fam.amb.FR t`; `rowSum_of_hypotheses_alt` proof-read (11 fields, 0, 0);
`constK_alt` proof-read (`SquareNonzero` = ∃ M, M.Is t ∧ ∃ Θ Θ', IsMatched ∧ ∃ z g g₁, SquareConv ∧ ∫ translates z
(kerSmall Θ' g g₁) ≠ 0; `SquareConv` = integrability of `kerBig` and of `translates z kerSmall`; `translates z φ u =
Σ z_k φ(u k)`; c : Fin m → Fin m → T → ℂ); `twist_linear_independence_test` proof-read; its first input
`twisted_theta_lift_automorphic` → `RowLift.twisted_lift_from_base_field` proof-read: grid realisation
`twist_row_lift_exists`, `LiftsCuspidal` on the (X) arrows, `start_mem`, `transport_stepS`, `row_induction`;
`twisted_period_identity_local` and `proj_thDn` proof-read.
Findings:
1. (major, statement) (b) as consequence of the published inputs and restricted to good x; x clash. Fix: (b) as the
   implication (a) ⇒ (b) with the same constants, for all rational points z.
2. (major, statement) (c) drops SquareConv. Fix: print the conjunct with translates and degree made explicit.
3. (major, statement) field condition undefined; "grid choice". Fix: unfold `NumbersIn` at one level; "the choice".
4. (major, proof) (d): "follow from R10b(a) applied step by step" is an inference not matching Lean (R10b(a) concerns
   cusp forms of type on a grid; the archive realises the choice's bottom row by a grid and uses Ledger (vi)). Fix:
   rewrite following `twisted_lift_from_base_field`; ledger the realisation and transport lemmas.
5. (minor, proof) (c): "onto (R10a)" and "a field of the grid choice" mis-cited (axiom `onto_big` of the real match;
   admissibility `hch.const`). Fix citations.
6. (minor) notation t, a, x, u, d, ch, M, tau against C.1 and the notation of R08/R10a.

### P6.S6.R11: verdict blocker
Evidence: `genPer`, `GenConv`, `defPer` (moved vectors); `genPer_multilinear` (pointwise, hyp. ∀ Q ξ η GenConv);
`genPer_conv` (Big, 0, 0) proof-read; `genPer_move` (pointwise; hyp. hL, hMr, hMc, hd1, hd2, hξ, hη, h1, h2; no
convergence) proof-read; `outer_move`, `pathLift_column_translate`, `kappa_fst_move`, `measurePreserving_mul_right`,
`map_mul_right_of_finE` read; `gen_left` (Big, all a ξ t y η) proof-read; `integrableOn_of_cocompact` proof-read.
Findings:
1. (blocker, statement) local re-definition of genPer/GenConv without moved vectors. Fix: delete it and use R08(c).
2. (major, statement) (ii), (iii), (iv) printed in a narrower scope than the Lean. Fix: (ii), (iii) pointwise with the
   Lean hypotheses and the Bochner convention made explicit; (iv) for all 𝔦, ξ, μ, y, η.
3. (major, proof) (iii): right invariance of the volume data under the real points is used but not justified. Fix:
   a measure at a level is a Haar measure giving measure 1 to the open subgroup $\{h:h_f\in K\}$; right translation by
   an element of it multiplies by the modular character, which is therefore 1 (`map_mul_right_of_finE`).
4. (minor, proof) (i): "$\nu(\mathcal F)=\sum_\gamma\nu(\mathcal F\cap\gamma C_V)\le\nu(C_V)$" (the equality is
   false, the inequality needs left invariance). Fix the chain.
5. (minor) notation (ρ for ρ^+ and ρ_X, τ for expansions, t/a/d letters).

### P6.S6.R12: verdict major
Evidence: `invLine_big` (Big; C0 = max of gen_left, genPer_conv constants), `InvLine`, `invLine_of_iso` proof-read
(e(Q) = ⊗ tc_j Q_1j ⊗ ⊗ tr_i Q_2i ⊗ Aψ⁻¹(ch.ξ) ⊗ Bf⁻¹(R.prX.flip ch.cv.v), independent of the data; frames via
`posOnb_of_defNode`; Bf needs `models_inf`, `models_cX`, `models_prX`, `hch.weil`); `periodsOnLine_of_invLine`,
`realLine_of_periodsOnLine`, `periodsOnLine_big`, `realLine` proof-read.
Findings:
1. (major, statement) first root InvLine not printed. Fix: add it as part (a).
2. (major, proof) Step 1 uses R10(a), (b) without checking their hypotheses (orthonormal frames at $V^{\rm top}_0$ and
   $V_{0,m}$, models of 𝓡, Weil datum over 𝓡). Fix: add them with sources (`posOnb_of_defNode`, core (H5),
   admissibility).
3. (minor, proof) e defined after fixing the data and $\eta_{ch}$ not identified. Fix: define e from the choice
   alone with $\eta_w=(v\mapsto\mathrm{pr}_X(v)(w))$ and note $F_{\eta_w}=\mathrm{formTop}(\mu,y)$ by definition.
4. (minor) notation (weylSub, hw, n_R; P for Fock pairs; K for a constant; defTot arguments).

## COMPLETENESS
All 4 units present, in file order (R10b, R10c, R11, R12), labelled res:<id>, with origin marks and \Lean lines; the
split items D1, L1, L2, L3 are labelled; D1 had no \Lean line (fixed). Ledger remarks: R10b.Ledger (i)-(ix) and
R10c.Ledger are justified by the size of the cones; in R10c (d) the draft had an unledgered and inaccurate step (fixed
with new ledger entries); R11 and R12 need no ledger.

## RULES W1-W12, DENSITY
W6 (one letter one meaning; notation of earlier results): several violations (t, a, d, x, u, b, K, m, Φ, θ, ψ, ρ, τ),
fixed by adopting the notation of R08/R10a (μ, 𝔦, 𝐝, z, 𝖬', ϖ, 𝖼𝗁) and renaming locally. W7: Lean-like names in a
display of R12 (weylSub, hw) replaced by $W_\psi$, $W_{\rm base}^\ast$. W3: inferences presented as proof in R10b
((th), (up), (dn), (b)) and R10c (d) (fixed). Density adequate: the convergence estimates of L1, L2 are the archive's
and are not textbook re-derivations; nothing to cut. R11 (i) and L3 now share the covering argument (stated once in
each; short).

## BUILD
`build_section.py ... --name P6_S6_b_ref` on the draft: OK, 14 pages, 0 undefined control sequences, 59 undefined
references (other chunks), 37 overfull boxes. After repair (`--name P6_S6_b`): OK, 16 pages, 0 undefined control
sequences, 68 undefined references (other chunks), 51 overfull boxes (long Lean names). Not fully repaired: the grid of
R10b (Lean `GridPre`, `GridPre.Is`) is still defined only later (P6.S6.R43a, P9.S6.R01); recorded as Ledger item (x).
The matched pairs and kernels of R10c (c) and the square hypotheses remain at name level (Ledger).
