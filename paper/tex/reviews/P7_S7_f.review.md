# Referee report: chunk P7_S7_f (unit P7.S7.R33, Local Theorem II, small primes)

File reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex` (writer's draft), with `P7_S7_f.evidence.md`.
Build of the draft (`build_section.py ... --name P7_S7_f_ref`): OK, 15 pages, 0 undefined control sequences, 30 undefined references (all to other chunks), 0 overfull boxes.

## What was checked against the Lean (all PROOF-READ by the referee unless said otherwise)

- First root `Formalism.L2.G.loc_proved : Loc` (field `p14R : ∀ D, SecondTheoremReduced D`), `G.criterion_restricted_of_closed` (discards the two `aux₃` hypotheses), `TraceSpectra.stmtE`, `tableLineDegreeFive.aux₃`, `ConclusionE`, `ClosedFormOfAdmitted`, `OrbitHyp`, `WeightHyp`, `La`, `tBound`; `G.orbitWindowCount`, `goodG'`, `goodU`, `goodEll`, `orbitSmallMultiplicity`, `IsGoodOrbit`; `G.HidaSetting`, `UnramifiedQuadraticSetting`, `IsLattice`, `colSpan`, `Edge`, `IsEdge`, `scale`, `HL`, `HLe`, `Re`, `Re'`, `Ar`, `lamAt`, `nuOf`, `Vsp`, `dimV`, `be`, `Nsrc`, `Ntgt`, `GoodRankK`, `LPprimeAt`, `LPprime`, `IsBaseWeight`, `IsDominant`, `GradedWeylDivisibility.dualLat`, `tensorLat`, `dualWeyl`. Every constant of $(\mathrm H_C)$, $t_C$, $\kappa_C$, $\mathrm{La}_C$, $U,M_0,G',N_1$ agrees with Lean.
- L1 `Pf14.manyEdges` / `ManyEdges`; L2 `Pf14.smith_mem`, `dvd_of_add`, `goodRank_of_prim`, `ValLe`; L3 `Pf14.s7` / `S7` / `SrcTests`, `p_nonunit`; L4 `Pf14.asm` / `Asm` / `EdgeFam`; L5 `Pf14.num` / `Num`, `num_size`, `level_bound_numeric`, `num_count`, `numeric_product_inequality`, `Hyps`, `t0`, `om`; L6 `Pf14.edgeFamOf` / `EdgeFamOf`, `HL_mul`, `Re_mul`, `L2.G.Model.products_sections_integral` (proved for every D, argument unused), `L2.G.Model.dualInclusionLattices`; L7/L8 `Pf14.edgeStep_of` (whole body), `EdgeStep`, `RestEdge`, `restEdge_of`, `CloudStep` (statement), `flatDeg`, `dT`, `flW`, `restW`, `lambda_zero_eq_product`, `flW_dom`, `restW_dom`, `SourceCleaning.cPrime` ($=c^\ast+\omega$); assembly `Pf14.theorem_II_of_edge_bound_constants`, `prvE_of_gl_operators_form_representation`; `G.LPOneEvery`, `G.BePerfect`, `G.DualHeightInclusion`, `tableLineDegreeFive.LevelPrimesProviso`.
- (b), (c): `AuxBlock8.adm6`, the family functions `G.L1, L2, KG, rG, hG, N1, Gp, cG, c0num, NplusF, DIIf, tIIf, kapIIf, winA, winB, Qp, La, Nstar`, `Scale.A = 26`, `Scale.p0`, `Scale.X'`, `Scale.b'`, `Scale.delta1`; `G.second_theorem_absolute_constant` (case split on `Nonempty D7`), `G.second_theorem_closed_everywhere` (statement and assembly), `G.second_theorem_closed_form`, `G.SecondTheoremAtFamily`, `tableLineDegreeFive.OrbitValuationBound`, `G.family_second_bound_of_theorem`, `G.Ev`, `G.Ev.x1`, `G.Nm_le_Sc`, `G.w''_le`, `G.two_b'_le_a`, `G.Joints.type_two_hypothesis_of_counts` (whole body), `Joints.LPprime_mono_kappa`, `Joints.LPprime_min_one`, `MainNotions.Closed`, `FamP.Large`, `FamCore` (field `D : ∀ x, Ix x → D7`, `Ix_zero`). Consumers of `SecondTheoremAtFamily`: only `linkG_fam_noKer` through `family_second_bound_of_theorem`.
- All 112 names of the `\Lean` lines exist in the index (script check).

## Verdicts per result

| result | verdict | summary |
|---|---|---|
| conventions / local data of type II | minor | statements agree with Lean; positivity claim needs (H3),(H11); $\mathrm{LT}_{II}(C)$ defined only for $C>0$ but used with $0\le C$ in (c); (H2) cites a 7-parameter notion not defined in the written P2.S5.R03a/P2.S4.R05a; (LP) numbering and notation differ from the printed R01; $p\ge5$ missing in the recollection |
| L1 (many edges) | correct | follows `manyEdges` |
| L2 (good rank from primitive tests) | minor | correct; Smith form cited from Lang directly, not via Appendix A entry A.3.4 |
| L3 (source tests give LP'_L) | minor | correct (integrality derived from definitions instead of `BePerfect`, equivalent); (LP) numbering |
| L4 (assembly of edge families) | correct | follows `asm` |
| L5 (numerical inequalities) | correct | follows `num`, `num_size`, `level_bound_numeric`, `num_count` (computations redone) |
| L6 (products form edge families) | correct | follows `edgeFamOf`; cross-reference to R40 can now name R40.L7, R40.L11 |
| L7 (flat and rest data) | **blocker** (ledgered) | statement verified against the assembly of `edgeStep_of` (it is exactly the data fed to `edgeFamOf`: $N_\flat$ = rank of the saturated symbol submodule, $N_\sharp$ = `n2`, $T_\flat=\lfloor X\rfloor$, $T_\sharp$ = `oS`, $c'$ = `cPrime` $=c^\ast+\omega$, $C_{t0}=\max(C_{t0},\lvert C_{\deg}\rvert)$, $C_r=\max(C_{rk},1)$, $C_1=\max(C_g,C_2,C_3,2,\lvert C_{\rm La}\rvert,C_{D1})$); proof missing (about 2,300 declarations); minor: $\lambda_1,\lambda_2$ introduced before the datum is quantified |
| L8 (edge families at $W^{\mathsf k}$) | minor | correct; cites "the size step in the proof of L5" instead of L5 itself (Lean applies `num` with $(C_{t0},C_r)=(1,1)$) |
| Theorem P7.S7.R33 (a) | correct modulo L7 | follows `prvE_of_gl_operators_form_representation`; $C_{II}=\max(C_1,2,C_{t0},C_{D1},C_r+1)$ as in Lean; symbol $\varpi$ clashes with R01's uniformiser |
| (b) | minor | statement equals `adm6` at $x\ge x_{\mathfrak F}+1$ (Lean: eventually; the text's stronger form is valid because $\mathrm{LT}_{II}(C)$ does not involve the point); $\lceil t_{II}\rceil$ should be $\lceil t_{II}\rceil_+$; $L_2=0$ convention for an empty set omitted; $\lfloor c_G\rfloor\le c_G$ step omitted |
| (c) | minor | equals `second_theorem_closed_form` with $\varepsilon_1=1$, threshold $(0,0,C'_{II},C'_{II})$; the replacement of Lean's "eventually at the points of the family" by "$\mathrm{LT}_{II}(C)$" is not justified in the text |
| Remark (formal statements) | minor | $\mathcal A(\mathcal D;\dots)$ clashes with the macro `\ASK` (inert count) |
| Ledger | justified; minor | L7 cannot be reconstructed from the Lean within this chunk (2160 + 177 declarations, about 30,000 lines; the step is the cloud step and the symbol realisability bound with the discharge of the 37-clause package); abbreviated Lean names (W7 asks for full names) |

## Findings (writer's draft) and fixes

1. **blocker (L7, ledgered).** The proof of L7, the existence of the flat and rest data with the count and the exponent bounds, is missing; (a), and through it (b) and (c), depend on it. The statement is right (checked line by line against `edgeStep_of`). Fix: not possible in this chunk; it needs a further split of the cone of `Pf14.RestEdge` (symbol realisability `Pf14.sources_realisable_holds`; cloud step `restCloud_of_X ∘ restCloudX_of_Y ∘ restCloudY_of` with `TestSideCounting.rest6a` and `test_bound_of_two_halves`; package discharge `G.second_theorem_closed_everywhere`) into units by the editors (W9). The Ledger entry is honest and gives the entry points.
2. minor (conventions). "Under (H1), (H6) and (H12) the left-hand side of (H12) is positive": false without (H3) (which gives $\lvert\mathsf T\rvert\ge1$ since $N_1\ge1$) and (H11) ($c^\ast\ge8$). Fix: add them.
3. minor (conventions, (c)). $\mathrm{La}_C,\kappa_C,t_C,(\mathrm H_C),\mathrm{LT}_{II}(C)$ are defined for $C>0$ only, but (c) (Lean `SecondTheoremAtFamily`, $0\le C$) uses $\mathrm{LT}_{II}(C)$ with $C\ge0$. Fix: define them for $C\ge0$, with the products $C\log a_\ast$ read as $0$ at $C=0$ (the only place where $a_\ast=0$ can occur).
4. minor ((H2), (b)(i)). The 7-parameter "good pattern with parameters $(L_2,\varrho-1,\varrho,U,M_0,G',N_1)$ (P2.S5.R03a)" is not the notion printed in P2.S5.R03a / P2.S4.R05a (parameters $(L,\varkappa,\varrho;\delta,\vartheta,x)$ with $\delta\in(0,1]$, $\vartheta\ge0$, $x>1$). Fix: restrict the local datum to $0<\delta\le1$, $h\ge0$ (still covers (b): $\delta_1\in(0,1]$, $h_G\ge0$), cite P2.S4.R05a (2) with $(L_2,\varrho-1,\varrho;\delta,h,z)$ and note that its derived numbers are $U,M_0,G',N_1$; same in (b)(i); update Remark (3).
5. minor (conventions, L3). The conditions of $\mathrm{LP}'_L$ are numbered (LP1)-(LP3) here, (LP1)-(LP4) in the printed R01 (where (LP1) is the edge condition); the recollection of the Hida setting omits $p\ge5$; the notation ($W,O,w,R_e,H_e,\varrho,t_\ast$) differs from R01's printed notation ($\mathsf W,\mathsf O,\varpi,\mathcal R_e,\mathrm{HL}(e),\mathsf r,\mathsf t$) without a dictionary. Fix: renumber as in R01, add $p\ge5$, add a one-line dictionary (the notation used is that of the recollection in R40).
6. minor (L2). Smith normal form cited from Lang directly. Fix: cite Appendix A entry A.3.4.
7. minor (L6, conventions, (a)). (M), (DI), (T) cited as "statements of R40" globally. Fix: cite R40.L11 (with the product rule), R40.L7, R40.L10.
8. minor (L7). $\lambda_1,\lambda_2$ are defined "for a local datum" before the datum is quantified. Fix: move the definition after "let a local datum of type II satisfy $(\mathrm H_C)$".
9. minor (L8). The proof cites a step inside the proof of L5. Fix: apply L5 (iii) with $(C_{t0},C_{D1},C_r)=(1,C_{D1},1)$, as Lean does (`num C 1 CD1 1`).
10. minor (theorem title). "LP' for $r\ge2$" uses the fixed letter $r$. Fix: "for edges of type at least 2".
11. minor ((a)). $\varpi$ used for a count; in R01 $\varpi$ is the uniformiser $w$. Fix: rename.
12. minor ((b)). $\lceil t_{II}\rceil$ in the statement; Lean has $\lceil t_{II}\rceil_+$ (equal here since $t_{II}\ge0$, but the property is stated for arbitrary $K$). Fix: write $\lceil\cdot\rceil_+$.
13. minor ((b)). $L_2=2\sup\{\dots\}$ without the convention for an empty set (Lean `sSup ∅ = 0`; the set is bounded by $L_1(2)$). Fix: add "($L_2=0$ if there is no such prime)".
14. minor ((b) proof). In $t_C\le t_{II}$ the term $2r_Gn'\lfloor c_G\rfloor\le2r_Gn'c_G$ is not mentioned. Fix: mention it.
15. minor ((c)). Lean's property is "$\exists C$ ... and $\mathrm{LT}_{II}(C)$ at every point $(x,i)$ with $x\ge x_0$ for some $x_0$"; the text states "$\mathrm{LT}_{II}(C)$" without saying why these agree. Fix: one sentence (LT does not involve the point; $I(x)\neq\emptyset$ for $x$ in the unbounded window set).
16. minor (W2). The levels of $C_{II}$, $C'_{II}$ in the hierarchy are not stated. Fix: they are absolute constants (level 0).
17. minor (Remark (1)). "$\mathcal A(\mathcal D;C_{\rm La},\dots)$" clashes with `\ASK`. Fix: name it in words.
18. minor (Ledger, W7). Abbreviated Lean names (`restCloud_of_X`, `G.Joints.*`, ...). Fix: full names.
19. minor (W9, deps). The lemma ids L1-L8 were chosen by the writer, not numbered by the editors after a lemma list; the results used but missing from `deps` (P2.S4.R05a, P2.S5.R03a, P2.S4.R01a, P3.S4.R02, P3.S4.R03, P3.S4.R04a, P3.S4.R07, P3.S4.R07a, P0.S2.R03, P7.S7.R39/A.3.4) are reported in the evidence file but the order check has not been re-run. Fix: editors (not repairable in the chunk); listed again in the evidence file.

No statement was found to be wrong. Density: no textbook re-derivation to cut (the Smith-form argument in L2 (i) proves a non-standard consequence; L1's lattice argument is three lines); the proofs of L1-L6, L8 and (a)-(c) are at research-paper density; the only missing proof is L7.

## Repair

All findings except 1 and 19 were repaired in place (see "REVIEW RESPONSES" in the evidence file). The repaired file was rebuilt with the harness under the name `P7_S7_f`.
