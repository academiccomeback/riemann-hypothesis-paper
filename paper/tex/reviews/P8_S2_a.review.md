# Referee report: P8_S2_a (units P8.S2.R01, P8.S2.R04, P8.S2.R05)

Files reviewed: `paper/tex/sections/P8_S2_a.tex` and `P8_S2_a.evidence.md` (writer's draft).
I checked them against the Lean source.
Build of the draft (`--name P8_S2_a_ref`): OK, 19 pages, 0 undefined control sequences, 0 multiply defined
labels, 51 undefined references (other sections), 17 overfull boxes > 10pt (max 66pt).
Pointer check: all 59 `\LeanRef` names of the draft exist (`rhq.py sig`).

Summary: all three units are present in file order, with labels `res:<id>`, origin marks and `\Lean` lines. The
standing data (O1)-(O9) and (Y1)-(Y5) were checked definition by definition against `TermOp.lean`,
`TermDef.lean`, `IsPrimitiveSub.lean`, `BlockEnds.lean`, `FlagEEqHyperbolic.lean`, `GGMirabolic*.lean`,
`HidaSetting.lean` and `PoincareInHH.lean`. They are faithful: GCar/GRel, DCRel with the `zt` clause, which is
redundant under IsLift; Gt as an indicator; scl = 0 when the product is <= 0; blk, kOf, iotaOf/levi; vec, wt, ampN;
GG, Gam1, s0T, scalT; IsFixedConv, XS, AdmWit, IsGeneric, IsIdF, Relevant/LieN/dpsi; Zhat = (h(F_a, F'_b)); wRow/autLz.
No statement of a unit is wrong. One major gap and nine minor findings, listed below.

## P8.S2.R01: verdict CORRECT

Evidence: `Formalism.FourierDecayAlt.PB.FourParts` and `PB.SplitSum` (StatementPB.lean:113-124), with idSet, degSet,
ngSet, genSet, part, K, K0, AbsConv and IdDegenerate (lines 45-84). These are proved by `P.four_parts` and
`P.split_sum_alt`, wrappers of `t_FourParts` and `t_SplitSum`. The printed (a) and (b) state exactly this. The
hypothesis that the operators lie in a complete space is `[CompleteSpace H]`. The proofs are one-line set and
summation arguments, and the two pointers are appropriate. No findings.

## P8.S2.R04: verdict MINOR

Statement: the first root `Closed.KExpansionC_holds` proves `Full.KExpansionC`
(PoincareConstantEq.lean:118-129). Its hypotheses are FoldOK, InHH, FundExists, OOIntAll, OOFundIndep, AmpWellDef and
AbsConvT, and these are discharged by `OOIntAllC_outright`, `AbsConvC_outright`, `OOFundIndepC_holds`,
`AmpWellDefC_holds`, `FundExistsC_holds`, `FoldOKC_outright` (LevelSubgroupNormalized and WuDecay) and
`InHHC_holds` (Integrable ph). The printed (i)-(v) match FundExists, OOIntAll+OOFundIndep, AmpWellDef (one GRel step),
AbsConvT and KExpansion. `Kform` is `scl * <P_u T, P_u' T'>` in Mathlib's convention, so the printed identity is its
complex conjugate in the paper's convention, which is correct. The proof skeleton is `kExpansionC_holds_of`:
double transversal, `exists_NOcol_fund`, `slabFD_of`, `regroupC_all`, `kExpansion_of_steps`. It is followed by
Steps 1-3 and Lemmas L1-L6. I redid L2 (the coset bookkeeping S'r^{-1}s <-> Gamma_r\S), L5 (value of one orbit,
including the chi_2 conjugation), the assembly of (*), and Gamma_1 = prod |GL_k|/|U_k|. All are correct.

Findings:
1. (minor) Standing data, after (Y5). The text keeps only clauses (1), (2), (3), (5), (6), (7) of a reduction datum
   and gives no justification. The Lean statements quantify over `Y : Full X`, which also has `split`, `δ`, `M`,
   `agree` and `δ_pin`. I checked that no file using these fields lies in the dependency cones of the roots of R04 or
   R05 (the two cone hits are the definitions `ConcTie` and `LocTied` inside the statement of KppOffC). So the
   restriction is legitimate, but it must be said.
   FIX: one sentence saying that clauses (4) and (8) are unused and that the results hold for every reduction datum.
2. (minor) Before L4. The parenthetical "classes for right multiplication, which preserves Gamma^col by L1 applied to
   u'" is false: right multiplication by S^rat(u') does not preserve Gamma^col. In Lean, `ColCl` is the quotient of
   `GamCol` by `colRel`, i.e. gamma^{-1}gamma' in Srat(u') (RegroupPf.lean:34-48).
   FIX: define Cc(rho,rho') as the classes of that equivalence relation.
3. (minor) Proof, Inputs. "The level normalisation is part of the level conditions (formalized as
   level_subgroup_properties)". That declaration proves the normalisation for every Hida setting from compactness
   (`levelSubgroupNormalized_of_compact X AutKCompact_holds`), so the pointer does not state what the sentence says.
   FIX: keep the normalisation as a hypothesis, drop the pointer, and note that the formalization derives it.
4. (minor) (iv) and L6(ii) use ‖O_t‖ without saying which norm. With operator norms the constant C would miss a
   factor sqrt(dim). With Hilbert-Schmidt norms the bound is right, because a rank-one v⊗w* has HS norm ‖v‖‖w‖, so
   L6(ii) bounds the sum of ‖O_t‖_HS.
   FIX: use HS norms throughout and write the block-sum bound explicitly.
5. (minor, format) 17 overfull boxes > 10pt, caused by long names in the pointers.
   FIX: a local `\emergencystretch` group.

Pointers: the STATEMENT-READ pointers `orbit_unfold`, `double_coset_single_unfolding`, `termsLEC_of`, `ooLintSum_of`,
`slabAbsC_of` and `pointwise_majorant_by_columns` are each attached to a step whose argument is written in the text,
so they are acceptable. The Ledger items of rem:P8.S2.R04.ledger are real arguments: `gamUnipKu_holds` (dom 74),
`ratLevi_holds` (dom 43), `countC_holds` (dom 72), `frame_congruence_holds` (163 lines), and the level fact of P6.
They are justified as Ledger items.

## P8.S2.R05: verdict MAJOR

Statement: (a) is `TermOp.LemmaV` with `LemmaVC_holds`. (b) is `IdCellDiag`/`IdCellDiagC_holds` (u = u', with FN_u a
strict fundamental set of NOinf, (Y5)), `IdCellOff`/`idCellOffC_holds_of_vol` (u != u') and `idDegenerate_tO`.
(c) is `RowsConc.KppOffC`. Its proof `kppOffC_of_steps0` uses from KTwoHypotheses only `words_differ`, and from
ConcTie only LevelSubgroupNormalized and WuDecay. `words_differ` follows unconditionally from
`IdBlocks2.Geo.uS_ne`, so the printed strengthening (rem:P8.S2.R05.form) is correct. (d) is `CorankPos` via
`corankPos_tO`. Lean also assumes G(t') != 0 but does not use it, so the printed form is a correct strengthening.
The statements are faithful.

Findings:
6. (MAJOR) (b), diagonal. The computation a_t(rho,rho) = mu_f(K_2)/c_0(u) ∫... = id uses varsigma = c_0(u)^{-1} and
   cancels c_0(u). It therefore needs 0 < c_0(u) < ∞, which is never established. If c_0(u) <= 0, or if
   mu_N(FN_u) = ∞ (then c0X = 0 through toReal), we get varsigma = 0 and a(t) = 0 ≠ id. Lean supplies this through
   `VolPosC_holds` (dom 25) inside `idCellDiagC_of_steps3`. The finiteness of mu_N(FN_u) rests on the cocompactness
   of NO(u) in N(u)_inf (`noCofinite_holds` via `noCocompactC_holds`).
   FIX: insert the step, with the classical cocompactness of arithmetic subgroups of unipotent groups and a pointer
   to `VolPosC_holds`. Also treat V_{pi_u} = 0 separately.
7. (minor) (d). The proof uses G(F_u, F'_t) != 0, but G(t) is defined through the fixed representative F'_{c(t)}.
   The identification is the constancy of G on classes, which Lean gets from `gterm_G` via `TermFun_holds`. It is not
   cited.
   FIX: cite Ledger item (5).
8. (minor) (a). "R a closed subgroup containing RO(t), with the continuous character chi" is asserted without
   justification. Lean: `rClosedC_holds`, `psiInfChar_holds`, `roDiscreteC_holds`, and `nLamNinf` for RO(t) ⊆ R.
   FIX: one sentence with pointers. I proof-read the two pointers I added.
9. (minor) (c)(i) can be reconstructed. I proof-read `covariantRepZero_of_lemmaV` (lines 625-737). It splits on
   whether chi is trivial on R. If chi is not trivial, O_t = 0 by AvgCore. If chi is trivial, F_h(x) =
   W_u(hx)⊗W_u'(gamma^{-1}x)* is left R-invariant, pi_u(h)O_t = ∫_Omega F_h and O_t pi_u'(gamma^{-1}hgamma) =
   ∫_{h^{-1}Omega} F_h. Equality then comes from `shiftCore`, using a Haar measure on R that is invariant under
   conjugation by h (`rHaarRel0_holds`: `fixedDecompositionZero_holds` gives h = kappa n, then `conj_of_decomp`).
   The draft instead says "conjugating Omega_t by h gives again a strict fundamental set" and ledgers the whole
   covariance. This is inaccurate, and the ledger is too broad.
   FIX: write the main line; keep in the Ledger only the decomposition h = kappa n (172 lines, dom 43).
10. (minor) Ledger item (1) describes the content of `schurNFC_of` ("a copy of U(k) at some infinite place ...")
    although its proof was not read, so an inference is printed as fact. The actual content is `GeomB`
    (statement-read): there are unitary C_v such that every family (M_v) is realised by some h in the pointwise
    stabiliser, acting by ⊗π_{u,v}(M_v) and ⊗π_{u',v}(C_v M_v C_v*), followed by `SchurCoreA`.
    FIX: state GeomB in the Ledger and write the Schur step in (c)(ii). It is classical: external tensor products of
    irreducibles, the theorem of the highest weight, and Schur's lemma, applied with the distinct HC parameters of
    `uS_ne`.

Other checks: in (a) I redid the construction n = exp(sY), s = c delta^{-1}, c = g/(2N); it matches
`nonRelCharC_holds` (lines 118-262) and gives chi = e^{pi i} = -1. The G = 0 computation for identity terms (both
cases r_S >= 1 and r_S = 0) matches `gval_eq_zero_of_inSF`. The diagonal unfolding with Schur orthogonality and
(W4) is correct. The off-diagonal cell follows `idCellOffC_of_conjLift` (IdOffConj, IdOffIneq via
`idOffIneq_of_lift`, IdOffRO), with the conjugation and lift facts in the Ledger. For (d), I redid the Cramer
computation and the dimension count dim V - (2r_S+2) = k - 1. R05.L1: its proof via Weil's formula is a correct
standard argument. It is not the archive's route (`avg_core`, 263 lines, not read), and the text says so; no change
is needed. Ledger items (3) `rational_cocompact_holds` (dom 42), (4) `idMeetOneC_holds` (dom 9) and the conj/lift
facts, and (5) `term_function_const` (via `genericity_constant_double_cosets`, dom 57) are real arguments and are
justified.

## Rules W1-W12 and density
Within the rules. Lean names appear only in `\Lean` lines, `\LeanRef` pointers and the Ledger remarks. There is no
forbidden phrasing and no em dash, and the spelling is British. P14.S4.D01a/b and D02 are referenced but restated,
so no proof uses a later result. The density is at research level. L2 (Godement unfolding) and R05.L1 (Weil's
formula) are standard, but short and tied to the formal statements; I do not ask for them to be cut.

## Repair (done by the referee)
All ten findings are fixed in `P8_S2_a.tex`, and the evidence file has a REVIEW RESPONSES section. After the
repair: 63 pointers, all resolving. The build `--name P8_S2_a` is OK: 21 pages, 0 undefined control sequences,
0 multiply defined labels, 2 overfull boxes > 10pt.
