# Proof-Level Second Review (`REVIEW 2 / PASS 3`) for `P5_S2_a.tex`

Target file: `E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.tex`
Evidence file: `E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.evidence.md`
Build command: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.tex" --name P5_S2_a_rev2`
Build result: **OK, 25 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 `"Missing character"` lines**, **0 non-ASCII characters**, **0 overfull boxes > 10pt** (max 9pt), **10 expected external undefined references** (`res:A.4.4`, `res:A.6.7`, four `\cref{res:A.8.5}`, `res:P2.S4.R01b`, `res:P3.S4.R01`, `res:P3.S4.R02`, `res:P7.S7.R40.L20`; all 7 distinct external labels verified in `E:/Riemann Hypothesis/paper/tex/reviews/label_index.tsv` and inspected in their source `.tex` files).

## SUMMARY

- **Numbered results reviewed:** 18 (`res:P5.S2.R01` through `res:P5.S2.R15`, including `res:P5.S2.R05.L1`, `res:P5.S2.R08a`, and `res:P5.S2.R15.rem`).
- **Lean declarations checked:** 139 unique declarations (all 124 unique `\Lean` roots and all 23 unique `\LeanRef` pointers checked via `rhq.py sig`; proof bodies read via `rhq.py src` and cone sizes audited via `rhx.py show` for all 18 results and all 23 `\LeanRef` pointers).
- **Severity counts:** `blockers = 0`, `majors = 3` (`res:P5.S2.R08a`, `res:P5.S2.R11`, `res:P5.S2.R15.rem`), `minors = 2` (`res:P5.S2.R03`, `res:P5.S2.R12`).
- **Proofs repaired in place:** 5 (`res:P5.S2.R03`, `res:P5.S2.R08a`, `res:P5.S2.R11`, `res:P5.S2.R12`, `res:P5.S2.R15.rem`).
- **Statements changed or added:** 1 minimal mathematical repair in the explanatory parenthetical of `res:P5.S2.R11` (requiring $\nu$ to be non-increasing before indexing $x^{(\beta)}_q$ for $1\le q\le\nu_{\beta+1}$).
- **Disguised outlines / Ledger remarks added:** 0. Every `Origin F` proof is complete and mathematically verified step by step against Lean; every `Origin C` / `Origin R` proof cites verified Appendix~A statements and standard literature accurately.

## PROOF REVIEW

### Finding 1 — `res:P5.S2.R08a` (`major`)

- **Issue:** In the proof of `res:P5.S2.R08a` (line 314), the ambient $\Q$-algebraic group was misidentified as $\operatorname{Res}_{\mathbb K/\Q}\operatorname{Isom}(h)$: because $h$ is sesquilinear for the involution $c\mapsto\bar c$, $\operatorname{Isom}(h)$ is an algebraic group over the fixed field $\mathbb K^+=\{c\in\mathbb K:\bar c=c\}$, not over $\mathbb K$. In addition, the proof did not bridge `SameGenus` (defined via the $\fp$-localisations $M_\fp^\ast$ at `hcompl p`) to the adelic double-coset finiteness of `\cref{res:A.4.4}`~(c), did not justify why positivity of $\operatorname{Tr}_{\mathbb K/\Q}(h(\xi,\xi))$ on $V\setminus\{0\}$ implies positive definiteness over $\R$ (hence discreteness of $M$), and did not explain why $\mathrm{mass}(h,L)$ is independent of the choice of $\mathcal S_0$.
- **Verbatim `rhq.py` evidence:**
```
[def] Formalism.HermitianLatticesTheory.MassBasic  (Formalism/HermitianLattices/StatementMass.lean:56-66, dom=1)
    56| def MassBasic : Prop :=
    57|   ∀ (K V : Type) [Field K] [NumberField K] [StarRing K] [AddCommGroup V] [Module K V]
    58|     [FiniteDimensional K V] [Module (RingOfIntegers K) V] [IsScalarTower (RingOfIntegers K) K V]
    59|     (h : V →ₗ⋆[K] V →ₗ[K] K), h.IsSymm →
    60|     (∀ x : V, x ≠ 0 → 0 < Algebra.trace ℚ K (h x x)) →
    61|     ∀ L : Submodule (RingOfIntegers K) V, Submodule.IsLattice K L →
    62|       (∃ s, Formalism.ThetaLiftIndependence.IsClassReps h L s) ∧
    63|       (∀ s, Formalism.ThetaLiftIndependence.IsClassReps h L s →
    64|         mass h L = ∑ M ∈ s, ((Nat.card (Formalism.ThetaLiftIndependence.autL h M) : ℕ) : ℝ)⁻¹) ∧
    65|       0 < mass h L
[def] Formalism.HermitianLatticesTheory.SameGenus  (Formalism/HermitianLattices/StatementLat.lean:77-79, dom=1)
    77| def SameGenus (h : V →ₗ⋆[K] V →ₗ[K] K) (L M : Submodule R V) : Prop :=
    78|   ∀ p : Ideal R, p.IsMaximal → ∃ g ∈ isom h, gmap g (loc (K := K) p L) = loc (K := K) p M
[def] Formalism.HermitianLatticesTheory.hcompl  (Formalism/HermitianLattices/StatementLat.lean:57-59, dom=1)
    57| def hcompl (p : Ideal R) : Submonoid R :=
    58|   Submonoid.closure {s | s ∉ p ∧ ∀ t : R, algebraMap R K t = star (algebraMap R K s) → t ∉ p}
```
- **Fix applied:** Replaced the one-sentence proof with a complete reduction to `\cref{res:A.4.4}`~(c): defined the $\Q$-algebraic subgroup $G\le\GL(V_\Q)$ ($\cong\operatorname{Res}_{\mathbb K^+/\Q}\U(h)$) and open compact stabiliser $U$, assembled local witnesses $g_\fp\in G(\Q)$ across involution-orbits $\{\fp,\bar\fp\}$ above each rational prime $p$ into $g_p\in G(\Q_p)$ to exhibit an injection $\operatorname{Isom}(h)\backslash\mathrm{genus}(h,L)\hookrightarrow G(\Q)\backslash G(\A_{\Q,\mathrm{fin}})/U$, proved positive definiteness of $Q_\R$ on $V_\Q\otimes_\Q\R$ from density of $V_\Q$ and rationality of the radical $\ker(B_Q)$ to deduce $1\le\abs{\operatorname{Aut}_h(M)}<\infty$, and verified independence of $\mathcal S_0$ via conjugation $\operatorname{Aut}_h(g(M))=g\operatorname{Aut}_h(M)g^{-1}$.

### Finding 2 — `res:P5.S2.R11` (`major`)

- **Issue:** (1) Proof gap (`major`): the proof of `res:P5.S2.R11` cited `\cref{res:A.8.5}` and base change for $\Z\hookrightarrow\Q$, without justifying how `leadInterlaced` in `(a)` follows from the distinct leading monomials of the basis in `\cref{res:A.8.5}`~(i), without proving `(b)`, and without justifying `(c)` ($\Delta_R\subseteq\nabla_R$, $\Delta_\Q=\Q\cdot\Delta_\Z$, and $\Delta_\Q=\nabla_\Q$), none of which are stated in `\cref{res:A.8.5}`. (2) Minor statement edge-case bug: the parenthetical equivalence for interlaced $\gamma$ in line 421 indexed $x^{(\beta)}_q<x^{(\beta+1)}_q$ for $1\le q\le\nu_{\beta+1}$ without requiring $\nu$ to be non-increasing (whereas `res:P5.S2.R11` quantifies over arbitrary $\nu\in\N^{\mathsf n}$, matching `LeadInterlaced` and `SSBasis`, so $x^{(\beta)}_q$ would be undefined when $\nu_{\beta+1}>\nu_\beta$).
- **Verbatim `rhq.py` evidence:**
```
[def] Formalism.GradedWeylDivisibility.LeadInterlaced  (Formalism/GradedWeylDivisibility/StatementC.lean:135-138, dom=1)
   135| def LeadInterlaced : Prop :=
   136|   ∀ (B : Type) [CommRing B] [IsDomain B] (r n : ℕ) (ν : Fin n → ℕ) (f : MvPolynomial (Fin r × Fin n) B),
   137|     f ∈ dualWeyl B r n ν → f ≠ 0 → Interlaced ((colLex r n).degree f)
[def] Formalism.GradedWeylDivisibility.InterlacedAt  (Formalism/GradedWeylDivisibility/StatementC.lean:34-36, dom=1)
    34| def InterlacedAt {r n : ℕ} (s : ℕ) (l j : Fin n) (m : Fin r × Fin n →₀ ℕ) : Prop :=
    35|   ∀ a : Fin r, (∑ b : Fin r with b ≤ a, m (b, j)) ≤ s + ∑ b : Fin r with b < a, m (b, l)
[theorem] Formalism.GradedWeylDivisibility.weylLeDual  (Formalism/GradedWeylDivisibility/DualWeylDominanceOf.lean:41-48, dom=1)
    41| theorem weylLeDual : WeylLeDual := by
    42|   intro R _ r n hn ν hν
    43|   unfold weyl
    44|   rw [Submodule.span_le]
    45|   rintro _ ⟨w, rfl⟩
    46|   induction w with
    47|   | nil => exact hwMem R r n hn ν hν
    48|   | cons x w ih => exact rowDivStable R r n ν x.1 x.2.1 x.2.2 _ ih
[theorem] Formalism.GradedWeylDivisibility.weylEqNablaQ_of  (Formalism/GradedWeylDivisibility/FockSpaceTableaux/WeylEqNablaQ.lean:10-16, dom=1)
    10| theorem weylEqNablaQ_of (h : ClosedEqNabla) : WeylEqNablaQ := by
    11|   intro r n hn ν hν
    12|   refine h r n hn ν hν (weyl ℚ r n hn ν) (weylLeDual ℚ r n hn ν hν)
    13|     (fun a b k f hf => weylRowDivStable ℚ r n hn ν a b k f hf) ?_
    14| 
    15|   exact Submodule.subset_span ⟨[], rfl⟩
```
- **Fix applied:** Inserted `$\nu$ is non-increasing and ` into the explanatory parenthetical of the statement so the tableau reformulation is well-defined for all $\nu\in\N^{\mathsf n}$. Expanded the proof to explicitly derive `leadInterlaced` from the triangularity of the basis in `\cref{res:A.8.5}`~(i), prove `(b)` from commutation with $\mathrm{coladd}_{l,s}$ and injectivity of $\Z[Z][T]\hookrightarrow\Q[Z][T]$, prove $\Delta_R\subseteq\nabla_R$ from $\mathrm{hw}_\nu\in\nabla_R$ and commutation of $\mathrm{rowgen}_{\alpha,\beta}$ with $\mathrm{coladd}_{l,s'}$ and column homogeneity, deduce $\Delta_\Q=\Q\cdot\Delta_\Z$ from integrality of the generators, and cite characteristic-$0$ irreducibility (Akin--Buchsbaum--Weyman \S V.1; Jantzen II.2, II.8) for $\Delta_\Q=\nabla_\Q$.

### Finding 3 — `res:P5.S2.R15.rem` (`major`)

- **Issue:** Four proof defects in `res:P5.S2.R15.rem` (line 564):
  1. It claimed diagonal matrices in $\GL_N(R_{\mathfrak m})$ preserve $\Delta_{R_{\mathfrak m}}(N;\lambda)$ "(which scale each row homogeneously)", which is inaccurate as stated (elements of $\Delta_R$ need not be row-homogeneous) and misses how `Wlocal.lean` actually handles diagonal scalings: `wlocal_E a a (u - 1)` is itself evaluation at $T=u-1$ of `rowGen a a`, so ALL factors $I_N+c\,e_{\beta,\alpha}$ (both $\alpha\ne\beta$ and $\alpha=\beta$ with $c=\zeta-1$) preserve $\Delta_{R_{\mathfrak m}}$ by the exact same `rowgen` evaluation lemma (`wlocal_eval_rowGen`, `wlocal_good_E`).
  2. It omitted the conductor-ideal localisation argument (`wlocal_global`, `wlocal_loc`, `wlocal_kill`) explaining why $\Delta_R$-membership reduces to maximal localisations $R_{\mathfrak m}$, and omitted the local-ring Gaussian-elimination step (`wlocal_pivot`, `wlocal_main`).
  3. The opening sentence `(so $P((gh)^{\mathsf T}X)$ equals acting by $h^{\mathsf T}$ on the substituted variables...)` was ambiguous regarding composition order and did not explicitly address $\star_\lambda$ (though citing `factSqActMul`, which covers both).
  4. The final unitary-invariance sentence asserted row-substitution adjointness $\langle P(AX),Q\rangle_{\mathrm{Fock}}=\langle P,Q(A^\ast X)\rangle_{\mathrm{Fock}}$ without stating its 1-line proof (induction on polynomial degree via `\cref{res:P5.S2.R02}`~(i) and the chain rule, as in `LFocks_subAdj`).
- **Verbatim `rhq.py` evidence:**
```
[theorem] Formalism.BasicNotions.factSqStable  (Formalism/LocalRingCardinality/RankBoundMonotoneInDimension.lean:902-910, dom=2)
   902| theorem factSqStable : FactSqStable := by
   903|   intro R _ N lam g
   904|   refine ⟨fun f hf => ?_, fun f hf => ?_⟩
   905|   · unfold sqAct
   906|     exact Submodule.smul_mem _ _ (Formalism.GradedWeylDivisibility.dualWeylRowStable R N N _ _ f hf)
   907|   · unfold sqAct
   908|     rw [rowAct_tr_eq]
   909|     exact Submodule.smul_mem _ _ (Formalism.UG.Final.WeylGLStable R N N le_rfl _ _ f hf)
[lemma] Formalism.UG.P.wlocal_eval_rowGen  (Formalism/SatakeDualWeyl/AdelicIwasawaHecke/Wlocal.lean:56-57)
    56| lemma wlocal_eval_rowGen {r n : ℕ} (a b : Fin r) (c : R) (f : MvPolynomial (Fin r × Fin n) R) :
    57|     Polynomial.eval (C c) (rowGen R b a f) = rowAct R (wlocal_E a b c) f := by
[lemma] Formalism.UG.P.wlocal_good_E  (Formalism/SatakeDualWeyl/AdelicIwasawaHecke/Wlocal.lean:106-114)
   106| lemma wlocal_good_E {r n : ℕ} (hn : n ≤ r) (ν : Fin n → ℕ) (a b : Fin r) (c : R) :
   107|     wlocal_Good hn ν (wlocal_E a b c) := by
   108|   intro f hf
   109|   rw [← wlocal_eval_rowGen, Polynomial.eval_eq_sum_range]
   110|   apply Submodule.sum_mem
   111|   intro k _
   112|   rw [← map_pow, mul_comm, ← MvPolynomial.smul_eq_C_mul]
   113|   exact Submodule.smul_mem _ _ (coeff_rowGen_mem_weyl hn ν b a k f hf)
[lemma] Formalism.GradedWeylDivisibility.LFocks_subAdj  (Formalism/GradedWeylDivisibility/FockSpaceTableaux/FockSubAdj.lean:10-12, dom=4)
    10| lemma LFocks_subAdj {σ : Type*} [Fintype σ] [DecidableEq σ] (U : Matrix σ σ ℂ)
    11|     (f g : MvPolynomial σ ℂ) :
    12|     fockF (sub U f) g = fockF f (sub U.conjTranspose g) := by
```
- **Fix applied:** Rewrote `res:P5.S2.R15.rem` cleanly to state the exact substitution composition for both $\cdot_\lambda$ and $\star_\lambda$, present the conductor-ideal localisation reduction to $R_{\mathfrak m}$, local-ring Gaussian elimination into $I_N+c\,e_{\beta,\alpha}$ ($\alpha\ne\beta$) and $I_N+(\zeta-1)e_{\alpha,\alpha}$ ($\zeta\in R_{\mathfrak m}^\times$), and unified evaluation of $\mathrm{rowgen}_{\alpha,\beta}$ at $T=c$ for all $1\le\alpha,\beta\le N$, and include the degree-induction justification of $\langle P(AX),Q\rangle_{\mathrm{Fock}}=\langle P,Q(A^\ast X)\rangle_{\mathrm{Fock}}$ via `\cref{res:P5.S2.R02}`~(i) and the chain rule.

### Finding 4 — `res:P5.S2.R03` (`minor`)

- **Issue:** Line 100 cited `\cref{res:A.6.7}` as directly stating the differential-operator identity $\det(X)\det(\partial)=\sum_\sigma\operatorname{sgn}(\sigma)\prod_{s=1}^{\mathsf N}(\mathcal E_{\sigma(s),s}+(\mathsf N-s)\delta_{\sigma(s),s})$ for all $\mathsf N\in\N$, whereas `\cref{res:A.6.7}`~(a) assumes $N\ge1$ and defines the Capelli quantum determinant $C(Y)$ in $U(\mathfrak{gl}_N(\C))$ (centrality and Harish-Chandra eigenvalue) without explicitly printing the $\det(X)\det(\partial)$ polynomial operator equality.
- **Verbatim `rhq.py` evidence:**
```
[def] PI.HookSteps.DetDetId  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/HookLengthBound/DetShiftNormOf.lean:44-47, dom=1)
    44| def DetDetId : Prop :=
    45|   ∀ N : ℕ, LinearMap.mulLeft ℚ (detX N) * detD N =
    46|     Formalism.CohomologicalDescent.HeightDescentMinors.capelli (polE N) (algebraMap ℚ _ ((N : ℚ) - 1))
[def] Formalism.CohomologicalDescent.HeightDescentMinors.capelli  (Formalism/PieriBlockIdeals/CapelliCentralEnveloping.lean:145-148, dom=1)
   145| def capelli (E : Fin N → Fin N → 𝒰) (u : 𝒰) : 𝒰 :=
   146|   ∑ σ : Equiv.Perm (Fin N), ((Equiv.Perm.sign σ : ℤˣ) : ℤ) •
   147|     (List.ofFn fun j : Fin N => capA E (u - ((j : ℕ) : 𝒰)) (σ j) j).prod
```
- **Fix applied:** Updated line 100 to note the trivial $\mathsf N=0$ case, identify the right-hand side for $\mathsf N\ge1$ as $C(\mathsf N-1)$ of `\cref{res:A.6.7}`~(a) under $E_{\alpha\beta}\mapsto\mathcal E_{\alpha\beta}$, and cite Capelli~1887, Weyl Ch.~II \S4, and Howe--Umeda Thm.~2.1 for $\det(X)\det(\partial)=C(\mathsf N-1)$.

### Finding 5 — `res:P5.S2.R12` (`minor`)

- **Issue:** (1) In `(a)` (line 447), the proof detoured through an unproved uniqueness claim for contravariant forms on the $\Q$-representation $V$ (which relies on $\End_{\GL_{\mathsf r,\Q}}(V)=\Q$) even though `\cref{res:A.8.5}`~(ii) already states $\nabla_\Z(\mathsf r\times\mathsf n;\nu)=\Delta_\Z(\mathsf r\times\mathsf n;\nu)^\vee$ directly for the normalised Fock form $B$. (2) In the biduality paragraph (line 453), a $\Z$-linear functional $L\to\Z$ was misnamed "any $\Q$-linear functional $L\to\Z$", and the inclusion $L\subseteq(L^\vee)^\vee$ (by symmetry of $B$) was omitted. (3) In `(b)` (line 459), the $\Q$-linear independence of a $\Z$-basis was asserted without the one-clause justification (clearing denominators).
- **Verbatim `rhq.py` evidence:**
```
[theorem] Formalism.L2.DIV.weyl_eq_dual_nabla_holds  (Formalism/LocalToGlobal/Columns/CoefficientsModP/WeTransposeWordTransposeWord.lean:246-254, dom=20)
   246| theorem weyl_eq_dual_nabla_holds : WeylEqDualNabla := by
   247|   intro r n hn ν hν
   248|   have hfd := we_finiteDimensional r n ν
   249|   have hdd := (Formalism.HermitianLatticesTheory.dualLattice ℤ ℚ (dualWeyl ℚ r n ν) (weForm hn ν) (we_form_symm hn ν) (we_form_nondeg hn ν)
   250|     (fun z => ⟨z, by simp⟩) _ (we_weyl_lattice hn ν hν)).2.1
   251|   refine we_cut_inj (ν := ν) (we_weyl_le hn ν hν) (fun x hx => hx.1) ?_
   252|   rw [we_cut_bDual hn ν _ (we_nabla_le ν), nabla_eq_dual_weyl_holds r n hn ν hν,
   253|     we_cut_bDual hn ν _ (we_weyl_le hn ν hν), hdd]
[def] Formalism.GradedWeylDivisibility.FockQRowDivAdj  (Formalism/GradedWeylDivisibility/StatementB.lean:37-40, dom=1)
    37| def FockQRowDivAdj : Prop :=
    38|   ∀ (r n : ℕ) (a b : Fin r) (k : ℕ) (f g : MvPolynomial (Fin r × Fin n) ℚ),
    39|     fockQ (rowDiv ℚ a b k f) g = fockQ f (rowDiv ℚ b a k g)
```
- **Fix applied:** Streamlined `(a)` to cite `\cref{res:A.8.5}`~(ii) directly for $B$ (retaining `hwNe`, `fockQPos`, and `fockQRowDivAdj`), rewrote biduality over the PID $\Z$ cleanly using a $\Z$-basis $(y_i)$ of $L$, its $B$-dual basis $(\omega_i)$ in $L^\vee$, and symmetry of $B$ for $L\subseteq(L^\vee)^\vee$ (pointing to `\LeanRef{Formalism.HermitianLatticesTheory.dualLattice}` for the general Dedekind-domain version), and added the clearing-denominators note in `(b)`.

### Units audited with zero issues found

- `res:P5.S2.R01`, `res:P5.S2.R02`, `res:P5.S2.R04`, `res:P5.S2.R05.L1`, `res:P5.S2.R05`, `res:P5.S2.R06`, `res:P5.S2.R07`, `res:P5.S2.R08`, `res:P5.S2.R09`, `res:P5.S2.R10`, `res:P5.S2.R13`, `res:P5.S2.R14`, `res:P5.S2.R15` (definition): every statement, index shift, edge case ($\mathsf N=0$, $\ell=0$, $\mathsf n=0$, $N=0$), sign, constant, exponent, and proof step was verified directly against the Lean source (`rhq.py src`) and found completely sound.

## LEANREF POINTER AUDIT

- **Total `\LeanRef` pointers checked:** 23 occurrences, 23 unique declarations (100% verified via `rhq.py sig`, `rhq.py src`, and `rhx.py show`).
- **Invalid target names:** 0 (all 23 declarations exist in the Lean archive and match their claimed statements).
- **Misleading / under-supported prose around pointers fixed:** 0 pointer targets needed replacement, and the surrounding prose for 4 pointers was tightened so that NO real argument is hidden behind a `\LeanRef`:
  - `Formalism.BasicNotions.factSqStable` (`R15.rem`): underlying `Wlocal.lean` (`wlocal_global`, `wlocal_local`, `wlocal_main`, `wlocal_good_E`) is a 575-line localisation + Gaussian-elimination argument; all three key steps (conductor ideal, local-ring Gaussian elimination into elementary transvections and elementary diagonal matrices, and unified `rowgen` evaluation for all $1\le\alpha,\beta\le N$) are now accurately presented on the page before citing `factSqStable`.
  - `Formalism.BasicNotions.factSqActMul` (`R15.rem`): clarified substitution composition order for both $\cdot_\lambda$ and $\star_\lambda$.
  - `Formalism.BasicNotions.factNormFockUnitary` (`R15.rem`): added the degree-induction + `\cref{res:P5.S2.R02}`~(i) + chain-rule justification of `LFocks_subAdj` / `fockRowAdj`.
  - `Formalism.HermitianLatticesTheory.dualLattice` (`R12(a)`): fixed the prose description of biduality over $\Z$ and clearly noted that `dualLattice` formalises the general Dedekind-domain version via projective coordinates.
- **Complete checklist of all 23 unique `\LeanRef` targets (all verified valid and routine after prose repairs):**
  1. `GlobalTheory.MinorNorm.fock_prod_mul` (dom=5, 13 lines)
  2. `GlobalTheory.LowRowFock.fock_prod_of_supported` (dom=2, 15 lines)
  3. `GlobalTheory.MinorNorm.det_X_ne_zero` (dom=1, 20 lines)
  4. `GlobalTheory.MinorNorm.del_addCol` (dom=3, 7 lines)
  5. `GlobalTheory.MinorNorm.pol_del` (dom=2, 42 lines; `pol_minor` proved in prose)
  6. `GlobalTheory.LowRowFock.embTop_ne_embBot` (dom=1, 7 lines)
  7. `GlobalTheory.LowRowFock.deltaAt_eq` (dom=3, 16 lines)
  8. `Formalism.DivisionValues.W8.pair_abs` (outside-cone, 23 lines; both branches proved in prose)
  9. `Formalism.DivisionValues.W8.arith_fact_top` (outside-cone, 17 lines)
  10. `Formalism.DivisionValues.W8.arith_fact_off` (outside-cone, 13 lines)
  11. `Formalism.DivisionValues.W8.arith_per` (outside-cone, 18 lines)
  12. `Formalism.DivisionValues.RowsOrigin.origin_rewrite` (outside-cone, 18 lines)
  13. `Formalism.GradedWeylDivisibility.hwNe` (dom=3, 14 lines)
  14. `Formalism.GradedWeylDivisibility.fockQPos` (dom=4, 3 lines)
  15. `Formalism.GradedWeylDivisibility.fockQRowDivAdj` (dom=4, 174 lines via `LFocks_subAdj` dom=4)
  16. `Formalism.HermitianLatticesTheory.dualLattice` (dom=2, 130 lines; $\Z$-case proved in full in prose)
  17. `PI.SlopeSteps.nabla_operator_basis` (dom=1, 6 lines)
  18. `PI.SlopeSteps.monomial_factorization_lower` (dom=4, 13 lines + `col_fact_le` 5 lines)
  19. `PI.SlopeSteps.factorial_mul_det_sq` (dom=4, 8 lines + `factorial_mul_det_gram_cauchy_binet` 30 lines)
  20. `Formalism.BasicNotions.factSqActMul` (dom=3, 10 lines)
  21. `Formalism.BasicNotions.factSqStable` (dom=2, 9 lines; `Wlocal.lean` argument now sketched in full in prose)
  22. `Formalism.BasicNotions.bridge_normFock_extremal_holds` (dom=2, 9 lines)
  23. `Formalism.BasicNotions.factNormFockUnitary` (outside-cone, 22 lines; `LFocks_subAdj` justified in prose)

## CHANGED OR ADDED RESULTS

res:P5.S2.R11

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
