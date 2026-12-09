# Referee report: chunk P7_S5_d (unit P7.S5.R13, with its split D1, L1-L11)

File reviewed: `paper/tex/sections/P7_S5_d.tex` (writer's draft), evidence `P7_S5_d.evidence.md`.
Reference build of the draft: `build_section.py ... --name P7_S5_d_ref`: OK, 15 pages, 0 undefined control
sequences, 66 undefined references (other chunks), 1 overfull box (14pt).

Lean read for this report (PROOF-READ unless stated): `GlobalTheory.PdvClose.at_of_true_columns` (whole body),
`GlobalTheory.Pdv.At`, `Pdv.IsEntC`, `Pdv.Duty`, `Pdv.ColNorm`, `KerEntTied.TopPinned`, `KerEntTied.Adapted`, `AdaptedTh`,
`AdPl`, `adCoef`; `OrbitPlaces.{KFi, Stab0, KmapRat, LevelFree, EvenConditionsInert, EvenConditionsAtC,
EvenConditionsAllReal, JetIntegralityBis, EntGe, ThetaKernelShapeAtD, ShapeD, ofKer, Shape, Ent, Ent.row,
OrbitBoundWithoutOperator, OrbGe, OrbOK, BeOK, ThetaExpansionAllPlaces}`; `BasicNotions.KerEnt`, `KerEnt.UnUnit`, `LevFree`;
`UpperTheory.G2.{HasThetaProductForm, ShapeS, logS, beS, IsPos}`; `DworkPowerSeriesWeights.{genLog, BHyp, Unram, Integral,
mvExp, torus, lw, letterLog, de1, de2, s0, s1, s2, s1', s2', degE, degO, NoLowBidegree}`;
`product_zeroth_first_parts.{KvalGe, applyAt0, Gxz, minorXZ, ColChoice, expS}`; `G.IsCs`, `G.HEv`; `Ranks` (m >= 2);
L1 chain (`orbit_admissible_of_split_bound`, `five_le_of_class`, `five_le_of_prime_not_small_not_split`, `orbOK_of_class`,
`orbOK_iff`); `Ggeo.KerComb.comb_of_tied`, `L2.Ker.kernel_combination_form`, `TaylorLogMetric.{IsComb, admitted, DualB,
LocBasisW, tauSg, sgm}`, `GL3Columns.BasR`, `L2.Ker.ConjPr`; `T.isStandardBasesLatticeAtPlace_of_adapted_bases` (sig),
`KerStd.stdBases_of_basR`, `KerStd.StdBases`, `KerStd.stdSer`, `T.atLin_adaptedCoef_eq_standardSeries` (sig),
`T.partnerPlace_involutive_norm_conj_eq`, `KerStd.tauSg_invol_norm_conj_eq` (first level);
`Ggeo.frobeniusConjugation_conditions_adaptedKernelDatum_alt` (whole body); `KerStd.thetaExpansionRealPlaces_stdSer_of_adm`,
`UpperTheory.lattice_pairs_odd_degree_isometric` (bodies, top level); `Ggeo.AdmEntInt.kernelDatum_entries_integral_away_from_d`
(body); `Ggeo.KerShapeD.thetaKernelShapeAtD_ofKer_of_hyp_adapted` (body); `KerJ.ColSide`, `colSide_hyp` (body);
`Pdv.duty_of_std` (body); `Pdv.unUnit_stdKer`, `KerJ.unUnit_of_mtType` (bodies), `GL3Columns.KFTie` and
`KFTie.{un, cK, unS, unT, UnIs, unUnit}`, `KerJ.MtType`, `Pdv.UnStd.mtType_stdO`; `KerEntTied.RK`; `ThLoc.Inputs`;
`KerStd.BeFam`; signatures of `T.admissibleKernelSeries_inertPrime_nonConjugateFrobenius`,
`T.orbitBound_standardSeries_inertPlaces`, `T.frobeniusConjugation_conditions_adaptedKernelDatum`,
`T.kernelClassSums_carry_chainComplexForms`, `T.stab0_rec7_of_levelData`, `PdvKm.kmapRat_kerEntC'`, `kmapRat_kerEntC`.
Paper context read: `P7_S5_c.tex` (conventions (C1)-(C6), Lemmas R11.L1-L8, Theorem R11, Proposition R11.P1, Ledger R11.LG),
`P6_S2.tex` (R07, R08 and their ledgers), `P7_S4_a.tex` (R01, R05, R06), `P7_S3_d.tex` (R17 (a)), `P7_S5_b.tex` (R05 and
its remark), `P3_S4_b.tex` (R08a), `P7_S5_e.tex` (setting paragraph).

## Unit P7.S5.R13 (Definition D1, Lemmas L1-L11, Theorem): verdict MAJOR

The assembly of the theorem follows `at_of_true_columns` conjunct by conjunct and is correct: (K1) from
`kernelPairScalars_isUnit_trueColumns` (H0, H4); (K2) `kmapRat_kerEntC'` (H5 + RK); (K3) `kernelClassSums_carry_chainComplexForms`
(t' of the duty); (K4) `stab0_rec7_of_levelData` (H0 + level data of ex); (K5) and the parameters from
`admissibleKernelSeries_inertPrime_nonConjugateFrobenius` (CM-a, Host, Hyp, H6, H8), signs `fun _ _ => -1`; (K6)
`frobeniusConjugation_conditions_adaptedKernelDatum`; (K7) `orbitBound_standardSeries_inertPlaces` (Shape, row bound, H9, BeFam,
sg = -1); (K8) `jetIntegralityBis_ofKer_of_hyp`; (K9) `kernelDatum_thetaSeries_shape_at_d_adaptedBases`; (K10) `(hSh _).1`.
The unfolding of `Pdv.At` into (K1)-(K10) was checked predicate by predicate: the theta product form (HasThetaProductForm,
ShapeS, logS = genLog with iterate of `pos (2(n-1))`, beS with sg/2, BHyp with torus weight lw = (-1)^s p^s, NoLowBidegree,
de1/de2 = delta_1/delta_2 with the brackets as printed, letterLog, Unram), the jet valuation (KvalGe/applyAt0/Gxz), ShapeD
(|S| <= p^{1/2}, |u_t| <= 1, |m! coeff| <= 1, exp(-S sum u_t sum X_(0,t)X_(1,t))) all agree with the text. The statements of
L1-L11 agree with their Lean roots. The parity hypotheses `Even (N i * N (i+1))` are rightly dropped (k even, t odd), the
quantifier "for all Ee : Ent D" in the shape hypothesis is rightly replaced by the diagrams of the point (Shape reads Ee only
through its diagrams for i < m, which `Ent.nu_row` fixes), and ColNorm's `j <= m - 2 + 1` is `j <= m - 1` because `Ranks.two_le_m`.
No blocker. The findings:

### Majors

**M1 (duplication of P7.S5.R11; C.1 (7), density).** The chunk re-proves and re-defines material that the preceding chunk
(P7_S5_c, unit P7.S5.R11) already contains, with different notation:
- L1 is Lemma `res:P7.S5.R11.L1` verbatim (same Lean roots, same statement, same proof).
- L2 is Lemma `res:P7.S5.R11.L8` (same roots `comb_of_tied`, `kernel_combination_form`; same statement in other letters).
- L3, Steps 1-3 and the inert/signal half of Step 4, is Lemma `res:P7.S5.R11.L3` (same roots `isStandardBasesLatticeAtPlace_of_adapted_bases`,
  `stdBases_of_basR`); only the case p = d ((iii)) is new.
- The paragraph before L3 redefines the standard series and systems of standard bases of (C3), (C4) of P7.S5.R11; D1 redefines
  "p-adic combination" (= p-combination of (C4)), "admitted" ((C3)), the "host condition" (= "the host datum exists", (C5)),
  "adapted" (= (Ad) of R11) and the jet valuation (= `res:P7.S3.R17` (a), there with the same minors and the same partial
  pairing; the draft cites P7.S3.R11 instead).
Fix: cite these results and definitions; keep only what is new (the p = d case of L3, L4, L5-L11), and state once the
dictionary between the two chunks' notations.

**M2 (unledgered gap in the proof of the theorem, steps (K2)-(K4)).** The draft obtains (K2) "by P6.S2.R08 (i)", (K3) "by
P6.S2.R07 (ii)" and (K4) "by P6.S2.R08 (ii)", without checking their hypotheses. The ledgers of those results say explicitly
that at the constructed points the hypotheses are verified in Part VII and not reconstructed in Part VI:
P6.S2.R08 ledger (1): the image hypothesis on the rational vectors of the constructed entry data is `GlobalTheory.PdvKm.vqTie_kerEntC`
(with `frameWeightPolyDivByDet_proof`); P6.S2.R07 ledger: the hypotheses of (ii) come from `GlobalTheory.KFiClose.kFi_of_tie`
(entireness `KerTieEntire.kerTie_entire`, kernel law `T.classSum_term_law_stabiliser_target` (243 declarations), Fock ties);
P6.S2.R08 ledger (2): the injections of the stage-0 stabilisers of the twisted chains come from `Pdv.StabZero.gam_eq_one`.
This chunk is the Part VII consumer, and neither proves nor ledgers these steps. Fix: a Ledger remark after the theorem with
these entry points (Lean: `PdvKm.kmapRat_kerEntC'` -> `kmapRat_of_vqAll` + `vqTie_kerEntC`;
`T.kernelClassSums_carry_chainComplexForms` = `KFiClose.kFi_of_tie` (335); `T.stab0_rec7_of_levelData` =
`Pdv.stepZero_trivial_stabilisers_trueColumns`), and the proof text says which hypotheses are taken from there.

**M3 (statement not self-contained; forward references).** The hypotheses (H0), (H2), (H4), (H5), (H7) and the data
$I,l,Z,l_0$ are records of the construction of points in Part XIV (true-column inputs, pins, laws, later stages, standard
kernel datum, top chains: P14.S2.R30ab, R31b) and are not unfolded (the evidence admits it); the division datum $Y$ is cited as
P3.S4.R08a but is defined in P13.S1.R02 (forward); "constructed kernel entry datum (P6.S2.R08)" is defined nowhere in the
paper (P6.S2.R08 neither defines it nor the kernel entry datum: its ledger only names `kerEntC`). W2/W6 require the statement
pass to end with notions defined earlier. Fix in the chunk: correct the citations (P13.S1.R02 for the division datum; the
construction of entry data named as such), make the forward references explicit; the real repair (moving the definitions
of the true-column records before Part VII, or restating the theorem for an abstract tied kernel datum with the duties as
hypotheses) is an editors' decision and cannot be made inside this chunk.

**M4 (Definition D1 incomplete).** (K2) speaks of "rational value vectors of E", which D1 never introduces; D1 says the kernel
entry datum "consists in particular of" embeddings, series and scalars, attributes the datum and its kernel-form identity
to P6.S2.R08 (which contains neither), and paraphrases the kernel-form identity without the projections it involves. Lean
`KerEnt` has the fields `lam`, `iL`, `Th`, `VQ`, `ev`, `ev_inj`, `prS`, `prT`, ..., `un`, `un_ne`, `kform`. Fix: introduce in
D1 the $\LL$-spaces of rational value vectors $V^Q_{u,\mu,i}(c)$ with their injective semilinear evaluation maps, the two
projections, and state the kernel-form identity; state (K2) with them.

### Minors

**m1 (notation, W6, C.1 (1)).** Fixed letters reused: $t$ is the step of the chain (used as such in "$N_i=k+i(t+1)$, $t$ odd"
in D1 (0)) and the kernel datum, and the index in (K9) ($\sum_{t\in A}u_t$) and the translates $t_k$; $E$ is the host field
($E^{N_j}$, $\cO_E$, $M_N(E)$ in L2-L4) and the kernel entry datum in the same lemmas; $m$ (number of lifts) is a monomial in
(K8), (K9), L7; $\mu$ is the tuple and the monomial of \eqref{eq:P7S5R13-pair}; $a,b$ (fixed) are matrix indices next to
"$\le 2a$" in (H10); $u$ in $u_t$; $n$ in the theta product form; $K_0$ (subfield) collides with the step $K_0$; $\epsilon$ for
parameters and units beside the fixed $\varepsilon$; $Y$ (division datum) collides with $Y_j$, $Y(L,L')$ and the variables
$Y_{\tau,a',a}$; $L$ is the size data and a lattice. "$t.\mathrm{ent}$" is Lean dot notation in printed statements (L2, L6-L8,
L11, theorem). Fix: kernel datum $\mathfrak k$ (as in P7.S5.R11), entry datum $\mathcal E$, $\mathcal E_{\mathfrak k}$ its
entry datum, point $\mathsf P$, size data $\mathsf L$, division datum $\mathsf d$ (as in P3.S4.R08a, P7.S5.R11, P7.S5.R19),
indices $\mathsf a,\mathsf b$, monomials $\mathfrak m$, parameters $(\upsilon,\beta,\mathrm{sg})$ (as in P7.S4.R01, R06), positions
$z^{(e)}$ (P7.S4.R01), subfield $\Bbbk_0$, $\mathsf n$.

**m2 (W7).** Lean identifiers in the running text of proofs ("(Lean \texttt{...})" in L3 Step 4, L5, L7 Steps 2-3, L8, L9, L10,
L11). Fix: words in the proofs, names in the Ledger remarks and Lean lines only.

**m3 (wrong statement in Remark D1.rem).** "In (K10) the formalization requires the shape conditions for every entry datum on
D": the quantifier over all entry data is in the hypothesis of the theorem ((H10)); (K10) in `Pdv.At` is `Shape` for the one
entry datum `ofKer ... E ep be sg`. Fix: say (H10).

**m4 (citations of the shape conditions; (K7) not unfolded).** (K10) and (H10) cite "the shape conditions of P7.S4.R06": they
are (Sh1)-(Sh10) of `res:P7.S4.R05`, and the row bound is its condition (R) (the Lean `Shape` has exactly the ten fields
`wpos, low, top, top1, sizeA, rankA, xa, capW, alG, capG`). (K7) is only named. Fix: cite R05; write (K7) out from
`OrbitBoundWithoutOperator`/`OrbGe` (all places $w$, not only level-free ones; $p$ of inert class with (O), $h_p\ne0$,
$p\le X''$; every orbit representative; jet valuation $\ge\max(g_0^{(i+1)}(t_0),0)$).

**m5 (hypothesis of P7.S4.R06 not checked in (K7)).** P7.S4.R06 as printed assumes $\beta_{w,\rho}(0)=0$ at every place, while
Theorem P7.S5.R11 gives standard Gaussians only at signal and even-inert places (Lean `BeFam`). Fix: after choosing the
parameters, replace them by $\upsilon_w=1$, $\beta_{w,\rho}=0$ at the other places; (K5) only involves the signal and even-inert
places, (K6), (K8), (K9) hold for all parameters, (K10) does not involve them, and standard Gaussians have no constant term
((B3)).

**m6 (inaccurate sentence; L7, L8, theorem).** "The theorems of P7.S5.R05 include (CM-a)" and "By P7.S5.R05, (CM-a) implies the
local integrality theorems": the printed P7.S5.R05 consists of seven unconditional statements; it is the Lean bundle
`ThLoc.Inputs` that contains `AlgTAll` as a field (Remark after R05). Fix: L7 and L8 assume (CM-a) and use the statements of
P7.S5.R05.

**m7 (undefined symbols in L11 and L7).** The exponents $s^\sharp_i(\tau)$, $s^{\rm div}_i(\tau)$, the characters $\widetilde\mu_j$,
$\widetilde\xi_a$, and the "kernel-form tie" (introduced only inside the proof of L7, Step 3, and then used by L11). Fix: define
the kernel-form tie as a datum of a tied kernel datum before L7 (Lean `GL3Columns.KFTie`, fields `B`, `B_bas`, `c0`,
`unitAbs_eq_one`, `th`); name $s^\sharp_i$, $s^{\rm div}_i$ as the exponents of the twisted column chain (P6.S2.R07, R08);
drop the undefined characters.

**m8 (citations of hypotheses).** (CM-b) and (CM-c) are (b) and (c) of P7.S2.R10; (CM-d) is (Int) of `res:P7.S5.R11.P1`, and the
implication "(CM-b), (CM-c), (CM-d) give the host datum" is Proposition `res:P7.S5.R11.P1`, not Theorem R11; "adapted" is (Ad)
of R11. The gate ties ($hT$ in Lean) are missing from the list of data in D1 (0).

**m9 (undefined partner involution).** Condition (iii) of the systems of standard bases uses "the partner involution at $d$",
defined nowhere in the paper (the partners of P7.S1.R01 are a different notion). Lean: `tauSg` multiplies the group element of
the place by `sgm = ((-1,1),1)`. Fix: define it.

**m10 (Ledgers over-claim).** L3 ledger: the norm identity for $\tau_z,\tau_{z^{(1)}}$ is proved in `res:P7.S5.R11.L2` and the
common denominators are proved in the text, so neither is a ledger item; L2 ledger: smoothness and algebraicity of the
translates are derived in `res:P7.S5.R11.L8` from P6.S2.R03 and (Alg), so only `reading_is_kernel` (R11.LG item (vi)) remains.
L5 ledger says "the five Lean lemmas" and lists six.

**m11 (density).** The opening paragraph of the proof of L5 restates (C5) of P7.S5.R11; L4 re-checks finite generation and
re-explains the substitution. Fix: cut to references.

## Completeness (item 3)
The single unit is present, labelled `res:P7.S5.R13`, origin mark F, Lean line with the first root first; the split (D1,
L1-L11) is in dependency order and every lemma has an origin mark and a Lean line. Ledger remarks: L2 (over-claims, m10),
L3 (over-claims, m10), L5 (justified: the six sub-lemmas, 4-52 declarations, are outside what the paper proves; the
even-$n_p$ analogues of R11.L4-L7 do not cover odd $n_p$ or $h_p=0$), L7 (justified; reconstructing the change-of-basis lemma
would need the Hurwitz-integrality calculus of P7.S5.R05 (iii)-(v) for frames, not done here), L8 (justified, 79
declarations), L9 (justified, but it does not cover the gap M2).

## Rules (item 4)
W3: violated by M2. W6: m1, m9. W7: m2. W2: M3. Density: M1, m11. W10, W11: no issue found.

## Build (item 5)
Draft: OK (see top). After repair: see the evidence file, section REVIEW RESPONSES.
