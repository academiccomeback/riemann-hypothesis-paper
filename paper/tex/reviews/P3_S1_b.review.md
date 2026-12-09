# Review of P3_S1_b (units P3.S1.R10d to P3.S1.R19, chunk 2 of 3 of P3.S1)

Referee of chunk P3_S1_b ("Hermitian lattices over number fields", units R10d, R10e, R10f, R10g, R10h, R10i, R10j,
R10k, R10l, R10m, R11, R12, R13, R15, R18, R19 in file order). Files reviewed: `paper/tex/sections/P3_S1_b.tex` and
`P3_S1_b.evidence.md`; the writer's versions are kept in `paper/tex/build/scratch_P3_S1_b_referee/P3_S1_b.writer.tex`
and `P3_S1_b.writer.evidence.md`. Read first: blueprint CONVENTIONS (C.1 to C.4), STYLE RULES W1 to W12, Appendix A
entries A.3.2, A.3.3, A.3.4, A.3.6, and the definitions of chunk P3_S1_a that this chunk uses (R01 with (G1) to (G5),
R16, R02, R04, R07, R10, R10a, R10b, R10c).

Lean read for this review (`rhq.py sig/src`):
- Statements: `Formalism.HN.HNStep`, `HNSlopes`, `SlopeIneq`, `HNSum`, `ShiftInvariance`, `HtImage`, `SizeIneq`,
  `GramBlock`, `PlaceSplit`, `Rerealize`, `QuotRealize`, `DualPl`, `SlopeIneqMean`; `Formalism.F.SlopeInequality`;
  `Formalism.ExtensionFiltration.DescentSlope`, `SpanMuMin`, `GoodBadCut`; `Formalism.AtG.SlopeInequalityDenominators`;
  `Formalism.DivisionValues.KappaInvariance`, `DivIntoDualShift`, `ShiftPairing`; `Formalism.E.SubIndexNorm`,
  `HermDual`, `CovolGram`; `Formalism.HN.DualPolygon.key_lemma`, `mu_dual`, `rank_range_eq_and_degree_le`,
  `norm_starProjection_le`, `hnSum_orth`; `GlobalTheory.DescentFamily.descent`, `GlobalTheory.CutNum.slope_good_ge`.
- Definitions: `IsLat`, `IsSat`, `muMin`, `muMax`, `hnStep`, `slopeList`, `hnPoly`, `dualZ`, `ht`, `size`, `htQ`,
  `sizeQ`, `leastSize`, `largestSize`, `opNormAt`, `htMap`, `nPl`, `muDef`, `muMaxDef`, `muMinDef`, `logDisc`,
  `dualLat`, `dualFrame`, `realize`, `fcoord`, `normAt`, `majAt`, `F.muMax`, `F.slope`, `F.slopes`, `scaleFrame`,
  `detRatio`, `meanLog`, `DivisionValues.lcv`, `DivisionValues.gram`, `denIdeal`, `IsShift`, `IsShiftAt`, `smulLat`,
  `matLat`, `vw`, `localization₂`, `locS`, `hdual`, `AllWt.IsGram`, `HasGram`, `slope_sq`.
- Proof bodies read in full: `hnStep_of`, `hnSlopes_of`, `slopeIneq_of`, `rank_range_eq_and_degree_le`,
  `norm_starProjection_le`, `hnSum_of`, `shiftInvariance_of`, `duality_basic`, `span_min_slope`, `descent_slope`,
  `grid_lemma_A`, `DescentFamily.descent`, `DescentFamily.numeric`, `CutNum.slope_good_ge`, `CutNum.numeric`,
  `divisor_into_dual_shift`, `shift_pairing_formula`.
- Every name in the 22 `\Lean` lines (72 names) resolves in the index.

## Overall verdict

All 16 statements are the Lean statements (with the deviations listed below, each of which is either a harmless
restriction to the cases where the Lean value is not a totality convention, or a statement that follows from the Lean
one). I redid every proof and every computation: all are correct, and those of origin F follow the Lean proofs read
above. The one proof that is not the formal proof (R10l, origin R; the 1600-line `DualPl.lean` is not followed) is a
complete and correct reduction. No blocker, no major. Eight minor findings (notation against C.1/W6, duplication of
chunk P3_S1_a, four citations of R02 outside its hypotheses, four thin one-line steps, two "is clear", origin marks).
Build: OK, 14 pages, 0 undefined control sequences (the 72 undefined references are to other chunks and Appendix A).

## Findings (as found in the writer's draft)

- **M1 [minor, notation, W6 and C.1(7)]** The paragraph "Framed spaces" (before R10j.L2) re-introduces the objects of
  R01 with other symbols: $(V,b,X)$ for $(V,\beta,X)$, $z_v(x)$ for $[y]_v$, $\|x\|_v$ for $\abs{y}_v$,
  $\langle x,y\rangle_v$ for $h_v(y,y')$, $E_V,E_v$ for $\mathcal E_\iota,\mathcal E_v$, $n_\infty$ for $|S_\infty|$;
  it re-defines rk, ht, size, and it calls $\mathbb K$ "a totally complex number field with an involution" (no
  involution is used, R01 has none; the Lean `StarRing K` is not used by `realize`, `fcoord`, `normAt`, `majAt`). The
  R10j statement re-defines $\operatorname{ht}(L/S)$, $\operatorname{size}(L/S)$, least and largest size (R01(iii) has
  $\operatorname{ht}(N,S)$, $\operatorname{size}(N,S)$; R10j(a) needs the value at $S=A$, which the formula gives as 1);
  R10l re-defines $A^\vee$ and the dual frame (R01(iv)); R10m re-defines lcv (R01(iii)).
  FIX: paragraph rewritten as a recall of R01/R16 in their symbols, with $\operatorname{size}_{\min}$,
  $\operatorname{size}_{\max}$ as names for the least and largest size, $T_v(\varphi)$ as name for the matrix of
  R16(c), and the convention $\operatorname{ht}(N,N)=1$; all units switched to R01's symbols; re-definitions replaced
  by references.
- **M2 [minor, fixed letters, C.1(1) and W6]** Fixed letters reused: $x$ for vectors throughout (105 occurrences); $b$
  for bases (R01 uses $\beta$); $t$ in R18; $u$ for bases (R10f.L1, R10j.L1, R10j) and vectors (R15); $d_l$ in R19;
  $a,a'$ indices (R10m, R10j.L1); $a,b$ elements (R10g); $j$ index (R19); $f\in V$ (R13); $\epsilon$ for a map
  (R10f.L1); $p_0$ (a level-11 symbol) in R10f.L2; $\psi'$ ($\psi$ is the character) in R18; $J$ (a level-6
  parameter) in R10k, R10l. Global letters clash: $R$ for the ring ($R$ is the row lattice, macro `\Rrow`) and $E,F$
  for Euclidean spaces ($E$ is the host field); chunk P3_S1_a uses $\mathcal R,\mathcal E$. Also $N_g$ with $g$ the
  integer of R15. The evidence claim "x and b follow R01" is wrong (R01 uses $y$ and $\beta$).
  FIX: renamed ($z$, $\beta$, $\gamma$, $e_i$, $\beta^\#_l$, $l,l'$, $y_1,y_2$, $\jmath$, $\vartheta$, $\varphi'$,
  $\mathcal J$, conjugation bar, $\mathcal R$, $\mathcal E,\mathcal F$, $N_\pm$, $\lambda$ for the real parameter of
  R11(b), R13).
- **M3 [minor, density: duplication of earlier results]** R10j(b) re-derives the size formulas
  (display `eq:R10j-sizes`), which are R16(e); R13(ii) re-derives $\slope(B^s)=\slope(B)$, $\rk B^s=s\rk B$, which is
  R02(d); R10d(a), R10f.L1, R10i quote Bourbaki for facts that are (G1), (G3) after R01; R10j.L2 repeats the argument
  of the proof of R16(f) (kept, since R16's statement does not contain the place decomposition: EDITORS may move
  `Formalism.HN.place_decomposition` into the statement of R16).
  FIX: cite R16(e), R02(d), (G1), (G3); display `eq:R10j-sizes` removed, its one use (R10l Step 5) now cites R16(e).
- **M4 [minor, citation outside hypotheses]** R11(b) ($\cO y$), R11(c) ($\varphi(A)$, $A$) and R15.L1 (any $N'$) use
  $\slope(N)=-\frac{2}{[\mathbb K:\Q]\rk N}\log\operatorname{ht}(N)$ "by R02", but R02(a) is stated for good framed
  lattices ($\mathbb KL=V$), which these modules need not be. The formula holds for every non-zero finitely generated
  $N$ by R16(e) ($\slope=-2\log\operatorname{size}$). R10l Step 4 also cites R02 where the definition of $\slope$ and
  R04(b) are what is used. FIX: cite R16(e) (and R04(b) with the definition in R10l).
- **M5 [minor, thin steps]** R13 asserts $\kappa_B\ge\kappa_A$ without reason ($\Phi$ injective, $\Phi(A)\subseteq B^s$);
  R11(c) stops before the last combination (with $\rk I=\rk A$, $\slope(I)\ge\slope(A)-h(\varphi)$) and does not say
  $B\ne0$; R10e(d) omits $N=0$; R10f(a) uses $L\ne0$ tacitly; R10l.L1 leaves $\deg L'=-\deg L$ implicit; R10k(b)
  uses tacitly that $S$ saturated in $A$ is saturated in $N$ and that the map $p\rho(y)\mapsto\rho''(\pi y)$ is well
  defined. FIX: one clause each.
- **M6 [minor, citation]** R12(c) cites R08a for $\ell_w$, which is defined in R01(vi). FIX: cite R01(vi).
- **M7 [minor, W3]** "$\ge$ is clear" (R10g(b)) and "(c) is clear" (R10m). FIX: the one-line reasons written.
- **M8 [minor, editorial; NOT repaired: origin marks are kept by instruction]** R10d, R10e, R10f, R10g, R10h, R10i and
  R11 carry `\Origin{C}` but state the archive's generalisation (an arbitrary ring acting on $V$, an additive
  realisation; R11(b),(c) are number-field statements of the formalization) and print the archive's proof. Under W4
  ("on any mismatch the unit becomes origin R or F"; "the archive's own proofs of classical theorems are not
  reproduced") R10d, R10e, R10f, R10g, R10h and R11(b),(c) should be origin F; R10i and R11(a) can stay C (their
  proofs are then optional). R10j is marked R but its proof follows the formalization (could be F). The writer made
  the same recommendation; EDITORS to decide.

Not findings (checked, no change): R11 states two further Lean roots (`SpanMuMin`, `DescentSlope`) as (b), (c) and its
title has "; two consequences" (reported by the writer; consistent with `lean_roots`); R12(c) added from the Lean root
`SlopeInequalityDenominators` (correct); the auxiliary lemmas R10f.L1, R10f.L2, R10j.L1, R10j.L2, R10l.L1, R15.L1 are
correctly reported for numbering (W9); R10f.L2 is stated for $C\ge0$ (Lean allows any $C$; for $C<0$ both sides vanish;
only $C>0$ is used); no ledger remark in this chunk.

## Unit by unit

### P3.S1.R10d (canonical steps) — verdict: minor (M2, M3, M8)
STATEMENT. `HNStep`: for `IsLat ρ L` and θ: `IsSat ρ L (hnStep ρ L θ)`; `≠ ⊥ → θ ≤ muMin`; maximality among
non-zero `N ≤ L` with `θ ≤ muMin ρ N`; strict inequality for `hnStep < N ≤ L`. `hnStep = sSup {N ≤ L, N ≠ ⊥, θ ≤
muMin ρ N}`, `muMin` = inf of quotient slopes over saturated `N ≠ L`: these are R10(ii),(iii). Text = Lean.
PROOF. `hnStep_of` read in full: γ = deg − θ rk supermodular (`sm`), (P) ⇔ θ ≤ μmin (`charP`), closure under sums
(`supP`), finite sum (`FinSup`), saturation via `SatR` + `saturProps`, strictness via `RatioMax`. Text follows it;
checked (4): γ(N+A)+γ(B) ≤ γ(A+B)+γ((N+A)∩B) uses N+A+B = A+B; (d): from (deg N'−deg F)δ0 ≤ y0(rk N'−rk F) with
N' = M+F, δ0(γ(M+F)−γ(F)) ≤ (y0−θδ0)δ' ≤ δ0(γ(N0)−γ(F)). Correct.

### P3.S1.R10e (slope list and polygon) — verdict: minor (M5, M8)
STATEMENT. `HNSlopes`: antitone `slopeList`; card{j : θ ≤ λj} = rk hnStep; Σλ = deg L; deg N ≤ hnPoly(rk N);
deg hnStep = hnPoly(rk hnStep). `slopeList j = sSup{θ : j < rk hnStep}` (0-indexed) = paper's λ_{j+1}. Text = Lean.
PROOF. `hnSlopes_of` read in full (`hbdd`, `hatt` via `Nat.find`, `hiff`, `hpoly` by strong induction with an ε
argument, `hsubmax`, `hmax`, `hpolyle`). Text follows it; redone: key claim, (e) the two intervals
[ϑ(c−c'), (ϑ+η)(c−c')], (d) γ(N) ≤ γ(H) and P_L(c)−ϑc ≤ P_L(l)−ϑl. Correct; N = 0 in (d) omitted (M5).

### P3.S1.R10f (+L1, L2) (slope inequality for a bounded module map) — verdict: minor (M2, M3, M5, M8)
STATEMENT. `SlopeIneq` (C > 0, φ : L →ₗ M, bound on ρ'(φx)); L1 = `rank_range_eq_and_degree_le` (ker α = ker β,
discrete ranges, C > 0); L2 = `norm_starProjection_le`. Text = Lean.
PROOF. `slopeIneq_of` read: saturation N'' of N' ⊆ I, N = φ⁻¹(N''), L2 for projections, saturation of N, L1 on the
projected maps, `MuChar` for L; (b) via `slopeIneq_of_lemma`, replaced by L1 on N (same content). L1 proof
(Gram ≤ C² Gram, determinant monotone) and L2 (rounding, `le_of_forall_nat_mul_le_mul_add`) follow the Lean. Correct.

### P3.S1.R10g (sums of semistable pieces; orthogonal sums) — verdict: minor (M2, M7, M8)
STATEMENT. `HNSum`; `hnSum_orth` also gives A ⊓ B = ⊥ (added to the text; correct). Text = Lean.
PROOF. `hnSum_of` read: (a) induction with `le_muMin_sup_of_le_muMin` = (2),(4) of R10d; (b) `hnSum_split` (N+A =
A ⊕ B_N), two inequalities for μmax, `muMin_sup_le_muMin_of_orthogonal`. Text follows; checked N+A = A + (B ∩ (N+A)).

### P3.S1.R10h (shift invariance) — verdict: minor (M2, M8)
STATEMENT. `ShiftInvariance` (four clauses; polygon shift c·min(k, rk L)). Text = Lean.
PROOF. `shiftInvariance_of` read (rank criterion for saturation, `shiftInv_mu`, `hfilt`, slope list shifted by c).
Correct.

### P3.S1.R10i (duality of discrete subgroups) — verdict: minor (M3, M8)
STATEMENT. `duality_basic` (discrete, rk, deg = −deg, Λ** = Λ); `dualZ` = {y ∈ ℝΛ : ⟨Λ, y⟩ ⊆ ℤ} = R10(i). The text adds
ℝΛ* = ℝΛ and the dual basis (both in the Lean proof). Correct.

### P3.S1.R10j (+L1, L2) (height of an image; size inequality) — verdict: minor (M1, M2, M3, M8)
STATEMENT. `HtImage`: S = A ⊓ ker φ saturated, ht(φA) ≤ ∏ opNormAt^{2 rkK φA} · htQ(A, S) (no hypothesis φA ≠ 0;
htQ(A, A) = 1). `SizeIneq`: leastSize(B)/largestSize(A) ≤ (∏ opNormAt)^{1/nPl} for φA ≠ 0, φA ≤ B. L1 = `GramBlock`,
L2 = `PlaceSplit` (real dimension 2 rkK N). Text = Lean.
PROOF. (a): map T, saturation, Q = ρ(A)//ρ(S), bijection Q → ρ'(φA), place splitting, L1 with
dim(W_Q ∩ E_v) = 2(rk A − rk S): redone, correct. (b): roots of (a): correct (needs largest size finite, R16(e)).
Display `eq:R10j-sizes` duplicates R16(e) and is not used in (b) (M3).

### P3.S1.R10k (change of realisation; quotient) — verdict: minor (M1, M2, M5)
STATEMENT. `Rerealize` (no totally complex hypothesis; equal ht, size, slope, muMax, muMin, leastSize,
largestSize), `QuotRealize` (∃ β'', X'' invertible, norm formula with projection onto the orthogonal of the ℂ-span of
fcoord(span_K S), htQ = ht'' and sizeQ = size'' for S ≤ N ≤ A). Text = Lean, size identity restricted to N ≠ S
(Lean's value at rank 0 is a convention; recorded). Correct.
PROOF. (∗) isometry extension; (a) and (b) redone (injectivity of τ_v via V ⊗_{σ_v} ℂ ≅ ℂ^ι, dimension count by
R16(b), X''_v = M_v⁻¹). Correct; two tacit points (M5).

### P3.S1.R10l (+L1) (duality of framed lattices) — verdict: minor (M1, M2, M3, M4, M5)
STATEMENT. `DualPl` (seven clauses); size identities stated for D ≥ 1 (for D = 0 Lean's values are conventions);
equivalence with `mu_dual` (2c_K = log 2 − log|d_K|/[K:Q]) checked. Text = Lean.
PROOF. Origin R: an independent reduction (trace pairing, A† realised as ρ(A)*, A^∨ = 𝔇A†, L1, R10h with
c = −log 2, R04 for 𝔇). Every step redone: Tr f(x) = ⟨2·conj ρ^∨(f), ρ(x)⟩; covol(ρ^∨A^∨) = |d|^D covol(ρ^∨A†);
ht(A^∨) = ht(A)^{-1}; slopes of 𝔇M drop by log|d|/(2|S∞|); A^{∨∨} = A. L1: (1) ρ'(N^⊥) = (pΛ)*, (2) (M^⊥)^⊥ = M,
(3) bijection of saturated submodules: correct. Complete and correct.

### P3.S1.R10m (rescaling a frame) — verdict: minor (M1, M2, M7)
STATEMENT. `KappaInvariance` (five clauses). (b): Lean has no condition on X_S (total inverse and division); the text
states the numerator identity for all data and the ratio identity for invertible X_S, which implies the Lean clause.
Correct. PROOF. Redone: twist shifts −mlog τ (frame), +mlog τ (dual frame), lcv via size duality, operator norm scaled
by τ_v^{-1/2}. Correct.

### P3.S1.R11 (Euclidean slope inequality; two consequences) — verdict: minor (M3, M4, M5, M8)
STATEMENT. (a) = `SlopeIneq` for R = ℤ and `F.SlopeInequality` (`F.muMax` = sup of `F.slopes` = R10 for ρ = id; no C > 0
hypothesis in Lean, but C > 0 is forced by L ≠ 0, φ injective); (b) = `SpanMuMin`; (c) = `DescentSlope`. Text = Lean.
PROOF. `span_min_slope` and `descent_slope` read in full; text follows them. Citations of R02 outside its hypotheses
(M4); last combination of (c) not written (M5).

### P3.S1.R12 (slope inequality with mean height) — verdict: minor (M1, M6)
STATEMENT. `SlopeIneqMean` and `SlopeInequalityDenominators` (A ≠ ⊥, B ≠ ⊥, φ injective, φA ≤ (∏ p_w^{-a_w})B).
Text = Lean. PROOF. Rescaling c_v = ‖φ‖_v e^{-s} (Σ log c_v = 0), operator norm e^s, R10f; (c) by `grid_lemma_A`
(which uses the equality of `IdealScale`; the text uses the inequality R04(c), sufficient). Correct.

### P3.S1.R13 (slope descent) — verdict: minor (M2, M3, M5)
STATEMENT. `DescentFamily.descent` is stated for norm families on all embeddings with `HasGram` (= realised by a frame
at v.embedding only). The text states hypotheses at the places only: it follows from the Lean statement (put N(σ) =
the norm at the place of σ) and the Lean proof uses σ_v only. Correct.
PROOF. Lean: block-diagonal frame, `htMap_le_of_points`, `spanMuMin`, `descentSlope`, `power_slope_mu`, `numeric`.
Text follows (density of σ_v(K) for the operator norm); κ_B ≥ κ_A unjustified (M5); μ(B^s) re-derived (M3).

### P3.S1.R15 (+L1) (cutting off a small bad part) — verdict: minor (M2, M4)
STATEMENT. `CutNum.slope_good_ge` (Pythagoras hypothesis for all σ; same HasGram remark as R13); L1 = `GoodBadCut`.
Text = Lean (the text adds L ∩ im e ≠ 0, proved). PROOF. Self-adjointness from Pythagoras (non-real σ_v(ϑ)); L1:
φ = g(1−e), R10j(a), ht comparison; `numeric`: κ_b ≤ 4δκ_g, 3Qκ_b ≤ 12δQκ_g. Redone, correct.

### P3.S1.R18 (integrality into the dual) — verdict: minor (M2)
STATEMENT. `DivIntoDualShift` (ζ_w ≠ 0, v_w(ζ_w) = 0, (i) to (iv), `IsShift` = ∃ a_w with v_w(a_w) = −τ_w and equal
localisations, `localization₂` = {x : ∃ s ∉ p_w, s x ∈ L}). Text = Lean. PROOF. `divisor_into_dual_shift`,
`shift_pairing_formula` read; text follows. Correct.

### P3.S1.R19 (index and covolume formulas) — verdict: minor (M2)
STATEMENT. `SubIndexNorm` (Nat.card, 0 if infinite), `HermDual` (relIndex = [Λ# : Λ ∩ Λ#] = [Λ# : Λ]), `CovolGram`.
Text = Lean. PROOF. Dual basis, transitivity det_ℤ = N(det_S), Smith normal form, Cayley–Hamilton for units. Correct.

## Completeness and rules
- 16 units present, in file order, labelled `res:<id>`, each with origin mark and `\Lean` line; six auxiliary lemmas
  `res:<unit>.L<k>` numbered before their unit and reported. No ledger remark.
- W3: no forbidden phrase except "is clear" (M7). W10: British spelling, no em dashes, displayed constant c_K; no
  budget lines needed (no estimate charged to the bracket). W11: no novelty claims.
- Density: research-paper level; the duplications of M3 are the only re-derivations.
- Build (`build_section.py ... --name P3_S1_b_ref`): OK, 14 pages, 0 undefined control sequences, 0 multiply defined
  labels, 0 overfull boxes > 10pt.

## Repair (done by the referee)
All findings M1 to M7 repaired in `P3_S1_b.tex` (notation of R01 throughout, references instead of re-derivations,
citations, the one-line steps); every changed statement and proof re-checked against the Lean read above. M8 not
repaired (origin marks are kept; editors). Responses appended to `P3_S1_b.evidence.md` ("REVIEW RESPONSES").
Rebuilt under the name P3_S1_b: OK, 15 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull
boxes > 10pt; 92 undefined references, all to chunk P3_S1_a or Appendix A. Labels `res:*`, origin marks and `\Lean`
lines are byte-identical to the writer's (checked by diff).
