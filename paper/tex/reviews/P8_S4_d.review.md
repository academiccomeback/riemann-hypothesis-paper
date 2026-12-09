# Review of P8_S4_d (unit P8.S4.R27, "The model-place theorem and the built bounds")

Referee pass on `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_d.tex` (writer's draft) and its evidence file.
Build of the draft: `build_section.py ... --name P8_S4_d_ref` gives OK, 25 pages, 0 undefined control sequences,
23 undefined references (other chunks), 8 overfull boxes (max 76pt).

## Unit P8.S4.R27: verdict MAJOR (before repair)

Completeness: the one unit is present, labelled `res:P8.S4.R27`, origin mark F, `\Lean` line with the three
lean_roots (plus the proof root of (B)). It is preceded by the lemma list D1-D7, L1-L6 required by W9 (Split
REQUIRED). The statement of (A) is `JCT.ModelPlaceBuilt2` (root `model_place_built_holds`), the statement of (B)
is `KB.BuiltBounds2Cpt`; both were checked clause by clause against `JCT.IsBuiltPlace`, `D.IsBuilt`,
`D.componentFamilySetting_ofSetting`, `D.IsBaseFrame`, `C6.IsCut0`, `S6.Unram`, `C.HidaSetting`, `C.PlaceData`,
`Sz.Glob`, `Sz.Cfg`, `Sz.Cfg.Ok`, `Sz.IsWord`, `C.GridsOK`, `JCT.LongCut`, `I.OnCut`, `C.HidaSetting.admitted/AdmN`,
`D.AdmAt`, `JC.IsModelPlace`, `MA.HidaSetting`, `C7.LamInterlaces`, `MA.JDecay`, `MA.JAdj`, `MA.JEigen`,
`MA.cutoffEnergyForm`, `MA.chiJ`, `MA.startM`, `MA.sysQ`, `LE.Cut`, `LE.Sys.admitted/size`, `C7.principalHermitianLattice`,
`KB.IsLeadingFormSetting`, `KB.Pl`, `KB.GridsRich`, `C.ThmPPos`, `KB.IntAll`, `KB.dlB`, `JC.ThmPIntPlace`,
`JC.WaveByPlaces`, `JC.HidaCurvatureBarriers`, `JC.LiftBelowTop`, `JC.LiftTopDiag`, `JC.ThresholdsLift`,
`JC.SumFormConcrete`, `TB.Data` (Wb, N0, Nst, PSDOn, IsProb), `C.HidaSetting.mkData/gram/gramLoc/N1/Nhat`, `C.nLoc`.
The definitions D1, D2, D5, D6 were checked against `Hpk`, `Tz`, `inWb`, `UWset`, `Nset`, `ell`, `psi`, `cStd`,
`besselJ`, `B.JF`, `bigCell`, `bcWeight`, `Mdim`, `betaBig`, `B.beta`, `Zhat`, `fvec`, `Dmin`, `Gf`, `OmP`, `B.CCle`,
`B.CkOn`, `Q.FFl/SmoothLev/LeftEq/RightEq`, `D.LevTower`, `D.TowerNormalised`, `Q.CV/capL/uC/mdim/tL`, `M.Par/OK/Ty`,
`Q.IsType`, `Q.CapParam`, `Q.IsPlace`, `NF.Fib/Stab/muZ`, `MA.Qset/mu0/dens0/Gq/ip0/ipA/smSub/toSm/wq`, `MA.SS`,
`MA.l0A/m0A/xA/S12/S4/t11..t22/QQr`, `MA.nabA`, `MA.hatSet/bddSet`, `P.CutMP.trJ/IsFrame/IsGauge/IsGaugeQQ`.
Everything not listed in the findings below agrees with the Lean (indices, exponents $2(\mathsf n-2a-2)$ and
$2(\mathsf n-2l-1)$, sign $(-1)^{\mathsf k-l-1}$, $d_i=\rd_E^{2\nu(i,1)}\rd_E\mathsf g^3/2$, $N_{\rm top}=20(\mathsf r+1)$,
all quantifier orders in (B1')-(B5'), $c_{\rm mod}=\sigma_{\rm mod}=1$).

Proof of (A): the assembly `modelPlaceBuilt3_of_leavesQQ` (read in full) and `modelPlaceBuilt2_of_3` agree with
the written derivation of (M1)-(M6), including $C_{\rm pl}\ge1$ and the use of the long cut for $Y^-<Y^+$
(Lean: `hlt`), the eigen-relation via `trJ_congr`, `trJ_smul`, `prod_lamCfg`, and (M5) via `EnergyTr`, `trJ_foldr`,
`CutTr`, `EnergyReal`. I redid: the invariance of the leading minors under $U_W(z)N\times NU_W(z')$; the minors of
$\widehat Z$ at the big-cell point ($\widehat Z=\mathrm{diag}(c_0,\dots,c_{\mathsf r-1},\zeta)$, which needs the section
property); $w=w_0\prod\abs{c_l}^{-2}$; the interlacing inequalities of L5(ii) case by case from `Sz.Cfg.Ok`;
the sign bookkeeping $s_l^{\,s}=(-1)^{s(\mathsf k-(l+1))}$ and $C^{\rm mod}$ built from $s_l\,Q^{\rm mod}$ (linear in $Q$).
Proof of (B): `PBASM.core` read in full; Steps 1-3 agree with it (cut-offs `cutN`, constants
$\max(c_1,\dots,c_8,28e)$, $\Lambda'$ explicit, limits by `psd_of_tendsto`, `integral_formula_passes_to_limits`,
`PBA.limit_closed`).

Pointers of kind (c): all 16 checked with sig/src. Correct and routine: `JF_cutF`, `regularity_smooth_forms_holds`,
`coefficient_vector_preserves_form` (argument written in the text), `isBuiltPlace_mono3`, `Gauge.GC.intw_mul`,
`En.parseval`, `En.foldRev_of` (its one non-routine input, commutation of $C(Y)$, $C(Y')$, is justified in the text
by centrality), `Final.ma_modelFrameAn` (states more than used; the used conjunct is routine),
`eigenvalue_configuration_interlaces`, `prod_lamCfg`, `admissible_in_truncation_holds`,
`level_system_admissible_size`, `trJ_congr`, `trJ_smul`, `trJ_foldr`. `cutTr_Gf_gq`: see F2.

Ledger remarks: each names a real argument (elliptic regularity of Bessel transforms, normal form of the actual
transfer matrix, gauge construction, decay and adjointness transfer, square-integrability at a built place,
reality of the energies, the local statements of (B)), with dominated sizes from 8 to about 1000 declarations;
none is a routine verification, and none could be reconstructed from the Lean within this chunk. The centrality of
the Capelli determinant, quoted only from the Lean, is a classical input (A.6.7), see F15.

### Findings

**F1 (major) L1 and L3 state stronger results than the Lean: a hypothesis is missing.**
Evidence: the Lean statements behind L1(i) second part, (ii)-(v) and L3(ii), (iii) (`P.CutMP.RegFF3`, `CVPresFF`,
`BesselEigen`, `CutTr`, `En.BesselFoldBuilt`, `EnergyTr`, `EnergyReal`) all assume `BuiltOW Cc S ...`, i.e.
`IsBuiltPlace` together with `∀ v, (S.G.place (S.pl v)).Ok`, `Sz.IsWord S.G.k S.de`, `Sz.IsWord S.G.k S.de'`.
The printed L1 and L3 assume only "built with constant $C\ge C_1$ (resp. $C_3$)".
Fix: add "in which every configuration is admissible and $\delta,\delta'$ are words" to both statements (as in L4).

**F2 (major) The section $\mu_{\rm sec}$ is undefined, and the pointer for $G_f(g_{c,\zeta})$ hides its only input.**
Evidence: `B.RealPlaceData.sec : IsSection k r z z' μsec`, and `IsSection` = smooth on $\{\abs\zeta^2>\mathsf T\mathsf T'\}$,
$\mu_{\rm sec}(\zeta)^*H_b\mu_{\rm sec}(\zeta)=H_b$, $\langle\mu_{\rm sec}(\zeta)z',z\rangle_H=\zeta$. D1(c) says only
"a section of the big cell" and the Ledger lists it as not unfolded. `cutTr_Gf_gq` uses `D.sec.2` (the identity
$\langle\mu_{\rm sec}(\zeta)z',z\rangle=\zeta$); the text's sentence says the computation uses "$T(z_v)=\mathsf T$,
$T(z'_v)=\mathsf T'$". Fix: unfold `IsSection` in D1(c); state the computation ($\widehat Z(g_{c,\zeta})=
\mathrm{diag}(c_0,\dots,c_{\mathsf r-1},\zeta)$) with the section property in L1(iii).

**F3 (major) "Gauge for the transfer matrix" rests on an undefined notion with a wrong cross-reference.**
Evidence: D6(d) refers to "radial families $\Phi$ (\cref{rem:P8.S4.R27.L3.ledger})"; that remark does not define them.
Lean `P.CutMP.IsGaugeQQ` quantifies over `Gauge.FamR` families (domains $D(c)$ open, stable under the last-level
stabilisers, containing $\mu_Z(\zeta)$, each $\Phi(c,\cdot)$ in the last-level class), and the transport is
`Gauge.rawR`: $(|\zeta|^2-\mathsf T\mathsf T')^{(\mathsf k-1)/2}\langle\Phi(c,\mu_Z(\zeta)),e_\rho(\zeta)\rangle$,
not the transport of D6(c) as the proof of L2 says ("defined as in D6(c)"). The notion enters the statements of L2
and L4. Fix: define radial families and their transport in D6(d) following `FamR`, `rawR`, `Q.FamFF`, `Q.IsDom`.

**F4 (major) (B5') is not stated.**
Evidence: `JC.SumFormConcrete S C₄` ends in `crystallineComparison.SumForm S.base ε i s w Mv`, a 6-line statement
(a probability vector $\theta$ on $\mathcal W_b(\mathrm{cnt}(w)+5s)$ with $\sum_{t\in S}\re N^\ast(\eta,i,s,w,\mathcal P,\kappa;t,t)
\le M\sum\theta(w')N_0(\eta,i-s,w',\mathcal P,\kappa)$ for $S$ inside a coset of the period lattice of block
$(i-s+1,s)$). The draft prints only "the sum-form statement of Theorem A (P8.S3.R05) holds", and that attribution is
not supported (the roots of P8.S3.R05 are `TheoremAAfter`, `DomMin`; `SumForm` is used by `EstBlockOfSumForm`).
Fix: unfold `SumForm` in (B5').

**F5 (major, not repairable in this chunk) The proof of (B) uses a later result.**
Evidence: `rhq path Formalism.FourierDecayAlt.Final.pb_builtBounds2Cpt Formalism.FourierDecayAlt.P.germ_rate`:
length 9, through `built_bounds_compact_of_head_top`, `germ_rate_bound`, `germ_rate_lower_bound`, `germ_at_place`,
`FormNormSumIdentities.germPlace_of`, `germ_expansion_applies`. `germ_rate` is the Lean root of P8.S4.R30, which
follows P8.S4.R27 in `results_part8.jsonl` (section order R12, R16, R21, R27, R30, R07, R31). W3 forbids this.
Part (A) does not reach `germ_rate` (rhq: NO PATH; not evidence of absence, but the assembly of (A) was read).
Fix (editors): move P8.S4.R30 before P8.S4.R27 (R30 has no deps on R27) and re-run the order check; add R30,
R12, R16, R21 and P8.S3.R05 to the deps of R27.

**F6 (minor, pervasive) W7: Lean identifiers in running text; evidence notes in print.**
The proofs of L1-L4 and of the theorem contain dozens of `\texttt{...}` Lean names outside `\Lean` lines and
`\LeanRef` pointers ("statement \texttt{GTKap}, proved by \texttt{gauge\_kappa\_holds}", "This is the proof of
\texttt{beta\_frame\_identity\_holds}, read", the chain of reductions of Part (A), the constant of
\texttt{JfSmoothDS}, \texttt{GEqs}, etc.), and the Ledger remarks open with "Proof-read: ..." lists, which are
evidence for the editors. They also cause most overfull boxes. Fix: remove from proofs (the mathematics stays);
Ledger remarks keep only the unexplained argument and its Lean entry point; evidence lists stay in the evidence file.

**F7 (minor) Remark after D6 overstates the link with Lemma E.**
`MA.LemmaEModel` assumes, besides `HidaSetting`, `JDecay`, `JAdj`, `JEigen` at order $2N_{\rm tot}+2$, also
$\mathsf r+1\le N_{\rm tot}$ and $C_6(\mathsf kN_{\rm tot}(\mathsf r+1)^2+N_{\rm tot}^2(\mathsf r+1)^2)\le\beta-\alpha$.
"(M1) to (M4) are exactly the hypotheses of Lemma E" is false. Fix: say which hypotheses they are and what remains.

**F8 (minor) "the wall" is used in (B3')-(B5') but not defined.**
Lean: `S.base.Wall = (wall S.pts S.Ntop).subtype S.AdmN`. Since every letter point of a word of $\mathcal W_{\mathcal S}$
lies in $\mathrm{nodes}_v\cup(\mathrm{nodes}_v+1)$ and its length is $\le N_{\rm top}$, the wall is all of $\mathcal W_{\mathcal S}$.
Fix: define it in D7(c) with that observation, and write $w\in\mathcal W_{\mathcal S}$.

**F9 (minor) Notation clashes (W6).** $\mathfrak c$ is both the cut function (D5(e), D6(e), Theorem (A)) and the
configuration $\mathfrak c_v$ (D3); $Y$ is both the spectral parameter and a finite set of points (L6, D7, (B1')-(B5'),
conventions remark); $T$ is both a level tower and a finite subset of $E$ in (B4')(i). Fix: cut function
$\mathfrak h$; finite sets of points $\mathcal P$; finite subset of $E$ called $V_0$.

**F10 (minor) Undefined domains in L1.** "positive part $\Omega^{+}$ of the radial domain" (L1 proof) and "the open
domain of the radial coordinates" (L1(v)); Lean `Q.OmPlus` = $\{D_l\ne0\ (l\le\mathsf r),\ G_f>0\}$ and `JF.Om` =
$G\cap$ `OmPlus`, i.e. $G\cap\Omega$. Fix: write $G\cap\Omega$ / $\Omega$.

**F11 (minor) D5(b) misdescribes a model level.** The data fields of `R.LevelData` are $p_l,\bar p_l,c_l^{\pm1},
\bar c_l^{\pm1},\zeta^{\pm1},\bar\zeta^{\pm1},\mathsf G^{\pm1},\nabla,\nabla^*$ and the number $\mathsf T\mathsf T'$
(`MA.IsModelLevel` fixes exactly these); $\kappa(h)$ and $SS_{l'}$ are not fields. Fix wording.

**F12 (minor) Small inaccuracies in D1, D3, D4, D7.** D1(e): the Bochner convention for $\beta$ is not stated
(`betaBig` is a Bochner integral over all of $\C^{\mathsf r}\times\C$ with weight $0$ off $\abs\zeta^2\ge\mathsf T\mathsf T'$).
D3(a): "positive integers $\mathsf g_1,\mathsf g_2$" (they are natural numbers; positivity is (B1)). Remark D4.RR:
$b(p)$ also contains powers of $\pi$ (`D.bSt`). D7(b): the Lagrange coefficients are not defined (`F7.lagCo y j =
∏_{i≠j}(y_j-y_i)^{-1}`). D7(c): gram is restricted to "points of level $\le\mathsf r+1$" (Lean: all points, $0$ for
$i>\mathsf r+1$); in $\widehat N$ the local points are $\sigma_v(h)$. Fix each.

**F13 (minor) L2, Step 4 misdescribes the formal passage.** `gauge_construction_of_truncation` passes from the
radial space (functions on the last level group) to radial families, which gives the transfer-matrix property on
radial families; the Capelli property (`jdg_gauge_of_core`) passes from $\mathcal F(\Omega)$ to the radial family of
restrictions by the chain descent. The draft says the passage is "from radial families to functions in
$\mathcal F(\Omega)$". Fix wording.

**F14 (minor, density) The main line of (B) is thin at Step 2.** The local statements (local plane-wave, lift and
top bounds) carry Step 3 but are only named. Lean `KB.WaveLoc`, `KB.LiftLoc`, `KB.TopLoc` are short
block-positivity statements at one place. Fix: state them (statement-read), keep their proofs in the Ledger.

**F15 (minor) Classical input cited only through the Lean.** Centrality of the Capelli determinant (L1(ii), (iv),
L3(ii)) is quoted from `capelli_rho_commute` "statement-read"; it is Capelli's theorem (Appendix A.6.7). Fix: cite A.6.7.

**F16 (minor, format) 8 overfull boxes (max 76pt)**, mostly from `\texttt` names (F6) and long inline formulas. Fix
with F6 and line breaks.

### Not repairable here
F5 (order of P8.S4.R27 and P8.S4.R30 in the results file; an editors' action).

## Repair (done by the referee in place)
F1-F4 and F6-F16 repaired in `P8_S4_d.tex` (each change re-checked against the Lean named in the finding); one line
per finding in "REVIEW RESPONSES" of the evidence file. F5 left to the editors (results-file order). Final build
under the name P8_S4_d: OK, 26 pages, 0 undefined control sequences, 0 multiply defined labels, 24 undefined
references (other chunks, Appendix A), 1 overfull box (13pt).
