# Evidence for P4_S7_e (unit P4.S7.R19, with helper lemma P4.S7.R19.L1)

Chunk 5 of 5 of Part IV, Section 7 ("Theorem K: the base case and the induction on Witt indices").
Body file: `E:/Riemann Hypothesis/paper/tex/sections/P4_S7_e.tex`.
Census source: `audit_C11#C11-R52`.

---

## Lean declarations read

### Helper Lemma P4.S7.R19.L1 (`res:P4.S7.R19.L1`)
- `GlobalTheory.ThK.AnAll` (`Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean:294-298`) — STATEMENT-READ (definition).
- `PositivityTheory.ThKF.anAll_of` (`Development/WeilBound/ThetaLifts/CartanFactorisation/ExistsEnlarge.lean:67-118`) — PROOF-READ (full proof read line by line).
- `PositivityTheory.ThKF.exists_enlarge` (`ExistsEnlarge.lean:12-39`) — PROOF-READ.
- `PositivityTheory.ThKF.kill_aug` (`ExistsEnlarge.lean:43-66`) — PROOF-READ.
- `PositivityTheory.ThKF.exists_Ilin`, `good_std`, `pure_mem_So`, `so_le` (`Development/WeilBound/ThetaLifts/CartanFactorisation/Factor.lean:21-35, 62-99`) — PROOF-READ.
- `PositivityTheory.ThKF.ev_of_off` (`Development/WeilBound/ThetaLifts/CartanFactorisation/ExistsPureML.lean:62-65`) — PROOF-READ.
- `PositivityTheory.ThKF.pureAct` (`Development/WeilBound/ThetaLifts/CartanFactorisation/TensOfEval.lean:106-119`) — PROOF-READ.
- `GlobalTheory.PureFactor.exists_rest_factor`, `finprod_update`, `comp_add_of_at` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsFactorPureTensorComponentAtPlace.lean:48-118`) — PROOF-READ.
- `GlobalTheory.TensUniq.pure_mem_schA` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/EqOfComponentTensorAdelicFunctionEq.lean:43-51`) — PROOF-READ.
- `PositivityTheory.ThKF.ILeft` (`Development/WeilBound/ThetaLifts/CartanFactorisation/Factor.lean:16-19`), `PositivityTheory.ThKF.iLeft` (`InjPure.lean:28-30`), `PositivityTheory.ThKF.I_left`, `uniX`, `detX`, `det_of_sig` (`ExistsBeta.lean:112-151`), `PositivityTheory.ThKF.L2.integral_right` (`IntegrableOnRight.lean:21-25`), `PositivityTheory.ThKF.unimodularity_holds` (`Unimod.lean:102-109`) — PROOF-READ.
- `GlobalTheory.WeilM.schA`, `GlobalTheory.WeilM.SB` (`Development/AbelianVarietyTheory/Definitions/Divisors/HilbertNinetyQuotientHomEqIff.lean:11-16, 97-100`) — STATEMENT-READ.

### Theorem P4.S7.R19 (`res:P4.S7.R19`)
- `PositivityTheory.ThKG.Leaves.kBeta` (`Development/WeilBound/ThetaLifts/ConeHypotheses/CtSmallCone.lean:200-219`) — PROOF-READ (full proof read).
- `PositivityTheory.ThKG.Leaves.kAlpha` (`CtSmallCone.lean:220-232`) — PROOF-READ (full proof read).
- `PositivityTheory.ThKG.Leaves`, `const_of`, `claim_of`, `below`, `claim`, `polConst_of`, `isConst_of`, `kConst` (`CtSmallCone.lean:12-200`) — PROOF-READ.
- `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.StepBeta`, `StepAlpha`, `ThetaIntegralsAgree`, `stepFac`, `gauss`, `eps`, `condExp`, `unifAt`, `idealVal`, `chrW`, `Plane`, `Plane.IsAdapted`, `Base`, `Base.IsGood`, `Spc`, `Spc.IsHerm`, `Spc.IsSkew`, `Geo`, `Geo.IsGood`, `Chars`, `Chars.IsGood`, `Chars.Good`, `IsTriple`, `IsMatched`, `PolMatch`, `Match`, `IsConst`, `Decay`, `OneConst`, `Coinv`, `Model.So`, `Model.SoLoc`, `augAt` (`Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean:80-607`) — STATEMENT-READ / DEFINITIONS READ IN FULL.
- `GlobalTheory.ThK.agree_of_parts`, `KBeta`, `KAlpha` (`Development/AbelianVarietyTheory/Definitions/Divisors/MatchingOfParts.lean:20-43`) — PROOF-READ.
- `PositivityTheory.ThKG.agree_of_leaves` (`Development/WeilBound/ThetaLifts/AgreeOfLeaves.lean:7-9`) — PROOF-READ.
- `PositivityTheory.ThKR.theoremK_head2`, `theoremK_head2_of_mod` (`Development/WeilBound/ThetaLifts/Reductions/FiniteClosure/TheoremKOfMod.lean:14-28`) — PROOF-READ.
- `PositivityTheory.Sph.Tr.closeSph` (`Development/WeilBound/ThetaLifts/SphericalLattices/SphericalClosure/CloseSph.lean:28-193`) — PROOF-READ.
- `PositivityTheory.ThKG.KeyB`, `keyB_of`, `RelA`, `KeyA`, `keyA_of` (`Development/WeilBound/ThetaLifts/ConeHypotheses/KeyAOf.lean:12-128`) — PROOF-READ.
- `PositivityTheory.ThKG.split2_smul`, `polMatch_mem`, `pairV`, `pairV'`, `weilCondV` (`Development/WeilBound/ThetaLifts/ConeHypotheses/PureEqPureA.lean:16-119`) — PROOF-READ.
- `GlobalTheory.ThK.Split2`, `PolConst`, `CfgB`, `CfgA`, `SplitEx`, `MatchEx`, `FacNe`, `PolData`, `IsLevi`, `IsCT`, `HasLaw`, `reG` (`Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean:1-360`) — STATEMENT-READ / DEFINITIONS READ IN FULL.
- `PositivityTheory.ThK.Close.facNe`, `eps_ne_zero`, `exists_unit_chrW_ne`, `continuous_chrW'` (`Development/WeilBound/ThetaLifts/WeilDomination/ExistsUnitChrWNe.lean:13-52`) — PROOF-READ.
- `PositivityTheory.ThKG.Loc.locB_of`, `stepFac_eq`, `wT` (`Development/WeilBound/ThetaLifts/LocalTheory/LocBOf.lean:17-96`, `StepFacEq.lean:33-43`) — PROOF-READ (header/statement and `stepFac_eq`).
- `GlobalTheory.LFun.charL`, `charFam`, `locChar`, `val`, `UnrAt`, `UnrOff`, `IsHecke`, `ResEta` (`Development/AbelianVarietyTheory/Definitions/Foundations/NotIsSplitOfIsInertAt.lean:260-413`) — STATEMENT-READ / DEFINITIONS READ IN FULL.
- `GlobalTheory.LFun.eulerProd`, `locL`, `eulerFac`, `eulerPoly`, `LS`, `above` (`Development/AbelianVarietyTheory/Definitions/Foundations/NormEulerPolySubOneLe.lean:16-360`) — STATEMENT-READ / DEFINITIONS READ IN FULL.
- `GlobalTheory.SplitFlip.CondLE`, `unitCong`, `IsUnif`, `exists_isUnif`, `Res` (`Development/AbelianVarietyTheory/Definitions/Divisors/RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:44-103, 562`) — STATEMENT-READ / PROOF-READ.
- `GlobalTheory.AdelicU.splitPrime`, `splitPrime_under` (`Development/AbelianVarietyTheory/Definitions/Foundations/NonemptyAlgHomOfNotIsField.lean:189-206`) — PROOF-READ.
- `Formalism.L2.Host.atFin`, `unif`, `exists_unif`, `unif_spec`, `IsUnitAt`, `IsUnifAt` (`Formalism/LocalToGlobal/UnitaryNorms/IsUnitaryNormOf.lean:23-53`) — PROOF-READ.
- `GlobalTheory.SqStepBig.stepAlpha_cast` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/StageTriangleFactorStepFirst.lean:185-195`) — STATEMENT-READ (downstream consumer check).

---

## Sketch vs Lean Disagreements (and Resolutions)

1. **Notation clash for $\sigma$**: In `P4.S7.R19`'s blueprint sketch, $\sigma$ denotes `stepFac`, whereas `P4.S1.R01` and the Lean development use $\sigma$ for complex conjugation $E \to_F E$. In `P4_S7_e.tex`, $\sigma$ is retained for complex conjugation, the step factor is defined explicitly as $\mathrm{SF}_{B,X}(e_1,e_2,s;\mathfrak b,\mathfrak c;z)$, and $\Sigma,\Sigma'$ denote its two evaluations in parts~(a) and~(b).
2. **Goodness hypotheses and totality arithmetic**: Lean's `StepBeta` and `StepAlpha` quantify over arbitrary `B`, `G`, `G₁` without assuming `B.IsGood`, `G.IsGood B`, or `G₁.IsGood B` in the outer binders (they enter inside `IsMatched` via `IsTriple`, and the conclusion holds vacuously with $C=1$ if no matched triples exist; truncated natural-number arithmetic `((a - (b + 2)) / 2 : ℕ)` avoids negative or odd division). `P4_S7_e.tex` states the goodness hypothesis explicitly alongside the vacuity remark, so $\frac{a-b-2}{2}\ge 4$, $\frac{a-b}{2}\ge 5$, and $\frac{b+2-a'}{2}\ge 4$ are exact integers.
3. **Division by $C\,\Sigma$ in `StepBeta`**: Lean avoids division by writing `∃ u : ℂ, u * (C * stepFac ...) = 1 ∧ c * charL ... = u * c₁`. Over $\C$ this is equivalent to $C\,\Sigma \ne 0$ and $c\cdot L^{S_0}(\tfrac{a-b}{2},\nu) = c_1/(C\,\Sigma)$, as stated and explained in the proof (avoiding the reserved letter $u$).
4. **Dependence of $C$ and adapted plane positions**: The sketch wrote "$C$ depending only on the spaces, planes and archimedean maps" and omitted the coordinate positions of $H,H'$. Lean's `C` may depend on $F,E,\sigma,B,a,b\text{ (or }a'\text{)},G,G_1,H,H',R,R_1$ (and is independent of $X,\omega,\omega',R_f,\omega_1,\omega'_1,R_{f,1},c,c_1$), and the $0$-indexed positions are $(0,b+1)$ for $H$ and $(a,a+b+1)$ for $H'$ in `StepBeta`, and $(0,b+1)$ for both $H$ and $H'$ in `StepAlpha`. Printed verbatim from Lean.
5. **Helper lemma `AnAll` and third conjunct of `ThetaIntegralsAgree`**: `GlobalTheory.ThK.AnAll` and `PositivityTheory.ThKF.anAll_of` are listed in `P4.S7.R19.lean_roots` and used by `kAlpha`; they are stated and proved as numbered Lemma `\ref{res:P4.S7.R19.L1}` before `\ref{res:P4.S7.R19}`. Likewise `ThetaIntegralsAgree` is a Lean root of `P4.S7.R19`, whose second and third conjuncts are `KBeta` and `KAlpha` (`agree_of_parts`); part~(c) of `\ref{res:P4.S7.R19}` records that parts~(a) and~(b) together with `\cref{res:P4.S7.R18}` complete Theorem~K.

---

## Extra Dependencies Used (not in `P4.S7.R19.deps = ["P4.S7.R11", "P4.S7.R18"]`)

All extra references point strictly earlier in Part~IV (valid topological order):
- `P4.S1.R01` (`Base`, `Base.IsGood`, $v_1$, $\tau_1$, $P$, $\tau_v$, $\psi$),
- `P4.S1.R02` (`Plane`, `Plane.IsAdapted`),
- `P4.S1.R03` (vacuum vectors $\varphi_v^0,{\varphi'_v}^0$),
- `P4.S1.R04` (`ThetaBasic`, used in `P4.S7.R19.L1` via `I_left`),
- `P4.S1.R05` (`WeilConv` and unimodularity of $U(V')(\A_F)$, used in `P4.S7.R19.L1`),
- `P4.S1.R06` ($S_o$ and $S_{o,v_1}$),
- `P4.S6.R01` (`Geo`, `Geo.IsGood`, `Chars`, `Chars.IsGood`, `IsMatched`, `PolMatch`, `PolConst`),
- `P4.S6.R04` (archimedean matching maps $R$),
- `P4.S6.R07` (finite-place matching maps $R_f$, `LocalMatching`),
- `P4.S6.R08` (`Coinv` in `P4.S7.R19.L1`; `MatchEx` in `kBeta`),
- `P4.S7.R08` (`SplitEx` and constant-term splittings along $H'$),
- `P4.S7.R10` (`stepFac` definition),
- `P4.S7.R16` (`FacNe`, non-vanishing of `stepFac`, used in `kBeta`).

*(Note for editors: in Lean, `PositivityTheory.ThKG.keyA_of` (`P4.S7.R11`) takes `(hA : AnAll)` as an input parameter, whereas `anAll_of` is discharged at assembly (`CloseSph.lean:86`) and placed in `P4.S7.R19.lean_roots`. Here `AnAll` (`P4.S7.R19.L1`) is proved directly from `P4.S1.R04`, `P4.S1.R05`, `P4.S6.R01`, `P4.S6.R08`/`P4.S7.R18`.)*

---

## STATEMENT PASS (`P4.S7.R19`, tagged `Ready C`)

| Lean identifier | Unfolded mathematical meaning in `P4_S7_e.tex` |
|---|---|
| `B : Base F E`, `B.IsGood σ` | Base data $(\psi,(\mathrm{emb}_w)_w,m_\alpha,m_\beta,P,(\tau_v)_{v\in P},v_1,\tau_1)$ over $E/F$ (`P4.S1.R01`), with goodness (CM extension, unramified $\cO_E/\cO_F$, standard $\psi$, etc.) |
| `G : Geo σ a a'`, `G.IsGood B` | Geometric data $(p,q,V,V',W,M,M')$ of ranks $(a,a')$ with goodness ($a'<a$, $a+a'$ even, $2(p+q)+1<(a-a')/2$, signatures, models; `P4.S6.R01`) |
| `X : Chars F E`, `X.ν`, `X.S₀`, `X.Q`, `X.T` | Character data $(\alpha,\beta,S_0,Q)$ with $\nu=\alpha/\beta$ and $T_X=S_0\cup Q$ (`P4.S6.R01`) |
| `H.IsAdapted σ B ... i₀ i₁` | Hyperbolic plane data adapted to the spaces, lattices, ideals $\mathfrak b_H,\mathfrak b_{H'}$, Cartan involutions, and split bases at $0$-indexed positions $(i_0,i_1)$ (`P4.S1.R02`) |
| `R`, `Rf`, `IsMatched`, `IsConst` | Archimedean matching maps $R=(\Pi_\infty,p_\infty,p'_\infty)$ (`P4.S6.R04`), finite-place matching maps $R_f=(\Pi_v,p_v,p'_v)_v$ (`P4.S6.R07`), locally matched datum (`P4.S6.R01`), and matching constant $c\in\C^\times$ (`P4.S7.R18`) |
| `PolMatch`, `PolConst`, `G.M'.So B.ψ B.τ₁` | Polynomially matched pairs $(\Phi,\Phi')$, proportionality $I(\Phi)=c\,I'(\Phi')$ on polynomially matched pairs with $\Phi'\in S_o$ (`P4.S6.R01`, `P4.S1.R06`) |
| `stepFac B X e₁ e₂ s H.𝔟 H'.𝔟 z` | $\mathrm{SF}_{B,X}(e_1,e_2,s;\mathfrak b_H,\mathfrak b_{H'};z)$ defined explicitly via `idealVal` ($\nu(\mathfrak a)$), `chrW` ($\nu_v(s)$), `eps` ($\epsilon_v(z)$), `condExp` ($c_v$), `unifAt` ($\varpi_v$), and `gauss` ($g(\psi_v,\nu_v)$) |
| `charL X.ν (X.S₀ : Set (Pl F)) z` | Partial Hecke $L$-function $L^{S_0}(z,\nu)$ omitting places above $S_0$, evaluated at integers $z\ge 4$ |
| `StepBeta`, `StepAlpha`, `ThetaIntegralsAgree` | Parts (a), (b), and (c) of Theorem `res:P4.S7.R19` |
| `AnAll` | Helper Lemma `res:P4.S7.R19.L1` |

No Lean identifier or census label remains in any printed statement.

---

## DELEGATED TO THE FORMALIZATION (routine verifications of kind (c))

1. `GlobalTheory.TensUniq.pure_mem_schA` — PROOF-READ; pure tensors with locally constant compactly supported finite components agreeing almost everywhere with vacuum vectors lie in the Schwartz--Bruhat space.
2. `PositivityTheory.ThKF.so_le` — PROOF-READ; $S_o$ is contained in the Schwartz--Bruhat space.
3. `PositivityTheory.ThKF.pure_mem_So` — PROOF-READ; replacing the $v_1$-component of a pure tensor by an element of $S_{o,v_1}$ produces an element of $S_o$.
4. `PositivityTheory.ThKF.exists_enlarge` — PROOF-READ; enlarging the finite place set $T$ to $T\cup\{v_1\}$ by inserting a common vector at $v_1$ preserves the tensor matching equation.
5. `GlobalTheory.PureFactor.exists_rest_factor` — PROOF-READ; factoring out the coordinates outside $v_1$ in a pure tensor gives a function $\rho_{i'}$ independent of the $v_1$-component.
6. `PositivityTheory.ThKF.pureAct` — PROOF-READ; the single-place insertion map at $v_1$ into $\mathcal S((V'\otimes W)(\A_F))$ is $\C$-linear and $U(V')(F_{v_1})$-equivariant.
7. `PositivityTheory.ThKG.polMatch_mem` — PROOF-READ; polynomially matched pairs belong to the polynomial Fock spaces.
8. `PositivityTheory.ThKG.split2_smul` — PROOF-READ (used in both (a) and (b)); scaling a constant-term splitting by a scalar $c$ scales the $\alpha$- and $\beta$-components by $c$.

---

## Ledger entries

None. All steps in both `res:P4.S7.R19.L1` and `res:P4.S7.R19` are reconstructed from `PROOF-READ` Lean code.

---

## Build check

Compiled with `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S7_e.tex" --name P4_S7_e`:
- Status: `OK` (`pages=5`, below the ~6-page ceiling; `pdf=E:\Riemann Hypothesis\paper\tex\build\P4_S7_e\main.pdf`).
- Undefined control sequences: `0`.
- Multiply defined labels: `0`.
- Overfull `\hbox` > 10pt: `0` (`max 0pt`).
- Undefined references: `44` (all to earlier Part~IV units `res:P4.S1.*`, `res:P4.S6.*`, `res:P4.S7.*` outside this standalone chunk; internal references `res:P4.S7.R19.L1` and `eq:P4.S7.R19.L1.match` resolve).
- All 15 Lean identifiers printed in `\Lean{...}` and `\LeanRef{...}` were verified against `E:/Riemann Hypothesis/analysis/rhq.py sig`.


---

## REVIEW RESPONSES

All findings from [P4_S7_e.review.md](file:///E:/Riemann%20Hypothesis/paper/tex/reviews/P4_S7_e.review.md) have been verified against the Lean formalization and repaired in place in `P4_S7_e.tex`:

1. **Major — Symbol clash in `res:P4.S7.R19.L1` proof**: Renamed the finite index sets from $I,I'$ to $\mathcal J,\mathcal J'$ (indices $i\in\mathcal J$, $i'\in\mathcal J'$) so that $I,I'$ exclusively denote the theta integrals.
2. **Statement deviation in `res:P4.S7.R19`**: Moved $G,G_1,R,R_1$ inside parts (a) and (b) with their exact rank types (`R, R_1` as archimedean map data of the form in `\cref{res:P4.S6.R04}`, without presupposing `IsRealMaps`), removed the outer restriction to good $B,G,G_1$ by stating explicitly that when no compatible local matchings exist (in particular if any of $B,G,G_1$ fails to be good) the matching assertions hold vacuously with $C=1$ while goodness of $B$ and $G$ yields the rank inequalities, and quantified over all $c,c_1\in\C$ satisfying the matching identities (noting uniqueness and non-vanishing from `\cref{res:P4.S7.R18}`), matching Lean's `StepBeta`, `StepAlpha`, and `IsConst`. Added the independence parenthetical for $C$ and `\cref{res:P4.S1.R02}` in part (b).
3. **Minor issues in `res:P4.S7.R19.L1`**: Removed the potentially circular citation to `\cref{res:P4.S7.R18}~(c)` (keeping only `\cref{res:P4.S6.R08}~(a)`, matching `anAll_of`'s dependency on `KCoinv`); replaced "subspace $S_{o,v_1}$" by "subset $S_{o,v_1}$" (`Model.SoLoc` is a `Set`); and added `(h)` and the clarification of $\rho_{i'}$ and $A_{v_1}(\Weil')$.
4. **Minor issues in the step-factor preamble**: Replaced $v_w(\mathfrak a)$ by $\operatorname{ord}_w(\mathfrak a)$, clarified $F_v\to E_{w_v}$ (`complMap`), replaced `$1+\varpi_v^c\cO_{F_v}$` with `$\cO_{F_v}^\times\cap(1+\varpi_v^c\cO_{F_v})$` (exact at $c=0$, and equal to $1+\varpi_v^{c_v}\cO_{F_v}$ for ramified $\nu_v$ at $v\in P\cap T_X$ when $X$ is good), and expanded `$w\nmid S_0$` / `unr.` to `$w$ not above $S_0$` / `unramified`.
5. **Minor issues in `res:P4.S7.R19` proof**: Added the short derivation of `Below(p+q)` (`Claim`) directly from `\cref{res:P4.S7.R18}`~(b) via `\cref{res:P4.S6.R08}`~(b)--(c), `\cref{res:P4.S1.R06}`, and `\LeanRef{PositivityTheory.ThKF.pure\_mem\_So}` (verified PROOF-READ; already listed in DELEGATED TO THE FORMALIZATION item 3), added `\LeanRef{PositivityTheory.ThKG.Leaves.polConst\_of}` (item 9 below), and fixed `Canceling`/`canceling` to British `Cancelling`/`cancelling`.

### Additional routine verification of kind (c)
9. `PositivityTheory.ThKG.Leaves.polConst_of` (`Development/WeilBound/ThetaLifts/ConeHypotheses/CtSmallCone.lean:176-178`) — PROOF-READ; routine specialization of `IsConst` to polynomially matched pairs with target in $S_o$ using `MatchEx` (`P4.S6.R08`~(b)).

### Post-repair build check
Compiled with `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S7_e.tex" --name P4_S7_e`:
- Status: `OK` (`pages=6`, `pdf=E:\Riemann Hypothesis\paper\tex\build\P4_S7_e\main.pdf`).
- Undefined control sequences: `0`.
- Multiply defined labels: `0`.
- Overfull `\hbox` > 10pt: `0` (`max 0pt`).
- Undefined references (expected for other sections): `54`.
