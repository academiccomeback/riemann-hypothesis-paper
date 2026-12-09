# Referee report: P3_S4_a.tex (units P3.S4.R01 to P3.S4.R08, 16 units, file order)

Referee: chunk P3_S4_a, role referee. Draft read in full; every unit compared with the Lean declarations it names (statement and body; for the one lemma, the proof body). Evidence levels: PR = proof body / definition body read by the referee.

Build of the draft (`build_section.py ... --name P3_S4_a_ref`): OK, 28 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt, 36 undefined references (other sections).

Completeness: all 16 units present, in file order (R01, R01a, R01b, R01c, R01d, R01e, R02, R03, R07, R07a, R04, R04a, R04b, R05, R06, R08), each labelled `res:<id>`, each with `\Origin{F}` and a `\Lean` line. One ledger remark (`res:P3.S4.R01e.ledger`), discussed under R01e.

Density: these are definitions that unfold Lean records (C.1 (5)); no textbook re-derivation to cut. The one proof (R08) is of the right length. No inequality is proved here, so the budget-line rule of W10 does not apply.

Tally of findings (draft): 0 blocker, 1 major, 8 minor.

---

## P3.S4.R01: correct
Lean: `Formalism.BasicNotions.HCParam` (Params.lean 50-70), `wj` (DataParams₂ 73-74), `Formalism.MainNotions.wordBits`, D7 fields `u₀, hcW, hcW_*`, SData fields `Del, Del_pos, cloud_gap, letter, letter_inj, u_letter`. I checked the inequalities `v_i<u_i`, `u_{i+1}<v_i`, `-b_0<u_{k-1}` (conditional on k,m>0, which Ranks guarantees), the gaps `(t+3)/2`, the integrality fields, `wj` (w_0=e_1, 0 beyond m), and the index shift of `cloud_gap` and `u_letter` (0-based l < k-2 becomes 1 ≤ l ≤ k-2, u_{l+1}=v_l-1/2-Δ lt_l). The interval remark is derived from (a). No finding.

## P3.S4.R01a: correct
Lean: `HSpace`, `HSpace.gram/SigOK/IsDefinite/IsIsomEmb`, `CMData`, `Spaces` (DataSpaces.lean 14-139); `IsCMUnram`, `IsUnimodular` = `hdual` (⨅_{y∈L} comap (h y) of the image of O_E: {x : h(y,x)∈O_E ∀y∈L}), `IsOrthoLattice`, `HasSignature`, `Jpq`, `cT`, `sigR`, `inclE`; `Ranks.rankX' = r+mt`, `rankY j = r+jt`, `sigY0 = (k+r_S, r_S+1)`, `sigW j = (k+j-1, m-j)`, `rS = m/2-1`. Every clause (C1) to (C7) and the ranges of indices match. No finding.

## P3.S4.R01b: correct
Lean: `Rows.Places`, `Rows.Data`, `OLat`, `OLat.carrier`, `Data.downTo`, `iota`, `thetaT`, `Zj`, `Aj` (DataRows.lean 7-221). Note: `etaJ : ℕ → Pl → ℚ` has no label argument, as printed. `jMt_basis` quantifies over bases indexed by `ChooseBasisIndex`; "every L-basis" is equivalent (all bases of a vector space have index sets of the same cardinality, and the image property is invariant under reindexing). No finding.

## P3.S4.R01c: correct
Lean: `ColumnChain`, `wt`, `sharp`, `divDe`, `Kmap`, `K = kerOpM wt Kmap`, `col = chainOpM`, `ColumnsAtT`, `Nm`, `Mram`, `Xu`, `Tstar`, `PeriodMap`, `Ptil`, `PtilCol` (DataKernels.lean); `sExp e j = e - N(j-1)/2`, `sExp' e j = e - N(j)/2`. Recomputed: s♯_i = e_{i+1} - N_{i+1}/2 and s^div_i = e_{i+1} - N_i/2 (1-based e), N_i even since k even and t odd; K_i formula with weight 1/|Γ_{i,c}| and the divDe inverse; T° = (D*/d*)^{1/(fk)}, T* = T°Γ^{-2/(fk)}. No finding.

## P3.S4.R01d: minor (finding 6)
Lean: `MemberForms` (DataForms.lean 107-215), `ipC`, `S`, `ramSub`, `ramL`, `aTop`, `bTop`, `intW`, `locW`, `DomWeight`, `detShift`, `hcToWeightQ`, `rhoVec`, `wG`, `HLat`, `HLat.Good`, `majAt`, `normAt`, `cnorm`. Recomputed (I4): for 1-based i ≤ k, u_i - ((k-1)/2-(i-1)) = u_i-(k+1-2i)/2; for i > k, -wG(e_q,q+1) with q = ⌊(i-1-k)/(t+1)⌋ gives -(e_{q+1}-k/2-(2q+1)(t+1)/2). majAt(x,x) = cnorm(fcoord)^2, so ⟨x,x⟩_{Ξ,v} = ‖x‖² is right. b^top = -λ_0(ρ)_k (detShift = last entry, N_0 = k).
- Finding 6 (minor, W6): (I10) names the numbers `beOn` β(ρ); in the same section β is the split bound of the host (R02 (P1), R03 (S13), R04 (V2), R05 (Z24)). Fix: rename (I10) to $\mathsf{be}(\rho)$.

## P3.S4.R01e: major (finding 1), minor (findings 2, 3, 4)
Lean (read by the referee): D7 fields `Dt` ... `relDet_smul`, `rhoDet_eq_inv_muTilde_chiD_pow`, `rhoDetPrime_eq_muTilde_mul_chi_pow`, `SDLat`, `IsSDLat`, `stdH`, `smulLat`, `Host.emb`; `dsig`; `SData` (DataS.lean 13-85, whole), `S.Loc.LocAt`, `SplitAt` (PsiEDef.lean 13-66, whole), `S.Point`; `CDHaar`, `OmegaDensity`, `IsOmegaLeb`, `lieU`, `ballU`, `UpqT`, `Upq`, `UJ` (DataCD.lean 10-62, whole); `LocPrime` (DataNLoc 527-563), `LocAinf` (786-823), `LocTied` (LocTied.lean 11-37); `ThetaJet`, `JetLoc`, `JetLoc1` (DataJet.lean, whole); `GlobalExtra`; `GIdx`, `HNeZero`, `GAtP`, `G.Places`, `G.Level`, `HidaSetting`, `IsDominant`, `GAtP.d` (DataG.lean 33-205). (X1), (X2), (X7), (X8) and the conditions of (X3) and (X9) are exact.
- Finding 1 (major; ledger not justified in full; definition incomplete). The ledger remark leaves (X3) local data, (X4), (X5), (X6), (X9) un-unfolded and refers to definitions of later Parts (P6.S6.R43a, P5.S3.R14, P7.S7.R01, P11.S1.R01) for the content of a point, so that R02 (P10) is not a complete definition at this point. Part of this is reconstructible from the Lean in a few lines: (X3) `LocAt` is 45 lines (completion F_𝔭 of E⁺ at 𝔭, E_𝔭 free of rank 2 over F_𝔭 spanned by E, conjugation, integral closure, Q_ℓ-structure, the standard additive character ψ_E(y)=exp(2πi a) with a ∈ Z[1/ℓ] within 1 of Tr(y), optional split structure E_𝔭 ≅ F_𝔭×F_𝔭 with ℓ a uniformiser), and the remaining fields of `SData` are bare data without conditions (DataS.lean is 73 lines); (X4) `OmegaDensity` is 15 lines (Lie algebra u(P,Q) = {X : X*J+JX=0}; λ an additive Haar measure on u(P,Q) whose square pushes forward to Lebesgue measure on M_{P+Q}(C) under (A,B)↦A+iB; balls Σ|X_ij|<r; density = lim_{r→0+} μ(exp B_r)/λ(B_r)); (X9) `Level` (Γ, homomorphisms Γ→GL_{m+1}(Q_v), a character Γ→O^×) and `Places` (DVR towers with HidaSetting, ranks, dominant weights) are short. What genuinely cannot be unfolded here: (X5) the rings `LocRings`, `PeriodData`, `Per.*` (the archive's construction of Fontaine's rings), (X6) `NData`, `NTw`, `NAut`, `NBC`, `NExp`, `NTypes`, `NTh` and the four ties (about 1,100 lines), and in (X9) the definition of the rank d (module of invariant lattice functions, Part VII). Fix: unfold (X3), (X4), (X9) and describe (X5) at field level; restrict the ledger to the three residues just named.
- Finding 2 (minor; wrong description): (X9) says the datum consists of "... and integers e, d, with d = dim M^0_u". In Lean only e is a field; d is `GAtP.d = finrank_O M` (the rank of the module of invariant functions), and `gat_d` is a substantive equation. Fix: say so.
- Finding 3 (minor; wrong description): (X5) "rings B ⊆ B_dR": Lean has a Q_ℓ-algebra map ιB : B → B_dR, not an inclusion; the "period-ring record" is the A_inf-record `LocAinf` (actions on C_ℓ and on the tilt, ζ, ε, an injective map A_inf → B with Galois and Frobenius compatibility, filtration and Teichmüller conditions). Fix: describe as in Lean.
- Finding 4 (minor; W7, W5): the ledger remark prints Lean identifiers in running text (C.1 (9): only in Lean lines and Appendix B; entry points belong to the Appendix D entry, which the evidence file has), and states as a fact "no statement of this Part depends on (X3) to (X6) and (X9) except through the conditions of a family", which is the blueprint's inference, not checked. Fix: remove the identifiers (refer to Appendix D), drop the claim.

## P3.S4.R02: minor (findings 5, 8)
Lean: `D7` (all 260 lines), `Member`, `DivData` (DataArith 139-160), `sFrame`, `dU`, `Rsum`, `HLat.rank/mu/muMax`, `D7.duS`, `D7.BuRational`, `D7.besS`, `sigYD`, `Host.emb`, `Host.topPlaces`, `thickPlaces`, `IsThin`, `Frame.tau1/tau2/Psi`, `vAdd`, `eWL`. Every field is placed in (P1) to (P11) correctly; (P7) correctly prints only invertible frames (not "good"); s_W = 0 when all ranks vanish (Lean division by 0). 
- Finding 5 (minor; W6, C.2): the period map of the member of u is written P_u ((C_u,A_u,P_u), M^t(P_u), P_{u,μ}), and in R01d the member is (C,A,P) while P is also the parameter system; but P_u is the global symbol `\Pu` of the Bessel–Poincaré map (C.2), which R01e (X3) and the Bessel pairing of R02 use in the same definitions. Fix: write Π, Π_u, Π_{u,μ} for period maps.
- Finding 8 (minor; wrong pointer): "The lattices M_u, M^ram_u, N^0_u attached to a point are constructed in P3.S4.R14": N^0_u is a datum of the size data (R03 (S14), Lean `SizeData₂.NuLat`); R14 constructs M_u, M^ram_u and states the conditions on N^0_u. Fix wording.

## P3.S4.R03: correct
Lean: `SizeData₂` (DataParams₂ 76-182) and namespace (186-252), `Scale`, `phF`, `chiK`, `dlogL`, `lw`, `sizeBudget`, `budgetNc`, `rankBudget`, `bSize`, `Host.rdE`, `Host.v = rd_E/2`. All 23 items and the derived quantities match (x^{A/2} = x^{13}; log Ω with π/v = 2π/rd_E; N_c = |S_2|kbx^ε/(n·nx^{-ε}); class sum over odd i ≤ ⌊log_p a_t⌋+1 from `range(Nat.log p a_t + 2)`; (S12): for d ≡ 3 (4) the Legendre symbol mod d equals (−d/·), which I rechecked including p = 2). No finding.

## P3.S4.R07: correct
Lean: `PC`, `PTC`, `FC`, `cPre`, `cOut`, `cMid`, `cLast`, `Fixed`, `Large` (AsmIface.lean 10-93), `TransportedAlt`, `.le`, `.sup`, `GlobalTheory.EX.Std`, `G.Consts`, `Consts.Nonneg`, `ExtraC`, `ErrC`. Counted 15/23/7 constants and 1/16/10/32 tier entries; the closing remark (sixteenth entry max(C_o,J) for a family) checked against `FamP.cOut`. No finding.

## P3.S4.R07a: correct
Lean: IsResidueClassZero.lean 37-410 (all definitions named), `NoGain`, `posPl`, `posAdd`, `IsTypeV` (= even), `orbitSmallMultiplicity`, `goodG'`, `goodEll`, `goodU`, `orbitWindowCount`, `IsGoodOrbit`. Checked every formula (D_II, D_I, t_II, κ_II, c_f, t_I with dm, κ_loc, D_p, tv, κ_v, g_0, g_U, Pr, Cand, VV, S_v, τ_X, io_X, gain_X, Top_X, NoGain) and the identification M_0, G', N_1 = M_*, G_*, N_* of P2.S4.R05a. L_2 = 2 sSup: the set is bounded by L_1(2), so sSup is its maximum or 0. No finding.

## P3.S4.R04: correct
Lean: PairRowIffQdRows.lean 17-126 (`TOv`, `nWv`, `h0v`, `Delv`, `Lwv`, `RankVal`, `PairWin`, `PairRow`, `HostConst`, `HostVal`, `HCVal`, `Val`, `SzRow`), `X1`, `X2`, `kronSym`, `MUQ`, `MU`, `GamL`. v_i = (k-2-(i-1))·4Δ_0 = 4(k-1-i)Δ_0 rechecked; the quantifier ladder of `SzRow` is as printed. No finding.

## P3.S4.R04a: minor (finding 7)
Lean: DataParams.lean 9-291 (`LevelStarExponents.*`, `ParameterChoice'`, all fields), `parConsts` (order as printed), `Host.MuCond`. All of (Q1) to (Q14) checked inequality by inequality (including t+(r+6)+1 = t+r+7 and the 0-based shifts of `uk_extreme`, `sig_gaps`).
- Finding 7 (minor; W6): h_0 is defined as η/m here (and used so in R04b, R05) but as 2⌈x^{c_h}⌉ in R04 and in C.4. They agree under explicit values ((V4): η = m h_0), but the text does not say so. Fix: add the sentence.

## P3.S4.R04b: correct
Lean: `ParamsT` (DataParamsT.lean 13-109), `zBase`. (B1) to (B8) match; "s = r+6" rederived (r = k+m-1 odd). No finding.

## P3.S4.R05: correct
Lean: ElevenLe.lean (whole: 23 predicates and `11 ≤ splitBound`; `SizeTu` correctly not included), `NumAt` (AsmIface 120-145), `bTopOf`. No finding.

## P3.S4.R06: minor (finding 9)
Lean: DataForced.lean 15-135, `lpF`, `lpFeasible`, DataErr.lean 20-172, `DV.nuRow`, `DV.srcPar`, `DV.wSz`, `topsOf`, `G.ParametersFill`, `FamP.drop_iff` (field read), `Host.cls = primeClass`. Every formula checked (row parameters ν with the 1-based shift, W_ρ with natural division exact since t+1 even, E_G with vAdd = val_w on the non-zero argument conj(π_g), ct_D, E_C, E_I, E_X, kind sets, (G) (i)-(vi), (D)).
- Finding 9 (minor; unjustified step): in (F) and (E2) the Lean branch "p is of class ramified at d" (`cls p = .ramD`) is printed as "p = d". By `primeClass`, `.ramD` means p ∤ Q_S, p ≠ q, p = d; the equivalence needs gcd(Q_S, qd) = 1 (raw host, P2.S1, P2.S4.R01d (1)) and q ≠ d (q ≡ 3 (8), d ≡ 7 (16)). Fix: state it.

## P3.S4.R08: correct
Lean: `GlobalTheory.EX.exists_std_large` (proof body read), `stdConst`, `stdConst_cPre/cMid/cLast`. Statement identical (∃ C, Std C ∧ C_T2 ∧ C_pde = C_8 ∧ Large K C_F ∧ Large K' C_F ∧ Nonneg). The written proof follows the Lean proof: the package stdConst(C_T2,C_8,p,m,l) is the printed C(p_0,μ,λ) entry by entry, the three choices are those of Lean (Lean computes c_out from stdConst p 0 0 and c_mid from stdConst p m 0, which the text replaces by the explicit lists c°(p_0) and (μ)^10; I verified these lists are independent of the omitted arguments), c_LL^{-1} = λ. Density appropriate. No finding.

---

## Repairs made (see REVIEW RESPONSES in the evidence file)
All nine findings were repaired in P3_S4_a.tex; R01e now unfolds (X3), (X4) and the records of (X9) completely and (X5) at the level of its three records; the ledger is reduced to the three residues named in finding 1. Rebuilt as P3_S4_a.
