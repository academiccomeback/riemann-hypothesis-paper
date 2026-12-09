# Referee report: P3_S4_c (Part III, Section 4, units P3.S4.R22 to P3.S4.R30, file order)

Files reviewed: `paper/tex/sections/P3_S4_c.tex` (writer's draft), `paper/tex/sections/P3_S4_c.evidence.md`.
Build of the draft (`build_section.py ... --name P3_S4_c_ref`): OK, 26 pages, 0 undefined control sequences, 112 undefined references (other sections), 17 overfull boxes (all `\Lean` lines, max 105pt).

Completeness: all 16 units present, in file order (R22, R22a, R22b, R22c, R23, R24, R25, R25a, R26, R27, R28, R18, R19, R20, R29, R30), labelled `res:<id>`, each with `\Origin{F}` and a `\Lean` line. Four lemmas added by the writer (`res:P3.S4.R22.L1`, `res:P3.S4.R22a.L1`, `res:P3.S4.R25a.L1`, `res:P3.S4.R25a.L2`); each was checked against its Lean roots. All 190 Lean names printed in `\Lean` lines and ledger remarks exist in the index, except the Mathlib name `primorial_le_4_pow` (not in the archive index; it should not be printed, see F9).

Severity counts (draft): blockers 0, majors 4, minors 13.

## Findings

**F1 [major] Notation of the level prime does not match the definitions it relies on (W6); two clashes change meaning.** Units R22, R22.L1, R22a, R22b, R22c, R26 (d), preamble.
Evidence: the objects are defined in P3.S4.R01c, R01d, R02 (P7)-(P9), R14 (c), R21a (chunks a, b) as $\mathsf v_T$, $\varrho_{T,v}$, $\mathrm{Nm}_v$, $\mathsf M^0_u$, $\mathsf M^{\rm ram}_u$, $\operatorname{emb}_0$ ($\sigma_0$-semilinear, $V_0(u)\to\mathscr F_0$), $B_w(0,v)$, $S_w(0)$, $V^{\rm ram}(u)$, $V_u$, $N^\lambda_w(u)$, $S^{\rm ram}_w$. The draft writes $\mathcal V_u$, $\rho_v$, $N_v$, $M^0_u(\C)$, $M^{\rm ram}_u(\C)$, $\epsilon_u$ ("$\iota$-semilinear"), $B_w(v)$, $S_0(w)$, $V^{\rm ram}_u$, $V(\Nu u)$, $N_\lambda(w)$, $S^{\rm ram}(w)$. Two are genuine clashes: (i) $\epsilon_u$ is, by R02 (P8), the isomorphism $\mathsf C_u\to\mathsf M^{\rm ram}_u$, and R18 (DIV4) of this very chunk uses it in that sense, while R22a, R22b use $\epsilon_u$ for $\operatorname{emb}_0$; (ii) $\Xi_u$ is the frame of $\Nu u$ (R02 (P7)) but the draft defines $\Xi_u(w,v)$ as the summand of (L4). The preamble also says $V_0(u)$ "is the space written $V_u$ in R21a", which is false ($V_u$ is the space of $\Nu u$ in R14).
Fix: adopt the notation of R01c, R01d, R02, R14, R21a throughout; replace $\epsilon_u$ by $\operatorname{emb}_0$ in R22a, R22b; rename the summand $\Psi_u(w,v)$; rewrite the preamble.

**F2 [major] R22a: the quantity $\abs{\lambda_0(\tau_w(v))}$ in hypothesis (i) is undefined, and its natural reading is not Lean's.** Unit R22a (statement (i), proof Step 2 and Step 5).
Evidence: `LocalLatticeBases.SecondBranchInclusionLength` uses `wsum ((D.fm u).lam 0 τ)`, and `product_first_zeroth_parts.wsum l = ∑ i, l.w i`, the signed sum of the entries. Read as $\sum_c\abs{\lambda_0(\tau)_c}$ the hypothesis is a different statement, and Step 5 (which bounds each entry from above only, as `wsum_le` does) would not prove $\abs{\lambda_0(\tau)}\le a_{\max}(u)+(k-1)\mathrm{Wt}(u,\tau)$.
Fix: define $\abs{\lambda}:=\sum_c\lambda_c$ (signed sum) in the statement, and say so in Step 5.

**F3 [major] R23 (v): the equality $\dim_{\LL}V_u=r_u$ is not justified.** Unit R23, proof of (v).
Evidence: the draft argues "$\nu_u$ identifies $V(\Nu u)$ with $V^{\rm ram}_u$, and the lattice $\Mu u\cap V^{\rm ram}_u$ ... has rank $r_u$ (R21a (2))". R21a (2) is the operator $D_v$, and nothing earlier says $\dim_{\LL}V^{\rm ram}(u)=\dim_{\C}\mathsf M^{\rm ram}_u$ (the $\LL$-structure $\operatorname{emb}_0(V_0)$ of $\mathsf M^0_u$ need not cut out $\mathsf M^{\rm ram}_u$ a priori). Lean `D7.NuV_finrank` proves it through $\jmath_u$ (basis $b_u$ to a $\C$-basis of $\mathsf C_u$) and the isomorphism $\epsilon_u:\mathsf C_u\to\mathsf M^{\rm ram}_u$ (`D.jN_basis`, `D.eMu`), i.e. R02 (P8).
Fix: replace the argument by: $\dim_{\LL}V_u=\abs{b_u}=\dim_{\C}\mathsf C_u=\dim_{\C}\mathsf M^{\rm ram}_u=r_u$ by R02 (P8).

**F4 [major] R30 (a): the duality $\mumin(\Rdual)=-\mumax(\Rrow)$ is taken from P3.S1.R07 without its hypothesis (D$_L$).** Unit R30, proof of (a).
Evidence: P3.S1.R07 assumes (D$_L$) and its remark requires every use to cite P3.S1.R10l for it. Lean `Lnk.lat_at` uses `bridge_dual_mu_holds` (all good lattices of positive rank).
Fix: cite P3.S1.R10l (which gives (D$_L$), indeed $\mumin(A^\vee)=-\mumax(A)$ directly) together with P3.S1.R07.

**F5 [minor] Wrong cross-references.** R22 proof: "R21a (2)" for the equality of slopes of $\Mram u$ and $\Mu u\cap V^{\rm ram}$ (it is the Remark after R21a, `D7.ram_slopes`); R22a: "R21a (6)" for the Hida setting (it is R21a (4)); R22a Step 4 and R26 (d): "R21a (5)" for $N^\lambda_w(u)$ (it is R14 (c)); R22a Step 2: "R21a (1), (2); R02 (P9)" for $\dim V_0(u)=d_u$ (it is R01d (I5), (I6)); R22b: $\abs{\mathsf v_T}=f$ "R21a (1)" (it is R01c (b)); R26: "R16b (8)" (R16b has seven items; $\tau(w)=\tau_{\mathsf X}(p_w)$ is R06 (G)(v) with R16b (7)); R23 (B) and R28: "(N1) to (N5) hold (R09 (F12))", but (F12) gives (N1)-(N4) and (N5) comes from R08a (A6) through (F14).
Fix: correct each reference.

**F6 [minor] R25a.L1, R25a.L2, R25a, R26: notation differs from R07a, R16b and P2.S4.R05a.** The draft writes $V(p)$, $\mathrm{Rep}(p)$, $\mathrm{Rep}^{\rm good}(p)$, $\mathrm{Pos}(p,t_0)$, $t_v$, $M_G$, $\mathrm{La}_K$, $N_+(n')$, $c_6(p,n')$, $K_{II}$, $u_G$, $\beta(h_p,\cdot)$, $\Sigma(p)$, $\abs{T'}$, $a^\circ,b^\circ$, "cells / sub-cells / conditions (B), (C) / win$(n',i,G')$", for $\operatorname{VV}(p)$, $\operatorname{reps}$, $\operatorname{greps}$, $\operatorname{tp}$, $\operatorname{tv}$, $M_0$, $\mathrm{La}(K)$, $N^+(n')$, $c_{\rm f}(p,n')$, $K_{k\rm II}$, $c_\ast$, $\operatorname{bs}_{h_p}$, $\operatorname{Sig}(p)$, $\abs{\operatorname{tp}}$, $\mathfrak a_{t_0},\mathfrak b_{t_0}$, "tiles / cells / (GT), (GI) / $W_{n'}(i,G')$". Two misquotations: R26 (a) writes $\tau_p=\operatorname{ep}(p)+\sum m(\ceil{t_v}+D_p+1)$ with the integer ceiling, while R07a (j) and Lean `G.tauP` use $\ceil{\operatorname{tv}}_+$ (`Nat.ceil`); with the integer ceiling the integrality claim (a) is not proved by the argument given. R25a (ii) writes $\operatorname{ep}(p)=\ceil{C_efk^2\log_pa}$, R08a (A5) has $\max(0,\cdot)$.
Fix: use the earlier notation; write $\ceil{\operatorname{tv}}_+$ and $\max(0,\cdot)$.

**F7 [minor] $X''$ is written for the number $X_{\flat\flat}=xn\Xfl$ of P2.S4.R01a.** Units R25, R26, R28, R29, R18 (DIV3). (Chunk b, R16 and R17, also writes $X''=a/w''$; editors should unify.)
Fix: write $X_{\flat\flat}$ and recall $X_{\flat\flat}=a/w_\flat=xn\Xfl$ in the preamble, noting the name $X''$ of R16, R17.

**F8 [minor] R18, R19, R30: clashes with R02/R03 notation.** R18 uses $\phi$ both for $y\log y-y$ and for vectors $\varphi$; R18 says $\mathrm{MAIN}(u)$ "is the notation of R03", where the number is written $\mathcal M(u)$ with $\mathrm{ph}$; R19 and R30 write $\mathcal C_u$ for the Hilbert space $\mathsf C^S_u$ of R01e (X3), whose identification with $\mathsf M^0_u$ is the isometry $\kappa_u$ of (X3)(iii).
Fix: write $\mathrm{ph}$, say "the number written $\mathcal M(u)$ in R03", use $\mathsf C^S_u$ and $\kappa_u$.

**F9 [minor] W3/W7: a Mathlib name in a proof and no paper reference for $\prod_{p\le N}p\le4^N$.** Unit R25 (A) (also used in R26 (e)).
Fix: cite Step 1 of the proof of P1.S4.R08 (as P2.S3 does); remove the Lean name from the text.

**F10 [minor] Remarks cite the blueprint ("STRATEGY").** Remark after R18 ("STRATEGY, Master Theorem") and Remark after R20 ("STRATEGY, Theorem V; C.5 item 3").
Evidence: every route to the conditional link goes through `Formalism.L2.DIV.linkDIVt_of_rowsF`, whose proof starts `intro _ hN` (the covering premise is discarded); this is unit P13.S6.R07.
Fix: cite P13.S6.R07, and P0.S1.R06 for Theorem V.

**F11 [minor] R24: letter $k$ reused for local exponents; a hypothesis of (a) not checked in (b).** $k$ is the rank (C.1); R24 (c) and R28 use $k_w$. In (b) the proof applies (a) without saying that $\Nu u$ is finitely generated.
Fix: write $\kappa_w$ (as in P3.S1.R06 (b)); add the line "$\Nu u=I_u\Nzero u$ is finitely generated (P3.S1.R04 (b) or R23 (iv))".

**F12 [minor] R27: generic letters with fixed meanings.** The real-variable lemma calls $d_u$ the number which R28 sets equal to $r_u$ (not $d_u$), and uses $J$ (a constant of the family) for an index set.
Fix: write $d_N$ and $\mathcal J$.

**F13 [minor] W10 budget lines.** R28: "the term $C\,\mathrm{IO}$ is not estimated in this section" names no term of $\Brk$; R29 has no budget line.
Evidence: Lean `Lnk.Loss_at` (loss clause, P14.S6.R08) gives $\mathrm{IO}\le C\abs{\Top}mb\,x^{e_L\eps}$; $mb\le xb=a$.
Fix: name the loss clause and the term $\abs{\Top}a$; in R29, $Cm B_0=2C\,nm^2bx^\eps$ is paid by $m\cdot2nmbx^\eps$.

**F14 [minor] R22c: the Lean line does not say what the printed proposition is.** The first root `level_lines_of_form_tie : FamU Fm ConcreteFormsLevelZero → TuSize Fm → J.LvlF Fm` is not the printed statement (printed: its conditional part, i.e. `lvlF_of` with R22a, R22b); the blueprint roots `freeTT_holds`, `slopeLineT_holds`, `second_branch_all_members`, `integral_at_t0_lattice`, `hecke_ramified_zero_all`, `RT.hI_tied`, `RT.ConcreteFormsLevelZero` are missing from the Lean line. The Ledger remark is justified (about 780 dominated declarations of Part VI; the predicates are objects of Part VI); its content was checked against `LvlWire.lean` lines 15-31 and `RT.slope_free_branch_family`.
Fix: complete the Lean line and add one sentence saying that the proposition is the established part of `level_lines_of_form_tie`.

**F15 [minor] Local letters.** R22a.L1 assumes "$M$ torsion-free", which Lean (`LemmaC_twist_ram`) does not and the proof does not use; R22b's proof introduces an unused $H$ and uses $R$, $Q$ (row lattice, $Q_S$) for local objects; R23 (iii) uses $s$ both for a count and for multipliers.
Fix: drop the hypothesis; rename.

**F16 [minor] W5: two sub-arguments are not the formal proofs.** R22b (the dimension count of the common kernel; Lean `finrankFiberSumZero`, proof not read) and R25a.L1 (b) (the two counting inequalities; Lean `GrowthSums.Top.topCount`, 77 lines, not read) are independent arguments. The referee checked both: correct and of the same statements. The evidence file must mark them as such (not PROOF-READ).

**F17 [minor] R22a Step 5 uses $k\ge2$ without reference.** (Lean `two_le_N`; ranks have $m+3\le k$.)
Fix: cite the ranks (R02 (P1)).

## Per unit

| unit | verdict | Lean evidence checked (statement / proof) | findings |
|---|---|---|---|
| R22.L1 (added) | minor | `D7.lenLoc_atT` (statement = printed; Lean proof via `FBC.length_valuationRing`, printed localisation argument is equivalent and correct), `D7.Sram_eq` | F1, F5 |
| R22 | major | `J.lemma_five_one_of_theorem_two` (constant $4\cdot9$), `J.division_rank_slopes_of_lines` (d), (e), Bernoulli, $d_u=0$ case; `LocalQuadraticParts.adm26`, `J.LvlF`, `family_property_and`, `CongruenceLatticeLengthBound`; $r_u$=`A.du`=$\dim\mathsf M^{\rm ram}$, $d_u$=`duS`. Statement and proof correct; constant 36 and budget line recomputed. | F1 ($\Xi_u$ clash), F5 |
| R22a.L1 (added) | minor | `LemmaC_twist_ram`/`lemma_c_twist_ramified`: statement matches (draft adds an unused hypothesis); proof checked line by line | F15 |
| R22a | major | `congruence_no_kernel_minimal` (both cases), `hecke_ramified_lattice_stable_length`, `LemmaC_core` (unit $c_T$, $\alpha=e_w(k-1)$, $\rho=d_u$ via `finrank_S_le`), `Nlam_eq`, `twist_le`, `wsum_le`, `bTop_le`. Steps 1-5 correct. | F1 ($\epsilon_u$), F2, F5, F17 |
| R22b | major | `division_side_conditions_at_sizeData`, `FreeT` (fields `X`, `act`, `free`, `Θ`, `equiv`), `rank_line`, `rank_nat` (common kernel = `ramSub`, `finrankFiberSumZero`), `muMax_line'` ($d_u=0$ case) | F1 ($\epsilon_u$), F5, F15, F16 |
| R22c | minor | `LvlWire.level_lines_of_form_tie`, `lvlF_of`, `FamU` (Hida-setting premise), `RT.slope_free_branch_family`, `RT.ConcreteFormsLevelZero`; printed proposition correct | F14, F1 |
| R23 | major | `Lnk.nuCommens_of`, `nu_le_mram`, `exists_free_prime` (class `ram2` of 2, `ramQ` of $q$), `nuFull_of`, `nuCommensF_min`, `muRank_min`, `D7.NuV_finrank`, `D7.NuFull.rank`, `Places.rk_nu` | F3, F5, F15 |
| R24 | minor | `Places.mu_eq`, `Places.muMax_le`, `J.mu_diff` ($\operatorname{ur}=e_w\cdot$), `DV.Iu`; P3.S1.R04-R06 as stated in P3_S1_a | F11 |
| R25 | minor | `J.round_le`, `J.nprimeMu_at`, `J.sg_eq_zero` (F via `L.F_above`), `J.nprimeMuR_at`, `J.linkMu`, `J.log_T_le` (`m_le_f`), `muTu_of_tuSize`, `J.fN_le` (via (Z15) with $h_0=\eta/m$), `J.log_DGam_le`; $X''=a/w''=xn\Xfl$ (`Xpp_eq`); constants and budget recomputed | F7, F9 |
| R25a.L1 (added) | minor | `segment_count_log_bounds` (constant `20*logBoundConstant`, 16.8, 22.4, 4/3), `OrbitSizeBounds`; counting argument checked against P2.S4.R05a (GT), (GI) | F6, F16 |
| R25a.L2 (added) | minor | `bt_H` (22 fields), `bt_H_ev`; every inequality recomputed | F6 |
| R25a | minor | `family_exponent_sizes_hold`, `bt_at`, `bt_C` (constant matches), `CutSizes` (`Nat.ceil`), (A5) `ep_def`; cases $p<\pzero$, $p\ge\pzero$ recomputed | F6 |
| R26 | minor | `exists_tau_eq_natCast`, `VV_empty_of_ge`, `tau_eq_zero_of_le`, `lenLoc_atT_zero`, `ioP_nonneg`, `stmtFTa_proved` ($C_T=4(2\max(C,0)+1)$, $\delta=8x^{-\eps/2}$), `ta_le`, `size_alt`, Mertens derivation (incl. $1\le y<4$) | F5, F6, F7, F9 |
| R27 | minor | `HypLow`, `HypLow2`, `HypHigh`, `ClaimLow2`, `ClaimHigh`, `ClaimDe`, `deficit_bounds`; the key inequality and the final insertion recomputed | F12 |
| R28 | minor | `placesF_min'` (all hypotheses and their sources), `Lnk.slopesN_at_of`, `SlopesN_at`, `LoU`, `IOsum`, `slopesNF_of` | F5, F7, F11, F13 |
| R18 | minor | `LinkDIV_at` (nine clauses in order), `LinkDIVt`, `DIVinN_at`, `BesselId` (quantifier order), `etaSum`, `SizeData₂.MAIN`, `Nc` | F7, F8, F10 |
| R19 | minor | `LinkS`, `LinkS_at`, `hsDiagFull`, `S.Kmat` (rpow and division conventions), `S.c0`, `S.dimPi`, `S.dimPiU` (`sInf`), `GamOf`, `LinkIRR` (`Fm.ez`); Ledger remark justified (definition of the Gram data, P6.S6.R43a) | F8 |
| R20 | minor | `LinkN`, `LinkN_at`, `ShaFinOdd`, `vvTerm`, `SmallLevelRankEq`, `HypV`, `VVle` | F10 |
| R29 | minor | `LvlWire.slope_lemma_division_side` (proof term), `SlopeLemmaFamily`, `Conclusion4` (premise discarded) | F7, F13 |
| R30 | major | `Lnk.lat_at` (uses `bridge_dual_mu_holds`), `Lnk.dall_pos`, `Lnk.rrRankF_of`, `RRRankF` | F4, F8 |

Not established anywhere in the paper (carried by the Ledger remark of R22c, unchanged): that (F1)-(F3) of R22c hold eventually in the families used.
