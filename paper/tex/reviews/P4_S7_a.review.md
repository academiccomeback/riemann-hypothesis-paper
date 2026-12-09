# Referee Review: `P4_S7_a`

Target TeX: [`P4_S7_a.tex`](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P4_S7_a.tex)  
Target Evidence: [`P4_S7_a.evidence.md`](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P4_S7_a.evidence.md)  
Blueprint source: [`results_part4.jsonl`](file:///E:/Riemann%20Hypothesis/paper/blueprint/results_part4.jsonl) lines 39--43 (`P4.S7.R01`, `P4.S7.R02`, `P4.S7.R07`, `P4.S7.R08`, `P4.S7.R16`)  
Pre-repair build (`--name P4_S7_a_ref`): `OK pages=28`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull > 10pt: 1 (max 13pt)` (`13.21298pt` at line 174), `undefined references: 61`.

---

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| `res:P4.S7.R01` | `GlobalTheory.ThK.Dbl.locDist` (`LocDist`) | EXACT | Exact match (`LocDist`); rank-$0$ convention, non-continuity of $\chi,\ell$, and $\chi(\varpi_v)\notin\R_{>0}$ match Lean. |
| `res:P4.S7.R02` | `GlobalTheory.ThK.Dbl.constOfGood_of` (`ConstOfGood`) | EXACT | Exact match (`ConstOfGood`), including good base data $B$, $\mathsf n\ge 2$, and full rational-prime splitting of $v\notin S$ in $E$. |
| `res:P4.S7.R07` | `GlobalTheory.ThK.TowerB` | DEVIATION | Standing notation (`L10`, referenced in `L136`) describes $\mathrm{re}(G;\widetilde V,\widetilde V',\widetilde W)$ as changing split bases only at $P$, whereas Lean `reS` (`CTSmallCone.lean:110`) replaces `bas` at all finite places (off-$P$ entries being unconstrained by `IsHerm`/`IsSkew`); also `SigRe` strengthens `∃ h₀` to archimedean support (true from `sigRe_of`). |
| `res:P4.S7.R08.L1` | `GlobalTheory.ThK.EvZero` | EXACT | Matches `EvZero`, `EvCone`, `ModelChange`, `mixAB_of`, `lawsA`, `lawsB` (`L1`(c)(i)--(ii) specialize rational/complement arguments cleanly as used downstream). |
| `res:P4.S7.R08.L2` | `PositivityTheory.ThKCT.thetaExp_of` | EXACT | Matches `thetaExp_of`, `evUniq_of`, `twoExp_of`; minor polish helpful to note `(for part (b))` on $H,H'$ in `L248` and orientation $B_{X,W}(\mathsf z_{i_1},\mathsf u_{i_2})=\delta_{i_1 i_2}$ in `L250`. |
| `res:P4.S7.R08.L3` | `PositivityTheory.ThKCT.ctFub_of` | EXACT | Matches `CTFub` (`ctFub_of`) and `CTKernel` (`ctKernel_of`); clarify universal quantifier $\forall(\mu_N,\mathcal F_N)$ in the display of `(a)`. |
| `res:P4.S7.R08.L4` | `PositivityTheory.ThKCT.unipEx_of` | WRONG | (1) Part `(b)(ii)` (`L363`) omits the mandatory character conditions $\nu_0=\chi_W^{-1}$ (for $e_A$) and $\nu_0=\chi_W$ (for $e_B$) while claiming independence of $\nu_0$, rendering `(b)(ii)` false for general $\nu_0$; (2) Part `(b)(i)` (`L354--361`) claims $\mathrm{cone}(\Phi)\in\mathcal S$ for *every* $\Phi\in\mathcal S$, whereas Lean (`lineInt_of` + `LineOK.coneI_eq`, `ConeEx.lean:60-78`) proves Schwartz membership only for the inner $\A_{F,E}^\times$-integral on general $\Psi\in\mathcal S$ and for $\mathrm{cone}(\Phi)$ when $\Phi$ is $K_X$-finite; (3) `L339` mislabels global $K_X$ as "compact-open" instead of "compact" (archimedean factors are compact, not open), and `(b)(ii)` leaves $I_{11}$ undefined in the lemma statement. |
| `res:P4.S7.R08.L5` | `PositivityTheory.ThKCT.soStab_of` | WRONG | Part `(b)` (`L390`) falsely states $e_A(\Phi)=0$ identically for all $\Phi\in S_o(X,W)$; this is false (since $v_+\otimes w_-\notin I_A(H,H')$, a full-rank matrix $C$ at $v_1$ may vanish on $\tau_1(v_+)^{\mathsf T} C \tau_1(w_+)$ and $\tau_1(v_+)^{\mathsf T} C \tau_1(\iota' W_1)$ while staying non-zero on $\tau_1(w_-)$) and absent from Lean (`FormSwapZero.lean:113-146`, where `ev_zero` requires $v_+\otimes W(\A_F)\subseteq I$, i.e. $e_X$ or $e_B$, and `SoZeroA'` handles $e_A$ only when $e_0(\Phi)\in S_o$). |
| `res:P4.S7.R08` | `GlobalTheory.ThK.SplitEx` | DEVIATION | (1) Preamble (`L414`) fixes $(X,\Weil,\Weil')$ before `(a)--(e)`, whereas in `(b)--(e)` Lean's `CTBigZero`, `CTSmallCone`, `CTBigCone`, `CTSmallZero` quantify $\forall X,\Weil,\Weil',\Weil_1,\Weil'_1$ *inside* $\exists C\in\C^\times$ (and `(b)` never introduces $H$); (2) `L432` and `L438` mislabel global $K$ as "compact-open" instead of "compact"; (3) `(e)` (`L444`) presupposes existence of the splitting from `(a)` for all $\Phi'\in\mathrm{PolData}(B,M')$ rather than asserting `(f'_\alpha,0)` is the unique constant-term splitting; (4) `cone` in the preamble (`L414--418`) lacks compact/$K$-finite qualification. |
| `res:P4.S7.R16` | `GlobalTheory.ThK.Dbl.lInt2` (`LInt2`) | DEVIATION | Prose `L503` and statement `(b)` (`L527`) say "fractional $\cO_E$-ideals $\mathfrak b,\mathfrak c$", omitting **non-zero** (`stepFac` and `FacNe` in `WeilTensorModels.lean:552` and `CTSmallCone.lean:291` take elements of `FractionalIdeal (𝓞 E)⁰ E`); `L503` writes "base data $B$" instead of "good base data $B$" before using $[E:F]=2$ ($F_v\xrightarrow{\sim} E_{w_v}$) at `L508`. |

---

## Pre-Repair Tally Summary

- **Blockers found**: `2` (`P4.S7.R08.L5`(b) false statement & proof for $e_A$; `P4.S7.R08.L4`(b) missing $\nu_0=\chi_W^{\mp 1}$ hypothesis making `(b)(ii)` false + unproved non-$K_X$-finite Schwartz claim in `(b)(i)`/`L382`).
- **Majors found**: `6` (`R02` `L95` split-unitary formula error; `R08.L2` `L270-280` wrong domains/formula for $v_A,v_B$; `R08.L3` `L322` wrong Fubini citation `\cref{res:A.4.3}` and W3 forward reference to `L4`(a); `R08.L5` `L407` dropped $\tau_1(w_-)$ term in `two_rows`; `R08` quantifier-scoping deviation + global `"compact-open"` stabiliser error at `L339,L432,L438,L453`; `R16` missing non-zero hypothesis on fractional ideals $\mathfrak b,\mathfrak c$).
- **Wrong/deviating statements**: `5` (`2 WRONG`, `3 DEVIATION`).
- **Minors**: Proof logical slip in `R01` `L53`; `R07` `L10` (`bas` off $P$), `L151` (`exists_isotropic_of_indefinite` needs $\delta_0$ rescaling for $\varepsilon=-1$), `L172-173` (`13.21pt` overfull `\hbox`), `L175` ("join-irreducible" wording); `R08.L1` `L239` (bare reserved letters `b`, `t`, and Lean syntax `H.\iota`); `R08.L3` `L331` (`\operatorname{tr}_{E/F}(a_0)` for $a_0\in\A_F$) & `L334` condensed non-zero-$w$ Eichler step; `R08.L5` `L399` (bare reserved `\varepsilon` & `s_1`); `R16` `L503,L508` (`good base data` and $v_w(\mathfrak a)$ clarification); `P4_S7_a.evidence.md` stale line/page/overfull counts, truncated paths, and omission of `\LeanRef{GlobalTheory.T.unitary_fixing_vector_preserves}` from the delegated list.

---

## Per-Unit Detailed Review

### 1. `P4.S7.R01` (`res:P4.S7.R01`) — Verdict: **minor**
- **Lean evidence**:
  - `GlobalTheory.ThK.Dbl.LocDist` ([`PairsStable.lean:80-86`](file:///E:/Riemann%20Hypothesis/lean-archive/lean/src/Development/WeilBound/ThetaLifts/LatticeBasics/PairsStable.lean#L80-L86)) — STATEMENT-READ.
  - `GlobalTheory.ThK.Dbl.locDist` ([`LocDist.lean:11-22`](file:///E:/Riemann%20Hypothesis/lean-archive/lean/src/Development/WeilBound/ThetaLifts/LatticeBasics/LocDist.lean#L11-L22)), `LocDistA.lean:90-165`, `LocDistB.lean:45-142`, `LocDistD.lean:1-150`, `LocDistE.lean:30-145` — PROOF-READ.
- **Findings**:
  - Statement matches `LocDist` faithfully (no continuity on $\ell$, homomorphism $\chi$ with $\chi(\varpi_v)\notin\R_{>0}$, rank-$0$ convention).
  - **Minor (Proof `L53`)**: Writes "(as $\ker Y_{\mathrm{tail}}\ne 0$ when $Y_0=0$ implies $\ker Y\ne 0$)". In `LocDistD.lean:128-129`, degeneracy passes unconditionally in the *opposite* direction: if $\ker Y\ne 0$ (no hypothesis $Y_0=0$!), say $Y\mathsf v=0$ ($\mathsf v\ne 0$), then the lower $\mathsf n$ rows satisfy $Y_{\mathrm{tail}}\mathsf v=0$ so $\ker Y_{\mathrm{tail}}\ne 0$; hence contrapositively if $\psi$ vanishes whenever $\ker Y_{\mathrm{tail}}\ne 0$, then $Y\mapsto\phi_1(Y_0)\psi(Y_{\mathrm{tail}})$ vanishes whenever $\ker Y\ne 0$.
- **Exact fix**: Replace the parenthetical at `L53` with `(as $\ker Y\ne 0$ unconditionally implies $\ker Y_{\mathrm{tail}}\ne 0$, so contrapositively $\phi_1(Y_0)\psi(Y_{\mathrm{tail}})$ vanishes whenever $\ker Y\ne 0$)`.

### 2. `P4.S7.R02` (`res:P4.S7.R02`) — Verdict: **major**
- **Lean evidence**:
  - `GlobalTheory.ThK.Dbl.ConstOfGood` ([`PairsStable.lean:91-95`](file:///E:/Riemann%20Hypothesis/lean-archive/lean/src/Development/WeilBound/ThetaLifts/LatticeBasics/PairsStable.lean#L91-L95)) — STATEMENT-READ.
  - `constOfGood_of` ([`ConstOfGood.lean:131-148`](file:///E:/Riemann%20Hypothesis/lean-archive/lean/src/Development/WeilBound/ThetaLifts/LatticeBasics/ConstOfGood.lean#L131-L148)), `ConstIdele.lean`, `ConstHecke.lean`, `HeckeLEntireAndNonzeroAtOneHolds.lean:100-136`, `NotIsCompactUnivFv.lean:155-240`, `EqTopOfLines.lean:1-322` — PROOF-READ; `UnitaryMatrixEqProdQuasiReflectionsStatement.lean` — STATEMENT-READ.
- **Findings**:
  - Statement matches `ConstOfGood` exactly.
  - **Major (Proof `L95`)**: Writes `(via $M\mapsto e_{v_0}M+(1-e_{v_0})(J_X^{-1}(M^{\mathsf T})^{-1}J_X)$)`. Under $F_{v_0}\otimes_F E\cong F_{v_0}\times F_{v_0}$ (with $\sigma(x,y)=(y,x)$), a hermitian matrix $J_X^{\mathsf T}=\sigma(J_X)$ splits as $J_X=(J_1,J_1^{\mathsf T})$, where $J_1$ need not be symmetric. Preserving $J_X$ requires $M^{\mathsf T}J_1 N=J_1$, i.e.\ $N=J_1^{-1}(M^{\mathsf T})^{-1}J_1$ using $J_1$ (the first component), whereas taking the $(0,1)$-slot of $J_X^{-1}(M^{\mathsf T})^{-1}J_X$ uses $J_1^{\mathsf T}$ instead of $J_1$. Moreover, if $e_{v_0}$ is the adelic idempotent supported at $v_0$, then $1-e_{v_0}$ is $1$ at all places away from $v_0$ rather than supported at $v_0$.
  - **Minor (`L123`, `rem:P4.S7.R02`)**: `unitaryMatrix_eq_prod_quasiReflections` is the classical unitary Cartan--Dieudonn\'e theorem (should be noted explicitly alongside the `\LeanRef`), and `\mathrm{cut}_*(1)` avoids C.2-reserved symbol `j`.
- **Exact fix**: Rewrite the isomorphism clause in `L95` explicitly at $v_0$ via $F_{v_0}\otimes_F E\cong F_{v_0}\times F_{v_0}$ ($J_X=(J_1,J_1^{\mathsf T})$, embedding $M\in\GL_{\mathsf n}(F_{v_0})\mapsto (M,\,J_1^{-1}(M^{\mathsf T})^{-1}J_1)\in U(X)(F_{v_0})$ supported at $v_0$ and $I_{\mathsf n}$ elsewhere); polish `L123`.

### 3. `P4.S7.R07` (`res:P4.S7.R07`) — Verdict: **minor**
- **Lean evidence**:
  - `TowerB`, `TowerA`, `PolRe` ([`CTSmallCone.lean:110-202,317-322`](file:///E:/Riemann%20Hypothesis/lean-archive/lean/src/Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean#L110-L202)) and `TowerCodimensionTwo`, `SigRe` ([`PlaneRemovalConfiguration.lean:95-105`](file:///E:/Riemann%20Hypothesis/lean-archive/lean/src/Development/WeilBound/ThetaLifts/EigenvalueEndgame/PlaneRemovalConfiguration.lean#L95-L105)) — STATEMENT-READ.
  - `TowerCodimensionTwoOf.lean`, `PlaneMain.lean`, `PlaneReal.lean:80-205`, `PlaneBas.lean:40-146`, `ModelEx.lean`, `WeilEx.lean`, `Cartan.lean`, `CartanA.lean:295-327`, `RealTrans.lean:1-150`, `ArchimedeanMatchedMapsCompare.lean`, `PolReOf2T.lean`, `SigReOf.lean:1-80` — PROOF-READ; `ExistsIsotropicOfIndefinite.lean:105-149`, `PlaneIso.lean:1-120` — READ.
- **Findings**:
  - **Statement Deviation (`L10`, `L136`)**: Standing notation defines $\mathrm{re}(G;\widetilde V,\widetilde V',\widetilde W)$ as changing split bases "at $P$", whereas Lean `reS X Y := { X with θ := Y.θ, bas := Y.bas }` replaces `bas` at all places (off-$P$ entries being unused by `IsHerm`/`IsSkew`/`IsTriple`/`IsMatched`).
  - **Minor (`L151`)**: Cites `exists_isotropic_of_indefinite` for general $(Y,\varepsilon,\kappa,\mathcal D)$, whereas `exists_isotropic_of_indefinite` assumes hermitian $J_Y$; `PlaneIso.lean:58-119` first multiplies skew-hermitian $J_Y$ by $\delta_0\in E^\times$ ($\sigma(\delta_0)=-\delta_0$) so $\delta_0 J_Y$ is hermitian ($\mathsf n\ge 3$ as $\mathsf n_1\ge 1$).
  - **Minor (`L172-173`, `L175`)**: Overfull `\hbox` (`13.21pt`) on `$T:=\dots,\qquad T':=\dots$`; and "join-irreducible theta submodules" should read "unique maximal proper admissible $(\mathfrak u(W_\infty),K_{W,\infty})$-submodules inside $\mathrm{Pol}(M),\mathrm{Pol}(M')$" (`ArchimedeanMatchedMapsCompare.lean:16-62`).
- **Exact fix**: Clarify `re(G;\dots)` in `L10` (`bas` changed at $P$ in (a)--(c) and arbitrary admissible `bas` in (d)); explain the $\delta_0$ skew-to-hermitian rescaling at `L151`; split the `L172-173` display across two lines; clarify maximal-proper-submodule phrasing at `L175`.

### 4. `P4.S7.R08.L1` (`res:P4.S7.R08.L1`) — Verdict: **minor**
- **Lean evidence**:
  - `EvZero`, `EvCone`, `ModelChange` (`CTSmallCone.lean:146-185`) — STATEMENT-READ.
  - `EvFrame.lean`, `ExistsModel0.lean`, `EvZero.lean`, `EvCone.lean`, `ExistsAdaptedModelSkewPlane.lean`, `ExistsAdaptedModelTwoPlanes.lean`, `EvAdel.lean`, `ModelChangeOf.lean`, `AdelicEstimatesHolds.lean`, `UnitaryFixingVectorPreservesStatement.lean`, `MixABOf.lean`, `ConeLawAB.lean`, `ConeLaw.lean` — READ (`Proof` files PROOF-READ; `EvFrame.lean` PROOF-READ).
- **Findings**:
  - Statements match Lean accurately.
  - **Minor (`L239`, W6/C.2 & Lean syntax)**: Uses bare reserved letters `$t\in\{2,3\}$`, `$\mathsf m(t)$`, `$\mathsf v^{t^2}$` (`t` reserved) and `$b(z)$` (`b` reserved), plus Lean field notation `$H.\iota(z)$`. Also `\LeanRef{GlobalTheory.T.unitary_fixing_vector_preserves}` at `L239` was omitted from the 36-item list in `P4_S7_a.evidence.md`.
- **Exact fix**: Replace `H.\iota(z)+b(z)v_+` by `\iota(z)+\beta_0(z)v_+` and `t` by `\mathsf t`; add `GlobalTheory.T.unitary_fixing_vector_preserves` to `P4_S7_a.evidence.md`.

### 5. `P4.S7.R08.L2` (`res:P4.S7.R08.L2`) — Verdict: **major**
- **Lean evidence**:
  - `ThetaExp`, `EvUniq`, `TwoExp` (`ThetaUniq.lean:107-120,199-208`), `SliceSummable.lean`, `NormLeSum.lean:1-210`, `KerPol.lean:1-200`, `TwoExp.lean` — PROOF-READ.
- **Findings**:
  - Statement matches Lean accurately (clarify `for part (b)` for $H,H'$ at `L248` and orientation $B_{X,W}(\mathsf z_{i_1},\mathsf u_{i_2})=\delta_{i_1 i_2}$ at `L250`).
  - **Major (Proof `L270--280`)**: Step 2 applies Step 1 to `$v_A(\xi,z_1)=\xi(v_+\otimes w_-)+v_-\otimes\iota'(z_1)$ for $(\xi,z_1)\in E\times W_1(F)$` and `$v_B(\xi,y_1)=\xi(v_-\otimes w_+)+\iota(y_1)\otimes w_-$ for $(\xi,y_1)\in E\times X_1(F)$`. This is mathematically wrong: $E\times W_1(F)$ has $F$-dimension $2+2\mathsf d_1 < 2(\mathsf d_1+\mathsf n_1+2)$, omitting all $\mathsf n_1+1$ remaining coordinates of $X(F)\otimes w_-$ (and likewise on the $B$-side), so $(v_A,\dots)$ cannot span $(X\otimes W)(F)$ (`Polar.span` fails!). In Lean (`KerPol.lean:36-46,93,115` and `TwoExp.lean:128-188`), the maps are:
    $$v_A:X(F)\times W_1(F)\hookrightarrow (X\otimes W)(F),\qquad v_A(y,z_1):=y\otimes w_- + v_-\otimes \iota'(z_1),$$
    $$v_B:W(F)\times X_1(F)\hookrightarrow (X\otimes W)(F),\qquad v_B(z,y_1):=v_-\otimes z + \iota(y_1)\otimes w_-,$$
    and orthogonality to $A_\cap=\mathrm{span}_{\A_{F,E}}\{v_+\otimes w_+,\, v_+\otimes\iota'(W_1(F)),\, \iota(X_1(F))\otimes w_+\}$ forces $\langle y,v_+\rangle_X=0$, $\langle y,\iota(X_1(F))\rangle_X=0$ (whence $y=\xi v_+$ for a unique $\xi\in E$ by adaptedness of $H$), and $z_1=0$ (and symmetrically $z=\xi w_+, y_1=0$ for $v_B$).
- **Exact fix**: Rewrite Step 2 (`L270--284`) with $v_A$ on $X(F)\times W_1(F)$ and $v_B$ on $W(F)\times X_1(F)$ and the complete orthogonality reduction against $A_\cap$ (`v_+\otimes w_+`, $\iota(X_1(F))\otimes w_+$, $v_+\otimes\iota'(W_1(F))$).

### 6. `P4.S7.R08.L3` (`res:P4.S7.R08.L3`) — Verdict: **major**
- **Lean evidence**:
  - `CTFub` (`ThetaUniq.lean:230-235`), `CTKernel` (`Kernel.lean`), `IntegrableProdOfBound.lean`, `KerUni.lean:1-170`, `ConstantTermRationalUnipotentInvariant.lean` — PROOF-READ.
- **Findings**:
  - Statement matches `CTFub` and `CTKernel` (clarify universal quantifier $\forall(\mu_N,\mathcal F_N)$ in display of `(a)`).
  - **Major (`L322`, wrong citation & Rule W3 violation)**: Cites `\cref{res:A.4.3}` (which is Hasse norm / Landherr, NOT Fubini's theorem!) and commits a Rule W3 forward reference to `\cref{res:P4.S7.R08.L4}\,(a)` for cocompactness of $N(H')$. Cocompactness of $N(F)\backslash N$ follows in 3 lines directly from Step 1's Eichler parametrization $E_{H'}(z,a_0)^{-1}$ with $a_0=-\theta_0\langle z,z\rangle_{W_1}+\mathsf s$ ($(z,\mathsf s)\in W_1(\A_F)\times\A_F$, fixing $\theta_0\in\cO_E$ with $\theta_0+\sigma(\theta_0)=1$), shifting $z$ and then $\mathsf s$ by rational elements into compact fundamental covers of $W_1(F)\backslash W_1(\A_F)$ and $F\backslash\A_F$.
  - **Minor (`L331`, `L334`)**: `L331` writes `\operatorname{tr}_{E/F}(a_0)` where $a_0\in\A_F$ (should be `\operatorname{tr}_{\A_{F,E}/\A_F}(a_0)`); `L334` can concisely state the Eichler shift by $E_{H'}(z,-\theta_0\langle z,z\rangle_{W_1})^{-1}$ killing $w\in W_1(F)\setminus\{0\}$.
- **Exact fix**: Remove `\cref{res:A.4.3}` and the forward citation to `L4`(a) at `L322`, inserting the direct 3-line Eichler-coordinate cocompactness argument; fix `\operatorname{tr}_{\A_{F,E}/\A_F}(a_0)` at `L331` and add the explicit $w\ne 0$ Eichler killing sentence at `L334`.

### 7. `P4.S7.R08.L4` (`res:P4.S7.R08.L4`) — Verdict: **blocker**
- **Lean evidence**:
  - `UnipEx`, `IwaEx`, `Unfold`, `TateAbs`, `SchInt`, `LineInt` (`ThetaUniq.lean:121-186`), `ConeA`, `ConeB` (`HodgeTateFromSandwich.lean:22-58`), `UnipEx.lean`, `IwaExOf.lean`, `Unfold.lean`, `UnfAbs.lean`, `TateAbs.lean`, `SchInt.lean`, `LineInt.lean`, `ConeEx.lean`, `ConeCore.lean`, `ConeAB.lean` — PROOF-READ.
- **Findings**:
  - **Blocker #1 (`L363`, wrong statement in `(b)(ii)`)**: Introduces an unconstrained unitary character $\nu_0:\A_{F,E}^\times\to\mathbb S^1$ at `L352` and omits the required identifications **$\nu_0=\chi_W^{-1}$** (for $e_A$) and **$\nu_0=\chi_W$** (for $e_B$) in `(b)(ii)`, even writing "independent of ... $\nu_0$". Without $\nu_0=\chi_W^{\mp 1}$, both the unfolding equality and the $\frac{\chi_X(\mathsf t')}{\chi_W(\mathsf t')}\abs{\mathsf t'}_E^{(\mathsf d-\mathsf n)/2}$ Levi law fail (`ConeAB.lean:72,98` uses `χW⁻¹` for `coneA_of` and `χW` for `coneB_of`). Also $I_{11}$ is used at `L366--370` without having been defined in the lemma.
  - **Blocker #2 (`L354--362`, `L382`, unproved non-$K_X$-finite Schwartz claim in `(b)(i)`)**: Claims `cone(\Phi)\in\mathcal S((X_1\otimes W_1)(\A_F))` for *every* $\Phi\in\mathcal S((X\otimes W)(\A_F))$, whereas the proof (`L382`) only proves inner-integral convergence/Schwartzness of $\Lambda(\Psi):=\int_{\A_{F,E}^\times} e(\rho(u(l))\Psi)\,\nu_0(l)\abs{l}_E^z\,d^\times l$ (suppressing $\mathsf k\in K_X$ entirely without establishing continuity of $\mathsf k\mapsto\Weil(\mathsf k,1)\Phi$ in Schwartz seminorms). In Lean (`lineInt_of` + `LineOK.coneI_eq` in `ConeEx.lean:60-78` + `cone_core` in `ConeCore.lean:87-93`), `LineInt` establishes $\Lambda(\Psi)\in\mathcal S$ for all $\Psi\in\mathcal S$, and `cone(\Phi)\in\mathcal S$ is deduced only for **$K_X$-finite** $\Phi\in\mathcal S$ via $\Weil(\mathsf k,1)\Phi=\sum_i c_i(\mathsf k)\Psi_i$ ($c_i\in C(K_X)$).
  - **Major (`L339`)**: Calls the global group $K_X\subset U(X)(\A_F)$ `"the compact-open stabiliser"`, whereas at archimedean places the Cartan stabiliser is compact and non-open; globally $K_X$ is **compact**, not open.
- **Exact fix**: (1) Fix `"compact-open"` $\to$ `"compact"` at `L339`; (2) Split `(b)(i)` cleanly into what Lean proves and Step 2 justifies: the inner $\A_{F,E}^\times$-integral $\Lambda(\Psi)\in\mathcal S$ for every $\Psi\in\mathcal S((X\otimes W)(\A_F))$, and consequently $\mathrm{cone}(\Phi)\in\mathcal S$ commuting with $\lambda$ for every $K_X$-finite $\Phi\in\mathcal S((X\otimes W)(\A_F))$; (3) Add $\nu_0=\chi_W^{-1}$ (for $e_A$) and $\nu_0=\chi_W$ (for $e_B$) in `(b)(ii)`, drop $\nu_0$ from the independence list, and define $I_{11}$ explicitly; (4) Align Step 2 (`L382`) cleanly with `lineInt_of` + $K_X$-finite expansion (`LineOK.coneI_eq`).

### 8. `P4.S7.R08.L5` (`res:P4.S7.R08.L5`) — Verdict: **blocker**
- **Lean evidence**:
  - `SoStab`, `SoEv`, `SoZeroA'` (`ThetaUniq.lean:210-228`), `SoStab.lean`, `SoKill.lean`, `FormSwapZero.lean`, `SoZero.lean` — PROOF-READ.
- **Findings**:
  - **Blocker (`L390` & Proof `L403`, mathematically false statement & argument for $e_A$)**: Claims `$e_A(\Phi)=0$ identically for every $\Phi\in S_o(X,W)$` when $e_A$ satisfies `L1`(b) relative to $I_A(H,H')$. This is false because $v_+\otimes w_-\notin I_A(H,H')=I_0(X,H')\cup\{v_+\otimes\iota'(W_1(\A_F))\}$, so a full-rank matrix $C\in M_{\mathsf n\times\mathsf d}(F_{v_1})$ may satisfy $\tau_1(v_+)^{\mathsf T}C\tau_1(w_+)=0$ and $\tau_1(v_+)^{\mathsf T}C\tau_1(\iota' W_1)=0$ while having $\tau_1(v_+)^{\mathsf T}C\tau_1(w_-)\ne 0$. In Lean (`FormSwapZero.lean:113-146`), `ev_zero` requires $v_+\otimes W(\A_F)\subseteq I$ (holding for single-plane $e_X$ and two-plane $e_B$, NOT $e_A$ — indeed `(c)`/`SoZeroA'` exists precisely because $e_A(\Phi)=0$ requires $e_0(\Phi)\in S_o$).
  - **Major (`L407`, incomplete basis expansion in proof)**: Writes "expanding each standard basis vector $\mathsf e_{i_1}\in F_{v_1}^{\mathsf d}$ as $\beta_{i_1}\tau_1(w_+)+\tau_1(\iota' z_{i_1})$", omitting the essential $\alpha_{i_1}\tau_1(w_-)$ component! On both $\tau_1(w_+)$ and $\tau_1(\iota') z_{i_1}$ ($z_{i_1}\in F_{v_1}^{\mathsf d_1}$), the relations in $\mathcal R$ already vanish under *both* $\tau_1(v_+)$ and $\tau_1(\iota)\mathsf y_0$ individually; only the single column $C\tau_1(w_-)$ can fail to vanish, so a non-trivial combination of the two linearly independent rows $\tau_1(v_+)$ and $\tau_1(\iota)\mathsf y_0$ annihilates $C\tau_1(w_-)$ and hence all columns $C\mathsf e_{i_1}$ (`two_rows` in `FormSwapZero.lean:13-28,203-228`).
  - **Minor (`L399, L401, L403`, W6/C.2)**: Bare reserved letter `\varepsilon` (replace with `\varsigma`) and `s_1` (`\mathsf s_1`).
- **Exact fix**: Replace the false $e_A$ claim in `(b)` (`L390`) with any evaluation $e$ relative to $I\supseteq v_+\otimes W(\A_F)$ (noting specifically single-plane $e_X$ along $H$ and two-plane $e_B$ relative to $I_B(H,H')$), fix `L399--403` accordingly, and insert $\alpha_{i_1}\tau_1(w_-)$ with the complete two-row cancellation argument at `L407`.

### 9. `P4.S7.R08` (`res:P4.S7.R08`) — Verdict: **major**
- **Lean evidence**:
  - `SplitEx`, `CTBigZero`, `CTSmallCone`, `CTBigCone`, `CTSmallZero` (`CTSmallCone.lean:217-268`), `CTBasic` (`PlaneRemovalConfiguration.lean:75-80`), `KFinDataOf.lean`, `ExistsAbsGt.lean`, `ThetaKernelGeneralIdentity.lean`, `GenAnisoOf.lean`, `GenSmallOf.lean`, `IsoActFree.lean`, `Leaves.lean` — PROOF-READ.
- **Findings**:
  - **Major / Deviation (`L414, L427--444`, quantifier order & missing $H$)**: Preamble fixes $(B,G,X,\Weil,\Weil')$ before `(a)--(e)`, making the independence statements in `(b)--(e)` ("$C\in\C^\times$ depending only on $(F,E,\sigma,B,a,\mathsf b,G,G_1,H,H',e)$") ill-scoped relative to Lean, where `X, om, om', om₁, om₁'` are quantified *after* $\exists C\in\C^\times$; moreover `(b)` references $H$ in the dependence tuple without introducing $H$. Also preamble `cone` (`L414--418`) should specify that $K\subset U(X_0)(\A_F)$ is compact and $\mathrm{cone}(\Phi)$ is considered on $K$-finite $\Phi\in\mathcal S$.
  - **Major (`L432, L438, L453`)**: Global stabiliser $K$ mislabelled `"compact-open"` instead of `"compact"`.
  - **Deviation (`L444`, part `(e)`)**: States "its constant-term splitting has $f'_\beta=0$" for all $\Phi'\in\mathrm{PolData}(B,M')$, although `(a)` only stated splitting existence for $\Phi'\in\mathrm{PolData}(B,M')\cap S_o$. Should state explicitly that $(f'_\alpha,0)$ gives the unique constant-term splitting of $I'(\Phi')$ along $H'$ in the sense of `(a)`.
  - **Proof Step 2(iii) (`L476--480`)**: Uses `L5`(b) on $e_B$ and `L5`(c) on $e_A$; once `L5` is repaired, Step 2(iii) matches `GenSmallOf.lean` cleanly.
- **Exact fix**: Move $(G,X,\Weil,\Weil')$ from preamble into `(a)`; state `(b)--(e)` with $\forall X,\Weil,\Weil',\Weil_1,\Weil'_1$ inside $\exists C\in\C^\times$ and introduce $H$ in `(b)`; replace `"compact-open"` by `"compact"` at `L432,L438,L453`; qualify $K$ compact and $\Phi$ $K$-finite in preamble `cone`; refine `(e)` wording at `L444`.

### 10. `P4.S7.R16` (`res:P4.S7.R16`) — Verdict: **major** (or minor; flagged major for missing non-zero hypothesis on $\mathfrak b,\mathfrak c$)
- **Lean evidence**:
  - `LInt2` (`ExistsIsHeckeLOfCompleted.lean:175-179`), `FacNe` (`CTSmallCone.lean:289-293`), `stepFac`, `gauss`, `eps`, `chrW`, `idealVal` (`WeilTensorModels.lean:111-133,552-555`) — STATEMENT-READ.
  - `ConstOfGood.lean:16-34`, `Bridge.lean:173-220`, `ExistsUnitChrWNe.lean`, `FacNeGauss.lean:160-496` — PROOF-READ; `NotIsSplitOfIsInertAt.lean:350-420` — STATEMENT-READ.
- **Findings**:
  - **Deviation (`L503, L527`)**: Both prose (`L503`) and proposition `(b)` (`L527`) omit **non-zero** on the fractional $\cO_E$-ideals $\mathfrak b,\mathfrak c$. Lean `stepFac` and `FacNe` quantify over `(𝔟 𝔠 : FractionalIdeal (𝓞 E)⁰ E)`, the group of non-zero fractional ideals (required so `idealVal` / `v_w(\mathfrak a)` is defined).
  - **Minor (`L503, L508`)**: Prose `L503` writes "base data $B$" instead of "good base data $B$" (needed so $[E:F]=2$ and $F_v\xrightarrow{\sim} E_{w_v}$ along $\tau_v$ at $v\in P$); `L508` should define $v_w(\mathfrak a)\in\Z$ explicitly as the normalized $w$-adic valuation.
  - Formulas (`stepFac`, `eps`, `gauss`, `chrW`, `charL`) and Gauss-sum / $L$-value proofs are completely verified (`N(v)^{c_v}` orthogonality check redone and confirmed exact).
- **Exact fix**: Add "good" to "base data $B$" (`L503`), add "non-zero" to "fractional $\cO_E$-ideals $\mathfrak b,\mathfrak c$" (`L503, L527`), and clarify $v_w(\mathfrak a)\in\Z$ (`L508`).

---

## `\LeanRef{...}` Audit

All 37 unique `\LeanRef` pointers (39 occurrences in `P4_S7_a.tex`) exist in the Lean archive (`0` missing, `0` ambiguous). All are genuine routine verifications (kind (c)) or standard classical reductions paired with explicit citations, **with one omission in `P4_S7_a.evidence.md`**:
- `GlobalTheory.T.unitary_fixing_vector_preserves` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/UnitaryFixingVectorPreservesStatement.lean:13-24`, cited at `P4_S7_a.tex:239`) was missing from the numbered `DELEGATED TO THE FORMALIZATION` list in `P4_S7_a.evidence.md`.
- Wait: `PositivityTheory.ThKF0.exists_frOK`, `splitR`, `splitL` (`EvFrame.lean:21-102`) are now `PROOF-READ` in full; `GlobalTheory.T.unitaryMatrix_eq_prod_quasiReflections` in `rem:P4.S7.R02` (`L123`) is accompanied by explicit mention of the classical unitary Cartan--Dieudonn\'e theorem.

---

## Completeness, Blueprint Rules W1--W12 & C.1--C.4

- **Completeness & Order**: All 5 units (`P4.S7.R01`, `P4.S7.R02`, `P4.S7.R07`, `P4.S7.R08` with `L1--L5`, `P4.S7.R16`) are present in exact file order of `results_part4.jsonl`, with `\label{res:...}`, `\Origin{...}`, and `\Lean{...}`. No Ledger remarks are present or needed.
- **Rules W3 (no forward references)**: Violated at `L322` (`R08.L3` citing `R08.L4`(a)); fixed in repair.
- **Rules W6 / Blueprint C.2 (reserved single letters)**: Bare reserved letters violated at `L239` (`b`, `t`, plus Lean `H.\iota`) and `L399--403` (`\varepsilon`, `s_1`); fixed in repair.
- **Overfull `\hbox`**: One `13.21pt` overfull box at `L172--173`; fixed in repair.
- **Evidence file hygiene**: `P4_S7_a.evidence.md` had stale line count (`487 lines` vs actual `559`), stale build metrics (`pages=24`, `overfull: 0`), truncated Lean relative paths on lines 26--28, 34--35, 46--58, 64--101, and omitted `GlobalTheory.T.unitary_fixing_vector_preserves`; all corrected in `REVIEW RESPONSES`.
