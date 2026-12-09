# Statement and proof audit, batch P0_a

Files audited: `tex/sections/P0_S1.tex` (P0.S1.R01 to R12) and `tex/sections/P15_S1.tex` (A.1.1 to A.1.5).
Source of truth: the Lean archive under `lean-archive/lean/src` (read with `rhq.py sig/src/file`). Mathlib itself is not in the archive, so Mathlib statements were read off the way the archive calls them.
Both files compile after the edits (`build_section.py ... --name P0_S1_audit`, `--name P15_S1_audit`): 0 undefined control sequences, 0 multiply defined labels; 58 and 5 undefined references to other files.
Scratch: `tex/build/scratch_audit_P0_a/` (copies before the edits, diffs, line count of the archive).

Verdicts: EXACT (says what Lean says, or a correctly justified reformulation that the text declares), DEVIATION (differs, statement remains true), WRONG (false or not what Lean proves).

## 1. Statements

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P0.S1.R01 Main Theorem | `UpperTheory.EveryCharacter` (= `DirichletLNonvanishingRightOfHalf`, proved by `allChi`) | EXACT | nothing: `∀ N [NeZero N] χ s, 1/2 < re s → (χ ≠ 1 ∨ s ≠ 1) → L χ s ≠ 0` | nothing |
| P0.S1.R02 RH and GRH | `riemannHypothesis : RiemannHypothesis` | EXACT | (i) omits the Lean hypothesis `s ≠ 1`, empty for the true zeta; said in the text. (ii), (iii) are `DirichletLZerosOnLine`, `PrimitiveDirichletLZerosOnLine` word for word | nothing |
| P0.S1.R03 detector, windows | `Formalism.Sz` (with `Gz`, `gChi`, `Level.cyc`, `Level.Gm`, `HasWindows`) | EXACT | domain restricted to y > 0 (Lean is total); windows required with Y ≥ max(Y0,1), equivalent to Lean's Y ≥ Y0; both said in the text | nothing |
| P0.S1.R04 Theorem A | `Deduction.landau_window` | DEVIATION (by design, declared) | the printed statement is the instance Λ = cyc ψ of the third root `formB` (with s = 1 excluded for ξ = 1); the first root is the abstract theorem on pole data, which Part 0 did not state | statement unchanged; the remark after it now states what the third root says in general and gives the full statement of the first root (pole data, window hypothesis, conclusion) with the reference P1.S3.R13 |
| P0.S1.R05 Theorem B | `UpperTheory.Comparison₂.core_gm` | DEVIATION (by design, declared) with one false gloss | no single declaration: the statement is `Deduction.ch_core` fed by `charsA`, `gmA_eq`, `sigA_le`, `hostFactsS`; checked hypothesis by hypothesis. Faults in the definitions the statement uses: (H3) said that the first sign coordinate is "the character through which a ↦ (a/q) factors", which is not an axiom of a raw host (it is the extra field condition `HostRaw.PsQ` of hosts over ranks); `Frob_p` was used in the inert count and never defined; γ was Euler's constant in MAIN and an element of A in (H4); c was complex conjugation in the place map and the exponent constant of the theorem; a was a bound integer in χ_β and the real number of the bracket. The remark on the threshold said x1 is computed from c (it is not) and from a bound over all members of Λ_ψ (ξ = 1 carries a Lean junk value) | (H3) gloss corrected; `Frob_p = art(p)` defined, with the reason why inert primes do not divide Q_S q d; γ ∈ A renamed v; the name c removed from the place map; bound variable a renamed α; threshold remark corrected |
| P0.S1.R06 Theorem V | `UpperTheory.Top.VWin` (`VWinAt ψ 401`) | EXACT | window pairs defined only for Y > 1, with the remark that X0 may be enlarged (Lean has no such restriction; equivalent because ∃ X0 is monotone) | nothing |
| P0.S1.R07 Theorem C | `UpperTheory.Top.supplyChi` | EXACT | nothing: `∀ ψ, VWinAt ψ 401 → HostExW (3/2) (GChi ψ).req`; `HostExW`, `Scales`, `Scale`, `RankVal`, `GChi`, `FReq.req` unfolded and compared | statement unchanged; in the proof the letter W (a set in the statement) was also a real number, renamed Y_* |
| P0.S1.R08 Theorem D | `UpperTheory.Top.TopG` | EXACT | (a) is `TopG` with `FamilyClassConnected` unfolded, quantifier order ∃ e_D e_L ε1 ∀ ε ∃ F ∃ K c_HH e_K C_L x0 ∀ x. (b) is the composite `ch_top` + `tiedCore_of_chainTied` (declared in the text), checked | nothing |
| P0.S1.R09 Theorem G | `UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter : Row0b recT` | DEVIATION | all clauses of `PropsB`, `AwayB`, `AboveB`, `IsQpBig` agree. But `CG.infChar` has a totality convention (the multiset of n zeros when no infinitesimal character exists), which for n = 1 passes `IsRegAlg`; this was dropped silently. `inf_τ(π)`, c, E^+ and "local component" were used in the statement without being introduced in Part 0 | the four notions are introduced before the theorem; the remark after it states the convention and what the formal statement says in the conventional case |
| P0.S1.R10 A,B,C,D,V ⇒ Main Theorem | `UpperTheory.Top.zeroFreeAll_of_topG` | EXACT | conditional packaging of `zeroFreeAll_of_topG` + `imprimitive`; s0 = 1 excluded for ψ = 1 (Lean includes it by the junk value of ζ(1)) | nothing |
| P0.S1.R11 second level (remark) | `UpperTheory.Top.topDesWin` | DEVIATION | (C_abs, C_0, e_D, e_L) = (2,3,2,0), nine closed properties of which L_η is the ninth, 26 rows, 8 family-free statements: confirmed. The record was described as "three constants and forty-one properties"; `TopShapeAlt` and P14.S4.R06 have six data (class, selection, c_T, c_30, c_Ic, the join datum `selJ`) and forty properties | sentence corrected (join datum listed as a datum, forty properties, reference to P14.S4.R06) |
| P0.S1.R12 exposition (remark) | `riemannHypothesis` | WRONG in one number | toolchain `leanprover/lean4:v4.33.1`: confirmed; Mathlib rev `0df444a360eaa60ab8c11dca51a86af692955474`: confirmed (`lake-manifest.json`); 175,187 `.lean` files: confirmed (index and file system). Lines: 17,374,215, not "17.5 million" | "17.5 million" changed to "17.4 million"; the sentence on the location of the archive and `#print axioms` was not touched |
| A.1.1 | none (Mathlib: `riemannZeta_one_sub`, `LFunction_changeLevel`, `IsPrimitive.completedLFunction_one_sub`, ...) | EXACT | (d), (e), (f) compared with the Mathlib statements as called in `Formalism.VW.rh_of_right`, `Claim.prim_zero`, `Claim.prim_reflect`; (e) is the Mathlib functional equation multiplied by N^{(1-s+κ)/2}, rn(χ) = rootNumber(χ̄) | nothing |
| A.1.2 | none (Mathlib: `LFunction_ne_zero_of_one_le_re`, `riemannZeta_ne_zero_of_one_le_re`) | EXACT | s = 1 excluded for principal χ; said in the text | nothing |
| A.1.3 | `Deduction.LFunction_conj` | EXACT | Lean has no restriction at s = 1 (junk value); the text says so | nothing |
| A.1.4 | `primorial_le_4_pow`; `...AN.psi_le_three`; `mertens_upper/lower`; `PrimeLogSum`; `...Places.mertens` | EXACT | (d): `range ⌈y⌉₊` is the set of p < y, as printed | statement unchanged; two missing words of justification added in the proof of (b) |
| A.1.5 | `Formalism.HC.Landau.landau_entire` | EXACT | (b) is `landau_entire` hypothesis by hypothesis (`AP P a b 1 = 0` is P'(1) = (α0+α1)P(1)); (a) is `LandauEq`. I found no narrowing in (a) relative to `LandauEq`: H a.e. measurable on (1,∞), H ≥ 0 on (1,∞), Φ analytic at the points with re s > b and at the real points of (a,b] | nothing |

Totals: 17 results; 12 EXACT; 4 DEVIATION (R04, R05, R09, R11); 1 WRONG (R12, one number). Statements or definitions belonging to a statement edited: R05, R09, R11, R12; explanatory remark extended: R04.

## 2. Details and Lean evidence for every DEVIATION and WRONG

### R04 (Theorem A)

`UpperTheory.Comparison₂.formB : ∀ Λ : Level, Λ.FormB`, with
`FormB := ∀ la, 1 < la → ∀ θ, 0 < θ → θ < 1 → HasWindows {x | Λ.Gm x ≤ x ^ θ} la → Λ.ZeroFreeAbove θ` and
`ZeroFreeAbove θ := ∀ ψ ∈ Λ.KEPT, ∀ s, θ < s.re → LFunction ψ.χ s ≠ 0`.
The printed theorem is this for Λ = `Level.cyc ψ` (the only level used: `zeroFreeAll_of_topG` calls `formB` only at `Level.cyc ψ`). The set {x > 1 : ...} in place of {x : ...} is equivalent (argued in the printed proof). The first root is
`Deduction.landau_window (hP : PoleData g Φ Z) (hθ : 0 < θ) (hθ1 : θ < 1) (hδ : 0 < δ) (hW : WindowHypU g θ δ) : ∀ ρ ∈ Z, ρ.re ≤ θ`.
Part 0 named it but did not say what it states. Added after the theorem: the general-level form, and the full statement of the first root, read off `PoleData` (fields meas, growth, laplace, pos, diff, iso, pole) and `WindowHypU`.

### R05 (Theorem B)

Lean: `core_gm : ∀ Λ eD eL K cHH eK C eps, 0 < eps → ∃ x1, ∀ x ≥ x1, ∀ φ (H : HostAx φ) TT, EAtH Λ H.toHostRaw TT x eps C → CoreAtH H.toHostRaw TT eD eL K cHH eK eps x → Λ.Gm x ≤ x ^ (1/2 + (eD+eL+7)*eps)`; the text after the theorem states this.
The printed Theorem B is the step of its proof after the gap bound. Checked against:
- `Deduction.ch_core (C ε CE Ko c M) (hC : 0 ≤ C) (hε : 0 < ε) (hc : |c| ≤ 1) : ∃ x1, ∀ x ≥ x1, ... HostFactsS D S → 0 < b → 0 ≤ aE → 0 < k → m ≤ x^(1/2+ε/2) → x*m ≤ k → SizesA ... → ThinScales ... → CostWindows x (fPl H) b η θ → RestSize ... → (∀ s ∈ T2, s ∈ A0) → CharsA ... → (∀ u ∈ A0, gapA ... u ≤ x^(C*ε) * errorBracketSizeWindows ...) → GmA ... ≤ x^(1/2+(C+3)*ε) + SigA ...`;
- (Z1) = the five scalar hypotheses; (Z2) = `SizesA` (all ten clauses present; `IsThickAt` implies `InPhi`); (Z3) = `ThinScales`; (Z4) = `CostWindows` with `fPl = |PhiSet| = 2n` (so 4n and 12n); (Z5) = `RestSize`; the bracket = `errorBracketSizeWindows` (x^ε/x^{-ε} = x^{2ε}); gap = `gapA`; ASK, MAIN = `characterSumData.ASK`, `MAIN` (inert primes are p ≠ 2, q, d with Frobenius outside Φ; the exponents i with i·Frob_p outside Φ are the odd ones);
- (H1) to (H5) = the six fields of `Formalism.HC.EAtH` (`o_eq`, `kept`, `ps` with `psK = none` for a cyclic level, `shares`, `bdG`, `bdL`), with `Xp`, `Xm`, `psC`, `Bounded`, `Frame.lam` unfolded;
- `charsA` (EAtH ⇒ CharsA with c = (3o+1)^{-1}, M = 4o, Ko = `koOf Λ`, CE = C), `gmA_eq` (GmA = Λ.Gm), `sigA_le` (SigA ≤ 4o x^{1/2+ε}), `hostFactsS`, and `HostAx.ofRaw` (every raw host has the derived facts).
Faults found and corrected:
1. (H3) gloss. `HostRaw` has no axiom relating `(art u).1.1` to the Jacobi symbol modulo q; this is `HostRaw.PsQ`, a field (`flPS`) of `Formalism.BasicNotions.Host` (hosts over ranks; (F1) in P2.S5.R05). The condition (H3) itself (`ExceptionalCharacterKept` with `psK = none`: `¬ H.Kept S φ.psC`, `psC` = first sign coordinate) was right.
2. `Frob_p` undefined. Lean: `frob p = recH (frobUnit N p)`, which for p ∤ N is `art (p mod N)`. Inert primes do not divide N: 2 | Q_S and d ≡ 7 (16) make 2 split; `QS_split` and `HostHyp` (`jacobiSym (-d) q = 1`) make the primes dividing Q_S q split; d ramifies.
3. Letters: γ (Euler's constant in MAIN; element of A in (H4)); c (complex conjugation `art(-1)` in the place map; the constant c ≥ 0); a (bound integer in χ_β; the real number a of the bracket and of (Z1), (Z5)).
4. Threshold remark: in `ch_core` the threshold is `max 3 (max x₁ x₂)` with x₁ from `26 ≤ x^(3ε/8)` and x₂ from `|M| * A1 ≤ x^(1/4)`, `A1 = 5 + Cd + |Ko| + |M|*(4 + Cd + |Ko|) + 4*|CE|`; the exponent constant does not occur. `koOf Λ = ∑ ψ ∈ Λ.KEPT, ‖logDerivativeAtOne ψ.χ‖` includes ψ = 1 only through a Lean junk value; `CharsA` needs the bound only for ψ ≠ 0.

### R09 (Theorem G)

`Row0b Rc := ∀ E Ω [IsCMField E] [IsAlgClosure E Ω] l ι a, 1 ≤ a → ∀ π χ, (CG.mk π).IsRegAlg → PolarizedPair π χ → ∃ r wt HT, PropsB Rc π ι r wt HT`; `PropsB` = cont, ss, away (`AwayB`: dim, tor, tame0 with `IsQpBig w y.lpDim`), weights, weights_conj, above (`AboveB`: crys, nice with `IsQpBig w a`). All clauses agree with (1), (2), (3) as printed (including "for every finite place w" in (3) and the quantification over the place of the algebraic closure before the admissible map).
Convention dropped: `CG.infChar π τ := if h : ∃ m, π.HasInfChar τ m then h.choose else Multiset.replicate a 0`, and `isRegAlg_iff : π.IsRegAlg ↔ ∀ τ, (π.infChar τ).Nodup ∧ ∀ z ∈ π.infChar τ, ∃ n : ℤ, z = n + (a-1)/2`. For a = 1 the junk value {0} satisfies the condition. The remark after the theorem now says so. NOT CHECKED: whether a cuspidal π in the sense of `CuspSub` can fail to have an infinitesimal character (this belongs to P10.S2.R01, which is not among the section files).

### R11 (second level)

`GlobalTheory.Fc.TopShapeAlt` has 53 binders before the goal; with the five further components of the raw selection merged and `V = NR = True` these are the 46 fields of P14.S4.R06: data 𝒜, σ, `cT : ℝ → ℝ → ℝ`, `c30 : List ℝ → CountingConstants`, `cIc : ℝ`, `selJ` (join datum), and forty properties. The remark said "three constants, and forty-one properties", which contradicts P14.S4.R06 and its remark ("six data ... and forty properties"). Corrected. Confirmed in the same remark: `topDesWin` is applied with `2 3 2 0`; its closed hypotheses are N, Eta, IRR, Z, DIV, Rk, G, S, GL (nine); `LinkDIVt := LinkEta → DIVinN → LinkDIV`; `LinkS` has the bounds exp(-x^(eps/8)), `LinkIRR` the bound exp(-x^(ez/7)) with ez = eps/J; log Ω = γ + log(2π/rd_E) - Re L'/L(1,χ_d) (`SizeData₂.logOm`, `Host.v = rdE/2`).
NOT CHECKED: that the proof of the division link does not use L_η (stated in the remark; `linkDIVt_of_bridge_kernel` not read).

### R12 (exposition)

`lean-toolchain`: `leanprover/lean4:v4.33.1`. `lake-manifest.json`: mathlib rev and inputRev `0df444a360eaa60ab8c11dca51a86af692955474`. Index table `files`: 175,187 rows; file system: 175,187 `.lean` files under `lean/src`, 17,374,215 lines (newline count; every file ends with a newline; `scratch_audit_P0_a/linecount.txt`). "17.5 million" was replaced by "17.4 million".
NOT CHECKED (no network, not in the archive): what the author's note says (attribution, the quoted sentence on Stepanov, the list of known ingredients); the claims of (c) on the classical inputs of Part II (zero density, Landau–Page, Siegel).

## 3. PROOFS

| proof | verdict | what was checked or changed |
|---|---|---|
| R01 | correct (pointer) | pointer to P14.S8.R03 and R10; the sentence on the conventional value of L(1,χ) agrees with Lean |
| R02 | correct | read against `Formalism.VW.rh_of_right`, `Formalism.VW.critLine`, `Claim.strip`, `Claim.prim_zero`, `Claim.prim_reflect`, `Claim.factor_ne_zero`: (i) reflection with `riemannZeta_one_sub` at 1-s, the three cases of the cosine zero; (ii) change of level, completed L-function, functional equation, Main Theorem at 1-s for the inverse character; every evaluation is at a point where both sides are holomorphic |
| R04 | correct (pointer to P1.S3.R16) | equivalence of the two window hypotheses; description of the mechanism compared with `Deduction.PoleData`, `Deduction.zeroSet`, `Deduction.poleData`, `Deduction.lemmaL` |
| R05 | correct (pointer to P1.S5.R15) | mechanism compared with `AskMainBalance`, `ch_core`, `sigA_le`; statement of P1.S5.R15 read |
| R06 | correct as a pointer; target absent | points to P12.S10.R02, which is not among the files of `tex/sections`; NOT CHECKED beyond the blueprint entry |
| R07 | repaired (notation) | rescaling argument checked (ϰ ≤ Y_* gives ϰ^{1/2}Y_*^{3/2} ≤ Y_*^2; x^{400} ≤ x'^{401} for x' ≥ ϰ^{400}); agrees with P2.S5.R08, R09; letter W renamed |
| R08 | correct | (a) pointer to P14.S7.R10; (b) read against `core_gm` (lines 30 to 60), `tiedCore_of_chainTied`, `ch_top`, `LargeX`, `KBig`, `ErrWindows0`: monotonicity in c_HH needs e_K ≥ 0 (an error window), raising the exponent needs x ≥ 1 and bracket ≥ 0, the classes of the tie are all of A (`tr = id`), `GrowthInequalitySizes` gives (Z2) at every class, T2 ⊆ A0 by `digit_mem_cyclic_subgroup` |
| R09 | correct as a pointer; target absent | points to P10.S9.R01; Part X is not among the files of `tex/sections`. `everyCharacter_of_row h := ... ⟨h, recTExists, h⟩ (vwin_of_row h)` confirms "passed three times" |
| R10 | correct | all seven steps checked, and compared with `level_of_tiedWin`, `exists_small_eps`, `HasWindows.mono`, `Level.mem_cyc`, `hypV_of_cls`, `zeroFreeAll_of_topG`, `imprimitive`; the three `\LeanRef` pointers say what is claimed |
| A.1.1 | correct | (a) to (e) are citations; (f) proved in the text (Euler products, identity theorem); the last paragraph (normalisation of the functional equation) recomputed |
| A.1.2 | correct | citation; Euler product for re s > 1 |
| A.1.3 | correct | reflection principle on the connected domain D |
| A.1.4 | repaired (two phrases) | (a), (b), (c) are sketches with a pointer to P1.S4.R08, where they are proved in full (statement and Step 1 read); in (b) the bound for the terms l ≥ 2, the final "< 3y" and the case y < 1 were not said and are now said; (d) checked in full, including the case y < 4 |
| A.1.5 | correct | (a): reduction to Landau's theorem checked (connectedness of O', the case σ_c > σ_1); (b): Steps 1 to 4 read against `landau_entire`, `PhiP`, `PhiP_eq`, `PhiP_analyticAt`, `logDerivResidue'`, `logDerivZeroFree`; `mellinDeriv` says what the two pointers claim |

No Ledger remark was needed. Two pointer proofs (R06, R09) refer to Parts that are not yet among the section files; this is reported under needs_proof_repair for the editors, there is nothing to repair inside P0_S1.

## 4. NOT CHECKED

- Bibliographic theorem numbers in A.1.1 to A.1.5 (Davenport, Montgomery–Vaughan, Apostol, Titchmarsh, Whittaker–Watson chapters; Rosser–Schoenfeld Theorem 12; Landau 1905; Widder Ch. II §5; Montgomery–Vaughan Lemma 15.1). Not changed.
- The addendum after Theorem C (n = c_ψ 2^ν, gcd(N_ψ, qd) = 1, t ≤ x^{400}, V_E(⌊x^{400}⌋) ≤ √b): declared in the text as read from the proof; compared only with P2.S5.R08, R09, not with `supplyOfAdm`.
- The one-sentence descriptions of admissible local maps, toral, tame, square-free, period data (Theorem G): compared with the blueprint entries P10.S1.R01, R02, P10.S2.R01 only; `LawsT`, `Tor`, `TmW`, `Sqf`, `LocBridge` were not unfolded.
- The outline of the links in R11 beyond the items listed in section 2.
- The definition of the groups Ш¹ below `Formalism.GaloisCohomology.Sha` (`Sha1`, `locFam`, `GS`): read only to the level of `LData`, `qzTw`, `shaLen`.
- Existence in Mathlib of the library names of the Lean lines of A.1.1, A.1.2 that the archive does not call in the files read.

## 5. Notes for the editors (no change made)

- Notation differs between Part 0 and Part I for the same objects of Theorem B: X' and ϑ here, X_♭ and θ in P1.S5.R01, R15; classes are u here and u_0 in P1.S5.R01 and in the remark R11 (where u is a word). No letter has two meanings inside one statement after the edits.
- The first Lean roots of R04 and R05 are not the printed statements (design of the blueprint); both are now stated in full in the text after the theorems.
