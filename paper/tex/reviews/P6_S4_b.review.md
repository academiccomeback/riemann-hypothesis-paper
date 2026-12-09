# Referee report: P6_S4_b (unit P6.S4.R05, lemmas L1 to L7, ledger remark)

Referee of chunk P6_S4_b (chunk 2 of 2 of Part VI section 4). File reviewed: `paper/tex/sections/P6_S4_b.tex` as delivered by the
writer (findings below describe that draft; the repairs are recorded at the end and in the evidence file, section REVIEW RESPONSES).
Lean read with `rhq.py sig/src/file/sql` and `rhx.py find`. Labels: PR = proof body read, SR = statement read.

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| res:P6.S4.R05.L1 | `GlobalTheory.T.doublingEulerProductFarRight_of_rapidDecay_unramified` (concl. `Core.Rk.IP.EulerRight D`, unfolded: `Pair`, `HidaSetting`, `Unram`, `Cusp.A0`, `SphFun`, `LSD`, `dSfun`) | DEVIATION | printed "with $A'$ definite": no definiteness in `EulerRight` (`HidaSetting`: $1\le\rk A$, $1\le t$, $\rk B=\rk A+t$, `SigOK`, any signature); the unramified data (`Unram`: self-dual lattices, places above 2 off $S$ split, $\chi_B$ unramified off $S$, spherical theta functions) and the hypotheses `CuspRapidDecay`, `UnramifiedDoublingGL` not stated; $\mathcal Z,U_S,d^S$ deferred to the unwritten P4.S4.R04 although P6.S4.R04 (chunk a) defines exactly this identity ("Euler product hypothesis"); $L^S(s+\frac12,\mathrm{par}\times\chi_{B'})$ ambiguous (Lean twists by $\chi_B^{-1}$) |
| res:P6.S4.R05.L2 | `GlobalTheory.LiftPoleObj.simplePole_of_hecke` (concl. `SimplePole`; `Hyp`, `Concl`, `liftFam`, `twist`, `segFam`, `seg`, `LSTw`, `LS`, `eulerProd`, `Converges`, `zetaOff`, `above`, `IsZetaCont`, `HasSimplePole` unfolded) | EXACT | nits: $r,t\in\mathbb N$ in Lean ("integers" printed); $\mathrm{str}_w$ was defined with the global $t$, the lemma's $t$ is generic; `HeckeLPartialContinuation` (A.4.6) is a hypothesis of the root, cited in the proof only |
| res:P6.S4.R05.L3 | `GlobalTheory.T.thetaLift_nonvanishing_onString_of_definiteDown` (concl. `NonVan`; `SomeLift`, `downInt`, `thetaKO`, `IsThetaFunO`, `IsEigV`, `IsOpsV`, `hkF`, `rep`, `IsLab`, `Good`, `HasString`, `str`, `valV`, `LFun.val` unfolded) | DEVIATION | the root has the hypothesis `DownNe D` (criterion (DN)); the print drops it and derives it inside the proof (Step 1) from P6.S4.R04, L1, L2, A.5.8: a neighbouring statement; inherits the defects of "has a string" (F1), (G) (F2), (W) (F4) |
| res:P6.S4.R05.L4 | `GlobalTheory.DownLift.Params.paramsEx` (concl. `ParamsEx`); (iii) `T.downwardThetaLift_eigenform_is_eigenform` (`DownEig`, `partW`, `partFull`); (iv) `T.unramifiedThetaCorrespondence_all_goodPrimes` (`UnrCorr`) | DEVIATION | "Satake family" misdefined (F1); (i) says "every non-zero $\mathsf s$-eigenvector has a Satake family" where Lean says $\mathsf s$ has one; (ii)-(iv) otherwise EXACT ($\mathcal M_j[\mathsf c]$ = `partW` $\subseteq$ `Wall` checked: same level datum `datWp i triv`) |
| res:P6.S4.R05.L5 | `GlobalTheory.T.thetaLift_generation_at_realPlaces` (`GenInf`); further roots `GenFin`, `GoodMem`, `GoodNoChi`; `FinLike`, `NoChi`, `mirC`, `GoodVt`, `gaL` unfolded | EXACT | the preamble claims of the lemma (integrability, linearity, translation rule) are `T.integrableOn_downwardThetaLift_integrand` and `DownLift.GenFinite.downInt_transl` (both read, EXACT) but are not on the Lean line |
| res:P6.S4.R05.L6 | `GlobalTheory.DownLift.typeNZ_of_nonVan_gen` | DEVIATION | Lean hypotheses: `NonVan`, `GenInf`, `GenFin`, `GoodNoChi`, `GoodMem` at $(i,t)$ (with `Given`, `FullP` unused); the print replaces the last four by (G),(W) and discharges them by L5 inside the proof |
| res:P6.S4.R05.L7 | `GlobalTheory.LiftInjProof.hasString_of_lift` | DEVIATION | Lean hypotheses: `UnrCorr` on a set of places and on its complement, `ParamsEx`, `DownEig` (no `Given`, no `FullP`); the print assumes (G),(W) and discharges them by L4 |
| res:P6.S4.R05 (i)-(iii) | `GlobalTheory.T.liftInj_and_nonVan_typeNZ_of_given` (= `Core.Rk.LiftOnto.liftInj_nonVan_typeNZ_of_hypotheses_alt`; `LiftInj`, `NonVan`, `TypeNZ`, `GoodV` unfolded) | DEVIATION | (iii) and the shape of (i),(ii) EXACT; but "has a string" weaker than `HasString` (F1), (G) undefined (forward reference, F2), (W) weaker than `FullP` (F4); classical inputs list omits A.5.3 (part of `DoublingMethodLocalZetaIntegrals`) |
| res:P6.S4.R05, second form | `GlobalTheory.T.liftInj_and_properties_of_rallis_of_nonVan` | DEVIATION (justified) | hypothesis `RawLift.RallisConv D` omitted; verified dead (PR): used only for `rawLift_main`, whose component `UpInj` is passed to `DownLift.Sat.saturated`, which binds it (and `UnrCorr`, `ParamsEx`) to `_`; conclusions `TypeNZ`, `GoodMem`, `DownEig`, `UnrCorr`, `Saturated`, `LiftInj` match |
| res:P6.S4.R05, third root | `GlobalTheory.DownLift.AtReal.lift_splits_locally` | EXACT in substance | one sentence; it does not say that the doubling, Hecke and Siegel-Weil inputs there are fields (`dbl`, `udbl`, `hl`, `sw`) of `NRows.GeometricGaloisRepCompatibility`; "real-place data of the record" undefined |

Not unfolded (NOT CHECKED beyond names): the laws inside `Hk3.Core` (`IsModels` 21 fields, `IsChain`, `IsThP`, `IsFam`, `IsGrp`,
level axioms), `ParameterChoice'`, `GoodTypes`, `FWT.QGuard`; `satEig`, `bcParam`, `SatU`, `IsUnramInv`, `IsConjAt` (the Satake
dictionary at split and inert places); `RealAtO` beyond its shape; `ResidueKilled.DM`.

## Findings (draft as delivered)

**F1 (major; L3, L4, L6, L7, Theorem (i),(ii),(iv)): Satake family misdefined.** `LFun.IsSysParamOff` requires, for every place
$v\notin S$ and $w\mid v$, `IsSysParam`, which is the disjunction (split $\wedge$ card $=n$ $\wedge$ standard generators) $\vee$
(inert $\wedge$ $B=$ `bcParam n` $\alpha$ $\wedge$ spherical double cosets). A ramified $v\notin S$ makes it false. The print ("if $v$
splits ..., if $v$ is inert ...") leaves ramified places free, so "has a string" is weaker than `HasString` and (i),(ii),(iv), L3, L6
claim more than is proved; L3 Step 4's count $\abs{c_w}=(r+t)-t$ also needs the cardinality $n$ at inert places, which the print does
not state (Lean: `string_pole_hyp` uses `card_bcParam`). Fix: require every $v\notin S$ to split or be inert, and state $\abs{\Sigma_w}=n$
in both cases.

**F2 (major; Theorem and L3 to L7): (G) undefined.** (G) is "the conjunction of the standing conditions of $(R,F)$ in
P14.S4.O00b": a later unit (Part XIV), and one which does not contain them (its roots are `Fc.BundleCondition`, `RowSideFamily`,
`FamIn3`, `FamIn`; P14_S4_e names `RealDat` without unfolding). Lean: `LiftRows.Given` = {`core` (`lev`, `grp`, `fam`, `models`,
`chain`, `thP`), `params`, `irr`, `types`, `guard`, `gapR`}. Also the gap clause: Lean `gapR` is
$100r^4\le\lambda_n(\tau)-\lambda_{n+1}(\tau)$ for $n+1<r$ (ordered, first $r$ entries of `lamAt`), printed as "consecutive entries
differ by at least $100r^4$". Fix: list the seven components explicitly, refer to the paragraph "Real data" of P6.S4.R03 for the laws,
state the gap clause exactly, record "named, not unfolded" in the ledger.

**F3 (major; whole chunk): objects of the statement not defined; notation diverges from chunk a.** "family datum", "realisation",
"face" are not defined before this unit (P6_S4_a's ledger: "A defining unit for real data is missing in the paper"); chunk a calls the
same Lean object `RealDat` a *real datum* $\mathsf R$ for $(\mathsf P,\mathsf A)$ and lists its components; this chunk renames it
"realisation $R$ of $(D,A,\mathsf K)$", and $A$, $R$ clash with C.2 ($A$ the Galois group, $R$ the row lattice); $F$ clashes with
$F=\Ep$ of chunk a. The face (`Links.Face`: subgroups $P_0,P_1$ of $G$ with characters into $\LL^\times$, definite columns, spectral
periods, scale) is nowhere described. Fix: use chunk a's names ($\mathsf P,\mathsf A,\mathsf R$, real datum) with a pointer to its
paragraph, describe the face, keep the missing defining unit in the ledger.

**F4 (major; Theorem and L3 to L7): (W) weaker than `FullP`.** `IsWeilFull` = `datum` $\wedge$ `inert` $\wedge$ `real`. `SphInertAtO`
asks, at every finite place of odd residue characteristic not split in $E$ where both splitting characters are unramified (not only
at good places), for all self-dual lattices with frames, that elements supported at $v$ in the stabilisers fix every lattice vacuum
at $v$; `RealAtO` is a derivative formula for the action on polynomial Fock vectors. The print "spherical at the good inert places and
of standard form at the real places" assumes less than Lean. Fix: state (W1) to (W3) as read.

**F5 (major; L1): special case and missing data.** See the table. Since P6.S4.R04 (chunk a) assumes the Euler product hypothesis in
general form, the definite-only L1 does not supply the hypothesis of P6.S4.R04 used in L3 Step 1: a gap in the chain. Fix: state L1 as
"the Euler product hypothesis of P6.S4.R04 holds at every point", with the data of `Pair`/`Unram` and the two classical inputs.

**F6 (minor; L1 proof, ledger (a)).** "(PB) is the standard bound for Satake parameters" (W3 wording, no citation). Both cases of (PB)
are proved in the archive (`Core.Rk.BdSplit.paramBound_split` via `norm_le_of_isSatVecGL`, a 40-line bound from bounded matrix
coefficients; `T.sphericalParameterBound_nonsplit_places` via `InertZeta.unramDoublingInert`). Ledger (a) says "inert case of (LZ) and
(PB)" but lists `paramBound_split`. Fix: say both cases of (PB) and the inert case of (LZ) are used as stated; correct (a).

**F7 (minor; L3).** Statement deviates from its root (table). Step 1 cites P4.S3.R11d for $\tilde\eta$, but P6.S4.R04 requires $\tilde\eta$
as in P6.S4.R04.L2; Step 2 needs "definite with frame", not only "positive definite". Fix: make (DN) a hypothesis of L3; derive (DN)
in the proof of Theorem (i) (as `liftInj_nonVan_typeNZ_of_hypotheses_alt` does: `hEul`, `hPole`, `hNe`, `hNV`); correct the references.

**F8 (minor; L6, L7).** Statements deviate from their roots (table). Fix: state them with the Lean hypotheses (conclusions of L5,
resp. L4) and discharge in the proof of the theorem (as `liftInj_nonVan_typeNZ_of_hypotheses_alt` and `liftInj_of_typeNZ` do).

**F9 (minor; L4(i)).** Wording: the Satake family belongs to $\mathsf s$. Fix: "if $\mathcal H_{j,\mu}$ contains a non-zero
$\mathsf s$-eigenvector, then $\mathsf s$ has ...".

**F10 (minor; notation, W6/C.1).** $\nu$ (C.2: page exponent) for a Haar measure; $P$ both a polynomial of the Fock model and a level
place in the same paragraph group; $x$ (scale) for points of $\mathbb X_j$, for $k_P$-vectors and for vectors of $\mathcal H$ in Theorem
(iii); $b$ (fixed) for elements of $G_{V,\infty}$; $\varepsilon'$ (fixed letter $\varepsilon$) in L5(i); $k,k'$ for indices of Hecke
generators; $u$ (word) in the saturation proof; $v,w$ (places) for vectors in L5(i). Fix: rename.

**F11 (minor; preamble).** "($(\Vj j,\Wj j)$ has Lean index $j-1$)" in the running text (C.1.9, W7). Fix: move to evidence.

**F12 (minor; preamble).** The Fock theta functions $\phi_{j,\mu}(P)$ are components of the real datum (`RealDat.ptP`; chunk a's
$\mathrm{pt}_{j,\kappa}$), not the CM kernels of P6.S2.R03. Fix: cite chunk a's paragraph.

**F13 (minor; Theorem).** The list of classical inputs omits A.5.3 (Siegel Eisenstein series, part of the doubling hypothesis of
P6.S4.R04). The third-root sentence omits that the classical inputs are bundled there. Fix: add both.

**F14 (minor; L2).** "$r,t$ integers" (Lean $\mathbb N$); $\mathrm{str}_w$ formed with the lemma's $t$ not stated. Fix: wording.

**F15 (minor; L3 Step 3, preamble).** The positivity argument needs $\rho_j$ continuous (stated only "unitary"); "$\iota$ is linear"
should be "linear in its second argument" (Lean: `ioP i (tprod v)` is linear in $w$). The preamble says the chain datum provides $V_j$
positive definite; in Lean definiteness is the model law `models.vpos` (used in `real_ne`). Fix: wording.

**F16 (minor; density, L4(iii),(iv), L5(i),(iii),(iv)).** Thin: these proofs are assemblies of facts (c), (d) used as stated (ledger),
and L4(iv) cites P4.S5.R02 for the inert case although the evidence says the agreement with P4.S5.R02 was not checked (an inference
presented as a justification). No textbook re-derivation to cut (L2's convergence paragraph is four lines). Fix: say in L4(iv) that the
formula at both kinds of places is fact (c5) (`DownInert.unrCorr_inert`, `SplitCorr.unrCorr_at`), with P4.S5.R02 only as the classical
counterpart.

## Per unit

- **L1: major** (F5, F6). Evidence: `EulerRight D` quantifies over all `Pair`s (no definiteness), `Unram` data, cusp forms `Cusp.A0`,
  $\re s>\rk A+1$, integrability; proof `eulerRight_of_unramifiedDoubling` (PR): `eulerRight p2 D (SphFactor) hLZ hPB` with LZ split from
  `UnramifiedDoublingGL`, LZ inert and PB from the archive. Fix: restate as the Euler product hypothesis of P6.S4.R04.
- **L2: correct** (nit F14). Proof follows `LiftPole.simplePole_of_hecke`; every computation redone (string factor reindexing
  $l\mapsto t-1-l$; $\re(s-\frac{t-1}2)>1$ at $l=t-1$; $s_0+\frac{t-1}2-(t-1)=1$; residue $L^S(s_0,c,\kappa)\prod_{l<t-1}\zeta^S_E(t-l)Z_0(1)\ne0$).
- **L3: minor** as a statement (F7) but inherits F1, F2, F4. Proof follows `Core.Rk.NonVanAt.nonVan_of_downNe` (PR); Step 3 follows
  `Core.Rk.RealOcc.real_ne` (PR) with a direct positivity argument (checked; needs continuity, F15); Step 4 follows
  `Core.Rk.StringPole.string_pole_hyp` (PR; uses `card_bcParam`, F1).
- **L4: major** through F1; F9, F16. Proofs: `paramsEx` = `paramsV` + `paramsW` (PR); `DownEigen.downEig` (PR: inert via
  `vacFix_of_inert` + `sphCorr_of_inert`, split via `match_split` + `tri_solve'`, then `level_operators`).
- **L5: correct** (statement), proofs thin (F16): `genFin` (PR) followed step by step in (ii); (i), (iii), (iv) assemblies of facts.
- **L6: minor** (F8). Proof = `typeNZ_of_nonVan_gen` (PR), correct.
- **L7: minor** (F8). Proof = `hasString_of_lift` (PR), correct.
- **Theorem: major** (F1, F2, F3, F4; F13). (iii) proof = `liftInj_of_typeNZ` (PR), correct; (iv) = `DownLift.Sat.saturated` +
  `exists_adjoint_comp` (PR), the linear algebra redone ($Su=0\Rightarrow\norm{\theta_Gu}^2=\langle Su,u\rangle=0$; finite dimension);
  second form justified.
- **Ledger remark: minor** (F6). Entry points exist (checked by name); a few facts could be reconstructed cheaply ((b3)/(b4) are Schur
  orthogonality for the finite-dimensional unitary $\rho_j$ once its irreducibility is a model law; the split case of (PB) is the
  40-line `norm_le_of_isSatVecGL`) but are legitimately left as stated.

## Completeness, rules, build

- 1 unit (P6.S4.R05) present, labelled `res:P6.S4.R05`, origin F, `\Lean` line with the first root first; lemmas L1 to L7 labelled,
  each with origin mark and `\Lean` line; ledger remark present. Order: L1 to L7 precede the theorem; no later result used except the
  forward reference of F2.
- Rules: W3 (F6, F16), W6 (F3, F10), W7/C.1.9 (F11); W10 respected (British spelling, no footnotes, no em dashes).
- Build (`build_section.py ... --name P6_S4_b_ref`): OK, 10 pages, 0 undefined control sequences, 0 multiply defined labels,
  24 undefined references (other sections).

## Repairs made by the referee

All findings F1 to F16 repaired in `P6_S4_b.tex` (see REVIEW RESPONSES in the evidence file). Not repairable here: the laws inside (G)
and the Satake dictionary remain named, not unfolded, and the paper still lacks a defining unit for real data (ledger).
