# Statement audit C2P7_c (P7_S7_b, P7_S7_d, P7_S7_e, P7_S7_f)

Scope: the 50 results listed in the task. Method: each printed statement was compared with the first Lean root on its `\Lean` line (via `rhq.py sig/src/sql`). Structures and predicates were unfolded down to the definitions named below. Editors' closure and referee reports and the FC7 audits were treated as claims to check. Where they hold, the table says so; where they fail, the fault is listed.

Totals: 50 audited, 35 EXACT, 10 DEVIATION, 3 WRONG, 2 NOT CHECKED. 12 statements were corrected. 3 results need proof repair: `res:P7.S7.R38.L19`, `res:P7.S7.R40.L34` and `res:P7.S7.R33.L32`.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| **P7_S7_b** | | | | |
| res:P7.S7.R38.L9 | Formalism.GM.gamma_degree_bound | EXACT | none | none |
| res:P7.S7.R38.L21 | Formalism.InvariantFactorPaths.L4.highest_vector_projection_holds | EXACT | none | none |
| res:P7.S7.R38.L22 | Formalism.InvariantFactorPaths.L4.graded_bound_saturation_holds | WRONG | shifted thresholds were $\mathsf M_\gamma+e$; Lean (`shiftLastLetterThresholds`) has $\mathsf M_\gamma-e$ | `+e` → `-e` |
| res:P7.S7.R38.L10 | Formalism.InvariantFactorPaths.MC.gram_hypothesis_of_log_bound | EXACT | none | none |
| res:P7.S7.R38.L20 | Formalism.InvariantFactorPaths.PW.typeInt_of | DEVIATION | $\mathrm{Iso}_{\mathcal X}(\lambda)$ used but never defined | definition added (= Lean `PW.IsoW`) |
| res:P7.S7.R38.L19 | Formalism.InvariantFactorPaths.PW.Top.dischargeP | DEVIATION | Lean `HypP` also gives the restricted-index projectors (any excluded index $\rho$) and the mixed commutation (`Cs' ⊆ Cs`); the statement had only the full index set, while the proof already treated a "restricted-index case" | restricted-index clause and mixed commutation added; Ledger added |
| res:P7.S7.R38.L13 | Formalism.InvariantFactorPaths.MC.partner_condition_holds | EXACT | none | none |
| **P7_S7_d** | | | | |
| rem:P7S7R21-used-clauses | (remark; no `\Lean` line) | EXACT | none | none |
| res:P7.S7.R21.L19 | Formalism.GM.M.tieP | EXACT | none | none |
| res:P7.S7.R21.L20 | Formalism.GM.FockB.step_same | EXACT | none | none |
| res:P7.S7.R21.L21 | Formalism.MainNotions.G.SymmetricFormBlocks.gB_deg_le | EXACT | none | none |
| res:P7.S7.R21.L22 | Formalism.MainNotions.G.SymmetricFormBlocks.RestYbc | EXACT | (a) is the special case of `RestYbc`, which is stated for any domain $\cO$ and any $\iota\colon\Q_p\to\mathrm{Frac}(\cO)$ (a proved stronger form) | none |
| res:P7.S7.R21.L23 | Formalism.MainNotions.G.SymmetricFormBlocks.goodSub_of_dual | EXACT | none | none |
| res:P7.S7.R21.L24 | Formalism.MainNotions.G.GramWindowAlt.winLvl | EXACT | none | none |
| res:P7.S7.R21.L17 | Formalism.MainNotions.G.SymmetricFormBlocks.RestOpenE | EXACT | none | none |
| rem:P7S7R21-constants | (remark; no `\Lean` line) | EXACT | none | none |
| **P7_S7_e** | | | | |
| res:P7.S7.R40.L20 | Formalism.L2.G.Model.TS.fock_pairing_row_action | DEVIATION (cosmetic) | $c_0=\langle\mathrm{hw}_\nu,\mathrm{hw}_\nu\rangle$ was defined for all $(\mathsf h,\mathsf n)$, but $\mathrm{hw}_\nu$ needs $\mathsf n\le\mathsf h$ | "for $\mathsf n\le\mathsf h$, put $c_0:=\dots$" |
| res:P7.S7.R40.L22 | Formalism.InvariantFactorPaths.PW.weyl_integral_holds | EXACT | none | none |
| res:P7.S7.R40.L23 | Formalism.InvariantFactorPaths.INST.Top.sandwichDomain | EXACT | none | none |
| res:P7.S7.R40.L32 | Formalism.MainNotions.G.Joints.joint_types_corollary_sentences | EXACT | none | none |
| res:P7.S7.R40.D1 | Formalism.MainNotions.ColumnSystems.admitted | WRONG | $\mathrm{jointType}$ was defined as a span of products $\Psi_{\mathrm{pl}}\Psi_{\mathrm{tan}}$; Lean defines it as an intersection of isotypic components. $\Psi_{\mathrm{pl}},\Psi_{\mathrm{tan}},\mathrm{plTanCol},\mathrm{colRange}$, "used" and "costly", $h_c$ and $\mathrm{val}_S,\lambda_{1,S}$ were undefined; $E^{\mathcal L,S}$, $\mathrm{wt}_S$ and $\mathrm{Pol}$ were cited from places that do not define them | all of these defined as in Lean; citation extended to the paragraph before `res:P7.S7.R40.L32` |
| res:P7.S7.R40.D2 | Formalism.MainNotions.ColumnSystems.Loc | EXACT | none | none |
| res:P7.S7.R40.L33 | Formalism.MainNotions.ColumnSystems.Pf.extendedClosedForm | WRONG (via D1) | the statement rests on (Adm1)–(Adm20) of D1, which had the wrong jointType | fixed by the D1 edit; no text change in L33 |
| res:P7.S7.R40.L34 | Formalism.MainNotions.ColumnSystems.Pf.closed_extendedAllConclusions | DEVIATION | (c) assumed $\mathcal T(\mathrm{Rk})$; Lean does not assume it (it proves it as `restRk`) | hypothesis $\mathcal T(\mathrm{Rk})$ removed; Ledger added |
| res:P7.S7.R40.L35 | Formalism.MainNotions.ColumnSystems.Pf.numBranch_of | EXACT | none | none |
| res:P7.S7.R40.L36 | Formalism.MainNotions.ColumnSystems.Pf.lemma44_identity_of_raw_tail | DEVIATION | $\kappa_Z$, $a^+_j$ and (DigitsOK) undefined | defined: $\kappa_Z=\sum_x\mathsf k\floor{\log_p\mathrm{hhDegs}_x}$, $a^+_j=a_{\mathsf T}(\theta_{j+1})$, (DigitsOK) = compatibility of R21.L3(iii). The informal $\mathrm{ioBlock}$ embedding is NOT CHECKED |
| res:P7.S7.R40.L37 | Formalism.MainNotions.ColumnSystems.Pf.key3Ord | EXACT | none | none |
| res:P7.S7.R40.L38 | Formalism.MainNotions.ColumnSystems.Pf.restFacSys_of | NOT CHECKED | outer `TransportedAlt` structure confirmed; ColsAt, PreAt, TCoreAt and FacSysAt not unfolded | none |
| res:P7.S7.R40 | Formalism.L2.G.local_model_results | EXACT | none | none |
| res:P7.S7.R40.R2 | (Ledger remark; no `\Lean` line) | DEVIATION | the open list omitted $\mathrm{Rk}$, which L34(c) uses and the text does not prove | item (4) added |
| **P7_S7_f** | | | | |
| res:P7.S7.R33.L9 | Formalism.MainNotions.TestSideCounting.tr_tens_lift | EXACT | Lean gives onto (`tr_tens_lift`) and containment (`NablaLTwMem`); the factor is $\prod\det(M_s)^{\lambda^{(s)}(\mathsf k-1)}$ | none |
| res:P7.S7.R33.L10 | Formalism.MainNotions.Pf14.theta_exists | EXACT | Lean takes any parity vector (stronger); $F^g$ = `liftSubst`; (iii), (iv) = `IsFlatIdent` | none |
| res:P7.S7.R33.L12 | Formalism.MainNotions.G.Frames | EXACT | (V1)–(V6) = `Frames.Valid`; adapted = `FramesOK`; (X1)/(X2) = `XX'`; (d) = `Gen`/`IsLabel`/`phSeg`; constants = `symbolSpaces`, `E0`, `mStar`, `alpha`, `cPrime`; localiser = `SPR`; (g) = `Realisable` | none |
| res:P7.S7.R33.L13 | Formalism.MainNotions.Pf14.frames_of | EXACT | (H2) = `OrbitHyp`; $U,M_0,G',N_1$ = `goodU`, `orbitSmallMultiplicity`, `goodG'`, `orbitWindowCount`; the paper adds the harmless extra hypotheses $0<\delta\le1$, $h\ge0$, $z>1$ | none |
| res:P7.S7.R33.L23 | Formalism.MainNotions.SelectionLemmas.AdmB | EXACT | (i) names the 13 conjuncts of `AdmB` (checked one by one); (ii)(a) = `RestDeg` (needs only $C_{\rm La}\ge0$); (ii)(b) = `RestRank 1088 1`; hypotheses = `Dat.Hyp` | none |
| res:P7.S7.R33.L24 | Formalism.MainNotions.G.plane_count_theorem_with_constants | EXACT | the values 1088, 1088, 1, 10 come from `secondPartClosed` / `second_estimate_of_rank_bound` | none |
| res:P7.S7.R33.L14 | Formalism.MainNotions.Pf14.symbol_space_at | EXACT | $C_g=3041+\abs{C_k}$; `GainBoundAt` | none |
| res:P7.S7.R33.L25 | Formalism.MainNotions.Pf14.spdeg | NOT CHECKED | (i) EXACT (`spdeg`, $C\ge30$; `eSP_off`). (ii)–(iii): the paper's $\mathfrak{Sy}$ is defined by a realisability property, while Lean's `SyS` is built from `bc_KP`, `bc_IT` and `bc_agen`; the correspondence was not unfolded | none |
| res:P7.S7.R33.L15 | Formalism.MainNotions.Pf14.sources_realisable_holds | EXACT | $C_1=30$; `SymbolRealisableAt`; the `aux₃` hypothesis is discarded in the proof; `dT` = $\mathsf d$ | none |
| res:P7.S7.R33.L19 | Formalism.MainNotions.Pf14.count_of_exact | EXACT | $N_\sharp$ = `remainingWeightVectorCount`; (ii) = `Re_le_scale_HL` + `ordMax_rest` ($\omega$); the hypothesis `FewBadOrbits` is Weyl's dimension formula | none |
| res:P7.S7.R33.L26 | Formalism.MainNotions.TestSideWords.tensor_operators_holds | DEVIATION | $\mathsf E^{(s)}_{a,b}$ used before it is defined (first defined in L20) | definition inserted |
| res:P7.S7.R33.L27 | Formalism.MainNotions.TestSideCounting.restTSOp_of_ten | EXACT | `TSOpAt`, `TSProp`, `RestTSX` (Fock-scalar identity), `kap1`, `OpCl`; $C_1=1$; `admitted` discarded | none |
| res:P7.S7.R33.L28 | Formalism.MainNotions.TestSideCounting.ontoAll | DEVIATION | (i) was stated for an arbitrary dominant $\lambda_1$; Lean (`OntoAll`) has $\lambda_1=\lambda_{\mathsf d}$ (flat) | (i) restricted to $\lambda_1=\lambda_{\mathsf d}$ |
| res:P7.S7.R33.L29 | Formalism.MainNotions.TestSideCounting.restCloudB_of_two | EXACT | threshold $\max(1,2)=2$ (`restOpF_of_ten`, `restSize`) | none |
| res:P7.S7.R33.L20 | Formalism.MainNotions.TestSideCounting.restCloudB_of_op | EXACT | (R1)–(R5) = `CloudBAt`; loss = $\omega$; $C_\Lambda\ge1$ consistent with $C_1=2$ | none |
| res:P7.S7.R33.L30 | Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last | DEVIATION (partial check) | (i) realisability threshold "$C\ge C_{\rm sz}$, $C\ge C'_{\rm La}$, $C\ge C_D+1$"; Lean (`Conclusion6`/`OneSidedLemma4` need `HypII`, supplied by `hypII_at` for $C\ge1+2\abs{C'_{\rm La}}+2\abs{C_D}+\abs{C_{\rm sz}}$). The rest is NOT CHECKED (prose with undefined objects) | threshold → $C\ge1+2C'_{\rm La}+2C_D+C_{\rm sz}$ |
| res:P7.S7.R33.L31 | Formalism.MainNotions.TestSideCounting.restXi_of_NS | EXACT | `XiAt`/`XiStep`; bound $t_F$ = `t0` + $\abs{\mathsf T}c''$; `ValLe` = "in $O$ and divides" | none |
| res:P7.S7.R33.L32 | Formalism.MainNotions.TestSideCounting.restFlat_of | DEVIATION | $C_F$ used $\max(C_{\rm sz},C'_{\rm La},C_D+1)$; Lean's threshold contains `hypII_at`'s $1+2\abs{C'_{\rm La}}+2\abs{C_D}+\abs{C_{\rm sz}}$ | $C_F$ corrected; Ledger added |
| res:P7.S7.R33.L21 | Formalism.MainNotions.TestSideCounting.restFlat_of_Xi | EXACT | `FlatAt` ($c_\star=c^\ast+\omega$ = `cPrime`); bounds = `t0` and `CD` | none |
| rem:P7.S7.R33.formal | (remark; no `\Lean` line) | EXACT (items (1), (3), (4) checked; (2) NOT CHECKED) | (1) `loc_proved : Loc` = ∀ D, `SecondTheoremReduced` D; 37 conjuncts of `admitted`; the two extra hypotheses are discarded by `criterion_restricted_of_closed`. (3) arbitrary real $\delta,h,z$; natural subtraction in (H8). (4) `SecondTheoremAtFamily` / `OrbitValuationBound` | none |

## Details (DEVIATION and WRONG)

### res:P7.S7.R38.L22: WRONG
`Formalism.InvariantFactorPaths.L4.shiftLastLetterThresholds` sets the new threshold to `if K + 1 ≤ J k then M k + ((-(e : ℤ)) : WithTop ℤ) else M k`, that is $\mathsf M_\gamma-e$. The printed $\mathsf M_\gamma+e$ gives a different family $\mathsf C^{(-e)}$, so the hypothesis was not the one Lean uses. The proof refers to $\mathsf C^{(-e)}$ only by name and is unaffected.

### res:P7.S7.R38.L20: DEVIATION
The conclusion used $\mathrm{Iso}_{\mathcal X}(\lambda)$, but the statement never defined it. Lean's `PW.IsoW` is `G.gS {v | IsHW la v ∧ v ∈ W}`: the smallest stable subspace containing the highest-weight vectors of weight $\lambda$ in $\mathcal X$. The added sentence defines exactly this.

### res:P7.S7.R38.L19: DEVIATION (Ledger; proof repair)
`Top.dischargeP : DischargeP` gives `HypP p LL ρ e1` for every `ρ : Fin r` once `kapC ≤ e1`. `Formalism.GM.M.HypP` has two parts:
- For `Cs = univ ∨ Cs = univ.erase ρ` and every `CsSaturated Cs T`, there is a type projector with Fock self-adjointness and the $p^{e_1}$ integrality.
- Commutation `P ∘ P' = P' ∘ P` holds for `j ≤ j'` and `Cs' ⊆ Cs`.

The statement had only `Cs = univ`. The restricted version (any $\rho$; $T$ saturated off $\rho$) and the mixed commutation (`pr'` restricted whenever `pr` is) were added. In the proof, the first part covers (i), (ii) and the commutation only for the full index set, because it relies on L17 for the full $\mathfrak{gl}_{\mathsf r}$. The second part covers (iii) restricted only for $\rho=\mathsf r-1$. A Ledger remark (`rem:P7.S7.R38.L19.ledger`) records what is open.

### res:P7.S7.R40.L20: DEVIATION (cosmetic)
$\mathrm{hw}_\nu=\prod_{s\le\mathsf n}\Delta_s^{\dots}$ uses the leading minors $\Delta_s$ up to size $\mathsf n$, which exist only for $\mathsf n\le\mathsf h$. The scope of $c_0$ is now "for $\mathsf n\le\mathsf h$", which matches the parts (b), (c) and (f) where $c_0$ is used.

### res:P7.S7.R40.D1: WRONG
`Formalism.MainNotions.CovariantDegrees.jointType F LL nu ka` is `⨅ i : Fin (N+1), isoSub (glOpsE F LL {j | j < i} Fin.castAdd) (nu i) ⊓ isoSub (glOpsE F LL {j | j < i} Fin.natAdd) (ka i)`. It is an intersection of isotypic components. The printed span of products $\Psi_{\mathrm{pl}}\Psi_{\mathrm{tan}}$ is a different space, and (Adm…) stated with it is a different condition.

Undefined objects were filled in from Lean:
- `G.PsiPl`/`G.PsiTan`: `rename plVar`/`tanVar` of `G.Psi`.
- `G.plTanCol`: product of the renamed `Kcol` of `plPart`/`tanPart`.
- `G.colRange`: `Icc (-T) T` with $T=\sum_i\sum_m\abs{\mu^{(i)}_m}$; `G.Psi` takes its product over `colRange`.
- `G.colH`: $\#\{m:c\le\mu_m\}$.
- `G.IsUsed` and `G.IsCostly`.
- `G.valS`/`G.lam1S` via `G.twistSub` and `G.twistMat` (= $\mathbf g\operatorname{diag}(T^k\text{ at }j)\mathbf g^{-1}$): the inf at `lastIdx`, the sup at `0`.
- `glOpsE`: for a covector letter the operator is $-X_{l,b}\partial_{l,a}$.

$E^{\mathcal L,S}$, $\mathrm{wt}_S$ and $\mathrm{Pol}$ are defined in the paragraph before `res:P7.S7.R40.L32`, not in R21.L4(ii)/L5, so that paragraph was added to the citation.

### res:P7.S7.R40.L33: WRONG (via D1)
`Pf.extendedClosedForm` is the closed form of `ExtendedAllConclusions` under `admitted`. The statement was wrong only through D1's jointType clause. The D1 correction repairs it; L33's text is unchanged.

### res:P7.S7.R40.L34: DEVIATION (Ledger; proof repair)
`closed_extendedAllConclusions (h3 : adm3 D) (hU : RestUp) (hL : RestLow) (hL1 : PartnersToFactors) (hLift : RestLift)` has no Rk hypothesis. Its proof uses `restExt_of restRk …`, so Rk is proved internally (`restRk`, via `rkAt_all`/`thr_std`). The printed (c) assumed $\mathcal T(\mathrm{Rk})$, which makes it weaker than Lean. The hypothesis was removed. The proof of (c) uses Rk, which is not proved on the page, so a Ledger (`rem:P7.S7.R40.L34.ledger`) was added.

### res:P7.S7.R40.R2: DEVIATION
The open list now includes Rk as item (4).

### res:P7.S7.R40.L36: DEVIATION
$\kappa_Z$, $a^+_j$ and (DigitsOK) were used without definition. They were defined as in the formalization:
- $\kappa_Z=\sum_{x\in\Top_{\mathrm{loc}}\times\{\pm\}}\mathsf k\floor{\log_p\mathrm{hhDegs}_x}$ (Nat.log, so $\log_p0=0$);
- $a^+_j=a_{\mathsf T}(\theta_{j+1})$;
- (DigitsOK) is the compatibility condition `Compat` of R21.L3(iii).

The block embedding $\mathrm{ioBlock}$ is still described informally and was NOT CHECKED.

### res:P7.S7.R33.L26: DEVIATION
The operators $\mathsf E^{(s)}_{a,b}$ were used in L26 (and L27) before their definition in L20. The definition $\mathsf E^{(s)}_{a,b}=X_{s,a}\partial/\partial X_{s,b}$ was inserted; it agrees with `TestSideCounting.opWord` (`X (y.1, y.2.1) * pderiv (y.1, y.2.2)`, applied by `foldr`).

The rest matches `TenOp`:
- char 0 and $m\ge1$;
- $\nu$ antitone, with $\nu_t(0)\le c$ on $\mathsf T$ and $\nu_t=0$ off $\mathsf T$;
- $\beta,s$ in `tensorLat` of `dualWeyl`;
- each $t$ occurs at most $c$ times in a word;
- `Th0` with any parity vector (stronger than the paper's parity).

### res:P7.S7.R33.L28: DEVIATION
`OntoAll` assumes `lam = flW d + rest` with `rest` dominant, so the first summand is the flat weight $\lambda_{\mathsf d}$. The printed (i) allowed any dominant $\lambda_1$. The general case is true: it follows from `cartanOnto_proved` (R40.L12) by the printed argument. Still, (i) was restricted to $\lambda_1=\lambda_{\mathsf d}$, the only case used (in `restPairTop_of`, through L29). The proof is unchanged and still valid.

(ii) matches `sizeStep C (hC : 2 ≤ C) : SizeStep C 4`.

### res:P7.S7.R33.L30: DEVIATION (partial check)
`SourceCleaning.Conclusion6` and `TestSideCounting.OneSidedLemma4` make realisability conditional on `HypII CLa CD Csz …`, a list of numerical conditions on the datum. In the chain, `restFlat_of` obtains `HypII` from `Pf14.hypII_at`. That lemma needs $C\ge1+2\abs{C'_{\rm La}}+2\abs{C_D}+\abs{C_{\rm sz}}$, with constants $(C_6,C_6+1,C_6)$ from `one_sided_lemma4_of_admitted_theorem_II`. The printed thresholds $C\ge C_{\rm sz},C'_{\rm La},C_D+1$ are not what Lean proves, so they were replaced by $C\ge1+2C'_{\rm La}+2C_D+C_{\rm sz}$; the constants are positive.

The remainder of L30 is NOT CHECKED. That includes:
- the Gram package of (i), the signed-chain data, $\mathcal X$ and $\mathcal Y(24,60)$;
- all of (ii).

It is written in prose with objects defined neither here nor in P7_S7_e: signed-chain hypotheses, $\varphi_{\rm ch}$, $\mathsf d_{\rm ch}$, $E(2)$, $n_0$, $D_m$, $D_l$, $c_{\rm ch}$, bottom valuation. It cannot be compared with `restMEM_of_last`, which is itself conditional on `NoOpStep`, `RestPl` and an arithmetic step, or with `PlaneGram.stmt`, clause by clause. Its proof is already listed as open in `rem:P7.S7.R33.ledger`.

### res:P7.S7.R33.L32: DEVIATION (Ledger; proof repair)
`restFlat_of` needs $C\ge\max(C_2,1,C_4,C_{Df})$, where:
- $C_2$ comes from `RestXi`, i.e. L31's $C_\Xi$;
- $C_4=1+2\abs{C_6}+2\abs{C_6+1}+\abs{C_6}$ comes from `hypII_at`.

$C_F$ is now $\max(C_\Xi,1+2C'_{\rm La}+2C_D+C_{\rm sz},C_{DF},1)$. Step 2 of the proof still cites "$C\ge\max(C_{\rm sz},C'_{\rm La},C_D+1)$", so a Ledger (`rem:P7.S7.R33.L32.ledger`) records that it must cite the corrected L30(i) threshold. That threshold holds because $C\ge C_F$.

## NOT CHECKED
- res:P7.S7.R40.L38: inner interfaces (ColsAt, PreAt, TCoreAt, FacSysAt) not unfolded.
- res:P7.S7.R33.L25 (ii)–(iii): the paper's semantic $\mathfrak{Sy}$ against Lean's structural `symbolGeneratorData.SyS`/`Sy` (`bc_agen`, `bc_KP`, `bc_IT`).
- Partial:
  - R33.L30 beyond the (i) threshold;
  - R40.L36 $\mathrm{ioBlock}$;
  - rem:P7.S7.R33.formal item (2);
  - the explicit relation between L30(i)'s constants and `RestReal`'s threshold (here $C_1=1$, from `restReal`).

## Other observations (not statement faults; nothing changed)
- P7_S7_f, line after L20: "The proof of L20 is not reconstructed in this paper". The closure report and the ledger say L20 is proved from L26 via L27–L29 (L29 states exactly this). The note should be reconciled.
- The FC7_02 corrections to R33.L9, L10, L12, L13, L19, L20 and L21 were confirmed against Lean. The Pass-2 referee verdicts for R38.L22 ("EXACT") and R38.L20 ("EXACT (repaired)") were wrong: the threshold sign and the undefined $\mathrm{Iso}_{\mathcal X}$ remained.

## Builds
- `P7_S7_b_audit`: OK, 37 pages, 0 undefined control sequences, 13 expected external undefined references, 0 multiply defined labels.
- `P7_S7_e_audit`: OK, 50 pages, 0 undefined control sequences, 44 expected external undefined references (one more than before: the new `\cref{res:P7.S7.R21.L3}`, defined in P7_S7_d), 0 multiply defined labels.
- `P7_S7_f_audit`: OK, 45 pages, 0 undefined control sequences, 103 expected external undefined references, 0 multiply defined labels.
- P7_S7_d: one edit was made and reverted, so its text is unchanged; no rebuild was needed.
