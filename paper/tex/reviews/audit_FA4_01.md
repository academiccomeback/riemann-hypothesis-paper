# Statement audit FA4_01

Scope: P4_S1 (R01-R06 with R06.L1-L4), P4_S2 (R01, R02, R06), P4_S3_a (R01, R01a-c, R10.L1-L3, R10, R11, R11a-d), P4_S3_b (R13.L1, R13, R13a), P4_S5 (R01-R04), P4_S6_a (R01, R04.L1-L7, R04), P4_S6_b (R06.L1-L3, R06, R07, R08, R09).

Totals: 49 results audited. 32 EXACT, 11 DEVIATION, 0 WRONG, 6 NOT CHECKED. 11 statements corrected. One printed proof needs repair (P4.S3.R10.L3); a "Ledger" remark was added after it.

Changed files, each rebuilt with `build_section.py ... --name <key>_audit`, all with 0 undefined control sequences and 0 multiply defined labels:
P4_S1.tex, P4_S3_a.tex, P4_S3_b.tex, P4_S5.tex. No changes to P4_S2, P4_S6_a or P4_S6_b.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P4.S1.R01 | GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.Base | DEVIATION | the closing remark said that $v_1\notin P$ enters in P4.S6.R01; Lean asks for $v_1\notin T_X$ (Chars.IsGood.good) | "$v_1\notin P$" changed to "$v_1\notin T_X$" |
| P4.S1.R02 | GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.Spc | EXACT | - | - |
| P4.S1.R03 | PositivityTheory.ThKW.S.weilEx | DEVIATION | (i) the good-model condition (iii) said "cofinally" where Lean has `∀ᶠ v in cofinite`; (ii) the Weil commutation rule was stated as an identity on all functions, while Lean states it only on the Schwartz–Bruhat class | (i) "for all but finitely many $v\nmid\infty$"; (ii) the identity is now stated for $\Phi\in\mathscr S(\A_F^{\mathsf n\mathsf d})$ |
| P4.S1.R04 | GlobalTheory.ThK.ThetaBasic | EXACT | - | - |
| P4.S1.R05 | GlobalTheory.ThK.WeilConv | EXACT | - | - |
| P4.S1.R06.L1 | PositivityTheory.ThKCT.soStab_of | DEVIATION | the $S_o$ definition just before it (also used by L2 and R06) said "$\varphi_v=\varphi_v^0$ cofinally"; Lean Model.So has `∀ᶠ v in cofinite` | "for all but finitely many $v$" |
| P4.S1.R06.L2 | PositivityTheory.ThKEst.soFin_of | DEVIATION | (a) said "$\chi_{i,v}=\varphi_v^0$ cofinally"; Lean SoFin has `∀ᶠ v in cofinite` | "for all but finitely many $v$" |
| P4.S1.R06.L3 | PositivityTheory.ThKEst.sqSo | EXACT | - | - |
| P4.S1.R06.L4 | PositivityTheory.ThKEst.soSemiU_of | EXACT | - | - |
| P4.S1.R06 | PositivityTheory.ThKEst.soDecay | EXACT | - | - |
| P4.S2.R01 | GlobalTheory.ThK.Dbl.G2 | EXACT | - | - |
| P4.S2.R02 | GlobalTheory.T.eisenstein_half_holds | EXACT | - | - |
| P4.S2.R06 | PositivityTheory.RgEis.Sp.Hd.siegelEisensteinContinuation | EXACT | - | - |
| P4.S3.R01 | GlobalTheory.ThK.Dbl.IsDbl | DEVIATION | (a)(ii) made $\omega$ realise the action $w\mapsto wx^{-1}$; Lean uses actB, $w\mapsto wx^{\mathsf T}$, on the test class | rule changed to $\omega(x)\rho_\psi(w)\Phi=\rho_\psi(wx^{\mathsf T})\omega(x)\Phi$ for $\Phi\in\mathcal S(\A_F^\kappa)$ |
| P4.S3.R01a | GlobalTheory.QuadricCount.gauss_normSq | EXACT | - | - |
| P4.S3.R01b | GlobalTheory.CompanionTheory.SW.QuadricCount.quadric_count_even | EXACT | - | - |
| P4.S3.R01c | GlobalTheory.CompanionTheory.SW.LGPrim.density_primitive | EXACT | - | - |
| P4.S3.R10.L1 | GlobalTheory.ThK.Dbl.SiegelWeilStd | EXACT | - | - |
| P4.S3.R10.L2 | GlobalTheory.ThK.Dbl.FrameConj | EXACT | - | - |
| P4.S3.R10.L3 | GlobalTheory.ThK.Dbl.Box.theta_inj | DEVIATION | (b) left out the hypothesis that the Darboux map dd doubles the chart of $\mathcal M$ (IsDblCoord / IsDblCoordX in BoxSec, BoxSecX) | hypothesis added to (b); "Ledger" remark added after the proof (the proof of (a) uses the old covariance rule) |
| P4.S3.R10 | GlobalTheory.ThK.Dbl.SWAniso | DEVIATION | (b) has the same missing doubled-chart hypothesis (SWAniso, SWAnisoX, SWFull, SWFullX all assume it) | hypothesis added to (b), with a reference to R10.L3(b) |
| P4.S3.R11 | UpperTheory.Lit.Sw47.weilUnitary | EXACT | - | - |
| P4.S3.R11a | Formalism.BasicNotions.sigYD | DEVIATION | $\sigma_Y(j)$ was defined for every $j\ge0$ using $\lfloor(m-j)/2\rfloor$; Lean uses truncated ℕ subtraction, which disagrees with the paper for $j>m$ | domain changed to "$0\le j\le m$" |
| P4.S3.R11b | Formalism.BasicNotions.factHCMono | NOT CHECKED | centred-pair clause and $\lambda_j$ formula not unfolded | - |
| P4.S3.R11c | Formalism.IndefR.Lift.attChr | EXACT | - | - |
| P4.S3.R11d | GlobalTheory.nonempty_hFrame | NOT CHECKED | determinant-pack consequence and the twists in (b) not unfolded | - |
| P4.S3.R13.L1 | GlobalTheory.Published.SiegelWeilUnitarySchrodinger | EXACT | - | - |
| P4.S3.R13 | GlobalTheory.Published.SiegelWeilUnitaryConvergent | EXACT | - | - |
| P4.S3.R13a | GlobalTheory.Published.DoublingMethodLocalZetaIntegrals | DEVIATION | (b)(i) quantified over "every rapidly decreasing $\varphi_0$"; Lean Unfold0 asks for IsRapid: continuous, left $\U(Y)(F)$-invariant and $\lVert\varphi\rVert\,\mathrm{qht}^N$ bounded. The class of cusp forms $F_1,F_2$ in (a) was not unfolded | (b)(i) now asks $\varphi_0$ to be continuous, left $\U(Y)(F)$-invariant, with $\sup\lvert\varphi_0\rvert\,\mathrm{qht}^N<\infty$ for every $N$ |
| P4.S5.R01 | GlobalTheory.Hk3.howeUnram_holds | EXACT | - | - |
| P4.S5.R02 | GlobalTheory.ChainOnto.TransferOn | EXACT | - | - |
| P4.S5.R03 | PositivityTheory.ThK.FinInert | DEVIATION | the standing setting adds the hypothesis $v_1\in P$, which Lean does not have | standing setting: "$v_1\in P$" replaced by "a finite place $v_1$ with embedding $\tau_1\colon E\to F_{v_1}$" |
| P4.S5.R04 | PositivityTheory.BernsteinRamification.Close.finSplit | DEVIATION | same extra hypothesis $v_1\in P$ (FinSplit does not have it) | same edit as R03 (one edit in the shared setting) |
| P4.S6.R01 | GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.Geo | EXACT | - | - |
| P4.S6.R04.L1 | PositivityTheory.RL.even_im_hermitian_sub | EXACT | - | - |
| P4.S6.R04.L2 | PositivityTheory.RL.derEx | EXACT | - | - |
| P4.S6.R04.L3 | PositivityTheory.ThKR.localLift_holds | NOT CHECKED | explicit $z_X$ formula in (a) not unfolded | - |
| P4.S6.R04.L4 | PositivityTheory.KReal.pair_pos | EXACT | - | - |
| P4.S6.R04.L5 | PositivityTheory.KReal.polChi_small | NOT CHECKED | inner definitions (degW, shiftNu, polChi) not unfolded | - |
| P4.S6.R04.L6 | PositivityTheory.KReal.la_eq | NOT CHECKED | combV' not unfolded | - |
| P4.S6.R04.L7 | PositivityTheory.KRealA.onePlace | NOT CHECKED | inner definitions (GKMod, IrrGK) not unfolded | - |
| P4.S6.R04 | GlobalTheory.ThK.KReal | EXACT | - | - |
| P4.S6.R06.L1 | GlobalTheory.CompanionTheory.SmGL.Bernstein.prod₂_detRep_isIrreducible | EXACT | - | - |
| P4.S6.R06.L2 | GlobalTheory.CompanionTheory.SplitNarrow.ramMaps_of | EXACT | - | - |
| P4.S6.R06.L3 | PositivityTheory.ThK.SplitDict.split_place_dictionary | EXACT | see note 1 | - |
| P4.S6.R06 | PositivityTheory.BernsteinRamification.Close.finRam | EXACT | see note 2 | - |
| P4.S6.R07 | PositivityTheory.ThK.kFin_of | EXACT | see note 3 | - |
| P4.S6.R08 | PositivityTheory.BernsteinRamification.Close.kCoinv | EXACT | see note 4 | - |
| P4.S6.R09 | PositivityTheory.Sph.theta_kills_cusp_forms_spherical | EXACT | see note 5 | - |

## Details: deviations, with the Lean evidence

### P4.S1.R01 (Base data): $v_1\notin P$ in the closing remark
The remark under (c) said that "$v_1\notin P$ and full splitting of $v_1$" enter in P4.S6.R01. Lean has no condition $v_1\notin P$ anywhere. `Base` (WeilTensorModels.lean:140-157) has separate fields `P`, `τ`, `v₁`, `τ₁`. `Base.IsGood` (:350-357) has the fields cm, galois, unram, std, inert and psiP. The condition on $v_1$ comes from `Chars.IsGood.good : X.Good B.v₁` (:386), where `Chars.Good X v := v ∉ X.T ∧ SplitsFully E v` (:372-373). P4.S6.R01 uses the same notation, $v_1\notin T_X$ with complete splitting. Fault types: neighbouring letter / statement, (c) and (d). Fix: $v_1\notin T_X$.

### P4.S1.R03 (Weil representation): two faults in the definitions the statement uses
1. Good model, condition (iii): the paper had "$\varphi_v^0=\mathbf 1_{\cO_{F_v}^{\mathsf n\mathsf d}}$ cofinally". Lean `Model.IsGood.std : ∀ᶠ v in cofinite, M.vac v = Set.indicator {x | ∀ i, x i ∈ v.adicCompletionIntegers F} 1` (:239). "Cofinally" means "for a cofinal set of $v$", that is infinitely often. The Lean condition is "for all but finitely many $v$". This is fault (a), a totality or filter convention misread. Fix: "for all but finitely many $v\nmid\infty$".
2. Unitary Weil representation, condition (1): the paper had the operator identity $\Weil(g,h)\rho_\psi(z)=\rho_\psi(gzh^{\mathsf T})\Weil(g,h)$ on $\End_\C(\C^{\A_F^{\mathsf n\mathsf d}})$. `Model.IsWeil` unfolds to `IsUWeilPair`, which unfolds to `IsUWeilB`, then `IsUSplitting` and `IsSplitting`. There `IsSplitting.impl : ∀ g w, ∀ φ ∈ C.sp κ, om g (d.rho ψ w φ) = d.rho ψ (act g w) (om g φ)` (HilbertNinetyQuotientHomEqIff.lean:131) holds only on the test class. Fix: the identity is now stated for $\Phi\in\mathscr S(\A_F^{\mathsf n\mathsf d})$. The actions themselves agree with Lean: actB $h$ is $x\mapsto xh^{\mathsf T}$, and on the transposed chart $g$ acts by $x\mapsto gx$.

### P4.S1.R06.L1 (and the $S_o$ used by R06.L2 and R06): "cofinally"
The paragraph "Full-rank test functions at $v_1$", just before R06.L1, defined $S_o$ with "$\varphi_v=\varphi_v^0$ cofinally". Lean `Model.So` (WeilTensorModels.lean:278-280) is the span of `pure f φ` with `(∀ v, φ v ∈ SB _) ∧ (∀ᶠ v in cofinite, φ v = M.vac v) ∧ φ v₁ ∈ M.SoLoc ψ t`. Fault (a). Fix: "for all but finitely many $v$". The fault is counted once, here.

### P4.S1.R06.L2: "cofinally"
(a) had "$\chi_{i,v}=\varphi_v^0$ cofinally". The last clause of Lean `SoFin` (SquareIntegrableWeilRange.lean:167-169) has `∀ᶠ v in cofinite, χ i v = M.vac v`. Fault (a). Fix: "for all but finitely many $v$".

### P4.S3.R01 (Siegel–Weil datum): wrong covariance rule
(a)(ii) said that $\omega$ realises the right action $w\mapsto wx^{-1}$ through $\omega(x)\rho_\psi(w)\Phi=\rho_\psi(wx^{-1})\omega(x)\Phi$. In Lean, `IsDbl.weil : IsUWeilSplit … dd χ (diagCols (Fin n)) om` (Hypotheses2.lean:68) contains `IsUSplitting C ψ d (actB c) om` (HilbertNinetyQuotientHomEqIff.lean:423), and `actB h x = x * hᵀ` (:332-333). So the rule is $\omega(x)\rho_\psi(w)\Phi=\rho_\psi(wx^{\mathsf T})\omega(x)\Phi$, and only for $\Phi$ in the test class (`IsSplitting.impl`). For $x\in\U(Y\oplus-Y)$ we have $x^{\mathsf T}=J\bar x^{-1}J^{-1}$, which is not $x^{-1}$ in general. Fault (b), following the sketch rather than Lean. Fix: the action is $w\mapsto wx^{\mathsf T}$ and the rule $\rho_\psi(wx^{\mathsf T})$ holds on $\mathcal S(\A_F^\kappa)$. The proof of R10.L3(a) depends on this rule (see the next item).

### P4.S3.R10.L3: missing doubled-chart hypothesis in (b), and the proof of (a)
(b) only asked for a good model $\mathcal M$ on the doubled coordinate set. Lean `BoxSec` (PairsStable.lean:43-50) asks for `IsDblCoord (cA σ) (-1) (incM F A.J) (incM F Y.J) M.co dd → IsDbl … dd χ om S l → …`. `BoxSecX` asks for `IsDblCoordX M dd` (PairsStable.lean, line 32 of its block). `IsDblCoord` (HilbertNinetyQuotientHomEqIff.lean:374-378) says `dd.e (fromCols w₁ w₂) = (Sum.elim (d.e w₁).1 (d.e w₂).1, Sum.elim (d.e w₁).2 (-(d.e w₂).2))`. `IsDblCoordX` (HypothesesX.lean:17-21) is the transposed version. Without this hypothesis the Darboux map dd is unrelated to $\mathcal M$, and K-finiteness of the box product is not what Lean proves. Fault (b). Fix: the hypothesis is added to (b).
The statement of (a) is unchanged and agrees with `Box.dbl_comm`. Its printed proof, however, uses the old rule: it sets $wp=gw'$ and uses $\omega(p)\rho_\psi(wp)=\rho_\psi(w)\omega(p)$. Lean `Box.dbl_comm` (SiegelWeilAnisoOf.lean:58-72) writes `w = mat g * actB (cA σ) p w'`, that is $w=gw'p^{\mathsf T}$. A "Ledger" remark (label `res:P4.S3.R10.L3.ledger`) now follows the proof and records the needed substitutions, $w'=g^{-1}w(p^{\mathsf T})^{-1}$ and $\omega(p)\rho_\psi(w(p^{\mathsf T})^{-1})\Phi=\rho_\psi(w)\omega(p)\Phi$. The proof itself was not rewritten.

### P4.S3.R10: same missing hypothesis in (b)
Lean `SWAniso` (Hypotheses2.lean:80-88, line 84) and `SWFull` both have `IsDblCoord (cA σ) (-1) (incM F A.J) (incM F Y.J) M.co dd → IsDbl …`. `SWAnisoX` and `SWFullX` have `IsDblCoordX M dd`. Fix: (b) now asks for the Siegel–Weil datum "whose Darboux isomorphism dd doubles the chart of $\mathcal M$ as in R10.L3(b)". The proof of (a) only uses the statement of R10.L3(a), which still holds.

### P4.S3.R11a: domain of $\sigma_Y(j)$
The paper defined $\sigma_Y(j)=(n_Y(j)-\lfloor(m-j)/2\rfloor,\lfloor(m-j)/2\rfloor)$ for all $j\ge 0$. Lean `sigYD R j := (R.rankY j - (R.m - j) / 2, (R.m - j) / 2)` (DataSpaces.lean:75-76) works in ℕ. Because of truncated subtraction it gives $(n_Y(j),0)$ for $j>m$, where the paper's floor is negative. Fault (a), a totality convention dropped. Fix: the domain is now $0\le j\le m$. That is the only range used, for example in R11b ("for every $0\le j\le m$").

### P4.S3.R13a: test functions in (b)(i)
The paper allowed "every rapidly decreasing function $\varphi_0\colon\U(Y)(\A_F)\to\C$". Lean `Unfold0` (PairsStable.lean:65-74) asks for `IsRapid φ`, and `IsRapid φ := Continuous φ ∧ (∀ γ ∈ ratU σ Y.J, ∀ h, φ (γ * h) = φ h) ∧ ∀ N, ∃ C, ∀ h, ‖φ h‖ * (qht h) ^ N ≤ C` (:24-26). Left invariance is needed for the left side, an integral over $[\U(Y)]$, to make sense. Fault (b). Fix: (b)(i) now asks $\varphi_0$ to be continuous, left $\U(Y)(F)$-invariant, with $\sup_h\lvert\varphi_0(h)\rvert\,\mathrm{qht}(h)^N<\infty$ for every $N$. The class of cusp forms $F_1,F_2$ in (a) was not unfolded, so that part of R13a is NOT CHECKED.

### P4.S5.R03 and P4.S5.R04: extra hypothesis $v_1\in P$
The standing setting before R03 and R04 had "…unramified $\psi_v$ ($v\in P$), $v_1\in P$, …". `FinInert` and `FinSplit` are `FinAt` predicates that quantify over every `IsTriple B G X om om'` (FinSplit.lean:26-30). Nothing in `Base`, `Base.IsGood`, `Geo.IsGood` or `Chars.IsGood` asserts `v₁ ∈ B.P`; the only condition on $v_1$ is `X.Good B.v₁`. With the extra hypothesis, R03 and R04 would be weaker than Lean and could not be applied when $v_1\notin P$. Fix: "$v_1\in P$" is replaced by "a finite place $v_1$ with embedding $\tau_1\colon E\to F_{v_1}$". No proof in P4_S5 uses $v_1$.

## Notes on EXACT verdicts in P4_S6_b
1. R06.L3. `DictAt` (SplitDict.lean:19-34) asserts only that maps `gl, gl', hl` exist, with `hl` surjective. The paper names them as conjugation by the split bases. That is the witness the Lean proof gives (`inB τ b g = b⁻¹ * GeneralLinearGroup.map (piW τ) g * b`, PfDict.lean:409-411 and 505), so the stronger wording is backed by the proof. The paper's hypothesis $v\in T$ is stronger than Lean's (`Dict` holds for every $v,\tau$). Part (b) is `SplitAsm.core` through `finRam_of`, with $\Pi_v=$ `indSp a a' α β` $=\mathcal I(\alpha_v,\beta_v)$.
2. R06. Proved as `FinRam = FinAt (v ∈ X.T)`, then `IsFinAt` with its `zeta` field, which is `IsZetaAt`, built from `bigP`/`smallP` = `pRam`/`pRam'`. The formulas for $Z_v$ and $Z'_v$ are the ones for $p_{\mathrm{ram}}$ and $p'_{\mathrm{ram}}$ in R06.L2. The Lean `finsum` over shells matches the paper's sum, since R06.L2(a) says only finitely many terms are non-zero. The shells $K\varpi^\lambda K$ do not depend on the choice of uniformiser.
3. R07. The first root, `kFin_of`, gives part (b) (`IsFinMaps`). Parts (a) and (b) together are `LocalMatching` (`IsMatched` = `IsRealMaps` + `IsFinMaps`), obtained through `matching_of_parts`; both names are on the \Lean line.
4. R08. `kCoinv` takes the hypothesis `DictSt`, which `PositivityTheory.KCo.dictionary_statement` discharges. `Coinv`, `SoCoinv`, `augOn`, `SoLoc`, `Chars.Good`/`SplitsFully`, `MatchEx`, `PolMatch`, `Match`, `PolData` and `PolDense`/`IsPair` all match. The continuity clauses in (c) restate P4.S1.R05(b) and P4.S1.R06, both audited here.
5. R09. Parts (b) and (a) are `Kills` and `Factor`. The hypotheses of `theta_kills_cusp_forms_spherical` and `factor_of` are discharged inside `PositivityTheory.Sph.Tr.closeSph`.

## Needs proof repair
- P4_S3_a, P4.S3.R10.L3: the proof of (a) (parabolic commutation) uses the rule $\rho_\psi(wx^{-1})$. Under the corrected R01(a)(ii) rule $\rho_\psi(wx^{\mathsf T})$, the proof must use $w'=g^{-1}w(p^{\mathsf T})^{-1}$ (Lean `Box.dbl_comm`). The Ledger remark was added; the proof itself was not rewritten.
