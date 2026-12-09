# Closure report: P9_S8_d (unit P9.S8.R06c)

Ledger remarks: 1 before (Pass 1 left `res:P9.S8.R06c.R1` with 34 open items in 5 groups), 1 after (narrowed to 3 groups of $>1{,}500$-declaration foundational packages and deep intermediate links in `res:P9.S8.R06c.R1`, after resolving all small/medium cones into `L9`--`L17` and decomposing every cone $>1{,}500$ declarations into an explicit chain of intermediate statements). Build `P9_S8_d_close`: 38 pages (was 26 after Pass 1), 0 undefined control sequences, 0 multiply defined labels, 15 overfull boxes > 10pt (max 41pt); 18 undefined references, all to labels of other files present in `label_index.tsv`. All 233 unique Lean names (273 occurrences) exist in `decls.sqlite`.

## ITEMS

Items reviewed from the 34 Pass-1 entries in `res:P9.S8.R06c.R1` (plus one explicit carry-over from `E:/Riemann Hypothesis/paper/tex/reviews/closure_pass1/P9_S8_d.closure.md`):

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S8.R06c.R1 | (1) `firstFiveLaws` (cone 4,506) | (5) | Kept in narrowed group (1); classical members (`res:A.9.7`, Mumford) cited and Appendix A Request 1 completed from full Lean inspection of all 36 fields of `Laws`, `Laws2`--`Laws5`. |
| res:P9.S8.R06c.R1 | (1) `twistBaseChange_and_valuation_statements` (cone 2,689) | (5) | Kept in narrowed group (1) as an explicit law hypothesis of `L14`--`L17`. |
| res:P9.S8.R06c.R1 | (1) `T.chartFromPointDatum_of_laws` (cone 1,278) | (4) | Written as `res:P9.S8.R06c.L16`(iii) before `L8` (modulo `firstFiveLaws` and `pointStatements_on_copies_hold`). |
| res:P9.S8.R06c.R1 | (1) `T.boxTupSt_of_laws_of_twistBaseChange` (dom 12) | (4) | Written as `res:P9.S8.R06c.L16`(iv) before `L8` (modulo `Laws`, `Laws2`, `Laws4`, `TwistBaseChangeStatement`). |
| res:P9.S8.R06c.R1 | (1) `T.pointStatements_on_copies_hold` (dom 70 above laws) | (5) | Kept in narrowed group (1) (used in `L16`(iii),(v)). |
| res:P9.S8.R06c.R1 | (1) `GeneratorsAtPoint.main` (dom 35 above laws) | (5) | Kept in narrowed group (1) (used in Theorem `(c)`). |
| res:P9.S8.R06c.R1 | (1) `T.nonempty_tateIsometry_integralFramedPoint_chart` (dom 6) | (4) | Written as `res:P9.S8.R06c.L16`(i) before `L8`; Theorem `(c)` updated to cite it. |
| res:P9.S8.R06c.R1 | (1) `T.exists_productData_copies_trivialisation_valuation` (dom 45) | (4) | Written as `res:P9.S8.R06c.L16`(ii) before `L8`; Theorem `(c)` updated to cite it. |
| res:P9.S8.R06c.R1 | (1) `T.integralChart_columns_to_tuple_harmonicValues` (cone 2,282) | (4)+(5) | Intermediate chain (`L16`(iii),(iv), `universal_statement`, `frameNSt_holds`, `L9`(ii)) written as `res:P9.S8.R06c.L16`(v); `L8` updated to cite it; deep underlying law/universal-frame links kept in group (1). |
| res:P9.S8.R06c.R1 | (1) `Transfer.value_eq` (dom 4) | (4) | Written as `res:P9.S8.R06c.L16`(iv) before `L8`. |
| res:P9.S8.R06c.R1 | (2) `T.torusExtension_over_completeLocal_dvr` (cone 811) | (4) | Written as `res:P9.S8.R06c.L13`(i) before `L6` (assuming `globalFns` and `mulN` from `Laws`). |
| res:P9.S8.R06c.R1 | (2) `T.exists_integral_types_and_directions'` (cone 402) | (4) | Written as `res:P9.S8.R06c.L13`(ii) before `L6`; `L6` Step 1 updated to cite it. |
| res:P9.S8.R06c.R1 | (2) `SeriesCharacter.exists_connected_part` (dom 1) | (4) | Written as `res:P9.S8.R06c.L14`(i) before `L6`. |
| res:P9.S8.R06c.R1 | (2) `SeriesCharacter.charAt_of_series` (dom 13) | (4) | Written as `res:P9.S8.R06c.L14`(ii) before `L6`. |
| res:P9.S8.R06c.R1 | (2) `SeriesCharacter.charAt_of_multiplicative_series` (cone 1,161) | (4) | Written as `res:P9.S8.R06c.L14`(ii) before `L6` (modulo `Laws`, `Laws2`, `Laws4`, `TwistBaseChangeStatement`); `L6` Step 4 updated to cite it. |
| res:P9.S8.R06c.R1 | (3) `canonGauge_exists` (cone 379) | (4) | Written as `res:P9.S8.R06c.L9`(i) before `L2` (4-step regauging construction); `L2`(a) and `L8` updated to cite it. |
| res:P9.S8.R06c.R1 | (3) `canonGauge_independence_harmonic` (cone 349) | (4) | Written as `res:P9.S8.R06c.L9`(ii) before `L2`; `L2`(a) and `L16` updated to cite it. |
| res:P9.S8.R06c.R1 | (3) `Pf.EigA.eigLift_core` (dom 4) | (4) | Written as `res:P9.S8.R06c.L10`(i) before `L2`; `L2`(b) and `L3` updated to cite it. |
| res:P9.S8.R06c.R1 | (3) `Pf.ERam.beta_vanish` (dom 6) | (4) | Written as `res:P9.S8.R06c.L10`(ii) before `L2`; `L3` updated to cite it. |
| res:P9.S8.R06c.R1 | (4) `T.formal_group_points_of_integral_chart_spec` (cone 470) | (4) | Written as `res:P9.S8.R06c.L11`(i) before `L5`; `L5` and Theorem `(b)` updated to cite it. |
| res:P9.S8.R06c.R1 | (4) `T.integralChart_formalBiextension_gauge_bound` (cone 337) | (4) | Written as `res:P9.S8.R06c.L11`(ii) before `L5`; `L5` updated to cite it. |
| res:P9.S8.R06c.R1 | (4) `T.regular_section_integral_germ_unique_scale` (cone 427) | (4) | Written as `res:P9.S8.R06c.L11`(iii) before `L5`; `L5` updated to cite it. |
| res:P9.S8.R06c.R1 | (4) `T.finiteHeight_formalGroup_uniformisedModel` (cone 2,143) | (4)+(5) | 3-link chain (`univSt_holds`/`univConv` -> `LinkLaw.linkLaw` -> `exists_pow_le_of_isMapOf`) written as `res:P9.S8.R06c.L11`(iv); deep `univSt_holds`/`LinkLaw.linkLaw` links kept in narrowed group (2). |
| res:P9.S8.R06c.R1 | (4) `T.reachedSection_regular_on_integralModel` (cone 6,049) | (4)+(5) | 4-link `Reach` induction chain written as `res:P9.S8.R06c.L11`(v); Theorem `(b)` updated to cite it; deep model regularity kept in narrowed group (2). |
| res:P9.S8.R06c.R1 | (4) `T.gauge_thirdDifference_symmetry_integral_exponentials` (cone 107) | (4) | Written as `res:P9.S8.R06c.L12`(i) before `L5`; `L5` updated to cite it. |
| res:P9.S8.R06c.R1 | (4) `T.eval_thetaSeries_mul_quadratic_partials` (cone 214) | (4) | Written as `res:P9.S8.R06c.L12`(ii) before `L5`. |
| res:P9.S8.R06c.R1 | (4) `T.eval_iotaSeries_eq_quadratic_inversion_partials` (cone 207) | (4) | Written as `res:P9.S8.R06c.L12`(ii) before `L5`. |
| res:P9.S8.R06c.R1 | (4) `SplitKernel.splitKer_of_allRat` (cone 2,770) | (4)+(5) | 5-link chain (`finHt_of_good` + `LinkLaw` -> `kills_of_matV` -> `exists_completion` -> `descends_of_allRat` -> `mem_range_of_dense`) written as `res:P9.S8.R06c.L12`(iii); `L5` updated to cite it; `LinkLaw` kept in narrowed group (2). |
| res:P9.S8.R06c.R1 | (4) `TransUnit.exists_trUnit` (cone 5,586) | (4)+(5) | 3-link chain (`formPt_spec` -> `model_unit` via symmetric theta lift -> `germ_symmetricTranslate_fibre_eq_model`) written as `res:P9.S8.R06c.L12`(iv); `L5` updated to cite it; deep theta-lift links kept in narrowed group (2). |
| res:P9.S8.R06c.R1 | (5) `FramePull.exists_integral_frame_pullback` (cone 46) | (4) | Written as `res:P9.S8.R06c.L15`(i) before `L7`; `L7` Step 1 updated to cite it. |
| res:P9.S8.R06c.R1 | (5) `DepthBound.exists_jet_column` (cone 628) | (4) | Written as `res:P9.S8.R06c.L15`(ii) before `L7`; `L7` Step 3 updated to cite it. |
| res:P9.S8.R06c.R1 | (5) `DepthBound.exists_eigen_column` (cone 798) | (4) | Written as `res:P9.S8.R06c.L15`(iii) before `L7`; `L7` Step 1 updated to cite it. |
| res:P9.S8.R06c.R1 | (5) `PtTie.harmonicValue_translate` (cone 8,014) | (4)+(5) | 6-link chain written as `res:P9.S8.R06c.L17`(i) before `res:P9.S8.R06c`; deep `harmonic_value_of_tied_sections` link kept in narrowed group (3). |
| res:P9.S8.R06c.R1 | (5) `T.value_translate_pullback_eq_generator'` (cone 8,019) | (4) | Written as `res:P9.S8.R06c.L17`(ii) before `res:P9.S8.R06c`; Theorem `(c)` updated to cite it. |

## CHANGED OR ADDED RESULTS

- Added `res:P9.S8.R06c.L9` (lemma *Existence and harmonic independence of canonical gauges*), `\Origin{F}`, before `res:P9.S8.R06c.L2`.
- Added `res:P9.S8.R06c.L10` (lemma *Integral eigen-lifts and separated-place $\beta_H$-orthogonality*), `\Origin{F}`, before `res:P9.S8.R06c.L2`.
- Added `res:P9.S8.R06c.L11` (lemma *Formal-group points, gauge bounds, regular germs, and finite height on integral charts*), `\Origin{F}`, before `res:P9.S8.R06c.L5`.
- Added `res:P9.S8.R06c.L12` (lemma *Cubical and inversion exponentials, kernel splitting, and symmetric translation units*), `\Origin{F}`, before `res:P9.S8.R06c.L5`.
- Added `res:P9.S8.R06c.L13` (lemma *Torus extension over complete local discrete valuation rings and separated integral types*), `\Origin{F}`, before `res:P9.S8.R06c.L6`.
- Added `res:P9.S8.R06c.L14` (lemma *Torsion character extraction from multiplicative formal series via connected $p$-torsion*), `\Origin{F}`, before `res:P9.S8.R06c.L6`.
- Added `res:P9.S8.R06c.L15` (lemma *Integral pullback frame gauge and single-column eigen and jet bounds*), `\Origin{F}`, before `res:P9.S8.R06c.L7`.
- Added `res:P9.S8.R06c.L16` (lemma *Transfer of integral charts, Tate isometries, copy product data, and harmonic values*), `\Origin{F}`, before `res:P9.S8.R06c.L8`.
- Added `res:P9.S8.R06c.L17` (lemma *Level-prime harmonic translation and algebraic theta-rule evaluation*), `\Origin{F}`, before `res:P9.S8.R06c`.
- Updated the proofs of `res:P9.S8.R06c.L2`, `L3`, `L5`, `L6`, `L7`, `L8`, and `res:P9.S8.R06c`(b),(c) to cite `L9`--`L17` in place of `R1`.
- Narrowed the Ledger remark `res:P9.S8.R06c.R1` from 34 entry points in 5 groups to 3 groups of foundational $>1{,}500$-declaration packages and deep chain links.

## STILL OPEN

One narrowed Ledger remark (`res:P9.S8.R06c.R1`) remains, containing only the underlying $>1{,}500$-declaration foundational subsystems:
1. `GlobalTheory.firstFiveLaws` (cone 4,506), `GlobalTheory.twistBaseChange_and_valuation_statements` (cone 2,689), `GlobalTheory.T.pointStatements_on_copies_hold` (70 declarations above those laws), `GlobalTheory.GeneratorsAtPoint.main` (35 declarations above laws), `GlobalTheory.T.universal_statement`, and `GlobalTheory.PowGerm.{frameNSt_holds, frame1St_holds}`.
2. Deep links in the $>1{,}500$-declaration formal-group chains of `L11`(iv)--(v) and `L12`(iii)--(iv): `GlobalTheory.PowGerm.univSt_holds`, `GlobalTheory.LinkLaw.linkLaw`, `GlobalTheory.T.reachedSection_regular_on_integralModel` (cone 6,049), and `GlobalTheory.TransUnit.exists_trUnit` (cone 5,586).
3. Deep tied-section harmonic evaluation link `GlobalTheory.harmonic_value_of_tied_sections` inside the cone-8,019 chain of `L17`(i).

## APPENDIX A REQUESTS

Carried forward from Pass 1 (with Request 1 completed from direct `rhq.py src` inspection of all 36 fields of `ReciprocityTheory.ChartRestriction.G.Out.{Laws, Laws2, Laws3, Laws4, Laws5}`):

1. **Laws of abelian and semi-abelian schemes (supplement to A.9.7).** Let $S$ be a locally Noetherian scheme and $P = (A/S, L)$ a polarised abelian scheme of relative dimension $g$ with symmetric ample line bundle $L$:
   - (*Global sections, base change, ample generation, and torsion kernels*, `Laws.globalSectionsRank`, `secBaseChange`, `ample`, `kerPow`, `mulPull`, `mulN`): over an algebraically closed field $k$, $\dim_k H^0(A, L^{\otimes n}) = n^g$ ($n \ge 1$); locally on $S$, $H^0(A, L^{\otimes n})$ admits a local basis commuting with arbitrary base change $\operatorname{Spec} R \to S$; $L^{\otimes n}$ is globally generated and very ample for $n \ge 4$; for $N \ge 1$ and $x \in A(T)$, $x^* L^{\otimes N} \otimes \dots \cong \mathcal{O}_T$ holds Zariski-locally iff $N x = 0$; $[n]^* L \cong L^{\otimes n^2}$; and $[n] \colon A \to A$ ($n \ge 1$) is finite flat surjective, étale when $n \in \mathcal{O}_S(S)^\times$, with $\#A[n](k) = n^{2g}$ over algebraically closed $k$ when $n \neq 0$ in $k$.
   - (*Cube, square, rigidity, Weil pairing, theta group, and Serre's lemma*, `cube`, `square`, `rigidity`, `weil`, `weilNondeg`, `symLift`, `irred`, `goodPt`, `serre`): every rigidified line bundle $L$ on $A/S$ admits a unique cubical structure; $T_{xy}^* L \otimes L \cong T_x^* L \otimes T_y^* L$ Zariski-locally on $T$; rigidity for morphisms of abelian schemes; the Mumford Weil pairing $e_k$ on $A[k]$ is alternating, compatible with $[l]$ ($e_{kl}(x,y)=e_k(lx,y)$), equals the theta-group commutator, and is non-degenerate over algebraically closed $k$ when $k \neq 0$; symmetric theta-group lifts exist Zariski-locally for odd invertible $k$; over algebraically closed $k$, $H^0(A, L^{\otimes k})$ ($k=1$ or $k \ge 4$, $k \neq 0$) is irreducible under Mumford's theta group; for non-zero $\vartheta \in H^0(A,L)$ and $n \ge 2$ invertible in $k$, there exists $x \in A[n](k)$ where $T_a \vartheta$ or $\vartheta(ax)$ does not vanish; and an automorphism of $A/S$ preserving $L$ up to Zariski-local pullback and fixing $A[M]$ ($M \ge 3$) is the identity.
   - (*Semi-abelian schemes, theta evaluation, Raynaud global functions, quotients, and unramified DVR extension*, `extend`, `cubicalExtends`, `lemmaB`, `evVal`, `vvRank`, `globalFns`, `polBaseChange`, `quotient`, `unramExt`): semi-abelian homomorphisms over regular/normal bases extend from dense open subschemes and preserve cubical structures; Raynaud-extension Lemma~B; unique normalised evaluation at a section and frame (`evVal`); local freeness of rank $(m^2)^g$ for the $m$-invariant theta submodule at level $m^2$ ($m$ odd invertible); $H^0(A, \mathcal{O}_A) = H^0(S, \mathcal{O}_S)$ (`GlobalFnsSt`); arbitrary base change preserves $(A, L, g)$ (`PolBaseChangeSt`); quotients of $A$ over Noetherian affine $\operatorname{Spec} R$ by finite flat subgroup schemes exist as abelian schemes; and over a complete DVR $V$, any finite separable residue-field extension lifts to a formally unramified finite flat complete DVR extension $W/V$.
   - (*Twisting, Weil duality, and smoothness*, `Laws2`): base change of sections over arbitrary $S$ (`secBaseChangeAny`); local free basis of rank $q^g$ and mod-$\mathfrak{m}_R$ section lifting for $L$-twists by a point $c \in A(R)$ (`secTwist`); Pontryagin duality of $A[N](k)$ under $e_N$ (`charPair`); and generic smoothness of reduced schemes locally of finite type over an algebraically closed field (`smoothDense`).
   - (*Split extensions, cubical pullback, uniformisation base change, weight independence, and $T$-/$\cO$-linearity*, `Laws3`--`Laws5`): arbitrary base change of split extensions; pullback of cubical structures along cube maps; functorial base change of degeneration/uniformisation data (`unifBaseChange`, `oLinBaseChange`, `qkBaseChange`); triviality of jet expansions matching zero boundary sections (`weightIndep`); $\cO$-linearity and trace-form twist compatibility on $\mathrm{gt}_e$ (`tLin`); and generic-point existence of Raynaud $\psi$-data (`psiOnExists`).
   - Reference: D. Mumford, *Abelian Varieties*, §§6, 8, 13, 16, 20--23; G. Faltings and C.-L. Chai, *Degeneration of Abelian Varieties*, Ch. I--III; A. Grothendieck et al., SGA 3 / EGA IV. (Formalized as `GlobalTheory.firstFiveLaws`, `GlobalTheory.abelianSchemeLaws_all`.)
2. **Completed algebraic closure.** Let $K$ be complete for a discrete valuation $v$ of characteristic-$0$ fraction field, normalised by $v(\varpi)=1$. The completion $F$ of an algebraic closure of $K$ is algebraically closed, $v$ extends to $F$ with value group $\Q$, and the valuation ring of $F$ is complete for the $g$-adic topology for every $g$ with $0<v(g)<\infty$. Reference: S. Bosch, U. Güntzer, R. Remmert, *Non-Archimedean Analysis*, §3.4. (Formalized as `GlobalTheory.T.exists_algClosed_valuedField_over_completeDVR`.)
3. **Decomposition of $\cO_E\otimes\Z_p$.** For a number field $E$ and a prime $p$, $\cO_E\otimes_\Z\Z_p\cong\prod_{\mathfrak P\mid p}\cO_{E,\mathfrak P}$; hence for a nonzero prime $\mathfrak P$ and a complete discrete valuation ring $V$ of characteristic $0$ with fraction field $k$, there are $b_i\in\cO_E$, $a_i\in V$ with $\sum_i a_i\psi(b_i)$ equal to $1$ if the embedding $\psi\colon E\to k$ induces $\mathfrak P$ and $0$ otherwise. Reference: J.-P. Serre, *Local Fields*, Ch. II, §3. (Formalized as `GlobalTheory.PlaceInt.placeIdem`.)
4. **Different and discriminant.** For a number field $E$, $N(\mathfrak D_{E/\Q})=|\operatorname{disc}(E)|$; if $E/\Q$ is Galois and $|\operatorname{disc}(E)|=\ell^{a}m$ with $\ell\nmid m$, then for every prime $\mathfrak P\mid\ell$, $v_{\mathfrak P}(\mathfrak D_{E/\Q})\,[E:\Q]=a\,v_{\mathfrak P}(\ell)$. Reference: J. Neukirch, *Algebraic Number Theory*, Ch. III, §2. (Formalized as `ReciprocityTheory.ChartRestriction.G.PullbackSections.Pf.diffExp`.)
5. **Artin's theorem for finite free extensions of domains.** Let $A\subseteq R$ be domains with $R$ finite free of rank $r$ over $A$, and $G$ a set of $r$ distinct $A$-algebra endomorphisms of $R$. Then $\{x\in R: gx=x\ \forall g\in G\}=A$ and $\operatorname{Tr}_{R/A}(x)=\sum_{g\in G}g(x)$. Reference: S. Lang, *Algebra*, Ch. VI, §1 (Artin's theorem), applied to the fraction fields. (Formalized as `GlobalTheory.T.invariants_and_trace_finite_free_domain_endomorphisms`.)
6. **Power series of finite colength.** Let $V$ be a complete discrete valuation ring of characteristic $0$ and $\varphi_1,\dots,\varphi_m\in V[[X_1,\dots,X_m]]$ without constant terms such that $(X)^M\subseteq(\bar\varphi)$ in $k_V[[X]]$ for some $M$. Then $V[[X]]/(\varphi)$ is finite free over $V$ of some rank $r$, and there are $b_1,\dots,b_r\in V[[X]]$ such that every $f$ is uniquely $\sum_i c_i(\varphi)\,b_i$ with $c_i\in V[[X]]$. Reference: H. Matsumura, *Commutative Ring Theory*, Thm 8.4 and Thm 23.1. (Formalized as `GlobalTheory.T.exists_finite_basis_powerSeries_subst_finite_colength`.)
7. **Trace theorem for complete intersections.** Let $A$ be a Noetherian local ring, $\theta\colon A[[X_1,\dots,X_m]]\to B$ a surjection killing $f_1,\dots,f_m$, with $B$ free over $A$ with basis $b_1,\dots,b_r$, such that $\theta(\det(\partial f_i/\partial X_j))=\delta\,U$ with $\delta\in A$, $U\in B$, and such that every matrix $a$ over $B$ with $f_i(0)=\sum_j a_{ij}(-\theta X_j)$ has determinant outside $\mathfrak m_AB$. Then $\delta$ divides the trace over $A$ of multiplication by every $g\in B$. Reference: J. Tate; G. Scheja and U. Storch, *Über Spurfunktionen bei vollständigen Durchschnitten*, J. reine angew. Math. 278/279 (1975). (Formalized as `GlobalTheory.TraceJacobian.dvd_trace_of_ringHom`.)

New in Pass 2: none.

## REQUESTS TO OTHER FILES

- `P16_S13_a` (Appendix D), rows around line 2017: update `res:P9.S8.R06c.R1` (now narrowed to 3 groups of foundational $>1{,}500$-declaration packages and deep chain links) and add rows for `res:P9.S8.R06c.L9`--`L17` if Appendix D indexes Pass 2 lemmas.
- `P16_S15` (line 149) / `reviews/ledger_index.md`: update `res:P9.S8.R06c.R1` summary and cone description to match the narrowed 3-group Ledger.

## EDITORS' ITEMS

None.
