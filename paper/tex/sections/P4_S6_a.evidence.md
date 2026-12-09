# Evidence for P4_S6_a (units P4.S6.R01 and P4.S6.R04, with helper lemmas P4.S6.R04.L1--L7)

Chunk 1 of 2 of Part IV, Section 6 ("Theorem K: local matching").
Body file: [P4_S6_a.tex](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P4_S6_a.tex).
Census sources: `audit_C11#C11-R28` (`P4.S6.R01`), `audit_C11#C11-R29` (`P4.S6.R04`).

---

## Lean declarations read

### Definition P4.S6.R01 (`res:P4.S6.R01`)
- `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.At`, `HasExp`, `Base`, `Base.IsGood`, `Spc`, `Spc.IsHerm`, `Spc.IsSkew`, `Model`, `Model.IsGauss`, `Model.Pol`, `Model.SoLoc`, `Model.So`, `Geo` (`314-329`), `Chars` (`332-341`), `Geo.IsGood` (`360-371`), `Chars.Good` (`372-373`), `Chars.IsGood` (`374-387`), `IsTriple` (`388-394`), `RealMaps` (`397-406`), `FinMaps` (`409-418`), `RealQuot` (`425-432`), `IsRealMaps` (`433-447`), `IsZetaAt` (`448-457`), `IsFinMaps` (`458-471`), `PolMatch` (`474-482`), `Match` (`483-490`), `IsConst` (`491-492`), `IsMatched` (`493-497`) (`Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean:1-606`) — **STATEMENT-READ** (all definitions/structures read in full).
- `GlobalTheory.ThK.PolData`, `PolConst` (`Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean:39-41, 106-109`) — **STATEMENT-READ**.
- `GlobalTheory.WeilM.schA`, `SB`, `ActsD`, `Acts`, `IsUSplitting`, `adeleClass` (`Development/AbelianVarietyTheory/Definitions/Divisors/HilbertNinetyQuotientHomEqIff.lean:1-491`) — **STATEMENT-READ**.
- `GlobalTheory.SplitFlip.omA`, `omB`, `invT`, `shellSet`, `shell`, `shellSum`, `bigF`, `smallF`, `bigP`, `smallP` (`Development/AbelianVarietyTheory/Definitions/Divisors/RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:140-250, 540-745`) — **STATEMENT-READ**.
- `GlobalTheory.LFun.UnrAt`, `UnrOff`, `IsHecke`, `charL` (`Development/AbelianVarietyTheory/Definitions/Foundations/NotIsSplitOfIsInertAt.lean:240-420`), `GLintEqKOAndPrincEqKOne.IsSplitBasis` (`350-450`), `GenusMassVolumes.IsCMExt` (`1-45`) — **STATEMENT-READ**.

### Helper Lemma P4.S6.R04.L1 (`res:P4.S6.R04.L1`)
- `PositivityTheory.RL.even_im_hermitian_sub` (`Development/WeilBound/CoreStatements/GaussianSeminormBounds/RealSeminormFiltration/RLParity.lean:52-72`) — **PROOF-READ** (full file `1-75`).
- `PositivityTheory.RL.Frame.diag_ex` (`88-129`), `frame_conj` (`130-216`), `PositivityTheory.RL.frameEx` (`223-250`) (`Development/WeilBound/CoreStatements/GaussianSeminormBounds/RealSeminormFiltration/RLFrame.lean:1-251`) — **PROOF-READ** (full file).

### Helper Lemma P4.S6.R04.L2 (`res:P4.S6.R04.L2`)
- `PositivityTheory.RL.Der.evI_half_trace` (`281-292`), `hl_deriv` (`171-211`), `schr_pure` (`302-321`), `PositivityTheory.RL.derEx` (`328-353`) (`Development/WeilBound/CoreStatements/GaussianSeminormBounds/RealSeminormFiltration/EvIHalfTrace.lean:1-356`) — **PROOF-READ** (full file).
- `PositivityTheory.RL.actsLaws` (`Development/WeilBound/CoreStatements/GaussianSeminormBounds/RealSeminormFiltration/RLActs.lean:1-158`) — **PROOF-READ**.
- `PositivityTheory.RL.Fock.Heis.eq_zero_of_neg` (`406-429`), `vac_iff` (`465-482`), `exists_vac` (`485-541`), `vac_unique` (`542-548`), `exists_fockMap` (`549-610`), `tw_J` (`936-939`), `herm_frame` (`950-974`), `exists_heis` (`1017-1106`), `fockEx` (`1133-1141`), `vacLine` (`1142-1184`) (`Development/WeilBound/CoreStatements/GaussianSeminormBounds/RealSeminormFiltration/RLFock.lean:1-1187`) — **PROOF-READ** (complete `1-1187` read across turns).
- `GlobalTheory.RealLift.heisOp`, `IsFrame`, `Framed`, `IsFockMap`, `SD`, `SA`, `ActsLaws`, `DerEx`, `FockEx`, `VacLine`, `GenEx` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/IsFockMap.lean:1-245`) — **STATEMENT-READ**.
- `PositivityTheory.ThKEnd.Comp.PR.polRange_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/EigenKilling/PolRange.lean:97-165`), `mulX_mem_span` (`64-66`), `tens_top_heis` (`72-85`) — **PROOF-READ** (full file `1-166`).
- `PositivityTheory.KRealA.i_fockex` (`78-79`), `i_vacline` (`80-81`), `i_polrange` (`82-83`) (`KRealAsm.lean`) — **PROOF-READ**.

### Helper Lemma P4.S6.R04.L3 (`res:P4.S6.R04.L3`)
- `PositivityTheory.ThKR.localLift_holds` (`Development/WeilBound/ThetaLifts/Reductions/LocalLift.lean:153-229`) — **PROOF-READ** (full file `1-230`).
- `PositivityTheory.ThKR.LL.norm_exp_sub_le` (`NormExpSubLe.lean:22-30`), `iso_of_integral` (`37-41`), `iso_big` (`185-188`) (`Development/WeilBound/ThetaLifts/Reductions/IsoOfIntegral.lean:1-217`) — **PROOF-READ**.
- `PositivityTheory.ThKR.sympl_of_mem` (`21-25`), `scalar_lie` (`26-146`), `mid2` (`152-243`), `main2` (`256-415`) (`Development/WeilBound/ThetaLifts/Reductions/SymplOfMem.lean:1-420`) — **PROOF-READ**.
- `PositivityTheory.RL.Up.char_lie` (`39-99`), `real_form_trace` (`122-176`) (`RLLieC.lean:1-179`); `PositivityTheory.RL.lieScalar`, `lieSecond` (`TraceBlocks.lean:1-460`); `PositivityTheory.RL.Up.fock_eq` (`152-216`), `sw_fock` (`249-262`), `PositivityTheory.RL.lieFirst` (`269-290`) (`RLLieH.lean:1-293`); `LieScalar2.lean:1-164` — **PROOF-READ**.
- `PositivityTheory.RL.genEx` (`471-501`), `lineEx` (`502-571`), `kLine` (`572-606`) (`RLLines.lean:450-609`) — **PROOF-READ**.

### Helper Lemmas P4.S6.R04.L4--L7 (`res:P4.S6.R04.L4` -- `res:P4.S6.R04.L7`)
- `Formalism.BasicNotions.TH.Ix`, `Mat`, `Jm`, `upq`, `sameBlock`, `posC`, `Eab`, `IsLieAct`, `wtSub`, `hwSub`, `IsHW`, `KStable`, `Ln`, `Pol`, `lineSign`, `linePos`, `lowB`, `raiB`, `omE`, `omAct`, `fockAct1`, `fockAct2`, `plusPart`, `minusPart`, `homog`, `cPair`, `shiftNu`, `degW`, `JointShape` (`Formalism/LocalRingCardinality/DataTheta.lean:1-479`) — **STATEMENT-READ**.
- `fock_joint_multiplicity` (`Formalism/PeriodIntegrals/OrbitalBoundsConclusion/FockJointMult.lean:4-5`), `fock_degree_one` (`FockOneDeg.lean:11-18`), `harmonicSplitting_holds` (`FockHarmSplit.lean:3-4`) — **STATEMENT-READ** (signatures verified; classical Fock Howe--Kashiwara--Vergne theorems in Part III / Appendix `A.5.11`).
- `ReciprocityTheory.ThetaSummability.Real.RealData`, `RealData.Hyp` (`ReciprocityTheory/ThetaSummability/RealCoinvariants/Numbers.lean:1-57`) — **STATEMENT-READ**.
- `PositivityTheory.KReal.IsLie`, `GlK`, `KSt`, `HwK`, `genG`, `casK`, `casW`, `StarK`, `AdjK`, `Side`, `ThC`, `thMkC`, `thAct`, `CombOK`, `PairData` (`CoreDefs.lean:1-161`) — **STATEMENT-READ**.
- `CoreShape.lean:1-194`, `exists_blk` (`10-49`), `pair_of` (`69-84`), `pair_pos` (`101-114`), `pair_neg` (`115-128`) (`CorePair.lean:1-131`), `CoreDelta.lean:1-311`, `CoreGraph.lean:1-292`, `proj_gen` (`CoreProj.lean:85-98`), `nontrivial_of_pair` (`CoreNonv.lean:160-239`) — **PROOF-READ**.
- `charSplit`, `polChi_small`, `th_small`, `th_plus1`, `th_next` (`CoreSplit.lean:1-132`), `th_gen_harm`, `gen_oneDeg`, `exists_gen` (`CoreGen.lean:1-169`), `root_of_hw` (`CoreRoot.lean:1-139`), `supp2` (`CoreSupp.lean:1-383`) — **PROOF-READ**.
- `casW_eq`, `casW_root` (`CoreCasW.lean:1-142`), `extreme`, `comb_pos`, `comb_neg`, `nm_facts`, `la_eq`, `combV`, `combV'` (`CoreComb.lean:1-385`), `star_th` (`CoreStar.lean:77-167`) — **PROOF-READ**.
- `cas_one` (`CoreCasA.lean:72-200`), `filtX_perm`, `wordX_comm` (`CoreCasB.lean:103-165`), `cas_tensor` (`CoreCasC.lean:56-187`), `cas_bound` (`CoreCas.lean:12-148`), `cas_bound_gl` (`CoreCasGl.lean:158-229`) — **PROOF-READ**.
- `side_of` (`CoreSide.lean:159-212`), `quot_of_local` (`19-87`), `local_of` (`143-559`), `common_quot` (`583-714`) (`CoreMain.lean:1-717`), `coreLM` (`CoreLM.lean:14-31`) — **PROOF-READ**.
- `PositivityTheory.KRealA.scalarEnd_of` (`78-100`), `onePlaceD` (`111-142`), `onePlace` (`143-155`) (`KRealAsmOne.lean:1-158`) — **PROOF-READ**.
- `PositivityTheory.KReal.isAlgebraic_of_rank_le` (`14-37`), `schur_countable` (`38-58`) (`Tensor.lean`) — **PROOF-READ**.

### Theorem P4.S6.R04 (`res:P4.S6.R04`)
- `GlobalTheory.ThK.KReal` (`Development/AbelianVarietyTheory/Definitions/Divisors/MatchingOfParts.lean:28-31`) — **STATEMENT-READ**.
- `PositivityTheory.KReal.dense_countable` (`59-64`), `one_op_fin` (`93-106`), `map_mem_of_one_op` (`107-128`), `tensorIrr` (`131-166`) (`Tensor.lean:1-169`) — **PROOF-READ**.
- `UpperTheory.Reformulated.B.DYhd6.main` (`Development/AutomorphicArithmetic/IntegralCasts/CapelliIdentities/SpectrumNonemptyOfCountableRank.lean:68-140`) — **PROOF-READ** (reduces via `spectrum_nonempty_of_countable_rank` to classical `jacobson_density`).
- `GlobalTheory.ExpAct.expAct_fock` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/WeakExponentialActionOnFockVectors.lean:1-212`) — **PROOF-READ**.
- `PositivityTheory.KRealA.incM_map_piInf` (`27-31`), `hasExp_div` (`32-45`), `map_sumPl` (`60-65`), `i_tensirr` (`68`), `i_locfin` (`70`), `i_expact` (`72`), `locFin_fock1` (`157-161`), `locFin_fock2` (`162-166`), `isLift_fock1` (`167-174`), `isLift_fock2` (`175-182`), `exp_equiv` (`138-147`), `side_quot` (`201-238`), `side_wlie` (`248-265`), `side_wcpt` (`266-287`), `kReal_of_lie` (`292-385`) (`KRealAsm.lean:1-388`) — **PROOF-READ**.
- `PositivityTheory.ThKR.kReal'` (`Development/WeilBound/ThetaLifts/Reductions/KReal.lean:6-9`) — **PROOF-READ**.

---

## Sketch vs Lean Disagreements (and Resolutions)

1. **`v_1 \in P` is not assumed in Lean**: Neither `Base.IsGood` (`WeilTensorModels.lean:350-357`) nor `Chars.IsGood` (`374-387`) assumes $v_1\in P$; instead they require an embedding $\tau_1:E\to F_{v_1}$, $v_1\notin T_X$, and that the rational prime below $v_1$ splits completely in $E$ (noting `P4_S6_b.tex` line 5 uses informal prose suggesting $v_1\in P$). `P4_S6_a.tex` follows Lean verbatim in `res:P4.S6.R01`.
2. **Purely archimedean conditions `At (evI F)` and `HasExp`**: In `WeilTensorModels.lean:70-71, 114-116`, `At (evI F) z` means vanishing finite-adèlic component, and `HasExp` specifies infinity types only on purely archimedean idèles $z$ ($z_{\mathrm{fin}}=1$). `P4_S6_a.tex` states these exact predicates.
3. **`RealQuot` carries no topology/continuity assumption**: `WeilTensorModels.lean:425-432` requires only $\C$-linearity on $\mathcal S(F_\infty^{\mathsf n(a+a')})$, surjectivity of the restriction to $\mathrm{Pol}(M)$, vanishing on $\mathcal L_\infty(V)$-derivatives (`ActsD`) on $\mathrm{Pol}(M)$, and invariance under $K_{V,\infty}$-actions (`Acts`) on $\mathrm{Pol}(M)$. `P4_S6_a.tex` follows Lean verbatim (note this aligns directly with chunk 2's construction in `P4_S6_b.tex`).
4. **Even integer `(a - a')/2` and split frames on `IsZetaAt` vs `SoLoc`**: Because `Geo.IsGood` assumes `Even (a + a')`, $(a-a')/2$ is an exact integer (agreeing with Lean's truncated natural division). In `IsZetaAt` (`448-457`), $\iota$ and $\iota'$ use the split bases `G.V.bas v`, `G.V'.bas v`, `G.W.bas v`, and `bigP` (`RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:707-715`) evaluates at $g[I_a\ 0](h^{-1})^{\mathsf T}$ via `invT` (matching `P4_S6_b.tex:124`), whereas `Model.SoLoc` (`275-277`) uses `IsLinBar` with identity frame matrices.
5. **No real metaplectic axiom (`A.5.13`)**: Although `blueprint.md` and `P4.S6.R04`'s census sketch suggest invoking `RealMetaplecticRepresentation`, `PositivityTheory.ThKR.localLift_holds` (`LocalLift.lean:153-229`) constructs the real metaplectic Schwartz operator explicitly via Fourier--quadratic kernels without axioms, and `P4_S6_a.tex` follows this constructive proof in `res:P4.S6.R04.L3`.
6. **Reserved letters (`C.2`) and unification with chunk 2 (`P4_S6_b.tex`)**: Globally reserved symbols (`x,\eps,b,a,m,k,t,n,f,r,o,q,d,u,u_0,j`) are never reused as generic dummy variables (retaining only the fixed `Geo` parameters $a,a',p,q$ and `Base` characters $m_\alpha,m_\beta$ to match `P4_S6_b.tex`). The index notation $\mathrm{Ix}_{\mathsf r,\mathsf s}=\{0,\dots,\mathsf r-1\}\sqcup\{0,\dots,\mathsf s-1\}$ (elements $i^+,j^-$) renders Lean's `Fin r ⊕ Fin s` ($0$-indexed) verbatim without index shifts.

---

## Extra Dependencies Used (beyond `P4.S6.R01.deps = ["P4.S1.R01", "P4.S1.R02", "P4.S1.R03", "P4.S1.R06"]` and `P4.S6.R04.deps = ["P4.S1.R03"]`)

- Within chunk 1, `res:P4.S6.R04` depends on `res:P4.S6.R01` (for the full unpacked definitions of `IsTriple`, `Geo.IsGood`, `Chars.IsGood`, `Pol`, `RealQuot`, `IsRealMaps`), on `res:P4.S1.R01` and `res:P4.S1.R02` (CM extension properties, standard $\psi$, Cartan/Gram matrices), and on `res:P4.S6.R04.L1`--`res:P4.S6.R04.L7`.
- In addition, `res:P4.S6.R04.L4` and `res:P4.S6.R04.L5` invoke the classical Fock joint-multiplicity, harmonic degree-one, and harmonic splitting theorems of Howe duality (\cref{res:A.5.11}: Howe 1989; Kashiwara--Vergne 1978, formalized in Formalism as `fock_joint_multiplicity`, `fock_degree_one`, `harmonicSplitting_holds`), and `res:P4.S6.R04` Step 3 invokes Jacobson's density theorem (formalized in `UpperTheory.Reformulated.B.DYhd6.main`).

---

## STATEMENT PASS (`P4.S6.R01`, tagged `Ready C`, and `P4.S6.R04`, tagged `Ready B`)

| Lean identifier | Unfolded mathematical meaning in `P4_S6_a.tex` |
|---|---|
| `Base.IsGood` | CM extension $E/F$ ($E/\Q$ Galois, $\cO_E/\cO_F$ unramified), standard continuous $\psi:\A_F/F\to\mathbb S^1$, inert primes satisfy $2\notin\fp_v$, $N(v)>3$, $\psi_v$ unramified, and $\psi_v$ unramified on $P$ (`P4.S6.R01`~(a)) |
| `Geo`, `Geo.IsGood` | Ranks $a'<a$, $2\mid(a+a')$, $m_\alpha(w)-m_\beta(w)>a+a'$, $2(p+q)+1<(a-a')/2$, $2(p+q)+1<a'$; Hermitian $V,V'$ of signatures $\sig{a-p}{p},\sig{q}{a'-q}$ and skew-Hermitian $W$ of signature $\sig{a+a'-(p+q)}{p+q}$ with Cartan involutions, self-dual lattices, $P$-frames / split bases, and good Schr\"odinger models $M,M'$ (`P4.S6.R01`~(b)) |
| `Chars`, `Chars.IsGood`, `Chars.Good`, `IsTriple` | Unitary Hecke characters $\alpha,\beta$ of $E$ with $\alpha|_{\A_F^\times}=\eta_{E/F}^{a'}$, $\beta|_{\A_F^\times}=\eta_{E/F}^a$, infinity types $m_\alpha,m_\beta$, disjoint $S_0,Q$, $T_X=S_0\cup Q\subseteq P$, ramification of $\nu=\alpha/\beta$ at $T_X$ and unramifiedness elsewhere, good place $v_1\notin T_X$ over a completely split prime, plus unitary Schr\"odinger Weil representations $\Weil,\Weil'$ (`P4.S6.R01`~(c)) |
| `Model.Pol`, `PolData`, `Model.SoLoc`, `Model.So` | Smallest $\C$-subspace containing Gaussian vacua and stable under purely archimedean Heisenberg derivatives (`Pol`), its finite-place tensor span (`PolData`), local full-rank-support space $\mathcal S_{o,\tau}$ at $v$, and global tensor span $S_o$ (`P4.S6.R01`~(d)) |
| `RealMaps`, `FinMaps`, `RealQuot`, `IsRealMaps`, `IsZetaAt`, `IsFinMaps` | Archimedean maps $R=(\Pi_\infty,p_\infty,p'_\infty)$ killing $\mathcal L_\infty(V),\mathcal L_\infty(V')$-derivatives, invariant under $K_{V,\infty},K_{V',\infty}$, commuting with $\mathcal L_\infty(W),K_{W,\infty}$, with non-zero irreducible $\Pi_\infty$; finite-place maps $R_f=(\Pi_v,p_v,p'_v)_v$ matching spherical vacua off $T_X$ and zeta-integral identity `IsZetaAt` on $T_X$ (`P4.S6.R01`~(e)(i)--(ii)) |
| `PolMatch`, `Match`, `IsConst`, `PolConst`, `IsMatched` | Polynomially matched pairs $(\Phi,\Phi')$ in tensor product $\Pi_\infty\otimes\bigotimes_{v\in T'}\Pi_v$, archimedean Schwartz limits with $\Phi'\in S_o$ (`Match`), and proportionality constants $c\in\C$ for theta integrals $I(\Phi)=c\,I'(\Phi')$ (`P4.S6.R01`~(e)(iii)) |
| `IsRealMaps`, `KReal` | Existence of an archimedean matching datum $R=(\Pi_\infty,p_\infty,p'_\infty)$ for every admissible complementary triple $(B,G,X,\Weil,\Weil')$ (`res:P4.S6.R04`) |

No Lean identifier remains in any printed statement.

---

## DELEGATED TO THE FORMALIZATION (routine verifications of kind (c))

Exact 1-to-1 list of all `13` unique `\LeanRef{...}` declarations appearing in `P4_S6_a.tex`:

1. `PositivityTheory.RL.Der.evI_half_trace` — **PROOF-READ**; $\operatorname{tr}_{F_\infty/\R}(\operatorname{ev}_\infty(1/2)\, S) = \frac{1}{2}\operatorname{tr}_{F_\infty/\R}(S)$ from $\mathrm{ev}_\infty(1/2)+\mathrm{ev}_\infty(1/2)=1$ (`res:P4.S6.R04.L2`~(a)).
2. `PositivityTheory.ThKR.LL.iso_big` — **PROOF-READ**; verification that the composite of two quadratic phase multiplications, dilation, Fourier transform, and inverse Fourier transform preserves the Schwartz $L^2$-pairing (`res:P4.S6.R04.L3`~(a)).
3. `PositivityTheory.RL.Up.fock_eq` — **PROOF-READ**; explicit index-and-sign expansion identifying the symmetrised trace contraction of Heisenberg operators $\mathsf H_{\mathsf c}$ with $\omega_2(\mathsf Z)$ for $\mathsf Z\in\mathfrak u(\mathsf r,\mathsf s)$ (`res:P4.S6.R04.L3`~(b)).
4. `PositivityTheory.RL.Up.sw_fock` — **PROOF-READ**; swapping polynomial index blocks $\mathrm{Ix}_{\mathsf r,\mathsf s}\times\mathrm{Ix}_{\mathsf p,\mathsf q}\simeq \mathrm{Ix}_{\mathsf p,\mathsf q}\times\mathrm{Ix}_{\mathsf r,\mathsf s}$ intertwines $\omega_2$ with $\omega_1$ (`res:P4.S6.R04.L3`~(b)).
5. `PositivityTheory.KReal.nm_facts` — **PROOF-READ**; integer/rational arithmetic verifying $\mathsf n_D,\mathsf m_D>0$ and $\kappa/2=\mathsf n_D+c_{\mathsf r,\mathsf s}=\mathsf m_D-c_{\mathsf r,\mathsf s}$ (`res:P4.S6.R04.L6`~(a)).
6. `PositivityTheory.KReal.la_eq` — **PROOF-READ**; pointwise four-branch verification that $\Lambda_2(l)+\kappa/2=\Lambda_1(l)$ (`res:P4.S6.R04.L6`~(a)).
7. `PositivityTheory.KReal.combV'` — **PROOF-READ**; dual arithmetic verification of the uniqueness and Casimir-gap conditions on the negative branch $(-\kappa/2,\kappa/2,\Lambda_2)$ (`res:P4.S6.R04.L6`~(a)).
8. `PositivityTheory.KReal.filtX_perm` — **PROOF-READ**; induction on list permutation showing that permuting $\mathfrak p_{\mathsf r,\mathsf s}$-letters in a word changes the action modulo the lower filtration step (`res:P4.S6.R04.L7`).
9. `PositivityTheory.KReal.wordX_comm` — **PROOF-READ**; word-length induction commuting a $\mathfrak k_{\mathsf r,\mathsf s}$-operator past an off-block word via $[E,X_i]=\sum c_{j i}X_j$ (`res:P4.S6.R04.L7`).
10. `PositivityTheory.KRealA.isLift_fock1` — **PROOF-READ**; algebraic cancellation $(x + c)\operatorname{tr}=0$ on the first-factor Fock action under $\pi_w$ (`res:P4.S6.R04` Step 1).
11. `PositivityTheory.KRealA.locFin_fock1` — **PROOF-READ**; local finiteness of $\omega_1(\mathsf Y_w)+c\operatorname{tr}(\mathsf Y_w)I$ ($\mathsf Y_w\in\mathfrak k$) from `pol_locFin_weights` (`res:P4.S6.R04` Step 1).
12. `PositivityTheory.KRealA.isLift_fock2` — **PROOF-READ**; algebraic shift matching $\omega_2(\mathsf Z_w)+c\operatorname{tr}(\mathsf Z_w)I$ to $\omega_{\Pi_w}(\mathsf Z_w)+c'\operatorname{tr}(\mathsf Z_w)I$ under $\pi_w,\pi'_w$ (`res:P4.S6.R04` Step 2).
13. `PositivityTheory.KRealA.locFin_fock2` — **PROOF-READ**; local finiteness of $\omega_2(\mathsf Z_w)+c\operatorname{tr}(\mathsf Z_w)I$ ($\mathsf Z_w\in\mathfrak k$) from `pol_locFin_weights` (`res:P4.S6.R04` Step 2).

---

## Ledger entries

None. All mathematical arguments in `res:P4.S6.R01`, `res:P4.S6.R04.L1`--`res:P4.S6.R04.L7`, and `res:P4.S6.R04` are reconstructed directly from `PROOF-READ` Lean code.

---

## Build check

Compiled after the final edit to `P4_S6_a.tex` with `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S6_a.tex" --name P4_S6_a`:
- Status: `OK` (`pages=23`, within the `< 24`-page ceiling; `pdf=E:\Riemann Hypothesis\paper\tex\build\P4_S6_a\main.pdf`).
- Undefined control sequences: `0`.
- Multiply defined labels: `0`.
- Overfull `\hbox` > 10pt: `0` (`max 2pt`).
- Undefined references: `17` (all external: `12` to Part IV Section 1 labels `res:P4.S1.R01`, `res:P4.S1.R02`, `res:P4.S1.R03`, `res:P4.S1.R06` and `5` to Appendix A label `res:A.5.11`; all internal references to `res:P4.S6.R01` and `res:P4.S6.R04.L1`--`res:P4.S6.R04.L7` resolve).
- Automated audit of `P4_S6_a.tex`: all `95` `\Lean{...}` declarations (`94` unique) and all `13` unique `\LeanRef{...}` declarations verified via `rhq.py sig` (`0` missing, `0` raw Markdown backticks, `0` em dashes, `0` remaining reserved-letter dummy collisions).

---

## REVIEW RESPONSES

Addressing all findings in [P4_S6_a.review.md](file:///E:/Riemann%20Hypothesis/paper/tex/reviews/P4_S6_a.review.md):

1. **`P4.S6.R01` (major / WRONG fixes)**:
   - `(b)(iii)`: Corrected `Spc.IsHerm.dual` from false $\Z$-integrality to $\cO_E$-self-duality ($y\in L_Y\iff\forall z\in L_Y,\,y^{\mathsf T}J_Y\sigma(z)\in\cO_E$, `WeilTensorModels.lean:186`) and stated `Spc.IsSkew.dual` (`196`) explicitly in `(b)(iv)`.
   - `(d)` & `(e)(i)`: Replaced the conflated admissible-functional derivative `SD`/`SA` in `R01(d)` and `(e)(i)` with the exact `Rest (evI F)` slice formalism (`ActsD (evI F)` and `Acts (evI F)` from `WeilTensorModels.lean:75-83`) used by `Model.IsGauss`, `Model.Pol`, `RealQuot`, and `IsRealMaps`. Added `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.Acts{,D}` to `\Lean`.
   - `(d)` (`SoLoc` & `So`), `(a)`, `(c)`: Corrected `SoLoc` to require a $\bar W$-linear model (`IsLinBar`) and $\rk Z\ne\mathsf n$; included $\varphi'_v\in\mathcal S(F_v^{a'(a+a')})$ for all finite $v$ in `So`; aligned `Base` vs `Base.IsGood` and `Chars` vs `Chars.IsGood`; added $\mathrm{emb}_w(z)\ne 0$ ($z\in\A_E^\times$) totality note in `(c)(iii)`; fixed `#\{\text{primes of }\cO_E\text{ over }\fp_{v_1}\cap\Z\}=[E:\Q]` in `(c)(v)`; replaced reserved dummy slice factor $r$ in `(d)` with $\vartheta$; and replaced continuous $s\to\infty$ with discrete $(\Phi_\ell,\Phi'_\ell)_{\ell\in\N}$ in `Match`.

2. **Conventions preamble & `P4.S6.R04.L1` (minor)**:
   - Replaced globally reserved symbol `j` (`j^-`) with $\ell^-$ throughout lines 81–89 and `L4`–`L6`.

3. **`P4.S6.R04.L2` (major)**:
   - Introduced strong admissible-functional derivative $\partial^{\mathrm{adm}}$ (`SD`) and strong slice equality $T^{\mathrm{adm}}$ (`SA`) explicitly, corrected `(a)` to state the true `ActsLaws` implications and uniqueness (`RLActs.lean:128-158`), and labelled `(b)` with $\partial^{\mathrm{adm}}$.
   - Rewrote the proof of `(a)` to follow `EvIHalfTrace.lean:105-211` (`phase_line`, `evI_half_trace`, `hl_line_deriv` via unitary quadratic chirp conjugation and `schwartz_dq_tendsto`, and `hl_deriv` adjoining an auxiliary $\R$-factor near $0$), removing the inaccurate `$+O(\varsigma^2)$` and DCT-cutoff prose.

4. **`P4.S6.R04.L3` (blocker)**:
   - Fixed the **wrong sign** in `(b)`: replaced $c_1(w)+\mu_2(w)/2=0$ with **`c_1(w) = +\mu_2(w)/2`** (`\frac{m_\beta(w)-m_\alpha(w)}{2}` on $M$ and `\frac{m_\alpha(w)-m_\beta(w)}{2}` on $M'$), matching `LieFirst` (`IsFockMap.lean:202-211`) and cancelling step 1 of `P4.S6.R04`.
   - Fixed `(a)` by defining $\mathcal V(A_1,B_1,C_1,c_0)$, $Q_X$ (with non-reserved indices $c,c'$), $z_X$, and $X_{11}$ explicitly and stating `SymplOfMem.lean:256-267` (`main2`) with its exact paired-matrix $(8\pi i)^{-1}\sum_i(D_{\mathsf u_i}D_{\mathsf v_i}+D_{\mathsf v_i}D_{\mathsf u_i})$ formula for continuous unitary splittings `om` acting by $y_0\mapsto y_0 g^{\mathsf T}$.
   - Fixed `(a)` proof: corrected `ph(-(Ai*B))` ($A^{-1}B$ rather than $BA^{-1}$) and `ph(C*Ai)` (minus sign $e^{-\pi i\langle y, C A^{-1}y\rangle}$), and replaced the false `\cref{res:P4.S1.R03}` citation with the actual `schur2` (`RLLieE.lean:172`) + `scalar_lie` + `real_form_trace` argument.
   - Fixed `(b)` proof: dropped the fabricated $\chi_2(\det)^{-1}$ calculation; explained `lieFirst` via `sw_fock` + `lieSecond2` (`RLLieH.lean:269-290`, `LieScalar2.lean:14`).
   - Replaced `A.5.13`-dependent `PositivityTheory.RL.lieScalar, PositivityTheory.RL.lieSecond` on `\Lean` with constructive `PositivityTheory.ThKR.lieSecond2`, and unified `\mathcal R\mathcal L` to `\mathcal L_\infty`.

5. **`P4.S6.R04.L4` (blocker)**:
   - Fixed the **blocker** negative-branch hypothesis: replaced $\mathsf p\le\mathsf r,\ \mathsf q\le\mathsf s$ on both branches with $\mathsf p\le\mathsf r,\ \mathsf q\le\mathsf s$ on the positive branch and **$\mathsf q\le\mathsf r,\ \mathsf p\le\mathsf s$** on the negative branch (`pair_pos`, `pair_neg`, `CorePair.lean:101, 115`), restoring applicability of `(b)` to $T_2$ in `L7`.
   - Added missing quantifier `e_0\in\N`, replaced reserved `j` with $\ell^-$, cited `\cref{res:A.5.11}` cleanly without raw Lean `[]` syntax, replaced the false `"(Part~III)"` attribution in `(b)` with the actual self-contained `graph_sub`/`graph_map` construction in `CoreGraph.lean`, and reordered `\Lean` so `pair_pos, pair_neg, nontrivial_of_pair` come first.

6. **`P4.S6.R04.L5` (major)**:
   - Replaced `\LeanRef{PositivityTheory.KReal.supp2}` (Level-of-Detail violation) with a complete proof sketch of `supp_gen_pos` / `supp_gen_neg` -> `supp_col_pos` / `supp_col_neg` (`CoreSupp.lean:118-380`, minimal-$w$-weight determinantal adjugate elimination), removing `supp2` from `DELEGATED TO THE FORMALIZATION`.
   - Replaced false `"Part~III"` attributions (`lines 230, 234`) with `\cref{res:A.5.11}` (`fock_joint_multiplicity`, `fock_degree_one`, `harmonicSplitting_holds`).
   - Replaced reserved `f_0` and `j` (and reserved proof dummies `d, u_j`) with $P_0$, $\ell^-$, and $(l, \mathsf u_{\ell'})$, and reordered `\Lean` with `PositivityTheory.KReal.polChi_small` first.

7. **`P4.S6.R04.L6` (minor)**:
   - Reordered `\Lean` to put `la_eq, combV, combV', star_th` first, distinguished $\mathsf d_1,\mathsf d_2$ explicitly on the two branches, and replaced reserved `j` with $\ell$.

8. **`P4.S6.R04.L7` (major)**:
   - Reordered `\Lean` to put `PositivityTheory.KRealA.onePlace` first (`KRealAsmOne.lean:143`), added **non-zero**, **locally $\mathfrak k_{\mathsf r,\mathsf s}$-finite**, and **$\mathfrak k_{\mathsf r,\mathsf s}$-weight-decomposed** (`GKMod`, `IrrGK`) to the statement, and replaced reserved `f_{0,1},f_{0,2},f_{12}` with $h_{0,1},h_{0,2},h_{12}$ in the proof.

9. **`P4.S6.R04` (major)**:
   - Reordered `\Lean` to put `GlobalTheory.ThK.KReal, PositivityTheory.ThKR.kReal', PositivityTheory.KRealA.kReal_of_lie` first, replaced reserved dummy `a(\varsigma,y)` and `\varphi_f` in Step 1 with $\eta(\varsigma,y)$ and $\varphi_{\mathrm{fin}}$, and made explicit the `ActsLaws` (`\cref{res:P4.S6.R04.L2}\,(a)`) step from $\partial^{\mathrm{adm}}$ / $T^{\mathrm{adm}}$ to $\partial^{\mathrm{pt}}$ / $T^{\mathrm{pt}}$ in Steps 1 and 2.

---

## AUDIT REPAIR (job R3_P4_S3_a+1, after `reviews/audit_W2D3_a.md`)

### `P4.S6.R04.L6` (`res:P4.S6.R04.L6`): Ledger `res:P4.S6.R04.L6.ledger` resolved and deleted

Lean declarations read:

| Declaration | Status | What it gave |
|---|---|---|
| `PositivityTheory.KReal.la_eq` | PROOF-READ (`CoreComb.lean:355-370`) | root; hypothesis `D.Hyp` only; pointwise $\Lambda_2+\kappa/2=\Lambda_1$ by case split on $k<\mathsf p$, $l<\mathsf q$ from `nat_facts`, `rat_facts` |
| `ReciprocityTheory.ThetaSummability.Real.RealData.Hyp`, `...RealData` | STATEMENT-READ (`Numbers.lean:7-24`) | $a'<a$, $1\le a'$, $a-a'$ even, $2p+1\le a$, $2q+1\le a'$, $a+a'<\kappa$, $\kappa$ even, $2(p+q)<a'$, $2p+a'<a$ |
| `PositivityTheory.KReal.nat_facts`, `PositivityTheory.KReal.rat_facts` | PROOF-READ (`CoreComb.lean:305-344`) | $2\mathsf n_D+a+a'=\kappa+2p+2q$, $2\mathsf m_D+2p+2q=\kappa+a+a'$, block sizes, the three strict inequalities used |
| `PositivityTheory.KReal.nm_facts` | PROOF-READ (`CoreComb.lean:345-354`) | $\mathsf n_D,\mathsf m_D>0$ from `h2`, `h5`; $\kappa/2=\mathsf n_D+c_{\mathsf r,\mathsf s}=\mathsf m_D-c_{\mathsf r,\mathsf s}$; $\mathsf p\le\mathsf r$, $\mathsf q\le\mathsf s$, $\mathsf q'\le\mathsf r$, $\mathsf p'\le\mathsf s$ |
| `PositivityTheory.KReal.combV` | PROOF-READ (`CoreComb.lean:371-376`) | calls `comb_pos` with `w1 : 0 < nD + 2 cPair P Q`, `w2 : 0 < mD - 2 cPair P Q`, discharged by `linarith` from `rat_facts` (i.e. from $a+a'<\kappa$, $2(p+q)<a'$, $a'<a$ and the identities) |
| `PositivityTheory.KReal.combV'` | PROOF-READ (`CoreComb.lean:377-382`) | calls `comb_neg` with `w1 : 0 < mD + 2 cPair P' Q'`, `w2 : 0 < nD - 2 cPair P' Q'`, same discharge |
| `PositivityTheory.KReal.comb_pos` | PROOF-READ (`CoreComb.lean:119-208`) | the case analysis of the printed proof: summand equation from `degW_root`, $l_1$ outside the prefixes, $l_2$ inside the opposite prefix by `Supp`, `extreme` with positivity of $\Lambda(l_2)-\Lambda(l_1)$, which is `w2` ($l_1=k^+$, $l_2=l'^-$) or `w1` ($l_1=l^-$, $l_2=k'^+$) |
| `PositivityTheory.KReal.comb_neg` | PROOF-READ (case structure, `CoreComb.lean:209-304`) | mirror: $l_2$ in the zero range (summand equation), $l_1$ excluded from the zero range by the lower `Supp` bounds, `extreme`; gaps `n - 2 cPair p q` and `m + 2 cPair p q` |
| `PositivityTheory.KReal.CombOK`, `laPos`, `laNeg`, `nD`, `mD`, `Supp`, `RootTo`, `Dom` | STATEMENT-READ (`CoreDefs.lean:122-149`) | definitions matching the printed $\Lambda_1,\Lambda_2$, support bounds, root relation $\nu+e_{l_1}-e_{l_2}=\Lambda$ |
| `cPair` | STATEMENT-READ (`Formalism/LocalRingCardinality/DataTheta.lean:398`) | $c_{x,y}=(x-y)/2$, as in the paper |

What was added (only in the proof of `res:P4.S6.R04.L6`; the corrected statement is unchanged; the auditor was right):
- First paragraph: $p<a$, $q<a'$ (so $\mathsf p,\mathsf q'\in\N$), and $\mathsf n_D,\mathsf m_D\in\Z_{>0}$ derived explicitly from the printed hypotheses ($2\mathsf n_D=\kappa-(a+a')+2(p+q)>0$ by $a+a'<\kappa$; $2\mathsf m_D=\kappa+(a+a')-2(p+q)>0$ by $2(p+q)<a'$; evenness from $\kappa$, $a+a'$ even); $c_{\mathsf r,\mathsf s}=(a+a'-2(p+q))/2$ recorded.
- Positive branch, off-block cases: the old citation of $2(p+q)+1<(a-a')/2$, $2(p+q)+1<a'$ replaced by the computation $\mathsf m_D-2c_{\mathsf p,\mathsf q}=(\kappa-a+a'+2p-2q)/2$, $\mathsf n_D+2c_{\mathsf p,\mathsf q}=(\kappa+a-a'-2p+2q)/2$ (with $2c_{\mathsf p,\mathsf q}=a-2p$), positive since $\kappa-a+a'+2p-2q>2a'+2p-2q>0$ ($a'>2(p+q)\ge q$) and $\kappa+a-a'-2p+2q>2a-2p+2q>0$ ($a>2p+a'\ge p$); the two cases are now labelled with their extremal positions.
- Negative branch: previously only a pointer to `combV'`; now its steps are written out (zero ranges $i<\mathsf p$, $\ell<\mathsf q$; total $\mathsf q'\mathsf n_D+\mathsf p'\mathsf m_D=\mathsf d_2$; $l_2$ in a zero range, $l_1$ excluded from the zero ranges by the lower support bounds of L5(c), dominance gives the extremal positions; via $\nu+\kappa/2=\Lambda_1-e_{l_1}+e_{l_2}$ the same Casimir identity, with gaps $\mathsf n_D+2c_{\mathsf p,\mathsf q}=\mathsf m_D+2c_{\mathsf p',\mathsf q'}$ and $\mathsf m_D-2c_{\mathsf p,\mathsf q}=\mathsf n_D-2c_{\mathsf p',\mathsf q'}$, the `w1`, `w2` of `comb_neg`), so its positivity also rests only on the printed hypotheses.
- The Ledger remark `res:P4.S6.R04.L6.ledger` was deleted (label referenced nowhere else in `paper/tex/sections`).
- Part (b) and the uniqueness/joint-shape check use only $\mathsf n_D,\mathsf m_D>0$, $\mathsf p\le\mathsf r$, $\mathsf q\le\mathsf s$ (automatic from $\mathsf r=\mathsf p+\mathsf q'$, $\mathsf s=\mathsf q+\mathsf p'$) and \cref{res:P4.S6.R04.L5}, so they hold under the printed hypotheses; checked, not changed.

What remains: nothing for this Ledger. `res:P4.S6.R04.L7` uses "the hypotheses of L6" and is unaffected (auditor: it is now exactly `KRealA.onePlaceD`).

Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S6_a.tex" --name P4_S6_a_rep` gives `OK P4_S6_a_rep pages=24`; undefined control sequences 0; multiply defined labels 0; overfull boxes > 10pt 0 (max 2pt); undefined references 17 (labels of other section files).
