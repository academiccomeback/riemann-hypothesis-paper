# Statement audit, batch P14_d

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P14_S6.tex` (11 results), `P14_S7_a.tex` (9), `P14_S7_b.tex` (11). Total 31 numbered results (`\label{res:...}` on a theorem, proposition, lemma, corollary or definition; the remarks that carry a `res:` label were read, not audited as statements).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), through `rhq.py sig/src/file` and `rhx.py find`.

Totals: EXACT 21 (11 of them printed in a stronger or more explicit form that the printed proof covers), DEVIATION 9, WRONG 1. Statements whose printed text was changed: 11 (10 corrections of DEVIATION/WRONG, 1 notation-only clarification of a statement judged EXACT, P14.S7.R01 (e)). Two results need proof repair (P14.S7.R06, P14.S7.R08; Ledger remarks written or extended). Five remarks were edited to stay consistent with the corrected statements (`res:P14.S6.R08a.rem`, `rem:P14.S7.R06.eta`, `rem:P14.S7.R06b.ledger`, `res:P14.S7.R08.Ledger`, `res:P14.S7.R09.rem`).

All three files were edited and recompile: `P14_S6_audit` 16 pages, `P14_S7_a_audit` 19 pages, `P14_S7_b_audit` 20 pages; each with 0 undefined control sequences and 0 multiply defined labels (undefined references to other files only). Backups of the three files as found: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P14_d/*.orig.tex`.

## 1. Table

### P14_S6

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S6.R01 | `Deduction.CH.IdentU` | DEVIATION | (R1) to (R5), the budget bounds (`BNBoundsU`) and the gap (`gapA`) agree; but the numbers `a(t)` were declared positive inside the definition of "reads", whereas `IdentU` has `a : H -> R` with no sign condition (positivity is only what gives `MAIN(a,w)` a meaning) | "positive reals" replaced by "real numbers"; positivity moved into the sentence defining the gap; one sentence on `a(t) >= 0` (`MAIN(0,w)=0`, as in Lean where `MAIN ell 0 w = 0`) |
| P14.S6.R02 | `Deduction.ch_top_main_eq` | DEVIATION | Lean: no sign hypothesis at all (junk logarithms); printed: `a(t)>0` (through R01) and `w>0`. Special case; the case `a(t)=0` is a meaningful case covered by Lean and by the form (5) of P3.S3.R02 | hypothesis `a(t)>0` now explicit; sentence added: both identities hold for `a(t) >= 0` with `MAIN(0,w)=0`, with its one-line reason; parenthesis saying what the formal statement covers |
| P14.S6.R03 | `Formalism.MainNotions.Lnk.Mod` | EXACT | model = `Mod` (fields `i0, av, bv, pt, point_base_value, pt_w`); record = `Mod.data` field by field (`delBar = exp(-x^(ez/7))`, `ez = eps/J`; `HH = x^CH b`; `ASK` formed with `arithOf` of the host of `i0`; `w` through `eP`); the two omitted entries (`logGam`, `Ta`) and the restriction to `x > xF` are stated in the text | none |
| P14.S6.R03a | `Formalism.MainNotions.ChainTied` | EXACT | (T0) to (T8) = `Ident`, `SizeData_2`, `ErrWindows ... eK K`, `BNBounds`, `GrowthInequalitySizes`, `ThinScales`, `ValuesAtX`, `CostWindows`, `RestSize`; `TiePts/TieGlobal/TieLocal/TieArith` are built into the choice of the record; the existential `ell` of Lean is pinned to `ell_{i0}` off the trivial character (P1.S5.R12 (iv), read); `x0 > xF` added in "tied at all large x" (equivalent: raise the threshold). All this is said in the note after the definition | none |
| P14.S6.R03b | `...ConductorDivisibility.jnt_induces_ch` | EXACT | paper-level lemma on the character `xi_phi` of P1.S5.R11/R12; each item is the statement of a listed root (`jnt_reads_apply`, `jnt_psC_Phi`, `jnt_chC_Phi`, `jnt_induces_ch/ps/chps`, `log_deriv_L_one_eq_of_induces`, `jnt_prim_isCharED`, `prim_one_iff`) with `xi_phi` in place of the Lean character `prim D psi` (chosen through the unramified primes); the difference is stated in the note after the proof and the printed proof is complete for the printed form | none |
| P14.S6.R04 | `Formalism.MainNotions.Lnk.Mod.hAD` | EXACT (stronger) | (a) is proved for any two members (Lean: `i0` and `pt u0`); (b1) to (b6) = `sum_places`, `pt_w`, `main_eq`, `data` fields, `ident`; (c) = `char_at`/`Char_at` (Lean: all real `x, eps`; printed with `x' > 0`, the only range where the real powers are defined) | none |
| P14.S6.R05 | `Formalism.MainNotions.Lnk.nodes_at` | EXACT (stronger) | (i) to (iii) = conclusion of `Nodes_at`, threshold `max(xF+1,3)` = `nodesF`; (iv), (v) are proved from (S2) alone (Lean `av_facts` takes them from `Win_at`) | none |
| P14.S6.R06 | `...Lnk.size_windows_of_thick_density` | EXACT (stronger) | (W1) to (W17) = the 17 conjuncts of `Win_at ... 5 c6`; explicit thresholds `y_1..y_5`, `y_7` where Lean has existential ones; (b) = `thick_density_of_construction` with `C_T = max(C_T2,0)+1`, `kappa = min(eps/2, eps^2/(12 C_T^2))` as in `size_windows_of_thick_set` | none |
| P14.S6.R07 | `UpperTheory.Top.divinN_of_hypV` | EXACT (stronger) | hypotheses `0 < eps`, `HypV`, `LinkN`, `SmallLevelRankEq`; conclusion `DIVinN` with constant `|C|+1`; threshold `max(x1,x3,x4,x6,xF+1)` with `x6` explicit | none |
| P14.S6.R08 | `...Loss7.stLoss7` | EXACT | (a) = `stLoss7` (`ChosenTT`, `ChosenBadp`, `LinkG` give `LossesSmallShares`); (b) = `lossF_of_7` (conclusion `LossFS Fm 0`, with the clause "some member has these top weights"); (c) = `chosenWS_of_wall` (threshold `max(x_w, xF+1)`); (d) = `loss_requirements_of_small_shares`. `aWin` has exponent `Scale.A/2 = 13` | none |
| P14.S6.R08a | `UpperTheory.Top.topDesWin` | EXACT (stronger) | Lean has a ninth closed hypothesis `hEta` (`LinkEta`) and (5) with `LinkDIVt = LinkEta -> DIVinN -> LinkDIV`; printed: no `hEta`, and (5) without the premise. The hypotheses of the Lean statement imply the printed ones (conjunction and implication of closed properties), so the printed theorem contains the Lean one; its proof is the Lean proof without the unused step. Conclusion printed for the given `(eD,eL)` (Lean: existential, proof returns them) | statement unchanged; one sentence added to `res:P14.S6.R08a.rem` deriving the formal statement from the printed one |

### P14_S7_a

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S7.R01 | `Formalism.MainNotions.Lnk.linkCore` | EXACT (stronger) | 14 hypotheses = `CountF, SlopesMF, SlopesNF, LatF, NodesF, FrameF, LossFS, CharF, WinF, ChosenTT, ChosenQD, ChosenThin, LinkIRR, LinkDIV`; signs `0<=Cabs, 0<=CH, 0<=eL, 0<c6`; witnesses `K = max(Cd,0)+Cc+Cs+C1+Cl+6`, `cHH = CH`, `CL = C5`, `x0 = xF+1+sum|y_i|` as in the Lean proof | (e): the set relative to which (Size) is taken (`T2 = dig(S_2)`) is now named (notation only) |
| P14.S7.R01a | `...StandardLattice.PartFiveFamilyBounds` | DEVIATION | (PF), (Z5), (Z6), (CV), (T2), (T5), (Ch7) agree with `Conclusion5_2`, `famC Conclusion5/6` (`Nums`, `Wts`), `tCV`, `FamU family_property_and`, `FamU CongruenceLatticeLengthBound`, `Chosen7`. But the sentence defining thick places used the undefined symbol `dig` and "s in T_2", where T_2 is elsewhere the thick set of the host (already shifted by the base class) and here stood for the second set S_2; and the letter `t` was both the third rank (in `N_j`, `mt`) and an element of the top set (fault (d)) | thick places written as `tau_2(z a_0 + u_0(P))`, `z in S_2`, identified with `tau_2(T_2)` of P2.S5.R05 (d); top places written `tau_1(Top)` |
| P14.S7.R02 | `Formalism.MainNotions.linkGLOBAL7_items` | EXACT (stronger) | `0<=Cabs, 0<CH, 3<=C0`; hypotheses `h5, hZ2, hZ3, tCV, hT2, hT5`, `TuSize`, `WeightVectorSmallSharesSeven`, `GlobalTheoremInputs`; conclusion `ChainTied Fm Cabs 0 ...`; explicit constants (`eK = 5`, `CL = C5`) as produced by the Lean proof | none |
| P14.S7.R02a | `Formalism.MainNotions.linkGLOBAL7_min` | EXACT | (E1) to (E11) = `h2b, h2v, h3, hZa, hZb (C5 real), tCV, hW, hmu, hI, hR, hB`; (c) = `Wire.linkGLOBAL_of_7w` | none |
| P14.S7.R03 | `Deduction.ch_top` | DEVIATION | Lean: `a : H -> R`, no positivity hypothesis (`SizeData_2` gives `aT >= 0`); printed: "the positive reals a(t)". Special case | "positive" removed; the conclusion now says that `a(t) >= 0` by (S1) and (R1) and how a term with `a(t)=0` is read |
| P14.S7.R04 | `UpperTheory.Comparison_2.core_gm` | DEVIATION | Lean: every `Level` (`core_gm`, `level_gm_le_on_family_scales`); printed: only the cyclic level of a primitive character. `CoreAtH` = the printed "tied record" clause by clause, except that Lean has `a : A -> R` (printed "positive reals") | part (c) added (general levels; the printed proofs apply verbatim, Theorem B being stated for every level); "positive reals" replaced by "real numbers (positive if x>1 by (Size))" |
| P14.S7.R06 | `GlobalTheory.Top.closed_linkEta_of_duty` | DEVIATION | fault (c): the printed statement is the second root (`closed_linkG_of_duty`, which it matches); the statement of the first root (same hypotheses, `Closed (D3 3 A) LinkEta`) appeared only in a remark | second assertion (closedness of L_eta, with the content of `LocsCoverTw`) added to the statement, marked as not used and not proved; the remark after the proof is now the Ledger for it |
| P14.S7.R06a | `GlobalTheory.Top.link_alt_alt_alt` | EXACT | hypotheses `hPA` (R6), `hLamP` (R7), `hDivG` (R8), `zL` (R38, closed); conclusion `Closed (D3 3 A) SmallLevelRankEq` | none |
| P14.S7.R06b | `Formalism.MainNotions.freeTT_holds` | DEVIATION | (i) to (v) agree with `FreeTT`, `SlopeLineT`, `IntegralityLevelZeroUnderForms`, `hecke_ramified_zero_all`, `SecondBranchIntegralityUnderForms` (hypotheses in the right places: no Hida setting in (i)). But condition (b) of "tied at level zero" was printed as "the admissibility condition of the bottom forms of u at the places above T"; Lean: `admS D u = (D.mem u).C.StabZero`, the triviality of the stabilisers of all classes of level 0 of the column chain (no places above T) | (b) rewritten as the Lean condition; the Ledger remark adjusted |

### P14_S7_b

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S7.R06c | `...Wire.famGLmin_of_realPlaceSecondLayer` | EXACT (stronger) | (i) = `Closed C RealPlaceSecondLayerConditions`, (ii) = `forall D, MassRatioUnderVolume D` (`VolumeRatio_2`, with the quotient convention stated explicitly), (iii) = `forall D, GenusMassAt D 2`; conclusion `FamGLmin C 4`; the "more precisely" sentence matches the Lean proof (`Closed.of_all` for E1, E3, E4, E5; `tie.imp` for the others) | none |
| P14.S7.R07 | `GlobalTheory.Top.link_gl` | EXACT | two closed properties, `ChosenE Fm 3 CH -> NuFullF and MuRank`, and `TuSize -> DGamSize -> LinkGLOBAL Fm 2 CH 3 2 0` | none |
| P14.S7.R07a | `...LocalQuadraticParts.adm2` | EXACT | (adm2) = `adm2`; the ten items = the ten fields of `DivisionKernelConstantBounds` in order (`adm11` uses the product over `{g0,g1}`, equal to `g0 g1` since `g_ne`) | none |
| P14.S7.R07b.L1 | `Formalism.L2.G.Adm2InU.period_geTU` | EXACT (abstract form) | the printed lemma is the algebraic core of the root (`pair_core`, `val_step`) for an arbitrary lattice and semilinear map, with a complete proof; the root is its application with `c = v_w(D_Gamma(u))`, made in Cases 1 and 3 of the proof of R07b | none |
| P14.S7.R07b | `GlobalTheory.Top.closed_family_admissible_twist_link_alt` | EXACT | seven hypotheses `aPt0, aPtTw, aPer0, aPerTw, aP10, aAtG` (closed) and `hServ` (not closed); conclusion closed "adm2 eventually" | none |
| P14.S7.R07c | `GlobalTheory.Top.selection_closed_of_wu_decay_alt` | EXACT | `hWu` (R14), `hRF` (R15), `selJ` (D6), `jOn` (R26), `rRows` (R27); conclusion `Closed (D3 3 A) ComplementCountFamily` (`adm13`) | none |
| P14.S7.R07d | `GlobalTheory.Top.wire_sel_alt` | EXACT | (b) is the root (`Wire4Alt ... 2`: `0<=Csz`, `DGamSize`, `RowsAtSelAlt`, one-map row eventually, `BuRational` eventually, `DIVinN` give the package with `Cabs = 2`); (a) states three steps of its proof (`hDivR`, `hDcPt`, `hD0`) and is proved in the text | none |
| P14.S7.R08 | `Formalism.L2.DIV.closed_linkDIVt_of_closed_bridge_kernel` | DEVIATION | the root is general (any class, any `Cabs`, any kernel data): closed `[sizes] => DKB` gives closed `[sizes] => LinkDIVt`. Printed: the composite for `Des(A)`, `Cabs = 2` and the kernel data of sigma, with the hypothesis derived from the record (`hBR`, `hDIV` of the proof of the R09 root). Special case/composite | general form added as last sentence of the statement; the Ledger of R08 extended (the last paragraph of the proof is written for `Cabs = 2`) |
| P14.S7.R09 | `UpperTheory.Top.shape_closed_link_n_of_green` | DEVIATION | fault (c): the root's statement is `Green -> TopShapeAlt True True (Closed . LinkN) TopG`, that is Theorem D (R10); the printed statement lists the steps of its proof ((DE), (1), (3) to (9)). Each step agrees with a `have` of the Lean proof, except that (2) `LinkEta` is not listed and (5) is printed without the premise L_eta (stronger; proved in R08, the Lean proof `linkDIVt_of_rowsF` discards the premise: `intro _ hN`) | closing sentences added to the statement: what the single formal statement is, and the two differences |
| P14.S7.R10 | `GlobalTheory.Fc.forall_goal_of_shape_of_hyps` | EXACT (stronger) | root is the passage from the record (`HypsAlt`) to the shape; applied to the root of R09 with `V = NR = True` it gives `TopG`; printed with the explicit exponents `(2,0)` (Lean: existential; the proof passes `2 3 2 0`), said in the remark | none |
| P14.S7.R00a | `Formalism.MainNotions.Lnk.Count_at` | WRONG (as printed, clause (Nod)) | all clauses agree with `Count_at, SlopesM_at, SlopesN_at/LoU, Lat_at, Frame_at, Loss_at/Reads, ChTT_at, ChQD_at/BoundsAtX, ChThin_at, Char_at, Win_at`, except (Nod): printed "thick at u_0(P) (P1.S5.R01, for the thick set T_2)". The thick set of a host is `{z a_0 + v_0}` (P2.S5.R05 (d)), so the literal clause bounds the weights at `((0,1), z a_0 + 2 u_0(P))`; Lean (`Nodes_at`): `T2 = dig(host.T2)`, thick at `u0` = `((0,1), dig(s)+u0)` | (Nod) rewritten: thick at `u_0(P)` in the sense of P14.S6.R03, with the formula, the set relative to which P1.S5.R01 is applied, and the equivalent form `rho = c(tau)`, `tau` a thick place |

## 2. Details for every DEVIATION and WRONG

### P14.S6.R01 and P14.S6.R02 (DEVIATION, special case; fault (a), second half)

Lean:
```
def IdentU (Dd : Data U0 W Top m f) (tr : U0 → H) (D : ArithData H) (N : ℕ) (ell : ...) (TT : Finset H)
    (a : H → ℝ) (w : H → Fin m → E0 × H → ℝ) (eT : Top ≃ TT) (eP : Fin f ≃ PhiSet) : Prop := ...
lemma ch_top_main_eq ... (hId : IdentU Dd tr D N ell TT a w eT eP) (u0 : U0) :
    Dd.Main u0 = ∑ t ∈ TT, ∑ j : Fin m, (MAIN ell (a t) (w (tr u0) j)).re
def MAIN (ell) (a : ℝ) (w) : ℂ := (a : ℂ) * (((Real.log a - 1 - γ : ℝ) : ℂ) + ell chC - ...)
```
No sign hypothesis on `a` or `w`. The printed R01 took the `a(t)` positive inside the definition of "reads", and R02 assumed `w>0`. For `w <= 0` the Lean statement is about junk logarithms and dropping it is right; for `a(t) = 0` it is a meaningful case (`MAIN ell 0 w = 0`, and P3.S3.R02 says its form (5) covers `a_t = 0`), which matters because under (S1) one only has `a_t >= 0`.

Changes. R01: `a(t)` are real numbers; the gap is defined for `a(t) > 0`, `w > 0`, and for `a(t) >= 0` with `MAIN(0,w) = 0`. R02: hypothesis `a(t) > 0` explicit; added sentence "both identities remain true if `a(t) >= 0` only ... the terms of such a tau ... are 0", and a parenthesis on the formal statement. The printed proof (case `a(t) > 0`) is unchanged; the case `a(t) = 0` is justified in the added sentence itself (a zero term on each side), so no Ledger was written.

### P14.S7.R03 (DEVIATION, special case)

Lean:
```
theorem ch_top ... (a : H → ℝ) ... (h1 : IdentU Dd tr D N ell TT a w eT eP) (h2 : SizeData₂ Dd C Xpp)
    (h3 : ErrWindows Dd C Xpp eK K) (h4 : BNBoundsU Dd T2) (h5 : LargeX Dd.x Dd.ε K C.cHH eK) (u : U0) :
    gapA D N ell TT a w (tr u) ≤ Dd.x ^ (CErr C * Dd.ε) * errorBracketSizeWindows Dd.x Dd.ε (card H) TT.card T2.card m Dd.b Dd.k Dd.a
```
(`CErr C = eDiv + eLoss + 3`, `KBig = 200 (1+K)^2 (1+cHH)(1+eK)`, bracket as printed after `x^eps/(n (n x^-eps)) = x^(2 eps)/n^2`.) No hypothesis `a(t) > 0`. Change: "the positive reals" became "the real numbers", and the conclusion states that `a(t) >= 0` follows from (S1) and (R1) and how `a(t) = 0` is read. The proof cites R02, whose statement now covers `a(t) >= 0`.

### P14.S7.R04 (DEVIATION, special case of the level)

Lean:
```
theorem core_gm : ∀ (Λ : Level) (eD eL K cHH eK C eps : ℝ), 0 < eps → ∃ x1 : ℝ, ∀ x ≥ x1, ∀ (φ : Frame) (H : HostAx φ) (TT : Finset φ.A),
    EAtH Λ H.toHostRaw TT x eps C → CoreAtH H.toHostRaw TT eD eL K cHH eK eps x → Λ.Gm x ≤ x ^ (1/2 + (eD + eL + 7) * eps)
theorem level_gm_le_on_family_scales (Λ : Level) : ChebyshevInequalityOnWindows ... Λ
```
`Λ` is any level; the text had only the cyclic level of a primitive character `psi`. `CoreAtH` was compared clause by clause with the printed "tied record" (`HostAddCharCompatible`, `Dd.x = x`, `Dd.ε = eps`, the three bounds on the constants, `forall s in A0, exists u, tr u = s`, `IdentU`, `SizeData_2`, `ErrWindows`, `BNBoundsU`, `SizesA`, `ThinScales`, `CostWindows`, `RestSize`, `T2 subset A0`): it agrees, with `a : A -> R` in Lean. Changes: part (c) (general levels; the letter `K` is the real constant, the level is written with a calligraphic L to avoid a second meaning); "positive reals" replaced by "real numbers" with the remark that they are positive for `x > 1`. The printed threshold `x_2` does not depend on `(eD,eL)` (Lean's does, through `ch_core`); this is the explicit threshold of Theorem B (P1.S5.R15, read) and is a stronger form. The proofs of (a), (b) use Theorem B, which is stated for every level, so (c) needs no new argument.

### P14.S7.R06 (DEVIATION, fault (c); proof repair)

Lean, first root and second root:
```
theorem closed_linkEta_of_duty : ∀ (𝒜 : FamClass) (sel : TwistSelection 𝒜) (hduty : ∀ Fm, 𝒜 Fm → Duty Fm), Closed (D3 3 𝒜) fun Fm _ => LinkEta Fm
theorem closed_linkG_of_duty   : ∀ (𝒜 : FamClass) (sel : TwistSelection 𝒜) (hduty : ∀ Fm, 𝒜 Fm → Duty Fm), Closed (D3 3 𝒜) fun Fm _ => LinkG Fm
def LinkEta Fm := ∃ x0, ∀ x ≥ x0, ∀ i, N.LocsCoverTw (Fm.D x i)
def LocsCoverTw D := ∀ j' w', 1 ≤ j' → j' ≤ D.R.m → muAt w' ≠ mu0 → ∑ i ∈ locs j' w', finrank (O i) (Mt i) = finrank LL (MtL (muTw w') j')
```
The proposition stated only the second. Change: the first is now the second assertion of the statement, with the content of `LinkEta`, and marked "not used in this paper, proof not given". The remark `rem:P14.S7.R06.eta` directly after the proof is retitled Ledger and says what is not established (the deduction of the covering condition from the three components of the tied self-dual data; Lean entry `Formalism.L2.linkEta_closed`, not read). The blueprint treats L_eta as a dead hypothesis; whether to prove it or to keep the Ledger is a decision for the editors.

### P14.S7.R01a (DEVIATION, undefined symbol and fault (d))

Lean: `IsTop D τ := plc D τ ∈ D.host.topPlaces`, `IsThick D τ := plc D τ ∈ D.host.thickPlaces`; `Lnk.thick_iff`: with `T2 = dig(host.T2)` and `u0` the base class, `IsThickAt T2 u0 ρ ↔ gOfM ρ ∈ host.thickPlaces`. The printed sentence "tau_2(dig(s)+u_0(P)), s in T_2" used `dig`, which no section of the paper defines, and T_2 for the second set `S_2` (in P2.S5.R05 (d), P3.S4.R02 and P14.S6 the thick set T_2 is `{z a_0 + v_0}`); and `t` was the rank in `N_j = k+j(t+1)`, `mt`, and an element of the top set in "tau_1(t), t in Top". Change: one sentence rewritten. Everything else in the definition was compared with `Conclusion5_2` (`Conclusion5`, `TorusPairsWithVariant`, `VandermondeVariationBound`, `lowB`), `Nums` (16 conditions), `Wts` (8 conditions), `flipTwoThree.Conclusion5/6`, `family_property_and`, `CongruenceLatticeLengthBound`, `Chosen7` and its eight clauses, and agrees.

### P14.S7.R06b (DEVIATION, a hypothesis described differently)

Lean:
```
def ConcreteFormsLevelZero (D) (u) : Prop := FormsTwistCompatibilityFamily D u ∧ product_first_zeroth_parts.admS D u
def admS : Prop := (D.mem u).C.StabZero
def ColumnChain.StabZero C : Prop := ∀ c, Subsingleton (C.stab 0 c)
```
Printed (b): "the admissibility condition of the bottom forms of u at the places above T holds". Change: (b) is now "every class of level 0 of the column chain of u has trivial stabiliser". The result has no printed proof (Ledger `rem:P14.S7.R06b.ledger`, already present and adjusted), so no proof is affected; R06c already used (b) in the Lean form.

### P14.S7.R08 (DEVIATION, special case/composite of the first root; proof repair)

Lean:
```
theorem closed_linkDIVt_of_closed_bridge_kernel (𝒟 : FamClass) (Cabs : ℝ) (Rk : ∀ Fm, 𝒟 Fm → Σ' x0, ∀ x (hx : Fm.x1 < x), x0 ≤ x → ∀ i, DivisionKernelData (Fm.ex x hx i))
    (h : Closed 𝒟 (fun Fm CH => ∀ hc : 𝒟 Fm, TuSize Fm → DGamSize Fm → DivisionKernelConstantBounds Fm (Rk Fm hc) Cabs CH)) :
    Closed 𝒟 (fun Fm CH => TuSize Fm → DGamSize Fm → LinkDIVt Fm Cabs CH)
```
The printed statement is this for `𝒟 = Des(A)`, `Cabs = 2`, `Rk` = the kernel data of sigma, together with the verification of `h` from the record (the `hBR` of the proof of `shape_closed_link_n_of_green`), and with the conclusion in the form without the premise L_eta (stronger, correct: `linkDIVt_of_rowsF` begins `intro _ hN`). Change: the general form added as the last sentence of the statement. The last paragraph of the printed proof is written for `Cabs = 2` and uses nothing special about it, but rests on P13.S6.R07, which is not yet in the paper; the Ledger `res:P14.S7.R08.Ledger` says so. Reported under needs_proof_repair.

### P14.S7.R09 (DEVIATION, fault (c))

Lean: `theorem shape_closed_link_n_of_green : GLq.Green → Fc.TopShapeAlt True True (fun 𝒞 => Closed 𝒞 fun Fm _ => LinkN Fm) Top.TopG`, where `TopShapeAlt V NR N G` is "for every class, selection and the listed properties of the record, `G`", and `TopG = ∀ la G, 1 < la → HostExW la G.req → (∀ Fm, G.cls la Fm → HypV Fm) → FamilyClassConnected (G.cls la)`. So the root states Theorem D. The printed R09 states the intermediate assertions of its proof body (lines 35 to 55 read): `hE` (DE), `nRest` (1), `closed_linkIRR_of_join_count` (3), `link_alt_alt_alt` (4), `hDIV` (5), `hgl.1` (6), `closed_linkG_of_duty` (7), `link_alt_alt_bis` (8), `hgl.2` (9), with classes `WithChN A`, `WithChN (A and G.cls la)`, `G.cls la` and constants `2 3 2 0`; the Lean proof has in addition `closed_linkEta_of_duty` (2). The printed assertions are true statements proved by the cited results. Change: three sentences at the end of the statement say that these are the steps of one formal statement (R10), and name the two differences ((2) not listed, (5) stronger). The remark `res:P14.S7.R09.rem` adjusted accordingly.

### P14.S7.R00a (WRONG as printed, clause (Nod); fault (d))

Lean:
```
def Nodes_at : Prop := ∀ (e : Frame) (m : ℕ) (T2 : Finset e.A) (u0 : e.A) (w : Fin m → E0 × e.A → ℝ), D.R.toFrame = e → D.R.m = m →
    (∀ h, h ∈ T2 ↔ ∃ s ∈ D.host.T2, h = e.dig s) → D.host.u0.val = hval e u0 → (w tied to the lift weights on the image of the places) → (w = 1 elsewhere) →
    (∀ j ρ, InPhi ρ → 1 ≤ w j ρ) ∧ (∀ j ρ, IsThickAt T2 u0 ρ → L.sc.b ≤ w j ρ ∧ w j ρ ≤ L.sc.b + L.etaSz + 1) ∧ (∀ j ρ, InPhi ρ → ¬ IsThickAt T2 u0 ρ → w j ρ ≤ 2 * L.sc.b')
def IsThickAt (T2) (u0) (ρ) : Prop := ρ ∈ T2.image (fun t => thickPl (t + u0))
```
So the bounds `b <= w <= b + eta + 1` are asked at `((0,1), z a_0 + u_0)`, `z in S_2`. The printed clause said "thick at u_0(P) (P1.S5.R01, for the thick set T_2)", and R00a introduces T_2 as the thick set of the point, which is `{z a_0 + v_0 : z in S_2}` with `v_0 = u_0(P)` (P2.S5.R05 (d); also the proof of P14.S7.R01, Step 7, speaks of "the thick sets of the hosts"). With P1.S5.R01 (a) ("rho = th(s + u_0), s in T_2") this is the place `((0,1), z a_0 + 2 u_0(P))`, where the claim is false in general. Change: (Nod) now gives the formula, the set relative to which P1.S5.R01 is applied, and the equivalent form through the thick places. The same care was taken in P14.S7.R01 (e) (notation-only insertion). The other eleven clauses were compared conjunct by conjunct (Win: 17 conjuncts; Char: the four clauses of `Char_at`; QD: `BoundsAtX` for `kron(-q)`, `kron(-d)` and their product modulo `8qd`; Thin: `IsCharED`, range `y >= exp(x^(eps/3))/3`; Fr: the two stated readings at `u_F = 0`, `delta = 1` are the Lean values `x/0 = 0`, `0^{-1} = 0`).

## 3. Notes on results judged EXACT

- P14.S6.R08a. Lean hypotheses `hEta : Closed (Des C C0) LinkEta` and `hDIV : Closed (Des C C0) (TuSize -> DGamSize -> LinkDIVt Fm Cabs CH)` with `LinkDIVt = LinkEta -> DIVinN -> LinkDIV`. The printed (5) is `[sizes] => (DIVinN => LinkDIV)`. From `hEta` and `hDIV` the printed (5) is closed (rules (i), (ii) of P3.S4.R11), so the printed theorem implies the Lean theorem; the printed proof is complete for the printed form. This design is the one of P3.S4.R18 (c) and of the blueprint.
- P14.S6.R03a, P14.S6.R03, P14.S6.R04, P14.S7.R00a and the conventions of the two sections: every "eventually" of Lean is `∀ x ≥ x0, ∀ i : Ix x` without `x > xF` (except where `Fm.x1 < x` is written: `PartFiveFamilyBounds`, `famC`, `fam0`, `FamU`, `FrameNumberBoundFamily`); the paper speaks of members at scales `x > xF` and says so in Convention (1) of each section. Equivalent after raising the threshold.
- P14.S7.R06c (ii). The convention "a quotient by 0 is read as 0" is carried into hypothesis (ii) explicitly, with its consequence (`vol(W) != 0`); this is the Lean hypothesis `VolumeRatio_2` and is not silent. No change.
- P14.S7.R00a (Count). The convention `log|y|`, `log 0 = 0` is stated in the clause; no change.
- Labels. (Z5), (Z6) are side facts in P14.S7.R01a and size conditions of a point elsewhere ((Z1) to (Z24)); (T2), (T5) are side facts in P14.S7.R01a and clauses of the tied package in P14.S6.R03a; (F1) to (F14) are hypotheses of P14.S7.R01 and axioms of a family in P3.S4.R09. Every use in the three files is qualified by a reference, so no statement is ambiguous, but the clash is reported for the editors. In P14.S7.R01a (Z5), (Z6) the letter Sigma is a real variable next to summation signs.

## 4. NOT CHECKED

- The inner content of predicates that these statements name through other results and that were not unfolded here: `SizeData_2` against (S1) to (S11) and `ErrWindows0` against (EW1) to (EW6) beyond the conjunct lists shown above (Part III); the clauses (DIV1) to (DIV9) of `LinkDIV`, `LinkG`, `LinkS`, `NprimeMuR` (Part III); `DataB` (the constraints (B) of P6.S10.R05); `MassRatio_2`, `BaseVolumeEqualsMass`, `SigmaDegreeTwoSidedBoundOfGap` against P5.S3.R08, P5.S3.R17, P6.S10.R04; `FreeT`, `HeckeIntegralLevelZero`, `HeckeRamifiedLevelZero`, `SecondBranchInclusionLength` against P3.S4.R22a/R22b; `ColVal` against P6.S10.R09; `DivisionKernelData`, `DivisionPackageKernel'`, `IndefiniteRealisationConstantBounds`, `DefRowsFAlt` (R07a (pkg), R07d (b)); `Duty`, `TwistSelection`, `SelectionBundle` and the other components of the selection (R06, R06a, R07b to R09); `DGamSize`, `DGamSmooth`, `TwGood`, `WithChN`; `EAtH` against the host conditions (H); `HostAx` against "raw host with derived facts"; `Compl3`/`hExpl6` and `sExpl`.
- The numbering (R3) to (R40), (D6) of P14.S4.R06 was compared with the order of the arguments of `TopShapeAlt` and with the item texts of P14.S4.R06 for the items used in these files ((R3) to (R9), (R14), (R15), (R19), (R20), (R26), (R27), (R33) to (R35), (R38) to (R40)); the items (R28) to (R32) were matched by position only.
- P14.S7.R04: that `Level.Gm` for the cyclic level is the detector `G_psi` of the Introduction (P1.S2.R02 (4)) was not re-derived.
- P14.S6.R06 (b), P14.S6.R07: the explicit thresholds are proved in the printed proofs; they were checked there for arithmetic only in the cases listed in the table (`y_1` to `y_5`).
