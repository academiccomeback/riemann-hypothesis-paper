# Statement audit P0_f: the ten results of Part 0 changed in the revision for the second release (2026-11-26)

Files audited and edited: `sections/P0_S1.tex`, `sections/P0_S2_a.tex`, `sections/P0_S2_b.tex`.
Scope: the ten numbered results listed in `reviews/revision2_P0.md`, section 4, as they now stand, and every sentence that the revision added or
rewrote in the three files (`build/scratch_revision2_P0/edits.log`, 71 replacements and 4 patches, all read).
Evidence marks: **Lean** = the declaration was read in this pass with `rhq.py` / `rhx.py`; **Part I** = the present text of `P1_S1.tex` to `P1_S5.tex`
was read at the place named; **A.1** = `P15_S1.tex`; **Part II / XIV** = one statement read in `P2_S1_a.tex`, `P2_S3_b.tex`, `P14_S6.tex`;
**NOT CHECKED** = not verified, with what would be needed. No network, no build of the Lean archive. Part I and Appendix A.1 were not edited.

Counts: 10 results audited; 5 EXACT, 4 DEVIATION, 1 WRONG (a remark on the exposition; no mathematical statement is affected); 5 statements corrected
(9 replacements in all); no printed proof is affected, no Ledger remark was added.

## 1. Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P0.S1.R05 Theorem B, with its preamble | `UpperTheory.Comparison₂.core_gm` | DEVIATION | (1) As in audits a and d, by design and declared in the text: the printed theorem is not the first root but the step `Deduction.ch_core` (with `hostFactsS`, `charsA`, `gmA_eq`, `sigA_le`) of its proof; the text states the first root after the theorem. (2) New in this audit: the definitions that the statement uses ((H), (Z), the gap and the bracket) contain `x^eps`, `x^{-1+eps}`, `log x`, `1/x`, and `x` was "an arbitrary real number"; Lean's total functions give these a value for `x <= 0`, the conventions of the paper (P0.S2.R01 (4)) do not, and Part I states `x > 0` (P1.S5.R01 (e), R07, R13). The changes of the revision (frame `(pg, n, A, h, a_0)`, sign group `G^x`, description of a raw host, `\mathcal H`, lift index `1 <= j <= m`, the count as `A_N` of P1.S4.R03, the d-term, the dictionary sentence) agree with Lean and with Part I | (2) only: "real numbers $x>0$, $\eps$, $a$, $b$ and $k>0$" in the definition of the gap and the bracket; the sentence after (Z) now says that $x>0$ is required and that one may take $x_1\ge3$ (Lean `ch_core`: threshold `max 3 (max x₁ x₂)`; P1.S5.R15) |
| P0.S1.R07 Theorem C | `UpperTheory.Top.supplyChi` | EXACT | title only ("hosts exist on 3/2-windows"); `∀ ψ, VWinAt ψ 401 → HostExW (3/2) (GChi ψ).req`; in `HasWindows` the number is an exponent (`x ≤ Y ^ la`) | nothing |
| P0.S1.R11 second level (remark) | `UpperTheory.Top.topDesWin` | DEVIATION | The new list of the eight properties names the seventh as "the full rank of the lattices N_u". In Lean the hypothesis is `hRk : Closed (Des 𝒞 C0) fun Fm CH => ChosenE Fm C0 CH → NuFullF Fm ∧ J.MuRank Fm`: full rank **and** `MuRank` (eventually `0 < rank (Nu u)`), which the proof passes to `J.linkMu_of_linkDIV`; P14.S6.R08a (6) has both clauses. Second point: "Part I, which is named only in the first line of the dependency diagram" (the last paragraph of the remark has "Parts I to XIV") | "the full rank of the lattices $\Nu u$ together with the ranks needed for the slope shift, namely $\rk\Nu u>0$"; "... and in the last paragraph of this remark" |
| P0.S1.R12 exposition (remark) | `riemannHypothesis` | WRONG in two sentences, one clause inexact | (b) "Every numbered result carries one mark": ten remarks of Part I, one of A.1 and two of Part 0 (P0.S2.R04i.rem, P0.S2.R05.rem) are numbered in the same sequence and carry none (Part I says so itself, `P1_S1.tex` line 8). (d) "the one instance in the present document [of a dropped unused hypothesis] is the ninth property of the Master Theorem": Part I drops the derived facts of a raw host other than (D1), (D2) (closing paragraph of P1.S5.R09; Lean `core_gm` takes `H : HostAx φ`, that is, a raw host with all of `HostDer`). (c) "The Landau-type argument of Part I has as its classical inputs ... A.1.1 to A.1.4": A.1.4 occurs in Part I only at P1.S4.R08, which proves it again and belongs to the proof of Theorem B. Everything else that the revision added to (a) to (f) was found true or is listed in section 4 as NOT CHECKED | (b) sentence rewritten (definitions, lemmas, propositions, theorems, corollaries and the three remarks R11, R12, P0.S2.R06 carry a mark; the other remarks of this document carry none); (d) "the one instance in Part 0 ..., an instance in Part I is the list of derived facts of a raw host ..."; (c) "The Landau-type argument of Part I and its proof of Theorem B have as their classical inputs ... (...; the last of these, which Part I proves again in P1.S4.R08, enters the proof of Theorem B only)" |
| P0.S2.R01 conventions | `Formalism.HC.ZeroFreeAll` | EXACT | nothing. (2): the citation agrees with the proof of A.1.1 (b). (3): the statement for all primitive characters is `HP_prim` of P1.S1.R02 word for word; P1.S1.R04 (b) is "`HP_prim` implies `HP`"; Lean `UpperTheory.Top.imprimitive : ZeroFreeAll → ...`. The name "generalised Riemann hypothesis" occurs in no section file outside `P0_S1.tex` (title and item (ii) of the corollary, report of the author's note) and this sentence | nothing |
| P0.S2.R03 four notions | `Formalism.MainNotions.FamCore` (for (a): `Formalism.BasicNotions.Host`, `Formalism.HC.HostRaw`) | DEVIATION (one clause of (a7); (a1), (a6) exact) | (a1): `Host R extends HostAx R.toFrame` with `flPS`, `sqq`, `QS_exact`, `QS_le`, `o_pow`, `q_ne_three`, `qd_big`: a raw host with further field conditions; the axioms of `HostRaw` are (R1) to (R5) of P1.S5.R09. (a6): Part I takes `Thick ⊆ A_0` in P1.S5.R04, R08, R15. (a7): "in Part I (P1.S4.R03) ... a prime is called inert if it is inert in K_d": P1.S4.R03 defines inert by `p ∉ {2,q,d}` and `F_p ∉ Pl` (Lean `IsInert`); that these are the primes inert in `Q(√-d)` for the host datum of a raw host is `rem:P1.S5.chid` | pointer added in (a7): "(\cref{res:P1.S4.R03}, with \cref{rem:P1.S5.chid} for the host datum of a raw host)" |
| P0.S2.R04 hierarchy | `UpperTheory.Top.designS` | EXACT | level 0 (a) only: "window exponents 2 (Theorem V, intervals [Y, Y^2]) and 3/2": `VWinAt` has `Y ^ 2 ≤ X` and `x ≤ Y ^ 2`; `supplyChi` has `HostExW (3/2)` | nothing |
| P0.S2.R04b size data | `Formalism.BasicNotions.SizeData₂` | EXACT | (S7) only: `chiK` is the quadratic character of `ZMod d`; A.1.7 (f) needs `d ≡ 7 (mod 8)`, which follows from `d ≡ 7 (mod 16)`. (The 63 fields were compared again with (S1) to (S14) in this pass: agree) | nothing |
| P0.S2.R04g explicit values | `GlobalTheory.EX.Val` (for (V2): `PairRow`, `kronSym`, `kron2`) | EXACT | (V2) only: `kron2 D = 1` iff `D % 8 ∈ {1, 7}` for odd `D`, which is the Kronecker symbol at 2 of A.1.7; `-d ≡ 1 (mod 8)` | nothing |
| P0.S2.R06 table of symbols (remark and one row) | none (a table of notation) | DEVIATION (overstatement) | "For Part I the letters with a second meaning are listed at the beginning of that Part": Part I says "each is declared where it occurs, and the principal ones are these" (`P1_S1.tex` line 10). The new row for `G^x` and the sentences on (Z) and on the word inert are true | "the principal letters with a second meaning" |

## 2. Details and Lean evidence for every DEVIATION and WRONG

### P0.S1.R05 (DEVIATION)

Lean, first root: `core_gm : ∀ (Λ : Level) (eD eL K cHH eK C eps : ℝ), 0 < eps → ∃ x1, ∀ x ≥ x1, ∀ (φ : Frame) (H : HostAx φ) (TT : Finset φ.A),
EAtH Λ H.toHostRaw TT x eps C → CoreAtH H.toHostRaw TT eD eL K cHH eK eps x → Λ.Gm x ≤ x ^ (1/2 + (eD + eL + 7) * eps)`. The printed theorem is the
step `ch_core (C ε CE Ko c M) (hC : 0 ≤ C) (hε : 0 < ε) (hc : |c| ≤ 1) : ∃ x1, ∀ x ≥ x1, ... GmA D ell Kp c x ≤ x ^ (1/2 + (C+3) ε) + SigA D ell A0 Kp x`
applied with `c = (3o+1)⁻¹`, `M = 4o`, `Ko = koOf Λ`, together with `gmA_eq`, `sigA_le` and `1 + 4o ≤ x^ε`. Compared again in this pass:

- Frame: `structure Frame` with `e : ℕ`, `ord : ℕ`, `grp : AddCommGroup (Idx ord)`, `h0 : Idx ord →+ Additive (HGrp e)`, `projection_surjective_field`,
  `gen0`, `∀ k : ℤ, h0 (k • gen0) = 0 → k • gen0 = 0`. The printed tuple `(pg, n, A, h, a_0)` is this; `GG = G0 × MA`, `G0 = ℤˣ × ℤˣ`.
- Raw host: `structure HostRaw (φ)` with `hyp : HostHyp q d` (`q.Prime ∧ d.Prime ∧ q % 8 = 3 ∧ d % 16 = 7 ∧ jacobiSym (-d) q = 1`), `two_le_e`,
  `QS_pos`, `tower_dvd : 2 ^ (e+2) ∣ QS`, `QS_coprime`, `QS_split` (odd primes `l ∣ QS`), `E` a number field, `galois`, `gal : (E ≃ₐ[ℚ] E) ≃* GG`,
  `sqd`, `sqd_sq`, `gal_sqd` (second sign coordinate `(gal σ).1.2`), `cycEmb`, `art`, `art_spec`, `art_neg_one`, `art_h`, `art_d`, `art_q`. This is the
  printed description, item by item, and (R1) to (R5) of P1.S5.R09. CM is not a field of `HostRaw`; it is `HostDer.cm`.
- "every raw host has these two facts": `HostDer` has `art_surj` (D1) and `art_ch` (D2); `def HostAx.ofRaw (H : HostRaw φ) : HostAx φ := ⟨H, H.der⟩`,
  so every raw host has all of `HostDer`, and a statement for `HostAx` is a statement for raw hosts. Part II: P2.S1.R05 (a), (d) and P2.S1.R06 (i).
- Dictionary: `toE g = ((sgn2 g.1.2, sgn2 g.1.1), iotaInv g.2)` is the map `ϖ` of P1.S5.R09 (e); `cc = (c0, 1)`, `c0 = (-1,-1)`, goes to
  `cconj = ((1,1),0)`; `iod = ((1,-1),1)` to `sgc0 = ((1,0),0)`; `tau1 t = ((1,1),t)` to `topPl t = ((0,0),t)`; `tau2 t = ((-1,1),t)` to
  `thickPl t = ((0,1),t)`; `InPhi g := g.1.1 = 0` is "second sign coordinate 1"; `partner t g = cconj + g + topPl t` is the place map.
- Count: `ASK D N a t w = ∑ p ∈ (range (N+1)).filter (IsInert D), 2 * log p * askP D N a t w p + log D.d * askD D N a t w`,
  `IsInert D p := p.Prime ∧ p ≠ 2 ∧ p ≠ q1 ∧ p ≠ d ∧ ¬ InPhi (frob p)`, `askP` over `i ∈ Icc 1 N` with `¬ InPhi (i • frob p)`, `askD` over
  `i ∈ Icc 1 N` and `g` with `g - i • frob d ∈ inertia d ∧ ¬ InPhi g`. For the host datum the inert primes are the primes inert in `Q(√-d)`
  (`HostFactsS.split_frob`, `HostDer.art_ch`; `rem:P1.S5.chid`). The printed formula and the description of the d-term agree.
- Gap: `gapA ... = ∑ t ∈ TT, ∑ j : Fin m, (ASK D N (a t) t (w u0 j) - (MAIN ell (a t) (w u0 j)).re)`; `Fin m` is printed `1 ≤ j ≤ m` (a renaming).
- (Z1) to (Z5) against `ch_core`, `SizesA`, `ThinScales`, `CostWindows` (with `f = fPl = 2n`), `RestSize`, `errorBracketSizeWindows`: agree.
- (H1) to (H5) against `EAtH`, `KeptInXp`, `ExceptionalCharacterKept`, `Frame.Shares`, `lam`, `Bounded`, `BoundedCharsPointwise`: agree.

What differed and was corrected: `errorBracketSizeWindows (x ε : ℝ) ...` contains `x ^ ε` and is defined for every real `x`; `SizesA`, `CostWindows`,
`RestSize`, `EAtH` likewise contain `x ^ (...)`, `1 / x`, `Real.log x` for arbitrary `x`. The printed text introduced the bracket for "real numbers
$x,\eps,a,b$ and $k>0$" and said that in (H), (Z) and Theorem B the letter $x$ is an arbitrary number. With the conventions of P0.S2.R01 (4) these
expressions need $x>0$. `ch_core` takes the threshold `max 3 (max x₁ x₂)`, so nothing is lost. The two replacements are in the table.

### P0.S1.R11 (DEVIATION)

`topDesWin (𝒞 𝒞' ℰ : FamClass) (Cabs C0 eD eL : ℝ) (hEx : DesignExists (WithTw (WithSm 𝒞')) C0) (h1) (h2) (hV : ∀ Fm, ℰ Fm → HypV Fm.toFamCore)`
with the nine closed hypotheses
`hN : LinkN`, `hEta : LinkEta`, `hIRR : LinkIRR`, `hZ : SmallLevelRankEq`, `hDIV : TuSize → DGamSize → LinkDIVt Fm Cabs CH`,
`hRk : ChosenE Fm C0 CH → NuFullF Fm ∧ J.MuRank Fm`, `hG : LinkG`, `hS : TuSize → LinkS Fm C0`, `hGL : TuSize → DGamSize → LinkGLOBAL ...`,
conclusion `FamilyClassConnected ℰ`. `LinkDIVt Fm Cabs CH := LinkEta Fm → DIVinN Fm → LinkDIV Fm Cabs CH` ("the form in which that theorem assumes
it"; the ninth property `LinkEta` enters only here). `NuFullF Fm := ∃ x0, ∀ x ≥ x0, ∀ i, (Fm.D x i).NuFull` with
`NuFull := ∀ u, (Nu u).L.FG ∧ span (Nu u).L = ⊤`; `J.MuRank Fm := ∃ x0, ∀ x ≥ x0, ∀ i u, 0 < ((Fm.D x i).div.Nu u).rank`; the proof uses both:
`J.linkMu_of_linkDIV Fm hD (aR hCh).1 (aR hCh).2 ...`. The printed list had the first clause only. The other seven names, the order of the proof
(`divinN_of_hypV` from the Sha hypothesis, `LinkN` and the rank equality; then `aD`; then the slope shift; then `aGL`) and "the ninth property is
discarded" agree with the declaration. The item "Rank facts" of the list of links already names "the ranks needed for the slope shift"; the corrected
sentence uses these words.

### P0.S1.R12 (WRONG in two sentences)

- (b): `build/scratch_audit_P0_f/marks.py` counts, per file, the numbered environments with and without `\Origin`: Part 0 has 33 definitions, lemmas,
  propositions, theorems and corollaries, all with a mark, and 5 remarks, 3 with a mark; Part I has 62, of which one without a mark (see section 5,
  point 2), and 10 remarks without; A.1 has 7 with and 1 remark without. In the section files of the other Parts 2 of 619 remarks carry a mark
  (`marks_all.py`: `P13_S6.tex` line 332, `P6_S5_b.tex` line 5), so the corrected sentence speaks of the remarks "of this document" only.
- (d): P1.S5.R09, closing paragraph: "In the formalization the results below are stated for raw hosts together with a longer list of derived facts
  about the field E ...; the proofs of the results below use only these two." Lean: `core_gm ... (H : HostAx φ)`, `structure HostAx extends HostRaw
  where der : HostDer toHostRaw`; `HostDer` has, besides `art_surj` and `art_ch`, the fields `cm`, `conj_iff`, `finrank_E`, `finrank_F`, `mem_F`,
  `cmType`, `ps_root`, `ps_d`, `frob`, `frob_any`, `inertia`, `decomp`, `inertia_d`, `decomp_typeI`, `decompConj`, `unramEF` and further ones.
- (c): `res:A.1.4` occurs in Part I once, after P1.S4.R08: "Parts (i) and (ii) are the Chebyshev and Mertens bounds recorded in A.1.4 (b) and (c) ...;
  we prove them in full."

Sentences of the revision in R12 found true: the results of origin R are P1.S1.R04, P1.S2.R10, P1.S2.R11, A.1.5 (grep of `\Origin{R}` in the nine
files; A.1.5 says after its statement that the mark applies to part (a) only); Part I cites A.1.1 to A.1.7, A.1.5 only in `rem:P1S3-landau`;
"a module is one Lean file" (175,187 modules, 175,187 `.lean` files); the list of what is not established (first item) agrees with P1.S5.R15,
P2.S1.R05, P2.S1.R06 and with the dependency lines of R11; the sentence after the dictionary of (e); "Part 0, Part I and Appendix A.1"; the sentence on
Rudin, Serre, Titchmarsh, Montgomery and Vaughan and Apostol agrees with the opening of A.1; the sentence on Mathlib agrees with `P1_S1.tex` line 8.
The word "Ledger" occurs in no remark title of the nine files, so "The present document contains no Ledger remark" stands.

The three axioms: the uses in the archive agree with the three sentences (`exact propext ⟨fun _ => by omega, fun _ => by omega⟩` proves an equality
of propositions, `LocalModelPeriodLattices.lean:366`; `Classical.choice (nonempty_coefficient_field p)` gives an element,
`SubsingletonRankIndicatorIff.lean:592`; `refine Quot.sound ⟨...⟩` proves an equality of classes from a relation, `POrbitConjSumLemmas.lean:228`).
The declarations themselves are in Lean's core library, which is not on this machine (section 4).

### P0.S2.R03 (DEVIATION, one clause)

P1.S4.R03: "A prime p is inert (for D) if p ∉ {2,q,d} and F_p ∉ Pl"; Lean `IsInert`. `rem:P1.S5.chid`: for a raw host with derived facts these are the
primes not dividing `Q_S q d` with `(p/d) = -1`, that is, the primes inert in `Q(√-d)`, and they are the classes signal and inert of (a7) together.
The printed sentence gave P1.S4.R03 as the place where "a prime is called inert if it is inert in K_d". The classification of (a7) itself was not
changed and is that of audit b.

### P0.S2.R06 (DEVIATION)

`P1_S1.tex`, line 10: "Some letters are used in Part I in a meaning other than the one of the table of symbols of Part 0; each is declared where it
occurs, and the principal ones are these." The list there is not presented as complete.

## 3. Sentences added or rewritten outside the ten statements, and the dictionary items of section 1 of the revision report

All 71 replacements were read. Found true, with the evidence used:

| Place | Sentence (short) | Evidence |
|---|---|---|
| Opening, "What this document contains", proof of the Main Theorem | Part I, with the proofs of Theorems A and B, is in this document; Theorem B up to two facts on raw hosts proved in Part II | Part I: P1.S3.R16 (c), P1.S5.R15 (stated for raw hosts with (D1), (D2)); Part II: P2.S1.R05 (a), P2.S1.R06 (i) |
| Proof of P0.S1.R02 | facts (a), (b), (c) are A.1.1 (f), (e), (c) and (d); A.1.2 not needed; `\widehat L(1-s, χ̄) = rn(χ) N^{s-1/2} \widehat L(s, χ)` is A.1.1 (e) divided by `N^{(1-s+κ)/2}` | A.1.1 read; computed here: `(N/π)^{(z+κ)/2} Γ((z+κ)/2) = N^{(z+κ)/2} Γ_R(z+κ)`, quotient of the two powers of N is `N^{s-1/2}`; the same computation is (P1S1-LFE) in the proof of P1.S1.R06 |
| the same | the cosine vanishes only at the odd multiples of π/2 (proof of P1.S1.R05) | Part I, proof of P1.S1.R05, case Re s < 1/2 |
| After P0.S1.R03 | definitions of Part I, §2 | P1.S2.R01, R02 (4) |
| "The sums in terms of the primes" | `Σ Λ(n)χ(n)n^{-s} = -L'/L`; `∫_1^∞ S_χ(y) y^{-s-1} dy = -L'/L(s,χ)/(s(s-1))` for Re s > 1; zeros are poles; the two integral identities | P1.S2.R04, Steps 2 and 4 of the proof of P1.S2.R06, P1.S2.R09 read; `y/n - 1 = y ∫_n^y t^{-2} dt` and the two identities recomputed (exchange of the sum and the integral; `y ∫_1^y dt/t = y log y`) |
| Text after P0.S1.R04 | "Borel measurable" | Lean `Deduction.PoleData.meas : Measurable g`, `g : ℝ → ℝ` |
| Proof note of Theorem A | the statement is P1.S3.R16 (c); (b) there is the same for an arbitrary level | Part I, P1.S3.R16; P1.S2.R02 (1) (a level contains 1 and is closed under conjugation; weights positive) |
| Preamble of Theorem B | objects defined in Part I, §§4-5; pointer for (Z); `χ_d` is the Legendre symbol modulo d | P1.S4.R01, R03, P1.S5.R01, R07, the notation paragraph before P1.S5.R04, R09; `rem:P1.S5.chid`; Lean `chiK` |
| After Theorem B | Part I proves the theorem for every level and for raw hosts with (D1), (D2); the threshold of Part I is explicit and does not depend on c | P1.S5.R15 (`x_1 = max(3, 26^{8/(3ε)}, (4 o c_*)^4, (1+4o)^{1/ε})`, `C_d = 12 + γ + 5 log 2` in P1.S4.R10); Lean `ch_core`: `max 3 (max x₁ x₂)` with `x₁`, `x₂` independent of `C` |
| Proof note of Theorem B | balance identity is P1.S4.R07; written in the additive group in Part I | Part I, opening of §4 and P1.S5.R15 |
| After Theorem V | no bound for J, X_0 in terms of ε; "on windows" | Lean `VWinAt`: `∃ J, 1 ≤ J ∧ ∃ X0, ∀ X ≥ X0, ∀ q d, WinPair eps (X^(1/J)) q d → ∃ Y, X^(1/J) ≤ Y ∧ Y^2 ≤ X ∧ ...` |
| Proof note of Theorem C | the rescaling in words; good pairs exist for every large Y and are good on [Y, Y^A] | `x'^{2+8ε} = x^{2+8ε}/c_ψ` recomputed; Part II: statement of P2.S3.R09 |
| After Theorem D | (a) does not relate the window set to the scales of the hosts | Lean `TopG`, `FamilyClassConnected`: the statement has `G.cls la Fm` only |
| "Galois representations" | Theorem G is an input of Theorem V and of Theorem D; one global object, every local component | Lean `UpperTheory.FinalTheorems.everyCharacter_of_row h := every_character_of_literature_of_vWin ⟨h, recTExists, h⟩ (vwin_of_row h)`: the formal Theorem G is passed to the proof of Theorem V and, twice, to the package of inputs of the rest; clauses (2), (3) of the printed theorem quantify over every local component. The route inside the package (record, Link N) is as R11 describes it and was not traced again (section 4) |
| P0.S2 opening; R01 (3) two parentheses | "Parts II to XIV"; terminology of Part I; weights in P1.S2.R03 | Part I, P1.S1.R02 (4), P1.S2.R03 |
| R04b (S7), R04g (V2) | pointers to A.1.7 | A.1.7 (definition of the Kronecker symbol at 2; part (f) for `d ≡ 7 (mod 8)`) |

Nothing outside the ten numbered results had to be corrected.

## 4. NOT CHECKED

1. The declarations of `propext`, `Classical.choice`, `Quot.sound` in Lean's core library: the library is not on this machine (the archive pins the
   toolchain but does not contain it). The three sentences agree with the three uses read in the archive and with the standard statements
   (`(a ↔ b) → a = b`; `Nonempty α → α`; `r a b → Quot.mk r a = Quot.mk r b`). Needed: the core source of Lean v4.33.1.
2. The paragraph "The terms used in these reports" (compile, kernel, compiled file, export, challenge file, comparison mode) and everything that
   R12 (a) reports from the verification page and from the joint statement: the two public pages could not be reached (no network). Audit d read them.
3. The theorem of Schoenfeld quoted after P0.S1.R03 and in R12 (d), and its bibliographic data: a journal reference; the paper was not available.
   The text says that it was read in a secondary source only.
4. The chapters of Davenport and of Apostol cited in P0.S2.R01 (2) through A.1.1 (b): the books were not opened.
5. "Theorem G ... enters [Theorem D] through the record and through the bound for the congruence lengths (Link N)": checked at the top level of the
   formal proof only (table of section 3); the passage from the package `OpenLiteratureStatements` to Link N was not traced. It agrees with R11.
6. "in the construction [the window set] is derived from that set (P0.S2.R04, level (7d))": level (7d) was not compared with the Lean again
   (audit b found it exact); P14.S3.R09 was not read.
7. R12 (d), "for the other works cited in this document what was confirmed is the bibliographic data and the place cited": not checkable for the
   works cited only in Part I (`rem:P1S3-landau` states its own limits).
8. The clauses of P0.S2.R01, R03, R04 and R04g that the revision did not change were not compared with the Lean again in this pass (audits b, c
   and e found them exact); P0.S2.R04b was compared again in full. The statement of P2.S3.R09 was read in Part II and not compared with its Lean root.

## 5. Disagreements between Part 0 and Part I or Appendix A.1 (not edited: outside the three files, or outside the ten results)

1. `P0_S2_a.tex`, opening paragraph (not one of the ten results): "In the full paper every object is defined again ... where it is first used:
   scales, frames and ranks in Part II, Sections 1 and 4". Frames, the sign group and raw hosts are now defined in Part I, Section 5 (P1.S5.R09 (a) to
   (c)), before Part II.
2. `P1_S3.tex`, line 245: the numbered definition `def:P1S3-window` carries no origin mark and no Lean line, against `P1_S1.tex` line 8 ("Each numbered
   definition ... carries ... an origin mark") and against P0.S1.R12 (b) as now worded.
3. Names of the axioms of a raw host: Part I has (R1) to (R5) (P1.S5.R09 (c)), and P0.S2.R03 (a1) now cites these; Part II, outside this document,
   uses (RH1) to (RH6) (proofs of P2.S1.R05, P2.S1.R06).
4. A.1, opening paragraph: "A.1.4 ... is used in Part I, Section 4"; Part I proves these bounds again (P1.S4.R08) and cites A.1.4 only as the place
   where they are recorded.
5. Declared differences, no action: Part I writes a frame as a quadruple `(pg, A, h, a_0)`; its threshold is `x_1(ψ, ε, C_L)`; `rem:P1.S5.chid` gives
   `d ≡ 7 (mod 8)` as the reason for A.1.7 (f) where P0.S2.R04b (S7) gives `d ≡ 7 (mod 16)` (both hold).
6. P0.S1.R05 uses the letter `c` for the real exponent of the gap bound, and the new dictionary sentence before it names "the element c" of Part I's
   group; Part I notes the same clash at P1.S5.R15. The table remark P0.S2.R06 does not list it (its list says "these include").

## 6. Builds after the corrections

```
OK  P0_S1_audit    pages=36  undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 8pt)
OK  P0_S2_a_audit  pages=20  undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 4pt)
OK  P0_S2_b_audit  pages=24  undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 10pt)
```

Undefined references in the single builds (127, 101, 153) are references to other files. `P0_S1` has one page more than before (35), from the added
clauses. The joint build of Part 0, Part I and A.1 was not run.

## 7. The nine replacements

`P0_S1.tex`: (1) "real numbers $x>0$, $\eps$, $a$, $b$ and $k>0$" (gap and bracket); (2) sentence after (Z): "... subject only to the conditions
stated, and to $x>0$, which is needed for the powers and the logarithm of $x$ to be defined (in Theorem B one may take $x_1\ge3$, as in P1.S5.R15)";
(3) R11, "... the first line of the dependency diagram and in the last paragraph of this remark"; (4) R11, the seventh property; (5) R12 (b), which
results carry a mark; (6) R12 (c), the classical inputs of Part I; (7) R12 (d), the dropped
hypotheses. `P0_S2_a.tex`: (8) R03 (a7), pointer to `rem:P1.S5.chid`. `P0_S2_b.tex`: (9) R06, "the principal letters". Replacements (5) and (6)
were each adjusted once after their first wording ("the other remarks of this document"; the clause on A.1.4). Labels, origin marks and Lean lines
were not touched.
