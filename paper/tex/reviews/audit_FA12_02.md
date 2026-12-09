# Statement audit FA12_02 (Part XII: P12_S2_f, P12_S3_a, P12_S3_b, P12_S4_a, P12_S4_b, P12_S5, P12_S6_a)

Scope: the 54 results listed for this batch, as they stood in the files on 2 Dec 2026. Each printed statement was compared with the first Lean root on its `\Lean` line. Where the statement has several parts, it was also compared with the other roots on that line. Structures and predicates were unfolded with `rhq.py sig/src` and `rhx.py show`, for example `LData`, `qzTw`/`zlTw`, `VLen`, `shaInv`, `HasMuQ`, `kBound`, `ShaK`, `LemmaK`, `ABound`/`FirstBound`/`SecondBound`, `IsTower`, `XDual`/`XRk`/`CardLe`, `AbF`/`IsAbField`/`HasMu`, `Lax`/`Sys`/`IsKol`/`IsNu`/`NuSys`/`Dat`/`ShT`/`Rec`, `PsiBound`/`psiLen`/`chiOf`, `ThmBcFree`/`VVminusLe`/`minusBound`, `IsWRing`/`IsChart`/`IsChart0`/`Eqns`/`M1`/`satSq`/`cotLat`, and the `Calc` rules `chi`/`Std`/`admitted`/`SES`.

Policy (the same as audit FA12_01):
- **EXACT** means the printed statement says the same as Lean. It also covers a stronger form that the paper proves (named in the table), and a statement restricted to the paper's own objects or to the case actually used (named in the table).
- **DEVIATION** means the statement is true but differs from Lean in a way worth correcting.
- **WRONG** means the statement is false, ill-defined, or not what Lean proves.

For the helper lemmas (`.L`), the first root is sometimes the parent declaration or a definition. In those cases each printed part was checked against the root that carries it, and the table names that root.

Totals: 54 audited. 51 EXACT, 2 DEVIATION, 1 WRONG, 0 NOT CHECKED. Three statements were corrected (P12.S3.R08, P12.S3.R13.L2, P12.S5.R01.L1). None of the corrections needs proof repair. The three changed files compile with 0 undefined control sequences: `P12_S3_a_audit`, `P12_S3_b_audit` and `P12_S5_audit`.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P12.S2.R22.L1 | `KStar.IdealCounting.log_classNumber_le` | EXACT | (a) is the root. (b) is `UpperTheory.V.K.numGens`, where a ∈ ℕ and Real.log 0 = 0; the paper states the convention log 0 := 0 explicitly. (c) is the private `gens_le` (NumThree.lean), with g(L) = `gens L` = 2n + Nat.log 2 h + 2. | none |
| P12.S2.R22.L2 | `UpperTheory.V.ZK.sNum` | EXACT | The parts are the private helpers of `sNum` and `numFin`. (a) is `num_poly`, (b) `num_three`, (c) `num_down` and (d) `numFin`, with CK = max C 0 + 9 in the proof. In (c) the paper also asks d, w ≥ 1. Lean gets these from n′ = dn ≥ 1 and D′ ≥ 1, so the two statements are equivalent. | none |
| P12.S2.R22.L3 | `UpperTheory.V.ZK.sFinal` | EXACT (specialised in (c)) | The parts are helpers of `sFinal`. (a) is `sf_nu` + `lenTwist`, (b) `sf_loc` + `local_H0_length_eq_sum` + `cardAbove`, (c) `vFormula_of_classicalTheorems` / `VLen_le_shaLen_add` and (d) `K.primeLe`. In (c) Lean has `PTCase` (ℓ ≠ 2 or no real places) and any e ∈ ℤ; the paper states the case it uses, L totally complex and e ≥ 1. | none |
| P12.S2.R22 | `UpperTheory.V.ZK.sNum` | EXACT (stronger: explicit constants) | (a) is `SNum` = SFew → SCount → SSha → SLayer → STors → ∃ C, ShaK C. The proof takes C = 5(max C0 9 + 2) + 11, as printed. (b) is `SFinal`, with CK = max C 0 + 9 from `numFin`. `ShaK` and `LemmaK` (Finite H2 ∧ log # ≤ kBound) match. | none |
| P12.S2.R01 | `UpperTheory.V.ZK.lemmaK_litN_alt` | EXACT (stronger) | `lemmaK_litN_alt hN = lemmaK_of_litN_alt hN bOdd = lemmaK bOdd (pt_s hN) lfK ltK`, so only PT, local finiteness and local Tate duality remain (A.11.1, A.11.2). The paper drops `IsTotallyComplex` and proves it from `HasMuQ`; C_K > 0 holds (max C 0 + 9). (b) is `Win.klen` + `shaLeV`. | none |
| P12.S2.R01.rem | (remark) | EXACT | The description of the hypothesis structure agrees with `lemmaK_litN_alt`/`lemmaK_of_litN_alt`/`lemmaK`. The literature citations are marked "to verify" in the remark and were not re-checked. | none |
| P12.S3.R03 | `UpperTheory.V.PropA.xUnip` | EXACT (specialised) | (a) matches `xUnip` with `levU U 1`, `Unip` = ∃N, InPow 1 ((γ−1)^N) and `xRep_apply`. Lean allows N = 0; the paper's D_N is defined only for N ≥ 1 (R00a). (b) is `twist`. (c) is `growth`, where Lean's truncated m − jZero is written as (ν−ν0)_+ and Nat.log ℓ 0 = 0 is stated; its last clause is `twLen_le_growth`, with `IsLevel` ⇔ c ≥ q_exp(ℓ). | none |
| P12.S3.R04 | `UpperTheory.V.PropA.lteNorm` | EXACT | The paper uses lteNorm's third conjunct. The first two (‖u‖ = 1, ℓ ∣ u−1) are the paper's standing hypothesis that ϰ is a 1-unit. (b) is `detBound`, (c) `lift`, and (d) `exists_centres` + `exists_centres_norm`; the same centres serve both, since the first bound implies the second. | none |
| P12.S3.R05 | `UpperTheory.V.PropA.aBound_of_isTower` | EXACT (stronger) | `ABound` has an existential c with a primitive ℓ^c-th root, and c ≤ c0(L0) gives the paper's c = c0(L0) by monotonicity. The proof (`aBound_of_descends`) uses K = ℚ_ℓ, R′ = R and s ∈ ℤ_ℓ, as printed. (ii) is `SecondBound`. (iii) is `exc`/`FirstBound`; the paper adds Exc ⊆ [1,Z], which costs nothing. | none |
| P12.S3.R07.L1 | `UpperTheory.V.FW.sinnott` | EXACT | — | none |
| P12.S3.R07 | `UpperTheory.V.FW.nonvan` | EXACT | (a) matches `nonvan` with `thetaH`/`gc`/`tw`/`piQ`/`QQ`/`WW`. (b) is `memZ`. | none |
| P12.S3.R07.rem | (remark) | EXACT | `sinnott` is entry A.11.3 (b), as checked in the Appendix A build. | none |
| P12.S3.R08.L1 | `UpperTheory.V.FW.thetaFull` | EXACT | (b) is `stickH` with `cycRep` (s acts by σ_s⁻¹). | none |
| P12.S3.R08.L2 | `UpperTheory.V.FW.core` | EXACT | difR = dif, torK = C[ℓ], powR = C^ℓ. | none |
| P12.S3.R08.L3 | `UpperTheory.V.FW.ambCyc` | EXACT | `clA t` = clMap σ_t⁻¹, as printed. | none |
| P12.S3.R08.L4 | `UpperTheory.V.FW.reflOdd` | EXACT | minK = C^−(J). (b) is `pOdd`. | none |
| P12.S3.R08.L5 | `UpperTheory.V.FW.pTwo` | EXACT | relIndex = [C^−:dif]. (b) is `sgnCyc`, including the exponent N. | none |
| P12.S3.R08 | `UpperTheory.V.FW.cyc` | **WRONG** (part (e)) | (e) bounded [Cl:Cl²] by (2^{[…:⟨γ⟩]}·∣dif∩Cl[2]∣)², without the exponent N. Lean (`pTwo` + `sgnCyc`) gives ((2^{[…]})^N·∣dif∩Cl[2]∣)². (a)–(d) and (f) match `stickH`, `core`, `ambCyc`, `reflOdd`/`pOdd` and `cyc`. | Exponent N inserted in (e). The proof (which cites L5) and the proof of (f) already use the corrected form. |
| P12.S3.R06 | `UpperTheory.V.Published.FerreroWashington` | EXACT | — | none |
| P12.S3.R06.rem | (remark) | EXACT | Agrees with `ferreroWashington` (`embed`, `cyc`, `desc`; bound D·ℓ^{n0}·B). | none |
| P12.S3.R09 | `UpperTheory.V.Two.levelRk` | EXACT (specialised) | `XRk`/`CardLe`/`XDual`: the trivial valuation subring adds nothing for N ≥ 1. (a) is also `pullOnto` + `cardClDual`, (b) `infRk` + `genOfRk`, (c) `abRk` + `genLE_of_abRk` and (d) `towerFixed` + R05. Lean's genOfRk, cardClDual and genLE_of_abRk allow N = 0; the paper's D_N needs N ≥ 1. | none |
| P12.S3.R11.D1 | `UpperTheory.V.AbF.sup` | EXACT | Matches `sup`, `cyc 4` = (4,{1}), `quad p` (p ≥ 1), `withI` and `base2`. | none |
| P12.S3.R11 | `UpperTheory.V.Two.twoBase` | EXACT | Matches `TwoBase`. (i) is `modulus_adjoinISqrtNegPrimes` + `degBasic`. | none |
| P12.S3.R10.L1 | `UpperTheory.V.Two.ineTwo` | EXACT | (a) Lean allows any p ∈ ℕ coprime to 2M, the paper a prime p. The two are equivalent, since A ∣ p means A ∣ p′ for a prime factor p′ of p. (b) is `orbTwo`/`OrbLe`. | none |
| P12.S3.R10.L2 | `UpperTheory.V.Two.charStep` | EXACT (specialised) | Lean asks only gcd(p,ℓ) = 1, while the paper takes p prime. The only user (`baseRk`, R10) applies it to the primes q and d. `CharOff` and `ineOff` (with I_off(0) = ∅) match. | none |
| P12.S3.R10.L3 | `UpperTheory.V.Two.quadStep` | EXACT | — | none |
| P12.S3.R10 | `UpperTheory.V.Two.twoIn` | EXACT (stronger) | `TwoIn` claims the result for some L0; the paper claims it for every field L0 of 𝔞₂, which `towerTwo` + `twoBase` + `aBound_of_isTower` give. R0 = 4(g + 6 deg 𝔞) comes from `baseRk`. | none |
| P12.S3.R12 | `UpperTheory.V.Win.window` | EXACT | `InRange`, `Good` and J = 2^{R+2}(Ct/η)^R match. | none |
| P12.S3.R13.L1 | `UpperTheory.V.Win.layerdisc` | EXACT (stronger: n0 ≥ 1) | — | none |
| P12.S3.R13.L2 | `UpperTheory.V.Win.point2` | **DEVIATION** | (1) The letter c₀ was both the real constant (c₀ ≥ 0, log(2∣disc∣) ≤ c₀x^{ε/4}) and the top root exponent c₀(L₀) ≤ c₁. (2) "the constant of Lemma K": point2 holds for every CK > 0 with LemmaK CK, and R13 applies L2 with max(C_{K,0},1). Noted, not changed: the conclusion is point2's per-twist bound (len+1 ≤ C(1+log x)+2exp(Cx^{3ε/4}), valid for x ≥ 1) summed via `final`; it holds with c = c₀(L₀), where Lean allows any c ≤ c₁ satisfying `FirstBound`. The only user (R13) needs the summed form. C = R(a+jZero+c₁+2CtJ)+1+(2n₀)^{CK}c₀, as in the proof. | "let C_K > 0 be a constant for which the conclusions (a) and (b) of Lemma K hold"; "with c₀(L₀) ≤ c₁" became "whose top root exponent (R00a (a)) is at most c₁". The proof is unaffected. |
| P12.S3.R13 | `UpperTheory.V.Win.thmBab_of_lemmaK` | EXACT (stronger) | The paper's C_K ≥ 1 is `thmBab_of`'s max CK0 1. The paper's R_ℓ ≥ 1 comes from the paper's choice of R_ℓ via R09 (d), made in its proof; Lean's `Rl` is a `Classical.choose` with no lower bound. Lemma K, a hypothesis of the root, is supplied by R01 from A.11.1/A.11.2. `BShape`/`IsBWindow`/`BaAt`/`BbAt`/`VVat`/`admitted` match, including the quantifier order (X0 before e, t). | none |
| P12.S4.R01 | `UpperTheory.V.Bern.genB` | EXACT | `bcoef` uses the zpow N^{(k:ℤ)−1} (no truncation). Matches `den`, `bnd`, `b_denint`, `den_dvd`, `b_primmem`, `b_denupper`, `log_bnd_le_mul_log`, `b_level` (k ≥ 1), `b_primeq`, `b_condmap` and `b_nzany`. Note: B_k(·) is used both for the Bernoulli polynomial and for B_k(Φ). This is standard overloading by argument type, so it was not changed. | none |
| P12.S4.R02 | `UpperTheory.V.ML.recip` | EXACT | `Rec` unfolded: `IsCoc` (locally constant cocycle), `dualChar` = cyc·α⁻¹, `Over`. | none |
| P12.S4.R03.L1 | `UpperTheory.V.ML.laxEx` | EXACT | Matches `Lax`, `HasOrd`, `AdmP`/`admitted`, `GenAt`, `Pows`/`Lifts`, `nrm` and `th`. | none |
| P12.S4.R03.L2 | `UpperTheory.V.ML.derBasic` | EXACT (specialised) | The first root, `derBasic`, is the proof ingredient. (a)–(d) are `kolEx`, `kolHom` + `derInv`, `kolUnr`, `kolStep` (`IsFrob` = Frobenius in D(A)) and `kolInit`. The Lean lemmas do not need ℓ odd; the paper states the case used in R03, where ℓ is odd. | none |
| P12.S4.R03 | `UpperTheory.V.ML.nuSysEx` | EXACT | Matches `Dat`, `NuSys`/`IsNu` (add, lc, eqv, tors, unr) and `zVal`. | none |
| P12.S4.R04.L1 | `UpperTheory.V.ML.pick` | EXACT | — | none |
| P12.S4.R04.L2 | `UpperTheory.V.ML.step` | EXACT | The printed statement is the private lemma `key` in FrobFix.lean (lines 68–75), which uses `step`; `Sn` is checked. The paper's extra hypotheses (a₀ ≠ 0, a ∣ a′ ∣ ℓ^m) follow from Lean's. | none |
| P12.S4.R04 | `UpperTheory.V.ML.count` | EXACT | `ShT` unfolded. | none |
| P12.S4.R05.L1 | `UpperTheory.V.ML.zCong` | EXACT | dk(k) = 2k·(k+1)#. | none |
| P12.S4.R05 | `UpperTheory.V.ML.zEval` | EXACT | Psi = cyc^e·ψ and dirG = ψ∘cls, so α = (cyc^i θψ)⁻¹. | none |
| P12.S4.R06 | `UpperTheory.V.ML.iv` | EXACT | (b) is `PsiBound` with `IsCycAct`, `chiOf` and `psiLen`. Unfolded: psiLen = len_O of `shaEig` = `selEig` = `eig` (ψ∘restrict-eigenpart under `selRep`, the conjugation action of G_ℚ) of `ShaU` = `LocSel` for `shaFam` (classes in H¹(G_E, ·) trivial on decomposition groups above ℓ and on all inertia groups), for the twist chiO^{−e} with e = i. This is the printed Sel_ℓ(G_E,i)^φ. The hypotheses match: CM, abelian, ℓ odd, ℓ ∤ [E:ℚ], e ≥ 1, χ(−1) = (−1)^{e+1}, a = al_N(e+1,χ). The first equality is S1.R05 (c), audited in FA12_01, and the theorem cites it. (a) is `vChar`. The extra assumption A.4.2 is a cited classical theorem (Lean proves `chebQ`). | none |
| P12.S4.R07.L1 | `UpperTheory.V.Odd.congr` | EXACT | Matches `yEl`, `ytEl`, `Eone`, `jv` (exact division) and `IsInt`. | none |
| P12.S4.R07.L2 | `UpperTheory.V.Odd.zKill` | EXACT | `Procyc` is "ℓ ≠ 2 or μ₄ ⊂ E". The embedding into ℚ(ζ_N) follows from `IsCycAct`. | none |
| P12.S4.R07.L3 | `UpperTheory.V.Odd.adjKill` | EXACT | Matches `mat`/`detR`. (a) is also `algebraMap_signedInvolutionQuotientDet_mem_span`; (b) is `det_mul_quotientByOrderTwo_eq_prod_charEval`. | none |
| P12.S4.R07.L4 | `UpperTheory.V.Odd.detVal` | EXACT | bdX = denY·sizeY. (b) is `killPow`, whose C = 30 comes from `bdxLog`. | none |
| P12.S4.R07.L5 | `UpperTheory.V.Odd.gen` | EXACT | — | none |
| P12.S4.R07.L6 | `UpperTheory.V.Odd.lenPow` | EXACT | — | none |
| P12.S4.R07 | `UpperTheory.V.Odd.stickBound` | EXACT | `StickBound`/`minusLen`/`ShaMinus`; `stick_of` gives C = 8·30 = 240. | none |
| P12.S4.R08 | `UpperTheory.V.Odd.thmBcFree_of` | EXACT (stronger: C ≥ 0) | Matches `ThmBcFree`, `VVminusLe`, `minusBound` and `condF`. (b) is `thmBc_iff` with the same C. Note: n := [E:ℚ] conflicts with the global fixed letter n (C.1). It is not a clash inside the statement, so it was not changed. | none |
| P12.S5.R01.L1 | `UpperTheory.V.HV.lPart` | **DEVIATION** | In (c), φ was both the Dirichlet character and Euler's totient ("ord(φ_(p)) ∣ φ(p^{v_p(N)})"); (a) and (b) also used φ for the totient. The content matches `lPart`/`lPrime`/`partOrd` (Lean's ¬ℓ∣orderOf a excludes infinite order, which the paper states), `idem`/`projZ`/`proj`/`projFacts`/`projProd`, `comp`/`compAlg`/`compCond`/`compOrd`. The algebraic part of (c) is stated for any commutative ring, where Lean assumes a domain; this is a correctly proved stronger form. | The totient is written ∣(ℤ/p^{v}ℤ)^×∣ (also in (a) and (b)). The proof is unaffected, though it still writes φ for the totient. |
| P12.S6.R04.L1 | `UpperTheory.V.Alg.M.rk_holds` | EXACT | Matches `IsWRing`, `IsCO`, `SmoothPt`/`IsChart`, `M1`, `mDims` and `cotLat`/`satSq`/`SpansCot`/`cotLen`. (b) is `sm_holds`, (c) `cut_holds` (`IsChart0` = reduced chart) and (d) `nz_holds`. | none |
| P12.S6.R04.L3 | `Formalism.MainNotions.V.Pf.V2.Calc.euler_additivity_of_rules` | EXACT | `chi` uses `.toNat`, and the paper states the convention ∞ ↦ 0. Matches `Std`, `Irr`, `admitted`, `Valid`, `SES`, `IsGr` and "eventually" (atTop on ℤ^k). The parts are `RuleFin`/`RuleIso`/`RuleShift`/`chi_cong`/`RuleNzd`, `EulerAdditivityExactSequence`, `EulerIndependenceOfOrder`, `RulePos`/`RuleMono`/`RuleUB` and `EulerAdditivityDegreeZero`/`RuleSmall`. | none |
| P12.S6.R04.L5 | `UpperTheory.V.Alg.M.low_holds` | EXACT (specialised) | The paper keeps all the hypotheses of L1 and L4 ((M1)–(M3)); low_holds needs only IsWRing, the chart, r ≥ 1, the Smith data and F_r ∈ satSq. J = `coefIdeal (ker φ)`. | none |

## Details of DEVIATION and WRONG

### P12.S3.R08 (WRONG, part (e)) — P12_S3_a.tex

Printed (e): [Cl(L):Cl(L)²] ≤ (2^{[(ℤ/N₀2^νℤ)^×:⟨γ_ν⟩]}·∣dif(J_L)∩Cl(L)[2]∣)².

Lean:
- `UpperTheory.V.FW.pTwo`: (powR C 2).index ≤ ((difR J).relIndex (minK J) * Nat.card (difR J ⊓ torK C 2))^2.
- `UpperTheory.V.FW.sgnCyc`: (difR (clMap (cE L))).relIndex (minK (clMap (cE L))) ≤ (2 ^ (Subgroup.zpowers γ).index) ^ N.

Together these give ((2^{[…]})^N·∣dif∩Cl[2]∣)². The printed bound has no N, and Lean does not prove it. The proof of (f) already uses the form with N.

Change: (e) now reads `\bigl(\bigl(2^{[(\Z/N_0 2^\nu\Z)^\times:\langle\gamma_\nu\rangle]}\bigr)^N\cdot\abs{\operatorname{dif}(J_L)\cap\mathrm{Cl}(L)[2]}\bigr)^2`. The proof of (e) cites L5 (a)+(b), which give this form, so no ledger is needed.

### P12.S3.R13.L2 (DEVIATION) — P12_S3_b.tex

Lean, `UpperTheory.V.Win.point2`:

> ∀ CK : ℝ, 0 < CK → LemmaK CK → ∀ (l R c1 n0 : ℕ) … (c0 J Ct eps a : ℝ), 0 ≤ c0 → … → ∃ C, 0 ≤ C ∧ ∀ L₀, HasMuQ l L₀ → SecondBound l R L₀ → ∀ (c : ℕ) X Exc, c ≤ c1 → FirstBound l R c L₀ ⌊X^Ct⌋₊ Exc → ∀ L₂, IsLayer l (jZero l R) L₀ L₂ → finrank L₂ ≤ n0 → ∀ x, 1 ≤ x → X^(1/J) ≤ x → x ≤ X → Good (eps/(2CK)) Ct Exc x → log(2∣disc L₂∣) ≤ c0·x^(eps/4) → ∀ e ≥ 1, e ≤ x^Ct → ∀ m L₁, IsLayer l m L₀ L₁ → m ≤ a(1+log x) → shaInv L₁ l e ≠ ⊤ ∧ (shaInv L₁ l e).toNat + 1 ≤ ptBound C eps x

Here ptBound C eps x = C(1+log x) + 2exp(C x^{3eps/4}), and the proof takes C = R(a+jZero+c1+2CtJ)+1+(2n0)^{CK}c0. `UpperTheory.V.Win.final` supplies x0 ≥ 2 with x^Ct·ptBound ≤ exp(x^{4eps/5}).

What differed:
1. Letter clash. The real constant c₀ and the top root exponent c₀(L₀) appeared in the same statement.
2. The constant. The statement said "the constant of Lemma K", but Lean quantifies over every CK > 0 with LemmaK CK. R13's proof applies L2 with C_K = max(C_{K,0},1), using `kmono`.

What changed:
- "let $C_K>0$ be a constant for which the conclusions (a) and (b) of Lemma K hold".
- "with $c_0(L_0)\le c_1$" became "whose top root exponent (R00a (a)) is at most $c_1$".

The proof still uses c₀(L₀) ≤ c₁ and Lemma K (b) with this C_K. That is valid because R01 (b) follows from (a) for any such constant (`klen`). No ledger is needed.

Noted, not changed:
- The printed conclusion is the summed consequence of point2's per-twist bound (via `final`), not that bound itself.
- The hypotheses are specialised to c = c₀(L₀).
- The only user (R13) needs exactly this form.

### P12.S5.R01.L1 (DEVIATION) — P12_S5.tex

In part (c), φ denoted the Dirichlet character (φ_(p)(w) := φ(proj_{p,N}(w))) and also Euler's totient (ord(φ_(p)) ∣ φ(p^{v_p(N)})). Parts (a) and (b) used φ for the totient as well. This is a letter with two meanings inside one statement, the same fault corrected in FA12_01 for P12.S1.R06 and R07.

Lean:
- `UpperTheory.V.HV.lPart`: x ^ (ordCompl[l] (orderOf x)) ^ Nat.totient (ordProj[l] (orderOf x)).
- `UpperTheory.V.HV.idem`: (ordCompl[r] N ^ Nat.totient (ordProj[r] N) : ZMod N).
- `UpperTheory.V.HV.compOrd`: orderOf (comp r χ) ∣ Nat.totient (ordProj[r] N).

Change: in (a), (b) and (c) the totient is written $\abs{(\Z/\ell^{v_\ell(\mathsf m)}\Z)^\times}$ or $\abs{(\Z/p^{v_p(N)}\Z)^\times}$. The character keeps the name φ. The proof is unchanged and valid; it still writes φ(·) for the totient in places.

## Notes (no change made)

- P12.S4.R01: B_k(T) (Bernoulli polynomial) and B_k(Φ) (generalised Bernoulli number) share a symbol. This is the standard overloading by argument type.
- P12.S4.R08: n := [E:ℚ] and P12.S3.R13: t(x) clash with the global fixed letters n and t of C.1. Neither is a clash inside one statement.
- `\LeanRef` appears in the running text of the remarks P12.S3.R07.rem, P12.S3.R06.rem and P12.S2.R01.rem, and of many proofs. This is outside a statement audit.
