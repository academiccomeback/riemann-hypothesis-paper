# Statement audit N4A15_b (Appendix A.8 to A.12, results changed 5 to 7 Dec 2026)

Auditor: Claude (Opus 5.5), 9 Dec 2026.

Method. For every result the first root of its \Lean line was read with `rhq.py sig`/`src` and the structures it uses were unfolded (notes: `build/scratch_audit_N4A15_b/lean_notes.md`) before the printed statement was compared; the diff against the 2 Dec files (`build/before_stageD/`, `build/before_pass3/P15_S12.tex`) located the changes (script `build/scratch_audit_N4A15_b/diffs.py`, output `diff_S*.txt`). Entries whose \Lean line says "none" or "no declaration" were checked against the literature.

Files changed: `sections/P15_S8.tex` (res:A.8.22), `sections/P15_S9.tex` (res:A.9.31, plus a new remark `rem:A.9.31.ledger` directly after its proof; res:A.9.32), `sections/P15_S12.tex` (res:A.12.8). `P15_S10.tex` and `P15_S11.tex` unchanged.

Builds (`build_section.py <file> --name <key>_audit4`): P15_S8 OK, P15_S9 OK, P15_S12 OK; each with 0 undefined control sequences and 0 multiply defined labels (undefined references only to other files).

## Summary table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| res:A.8.1 | GlobalTheory.tendsto_realEisenstein_sub_pole | EXACT | Part (i) is the root: limit as $s\to1^+$ of $E(\tau,s)-\pi/(s-1)$ equals $2\pi(\gamma-\log2)-\pi\log\operatorname{Im}\tau-2\pi\log(\lvert\eta(\tau)\rvert^2)$. The changed clause of (iii) (lattice homothetic to $\Z+\Z w$ along the inclusion, for every holomorphic uniformisation; $n(s)>0$ for every embedding, independent of the uniformisation) was also checked against GlobalTheory.chowla_selberg_lie_lines and agrees. | none |
| res:A.8.9 | none (cited) | EXACT | Classical check of (a)-(f), including the changed "$z\in\C\setminus\Lambda$" in (b) and "each coset once" in (f). Frobenius--Stickelberger sign: $(-1)^{n(n-1)/2}1!\cdots n!=-2$ for $n=2$, and the leading-term check of the proof is right. | none |
| res:A.8.17 | none (cited) | EXACT | Classical check against Serre, Local Fields II.4-6 and III.5: all parts correct (in (e) continuity uses $\lvert\iota\rvert\le1$). | none |
| res:A.8.22 | PI.VolStabS.weil_orbit_u | DEVIATION | (b) assumed the action "by measurable maps"; the Lean assumes no continuity or measurability of the action (invariance `hinv` is stated for preimages of measurable sets, the measure of a non-measurable set being its outer measure), so the print was a special case. The other differences are correctly proved stronger forms, argued in the proof via (a): finiteness on compact *measurable* sets only (Lean `hfin`: every compact set), and uniqueness of $\mu'$ (Lean: existence). | "by measurable maps" removed ("no continuity or measurability of the action being assumed"); invariance stated as $\nu_X^*(g^{-1}S)=\nu_X(S)$ for measurable $S$. The proof stays valid ($g\,\iota(B)=\iota(gB)$ is measurable). |
| res:A.9.31 | GlobalTheory.LN.uDvrSt_holds | WRONG | A neighbouring statement was printed: no PEL host on $E$ (the Lean quantifies over `H : Host E`: $d\equiv7\bmod16$ prime, $\mathrm{rt}$, $w_0$, ...), the clause `prim` ($w_0$-primitivity) of `SAB` missing from the hypotheses, and the conclusion `PELUnif` printed without its field `w0 : TraceFormTwistIso` and with `TorsionIso` only sketched. The weaker conclusion does not supply what (CU1) of Part IX (res:P9.S6.R09.D1 (f)) needs. | Statement corrected in the paper's vocabulary: PEL host $H$ (res:P9.S6.R01.D1 (a)); $(G,P)$ a semi-abelian $\cO_E$-scheme in the sense of res:P9.S6.R01.D1 (d) ($w_0$-primitive, Rosati-compatible); generic fibre "proper, $P_{K_T}$ ample of trivial kernel"; closed fibre an extension of an abelian variety by a split torus; conclusion adds the $w_0$-twist compatibility (res:P9.S8.R06a.D1 (b)) and torsion computed by the datum over every algebraically closed $\Omega\supseteq K_T$. Ledger remark rem:A.9.31.ledger added after the proof. |
| res:A.9.32 | GlobalTheory.InjHol.bijective_fderiv_of_injOn | DEVIATION | Printed "$d\ge1$"; the Lean holds for every $n\in\N$, $n=0$ included. The extra conclusion (open image, biholomorphism) is a correctly proved stronger form (inverse function theorem, cited in the proof). | "$d\ge1$" changed to "$d\ge0$". |
| res:A.9.2 | PositivityTheory.FormalThickening.formalAlgebraisation | EXACT | (c) is `FormalAlgebraisation.Morphisms` and `.Schemes` clause by clause. The changed (d) (GAGA for proper $Y/\C$) is stronger than the Lean root for (d) (`SerreHolomorphicSections`: smooth projective $Y$) and correctly cited (SGA 1, XII). | none |
| res:A.9.8 | GlobalTheory.Published.ToroidalCharts | EXACT | The root's content (a model $Y\supseteq X_0$, projective normal flat by `Model`, smooth of the dimension of $X_0$, SNC boundary, a chart at every boundary point) is in (c). The changed (b) "superadditive (upper-convex)" agrees with `IsPolFanOn.superadd` (the old "convex" was the inaccurate word). `HasChart` unfolded only at the top level. Note: (b) now refers forward to res:A.9.29 for $\mathcal A_{g,1,l}$. | none |
| res:A.9.11 | UpperTheory.Lit.farguesExact | EXACT | (b) is `FarguesExact` (`Valuation C NNReal` with $v(p)<1$, $\cO$ $p$-adically complete, $\zeta_1\ne1$, $B$ extending the normalised Tate pairing; `hodgeTateLinear`: $\cO\otimes T_pG\to\omega_{G^\vee}$, `dlogLinear`: $\cO\otimes T_pG^\vee\to\omega_G$). | none |
| res:A.9.16 | RootFieldNumerics.RF.pointEx | EXACT | Classical valuative criterion, correct, including the changed (b) (centre compatible with $\operatorname{Spec}V\to S$; uniqueness of the extension when $S$ is separated). The root `pointEx` is an application at the place of use, not a statement of the criterion; no one-to-one comparison is possible. | none |
| res:A.9.17 | none (cited) | EXACT | Classical check; the changed (c) (fields, $\Z$, Dedekind domains of characteristic 0, complete Noetherian local rings are Nagata; finite integral closure) is correct. | none |
| res:A.9.18 | PositivityTheory.HtPt.Gc.test_incl | EXACT | (b) is the root (Mathlib `IsLattice` = finitely generated and spanning; projective; height-one test). The changed (c) ($O[[X]]$ localised at $\varpi O[[X]]$: DVR, $X$ a unit, Gauss valuation) is correct. | none |
| res:A.9.23 | none (cited) | EXACT | Classical check; changed (b) (smooth implies formally smooth, étale implies formally étale, for nilpotent ideals) correct. | none |
| res:A.9.24 | GroundTheory.Heights₂.Heights.ForSecondHalf.projDeg_all | EXACT | The root is the multiprojective projection formula; `fnDeg` is the rank of the chart-ring extension, i.e. $[F(V'):F(V)]$, so the root follows from printed (a)+(b) (stronger classical form). The changed (c) (class on a closed subscheme $W$, Chow group of $\lvert D\rvert\cap\lvert D'\rvert\cap W$) is Fulton's commutativity, correct. | none |
| res:A.9.28 | ReciprocityTheory.ChartRestriction.G.Geo.Tor.ThetaUnifAV | EXACT | (c) matches the root (Appell--Humbert data and rigidification, Lie, endomorphisms lift, sections of $L^{\otimes n}$ = theta functions of type $(nH,\chi^n)$, $E$ integral and unimodular, commutator pairing $\exp(-2\pi\mathrm iE(a,b)/k)$); `hermForm` is $\C$-linear in the first variable, as the change says. Stronger form: the root's `PolAV` has $L$ symmetric (`sym`), the print does not assume it (classical, Mumford). The changed additions to (a), (b) are correct. | none |
| res:A.9.30 | GlobalTheory.T.exists_invariant_smoothProjFan_noSelfIntersections | EXACT | Root: case $O=\Z$, every $g$. `IsPolFanOn`/`IsCone`/`IsStrict` give the fan, smoothness, no self-intersections and the strict support form $\ell/N$ at integral points. The changed (iii) (continuity on the interior, linearity on cones, rational $\ell_\sigma$, $\varphi\le\ell_\sigma$ on all of $C(X)$ with equality exactly on $\sigma$) follows: superadditive and homogeneous gives concave, hence continuous on the interior; rational points are dense in every face; linearity on cones and the cover give equality exactly on $\sigma$. The $\cO_E$ case is the second root, which assumes a PEL host; the print states the classical result for every CM field. | none |
| res:A.10.17 | GlobalTheory.WachLattice.main | NOT CHECKED | Not unfolded: `WEt`, `WIo`, `WSer` (read in part), `WCl`, `WCmp`, and the four further roots. Observations: the first root is more general than the print (`Good K s LL`: any level $s\ge1$; $\ell=2$ allowed with $s\ge2$; $K\subseteq K_0(\mu_{\ell^s})$, possibly ramified), so the print is the case $s=1$, $\ell>2$, $K$ unramified; `WN.N_φ`/`N_φinv` give only *some* power of $\varphi^{s-1}(q)$, so the bound $\mathsf q(\pi)^{\mathsf h}$ of (a) must come from another root; `WN.N_junk` sets $N(T)=0$ for non-crystalline $T$, a case the print avoids by assuming $V$ crystalline. | none |
| res:A.10.10 | PI.WittUnram | EXACT | The root (a complete DVR $W$ with uniformiser $p$ and $p^f$ residue elements and a Frobenius lift $\sigma$ on $\operatorname{Frac}W$ gives $W(\F_{p^f})\cong W$ intertwining $\mathrm F$ and $\sigma$) follows from printed (a)+(b) (stronger classical form). | none |
| res:A.10.12 | GlobalTheory.T.exists_algClosed_valuedField_over_completeDVR | EXACT | The root asserts existence of an algebraically closed char-0 field with a $\Q$-valued valuation extending the normalised one (`ValOver`) whose valuation ring is $g$-adically complete for integers $g$ not units of $V$; the print identifies the field (completed algebraic closure), $v(F^\times)=\Q$, and completeness for every $g$ with $0<v(g)<\infty$: stronger classical form. | none |
| res:A.10.13 | GlobalTheory.T.character_ideal_principal_eigen | EXACT | Print = Raynaud's classification (classical); the root is a consequence for Hopf orders over $\cO_C$ (principal character ideals, eigen-elements $c\chi$), implied by "every $I_\chi$ free of rank one". The changed setup (residue characteristic $p$, $\chi_0(1)=1$) is correct and removes a vacuous reading. | none |
| res:A.10.15 | GlobalTheory.T.exists_teichmuller_log_unit_bcris | EXACT | The root gives some $b\in B_{\mathrm{cris}}$ with $\varphi b=\ell b$ and $g(b)=b+c\,\mathsf t$ when $g(x)=\underline\zeta^cx$; the print names $b=\log[y]\in B^+_{\mathrm{cris}}$ (stronger). The changed (a) (convergence in $B^+_{\mathrm{cris}}$; in $A_{\mathrm{cris}}$ when $[y]-1\in\ell A_{\inf}+\ker\theta$) and its proof are correct. | none |
| res:A.11.6 | GlobalTheory.Ord2.es_vanish | EXACT | `Nf`, `ES`, `Tame`, `Unr`, `Gr`, `KillsMu`, `IsBK`, `Z1` (continuous cocycles) match clause by clause; $\psi$ is a monoid homomorphism, so "surjective homomorphism" is right. | none |
| rem:A.11.6.ledger | (remark; under es_vanish) | EXACT | The four steps are those of the proof of `es_vanish`; `es_vanish` dominates 875 declarations. | none |
| res:A.11.10 | UpperTheory.V.Z.Kato.Final.zetaUr | EXACT | `ZetaUr`, `SrcUr`, `Newform` ($M>0$), `Att`, `heckePoly` ($X^2-a_pX+\chi(p)p^{k-1}$, $k=2i+1$) match; one character $\chi$ serves (S2) and (S3), as the change says. | none |
| res:A.12.5 | none (comparison) | EXACT | Classical check against BLGGT Thm 2.1.1 (polarisation with $\chi_v(-1)=(-1)^{\mathsf a}$; compatibility at $w\mid\ell$ through $D_{\mathrm{pst}}$). | none |
| res:A.12.6 | GlobalTheory.Published.LocalLanglandsGL | EXACT | All fields of `Laws`, `IsRec`, `IsLocalArtin`, `IsDeligneEps`, `FieldCompatible` match; `WDRep` requires every $\rho(\sigma)$ semisimple, so the target is Frobenius-semisimple classes and "bijection" is right. `HasPairEps`, `IsTateEps`, `Induces`, `IsLocalExt` read by name only. | none |
| res:A.12.8 | UpperTheory.V.W.ModUAlt | DEVIATION | (a) checked against `ModularAlt` field by field (`RingProps`, `Dense`, `PointTheoremBaseObject`, `ArithmeticPointDecomposition`, `IrrArithPointsAutomorphicAway`, `TwistOk`, `P1core`, `P3core`, `Large`). The Frobenius-ratio parenthetical was attached to the blocks $\rho'_i$; the Lean bounds every pair of Frobenius eigenvalues of the whole representation $\rho$ (pairs from different blocks included) at almost all places where $\rho$ is unramified. The print was weaker, still true. The single $J$ for both the modular properties and the $\mathsf n=3$ multiplicity clause is justified by a case split (ModUAlt, ModNAlt). Part (b) (other roots) not unfolded. | Parenthetical reworded: the bound now applies to any two $\iota$-images of Frobenius eigenvalues of the representation itself, from the same or different blocks, at almost every place where it is unramified. |
| res:A.12.13 | UpperTheory.BaseChangeIdentities.AscComp | EXACT | (a) and (c) are the two conjuncts of the root; "ascends" matches `AscEmb` (unnormalised induction with $\lvert\cdot\rvert^{(\mathsf a-1)((\mathsf d-1)/2-c)}$ on block $c$ equals normalised induction of $P\lvert\det\rvert^{c-(\mathsf d-1)/2}$, since $\delta_P^{1/2}$ on block $c$ is $\lvert\det\rvert^{\mathsf a((\mathsf d-1)/2-c)}$). The changed (c) is `HasSpehComp` (local components exist, Speh, infinitesimal character) plus a stronger classical clause (unramified iff $P_w$ is, Satake multiset), true since $P_w$ is generic. (b) is classical. | none |

Counts: 28 audited; 23 EXACT, 3 DEVIATION, 1 WRONG, 1 NOT CHECKED. Statements corrected: 4. Proof needing repair: res:A.9.31 (Ledger rem:A.9.31.ledger).

## Details for DEVIATION and WRONG results (Lean pasted from the lookup tools)

### res:A.8.22 (DEVIATION)

```
[theorem] PI.VolStabS.weil_orbit_u  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerVolume/ExStabU.lean:185-261, dom=8)
   185| theorem weil_orbit_u (x0 : X) (hcl : IsClosed (MulAction.stabilizer G x0 : Set G))
   186|     (μ : Measure G) [μ.IsHaarMeasure]
   187|     (νX : Measure X) (hnull : νX {y | ¬ ∃ g : G, g • x0 = y} = 0)
   188|     (hinv : ∀ (g : G) (s : Set X), MeasurableSet s → νX ((fun y => g • y) ⁻¹' s) = νX s)
   189|     (hfin : ∀ K : Set X, IsCompact K → νX K < ⊤) (hne : νX ≠ 0)
   190|     (hemb : MeasurableEmbedding (fun q : G ⧸ MulAction.stabilizer G x0 => q.out • x0))
   191|     (hcont : Continuous (fun q : G ⧸ MulAction.stabilizer G x0 => q.out • x0)) :
   192|     ∃ μ' : Measure (MulAction.stabilizer G x0), μ'.IsHaarMeasure ∧
   193|       ∀ f : G → ℝ≥0∞, Measurable f → ∀ s : X → G, (∀ y, (∃ g : G, g • x0 = y) → s y • x0 = y) →
   194|         ∫⁻ g, f g ∂μ = ∫⁻ y, ∫⁻ h', f (s y * (h' : G)) ∂μ' ∂νX
        (declaration spans 76 lines)
Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerVolume/ExStabU.lean: 286 lines; showing 181-183
   181| variable {G X : Type} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [LocallyCompactSpace G]
   182|   [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
   183|   [MulAction G X] [TopologicalSpace X] [MeasurableSpace X]
```

The variable line 183 has `[MulAction G X] [TopologicalSpace X] [MeasurableSpace X]`: no continuity or measurability of `g • ·`. `hinv` is stated for `MeasurableSet s` only, so the measure of the preimage is an outer measure when the preimage is not measurable. The print had added "by measurable maps". Old text: "Let $G$ act on a set $X$ endowed with a topology and a $\sigma$-algebra, by measurable maps, ... Let $\nu_X$ be a non-zero left $G$-invariant measure on $X$, finite on compact measurable sets and carried by the orbit $Gx_0$." New text: "... \textup{(}no continuity or measurability of the action being assumed\textup{)} ... Let $\nu_X$ be a non-zero measure on $X$, left $G$-invariant in the sense that $\nu_X^*(g^{-1}S)=\nu_X(S)$ for all $g\in G$ and measurable $S\subseteq X$ \textup{(}$g^{-1}S=\{y:gy\in S\}$, and $\nu_X^*$ the outer measure, which is $\nu_X$ on measurable sets\textup{)}, finite on compact measurable sets and carried by the orbit $Gx_0$." Kept as correctly proved stronger forms (both argued in the proof via (a)): finiteness assumed only on compact measurable sets, and uniqueness of $\mu'$. The proof's step "transported to $G/H$, $\nu_X$ is a left $G$-invariant Borel measure" still works: $g\,\iota(B)=\iota(gB)$ is measurable, so $\nu_X(\iota(gB))=\nu_X^*((g^{-1})^{-1}\iota(B))=\nu_X(\iota(B))$.

### res:A.9.31 (WRONG)

```
[def] GlobalTheory.LN.UDvrSt  (Development/AbelianVarietyTheory/Definitions/Degenerations/AdmissiblePadicIntMaximalIdeal.lean:41-44, dom=1)
    41| def UDvrSt : Prop := ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E)
    42|   (V : Type) [CommRing V] [IsDomain V] [IsLocalRing V], CDvr V → ∀ t : SAB H (Sp V), PolAt t (jK V) →
    43|   SplitOver t.G (IsLocalRing.maximalIdeal V) → ∃ P : PELUnif (IsLocalRing.maximalIdeal V) t, P.TorsionIso
[structure] ReciprocityTheory.ChartRestriction.G.Geo.Tor.SAB  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/TwoWeightEqOneAddRoot.lean:72-83, dom=1)
    72| structure SAB (H : Host E) (S : Scheme.{0}) where
    73|   G : Over S
    74|   [grp : GrpObj G]
    75|   [comm : IsCommMonObj G]
    76|   semi : IsSemiAbelian G
    77|   act : OAct (𝓞 E) G
    78|   PP : RigLB G
    79|   cub : CubicalStr G PP
    80|   sym : PP.IsSymmetric
    81|   adj : ∀ a, LBIso (cubeLB G ![fst G G ≫ act.act a, snd G G] PP.L) (cubeLB G ![fst G G, snd G G ≫ act.act (H.bar a)] PP.L)
    82|   prim : LBIso PP.L (cubeLB G ![𝟙 G, act.act H.w0] PP.L)
[structure] ReciprocityTheory.ChartRestriction.G.Geo.Tor.Host  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/TwoWeightEqOneAddRoot.lean:14-27, dom=1)
    14| structure Host (E : Type) [Field E] [NumberField E] [IsCMField E] where
    15|   d : ℕ
    16|   d_mod : d % 16 = 7
    17|   d_prime : d.Prime
    18|   rt : 𝓞 E
    19|   rt_sq : rt ^ 2 = -(d : 𝓞 E)
    20|   w0 : 𝓞 E
    21|   two_weight_eq_one_add_root : 2 * w0 = 1 + rt
    22|   bar : 𝓞 E ≃+* 𝓞 E
    23|   bar_eq : ∀ a : 𝓞 E, ((bar a : 𝓞 E) : E) = IsCMField.complexConj E (a : E)
    24|   unram : Algebra.Unramified (𝓞 (maximalRealSubfield E)) (𝓞 E)
    25|   rt0 : ℂ
    26|   sqrt_neg_disc_sq : rt0 ^ 2 = -(d : ℂ)
[def] GlobalTheory.LN.PolAt  (Development/AbelianVarietyTheory/Definitions/Degenerations/AdmissiblePadicIntMaximalIdeal.lean:31-34, dom=1)
    31| def PolAt {S : Scheme.{0}} (t : SAB H S) {K : Type} [Field K] (x : Sp K ⟶ S) : Prop :=
    32|   IsProper (pullback.snd t.G.hom x) ∧ RelAmple ((Over.pullback x).obj t.G) (t.PP.L.pull (pullback.fst t.G.hom x)) ∧
    33|     KTriv ((Over.pullback x).obj t.G) (t.PP.L.pull (pullback.fst t.G.hom x))
[def] GlobalTheory.LN.SplitOver  (Development/AbelianVarietyTheory/Definitions/Degenerations/AdmissiblePadicIntMaximalIdeal.lean:35-37, dom=1)
    35| def SplitOver {R : Type} [CommRing R] (G : Over (Sp R)) [GrpObj G] (I : Ideal R) : Prop :=
    36|   ∃ S : SplitExt (Sp (R ⧸ I)), S.IsGt ((Over.pullback (spMap (Ideal.Quotient.mk I))).obj G)
[structure] ReciprocityTheory.ChartRestriction.G.Geo.Tor.PELUnif  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/UniformisationConclusion.lean:83-93, dom=1)
    83| structure PELUnif {R : Type} [CommRing R] [IsDomain R] (I : Ideal R) (t : SAB H (Sp R)) where
    84|   D : Out.DegData R I
    85|   [mod : Module (𝓞 E) D.toPre.X]
    86|   oD : letI := H.starRing; D.toPre.OAct (𝓞 E)
    87|   A : Out.PolAV (Sp (FractionRing R))
    88|   oA : letI := H.starRing; A.OAct (𝓞 E)
    89|   U : Out.Unif I D A t.G
    90|   bundle : U.LG = t.PP
    91|   lin : letI := H.starRing; U.toUnifPre.OLinear (𝓞 E) oD oA t.act.toRingAct
    92|   w0 : letI := H.starRing; TraceFormTwistIso D.toPre oD H.w0
[def] ReciprocityTheory.ChartRestriction.G.Geo.Tor.PELUnif.TorsionIso  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/UniformisationConclusion.lean:101-110, outside-cone)
   101| def PELUnif.TorsionIso {R : Type} [CommRing R] [IsDomain R] {I : Ideal R} {t : SAB H (Sp R)} (P : PELUnif I t) : Prop :=
   102|   letI := H.starRing
   103|   ∀ (F : Type) [Field F] [IsAlgClosed F] [Algebra (FractionRing R) F] (k : ℕ), 1 ≤ k →
   104|     ∃ f : Out.QkPt P.D.toPre F k → (Out.TFK (R := R) F ⟶ P.A.A),
   105|       (∀ p x, P.ToA F k p x ↔ x = f p) ∧ (∀ x, x ^ k = 1 → ∃ p, f p = x) ∧
   106|       (∀ p p', f p = f p' ↔ Out.QkPt.Equiv P.D.toPre F p p') ∧
   107|       (∀ p p' p'', QkAdd p p' p'' → f p'' = f p * f p') ∧
   108|       (∀ a p p', QkAct P.oD a p p' → f p' = f p ≫ P.oA.act a) ∧
   109|       ∀ p p' (z : Fˣ), Out.WeilQkIs P.D.toPre F k p p' z ↔ Out.WeilIs P.A.A P.A.L k (f p) (f p') (unitOn z)
```

`Host` carries $d$ prime with $d\equiv7\pmod{16}$, $\mathrm{rt}^2=-d$, $2w_0=1+\mathrm{rt}$, complex conjugation, $\cO_E/\cO_{E^+}$ unramified, $\mathrm{rt}_0$ (this is the paper's "PEL host", res:P9.S6.R01.D1 (a)). `SAB` includes `prim : P ≅ (1, w0)^*P` (the paper's "$w_0$-primitivity", res:P9.S6.R01.D1 (d)). `PELUnif` includes `w0 : TraceFormTwistIso ...` (the paper's "$w_0$-twist compatibility", res:P9.S8.R06a.D1 (b)), and `TorsionIso` quantifies over every algebraically closed `F` over `FractionRing R` and every `k ≥ 1`. `CDvr V` is "DVR, complete, characteristic 0" (`cDvr_iff`); `PolAt t (jK V)` is "generic fibre proper, $P$ relatively ample, `KTriv`" (principal polarisation); `SplitOver` is "closed fibre an extension of an abelian scheme by a split torus".

Old statement: for every CM field $E$, $(G,P)$ with a symmetric rigidified cubical $P$ Rosati-compatible with the $\cO_E$-action (no host, no $w_0$-primitivity), the conclusion a PEL degeneration datum with $\cO_E$-actions and Weil pairings (no $w_0$-twist). This is neither the Lean statement nor a stronger form of it: hypotheses and conclusion are both weaker, and the paper's (CU1) (res:P9.S6.R09.D1 (f), used in Part IX via res:P9.S6.R09.L11 and in Part XIII) needs the $w_0$-twist conclusion. New statement: see `sections/P15_S9.tex`, res:A.9.31 (host, $w_0$-primitive semi-abelian $\cO_E$-scheme in the sense of res:P9.S6.R01.D1 (d), generic fibre proper with $P_{K_T}$ ample of trivial kernel, closed fibre an extension of an abelian variety by a split torus; conclusion: PEL Mumford uniformisation along the maximal ideal including the $w_0$-twist compatibility, and torsion computed by the datum over every algebraically closed $\Omega\supseteq K_T$). The closing "In particular ... abelian scheme and hence proper" sentence is not in the Lean but is a true consequence (extension of homomorphisms over a normal base); it was kept. The proof cites Faltings--Chai and the formalization, but its functoriality sentence mentions only the $\cO_E$-action and Rosati compatibility: Ledger `rem:A.9.31.ledger` records that it must also transport $w_0$-primitivity to the $w_0$-twist and cover torsion over every algebraically closed $\Omega$.

### res:A.9.32 (DEVIATION)

```
[theorem] GlobalTheory.InjHol.bijective_fderiv_of_injOn  (Development/AbelianVarietyTheory/Proofs/ModuliProofs/NotInjOnOfFderivEqZero.lean:368-377, dom=1)
   368| theorem bijective_fderiv_of_injOn :
   369|     ∀ (n : ℕ) (U : Set (Fin n → ℂ)) (f : (Fin n → ℂ) → (Fin n → ℂ)), IsOpen U →
   370|       DifferentiableOn ℂ f U → Set.InjOn f U → ∀ a ∈ U, Function.Bijective (fderiv ℂ f a)
        (declaration spans 9 lines)
```

The Lean quantifies over all `n : ℕ`; the print said $d\ge1$. Changed to $d\ge0$ (for $d=0$ both the Lean and the printed conclusions are trivially true). The added conclusion "consequently $f(U)$ is open and $f\colon U\to f(U)$ is a biholomorphism" is a correctly proved stronger form (holomorphic inverse function theorem, res:A.1.11 (f), cited in the proof).

### res:A.12.8 (DEVIATION)

```
[def] UpperTheory.V.W.ModUAlt  (Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/PointTheoremBaseObject.lean:44-48, dom=1)
    44| def ModUAlt : Prop :=
    45|   ∀ (l : ℕ) [Fact l.Prime] (L Ω : Type) [Field L] [NumberField L] [IsCMField L] [Field Ω] [Algebra L Ω] [IsAlgClosure L Ω]
    46|     (s : HidaSetting l L Ω) (V : s.Lev), V.S' = s.S → (¬ ∃ ζ : L, IsPrimitiveRoot ζ l) →
    47|     ∀ (c : Coef l), Large L c → ∀ (n : ℕ), 1 ≤ n → ∀ (r : Resid V.frame c.O n) (B : UniversalOrdinaryDeterminantRing r) (Λ : LamObj r) (ι : Qbar l ≃+* ℂ),
    48|       ∃ J : Ideal B.B, B.ModularAlt ι J Λ
[def] UpperTheory.GalN.V.ArithmeticPointDecomposition  (Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/AdmissibleResidues/ArithmeticPointDecomposition.lean:26-35, dom=1)
    26| def ArithmeticPointDecomposition : Prop :=
    27|   ∀ (x : B.Pt) (h : s.Wt n), J ≤ RingHom.ker x → x.Arith h →
    28|     ∃ ρ : G L Ω →* GL (Fin n) (Qbar l), Continuous ρ ∧ IsSSRep ρ ∧ x.IsRep ρ ∧
    29|       ∃ (a : ℕ) (d m : Fin a → ℕ) (ρ' : ∀ i, G L Ω →* GL (Fin (d i)) (Qbar l)),
    30|         (∀ i, 1 ≤ d i ∧ 1 ≤ m i ∧ Continuous (ρ' i)) ∧
    31|         (∀ g, (mat ρ g).charpoly =
    32|           ∏ i, ∏ j ∈ Finset.range (m i), (mat (Af.tw (ρ' i) (cycBar L Ω l ^ (-(j : ℤ)))) g).charpoly) ∧
    33|         ((∀ i, m i = 1) → ∀ᶠ w : Plc L in Filter.cofinite, ∀ b : Multiset ℂ, Af.FrobEig ι ρ w b →
    34|           ∀ z ∈ b, ∀ z' ∈ b, ‖z‖ < (normV w : ℝ) * ‖z'‖)
[def] UpperTheory.V.Af.FrobEig  (Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean:69-73, dom=1)
    69| def FrobEig (ι : Qbar l ≃+* ℂ) (r : G F Ω →* GL (Fin n) (Qbar l)) (w : HeightOneSpectrum (𝓞 F)) (B : Multiset ℂ) : Prop :=
    70|   ∀ A : ValuationSubring Ω, IsPlaceOver A w → (∀ s ∈ Ine (F := F) A, r s = 1) ∧
    71|     ∀ σ : G F Ω, IsFrob A (normV w) σ →
    72|       (r σ⁻¹ : Matrix (Fin n) (Fin n) (Qbar l)).charpoly.map ι.toRingHom = (B.map fun b => X - C b).prod
```

`FrobEig ι ρ w b` says that $\rho$ is unramified at $w$ and that $b$ is the multiset of $\iota$-images of the eigenvalues of $\rho(\sigma^{-1})$, $\sigma$ an arithmetic Frobenius. The conclusion bounds *every* pair `z, z' ∈ b` of eigenvalues of $\rho$ itself. The print read "with $\rho'_i$ continuous (satisfying Frobenius-ratio bounds $\lvert\alpha\rvert<\mathrm N(w')\lvert\alpha'\rvert$ almost everywhere when all block lengths satisfy $\mathsf m_i=1$)", which attaches the bound to each block $\rho'_i$ (pairs inside a block only): weaker than the Lean. New text: "with $\rho'_i$ continuous (and, when all block lengths satisfy $\mathsf m_i=1$, at almost every place $w'$ of $L$ at which this representation itself is unramified, any two $\iota$-images $\alpha,\alpha'$ of its Frobenius eigenvalues at $w'$, from the same or different blocks, satisfy the Frobenius-ratio bound $\lvert\alpha\rvert<\mathrm N(w')\lvert\alpha'\rvert$)". The remaining clauses of (a) agree with `RingProps` (finite, torsion-free, polarisation, ordinary relations O1-O3, Teichmüller types, $v_0$-unramified when `r.V0ok`), `Dense` (good points of every increasing weight), `TwistOk` (finite $\ell$-power anticyclotomic twists unramified at the `Iu` places and at $v_0$), `PointTheoremBaseObject` ($2\le\mathsf n\le4$, `IsAutCsdA`, trivial on inertia at $v_0$, `HasFlag` and $\psi_{v,i}\ne\psi_{v,j}\chi_\ell$), `IrrArithPointsAutomorphicAway`, `P1core`, `P3core`, `Large`. Part (b) belongs to other roots (ModNAlt, ThmS6_s, ...) and was not unfolded.

## Not checked in full

res:A.10.17 (first root `GlobalTheory.WachLattice.main`): pasted for reference.

```
[theorem] GlobalTheory.WachLattice.main  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/WachLatticesExistAllLayersOfBhattScholze.lean:175-204, dom=137)
   175| theorem main : GlobalTheory.Published.BhattScholzeCrystallineLattices →
   176|     ∀ (l : ℕ) [Fact l.Prime] (P : LocPrime l) (AI : LocAinf l P), LocTied l P AI → WachEx AI := by
   177|   intro BS l _ P AI tied K s LL hG Γ R I hW E
        ... (26 more lines; use --max)
[def] GlobalTheory.HWL.WachEx  (Development/AbelianVarietyTheory/Definitions/NonGaloisDescent/ConvZero.lean:29-32, dom=1)
    29| def WachEx {P : LocPrime l} (AI : LocAinf l P) : Prop :=
    30|   ∀ (K : FinExt l) (s : ℕ) (LL : FinExt l), Good K s LL → ∀ (Γ : GamS P K s LL) (R : WSer Γ) (I : IoS AI R),
    31|     IoW I → ∀ E : WEt I, Nonempty (NS E)
[def] Formalism.BasicNotions.Loc.Good  (Formalism/SharpRestriction/LevelLetterCocycles/DataNLoc.lean:477-480, dom=1)
   477| def Good (K : FinExt l) (s : ℕ) (LL : FinExt l) : Prop :=
   478|   1 ≤ s ∧ (l = 2 → 2 ≤ s) ∧ K.1 ≤ Ks K s ∧
   479|     ∀ τ : ↥(Ks K s) →ₐ[ℚ_[l]] Om l, ∀ x, τ x ∈ LL.1
Development/AbelianVarietyTheory/Definitions/NonGaloisDescent/ExistsOfLayers.lean: 336 lines; showing 18-26
    18| structure WGam (PD : PeriodData G Qp K₀ K B BdR) (LL O : Type) [Field LL] [Algebra Qp LL]
    19|     [CommRing O] [Algebra O LL] [TopologicalSpace LL] (v : AddValuation LL (WithTop ℚ)) (n s : ℕ) where
    20|   emb : ZMod n → (K₀ →ₐ[Qp] LL)
    21|   emb_bij : Function.Bijective emb
    22|   emb_σ : ∀ i, (emb (i + 1)).comp PD.σ = emb i
    23|   n_eq : n = Module.finrank Qp K₀
    24|   v_l : v (PD.p : LL) = 1
    25|   s_pos : 1 ≤ s
    26|   s_two : PD.p = 2 → 2 ≤ s
Development/AbelianVarietyTheory/Definitions/NonGaloisDescent/ExistsOfLayers.lean: 336 lines; showing 161-176
   161| structure WN (E : WEt I) {Zl : Type} [CommRing Zl] (zl : PowerSeries Zl →+* LetA O n) where
   162|   N : ∀ T, Submodule (LetA O n) (E.DD T)
   163|   N_base : ∀ T, IsCrys PD T.ρ → IsBaseChange R.EE ((N T).subtype)
   164|   N_φ : ∀ T, ∀ x ∈ N T, ∃ k : ℕ,
   165|     ((letφ (n := n) R.φ₀ ^ (s - 1)) (fun _ => R.q₀)) ^ k • E.φD T x ∈ N T
   166|   N_φinv : ∀ T, ∀ y ∈ N T, ∃ k : ℕ, ((letφ (n := n) R.φ₀ ^ (s - 1)) (fun _ => R.q₀)) ^ k • y ∈
   167|     Submodule.span (LetA O n) (E.φD T '' (N T : Set (E.DD T)))
   168|   N_fg : ∀ T, (N T).FG
   169|   N_Γ : ∀ T (g : Γ.Gam), ∀ x ∈ N T, E.γD T g x ∈ N T
   170|   N_π : ∀ T (g : Γ.Gam), ∀ x ∈ N T, ∃ y ∈ N T, E.γD T g x - x = (letπ : LetA O n) • y
   171|   map_N : ∀ {T T' : LocLat G Qp LL O} (f : LatHom T.L T'.L), IsCrys PD T.ρ → IsCrys PD T'.ρ →
   172|     ∀ x ∈ N T, E.map f x ∈ N T'
   173|   one_e : ∃ (e : E.DD Γ.one) (e₀ : ↥Γ.one.L.T), Submodule.span O {e₀} = ⊤ ∧
   174|     E.jD Γ.one e = (1 : RW) ⊗ₜ[O] e₀ ∧ N Γ.one = Submodule.span (LetA O n) {e}
   175|   N_proj : ∀ T, @Module.Projective (PowerSeries Zl) _ ↥(N T) _ (Module.compHom _ zl)
   176|   N_junk : ∀ T, ¬ IsCrys PD T.ρ → N T = ⊥
```

`WachEx` covers every level $s\ge1$ (with $s\ge2$ when $\ell=2$) and every finite $K$ inside $K_0(\mu_{\ell^s})$ (`Good`), while the print states only $s=1$, $\ell>2$, $K/\Q_\ell$ unramified: a special case. `WN.N_φ` and `WN.N_φinv` give only an unspecified power $k$ of $\varphi^{s-1}(q_0)$; the exponent $\mathsf h$ in (a) is not in this root. `WN.N_junk` makes $N(T)=0$ for non-crystalline $T$; the print restricts to crystalline $V$, so no junk value leaks. A full audit needs `WEt`, `WIo`, `WCl`, `WCmp` and the roots `HWL.Assembly.exists_wach`, `HWL.exists_hw_fon_cmp_ties`, `NL.LatLevel.lattice_at_level`, `WachRoots.exists_lines`. Recommendation for a follow-up: decide whether the print should state the level-$s$ form of the first root or say explicitly that it is the case $s=1$.

## Other observations (no change made)

- res:A.9.28: the proof says "the formalization proves (c)"; the formalization assumes $L$ symmetric (`PolAV.sym`), the printed (c) does not. The statement is the classical general form (fine); the proof sentence could say "for symmetric $L$".
- res:A.12.13: the proof says "the formalization proves (a) and (c)"; the unramified/Satake clause of (c) is not part of `HasSpehComp`. It is a classical consequence of the Speh description for generic $P_w$; the proof sentence could say so.
- res:A.9.30: the $\cO_E$ case is formalized only for CM fields with a PEL host (`exists_fine_invariant_fan` takes `H : Host E`); the print states it for every CM field, which is the classical result.
- res:A.9.8 (b) now points forward to res:A.9.29 for $\mathcal A_{g,1,l}$ (defined later in the same appendix section).
- res:A.9.16, res:A.10.13: the first roots are a use-site application (`pointEx`) and a consequence (`character_ideal_principal_eigen`) of the printed classical theorems, as the proofs say.

## CITATION DOUBTS

None of substance. The printed statements agree with the cited theorems as I know them (Kronecker/Chowla--Selberg, Weil's formula, Serre's $p$-rings, GAGA, Fargues, Fulton, Mumford, Raynaud 1974 Thm 1.4.1, Fontaine, Kato/Rubin, BLGGT Thm 2.1.1, Harris--Taylor/Henniart/Scholze, Mœglin--Waldspurger). Section numbers marked "to verify" were not checked.
