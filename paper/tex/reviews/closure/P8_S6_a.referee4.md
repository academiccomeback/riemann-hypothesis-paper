# Referee 4 report: P8_S6_a (independent check, 9 Dec 2026)

**Scope.** 20 items:
- `L18`--`L25`, added in pass 3;
- the proof of `L7`;
- `L26`--`L34`, `rem:P8.S6.R05.local` and `L6`, changed or added in pass 4.

**Method.**
- Statements were audited blind: `rhq.py sig` on the root, then `src` on each predicate, before the printed text was read.
- Proofs were read against the Lean bodies (`src`) to the depth needed.
- Pointer sizes were checked with `rhq.py reachcount` and the `dom` column.

**Build.** `P8_S6_a_ref4`:
- OK, 78 pages;
- 0 undefined control sequences and 0 multiply defined labels;
- every `\cref` target is in the file or in `label_index.tsv`, except the pre-existing `eq:P8.S2.R06.normexp`, which is defined in `P8_S2_b.tex`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P8.S6.R05.L18 | GlobalTheory.T.covolume_referenceLattice_stabiliser_bounds | EXACT | -- (IsFrameOf, IsUnimodMod, IsPlaces, vInv rendered field by field; only `T_z>0` required, as in Lean) | none |
| res:P8.S6.R05.L19 | GlobalTheory.T.integralUnipotent_covolume_finite_bounded (CovNC, CovTC) | EXACT | -- (`Std` = KH for some constants; muNB = (2v)^{-r_S k}2^{...} leb_N via covN_muNB_one) | none |
| res:P8.S6.R05.L20 | GlobalTheory.T.termAmplitude_le_covolume_localAmplitudes (FactC) | EXACT | -- (toReal reading of infinite covolume made explicit) | none |
| res:P8.S6.R05.L21 | GlobalTheory.T.fibreVolume_normalFormStabiliser | EXACT | -- (SubCut = measurable, sub-cutoff on G_std) | none |
| res:P8.S6.R05.L22 | GlobalTheory.T.amplitude_hsNorm_le_degreeBound_realPlace | EXACT | -- (degBd = dB of L15; TailBd as printed in (i)) | none |
| res:P8.S6.R05.L23 | GlobalTheory.T.hermFrame_weightSum_sameDatum_le | EXACT (stronger: extra clause g_I >= 1, proved by flagPairDefiniteThetaLattice_le_fixed_index_bound) | -- | none |
| res:P8.S6.R05.L24 | GlobalTheory.T.sum_frameClassWeights_le_datumBound | EXACT | -- | none |
| res:P8.S6.R05.L25 | GlobalTheory.TypeAsm.perRowC (PerRowC) | EXACT | -- | none |
| res:P8.S6.R05.L26 | GlobalTheory.T.bessel_integral_l2_norm_eq_div_formal_degree | EXACT | -- (GapOK = h >= 120N^3 + gap condition of R43d(ii); be/beInt orientation checked) | none |
| res:P8.S6.R05.L27 | GlobalTheory.T.pieri_tensor_decomposition | EXACT | -- (TensH/TensRaw field by field; H_{p,k} conjugate-linear in the first slot as declared in the Bessel paragraph, matching `herm`, `flat`, `ev`) | none |
| res:P8.S6.R05.L28 | GlobalTheory.T.cayley_endomorphisms_modular | EXACT ((a) is the special case epsilon = epsilon^natural) | -- | none |
| res:P8.S6.R05.L29 | Gp91.GlobalTheory.T.family_setup_cayley_recursion | EXACT | -- (constant A matches) | none |
| res:P8.S6.R05.L30 | Gp91.GlobalTheory.T.family_setup_cayley_bound | EXACT | -- ((b^2)^{2q}, a < r_S, y/0 = 0) | none |
| res:P8.S6.R05.L31 | GlobalTheory.T.oneMajorantLength_moment_lowestKType | EXACT | -- ((b) from inverseMajorantLength_moment_largeGap) | none |
| res:P8.S6.R05.L32 | GlobalTheory.T.majorantLength_twoSidedMoments_largeGap | EXACT (stronger: explicit C_H, the witness in two_sided_moments_gap) | -- | none |
| res:P8.S6.R05.L33 | GlobalTheory.TypeAsm.locDatC_of_besselOfW | EXACT | -- (GoodW/GoodS = (G1)-(G8); hypothesis BesselOfW = R43d(ii)) | none |
| res:P8.S6.R05.L34 | GlobalTheory.T.majorantLengthTailBound_of_moments | EXACT (stronger: explicit thresholds 0, max(1000,C_1), the witnesses in tailP_of_gap) | -- | none |
| rem:P8.S6.R05.local | (remark; GapIn.hyp_of_uniqGap, BranchingSupport.TensInh.lenA_eq_lA) | EXACT | -- | none |
| res:P8.S6.R05.L6 | GlobalTheory.TypeAsm.AmpP | EXACT | -- | none |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| L18 | SOUND | -- | Four-layer reduction, triangular fundamental set and volume count follow `covol_ref`; pointers are small (top_layer dom 29, exists_fund_skew dom 4) | none |
| L19 | SOUND | -- | Haar-uniqueness/dilation and index comparison sketched | none |
| L20 | REPAIRED | major | Step 3 asserted `prod_tau ||Phi^loc_tau||^2 = c_N c_H` by pointer. The Lean (`UnitW.prod_l2SG_eq`) rests on Weil's formula for `nu_u` and `int ||W_u||^2 d nu_u = 1` (`X.Wu_spec`), which was not on the page | Derivation added (Weil + local cut-offs + W_u = tensor of W_{u,v} + normalisation in R43a) |
| L21 | SOUND (minor clarified) | minor | Step 3(ii) box was stated without its input | Added the intermediate pairing bound (`moved_dual_vector_pairing_bounded_majorant`) |
| L22 | SOUND | -- | Steps 1--3 sketched with intermediate statements | none |
| L23 | SOUND | -- | index identities, split/near representatives, layer covolumes, counting: sketched | none |
| L24 | SOUND | -- | -- | none |
| L25 | SOUND | -- | -- | none |
| L26 | SOUND | -- | Schur orthogonality + unfolding; integrability via decay (pointer) | none |
| L27 | REPAIRED | major | (c): the bound `prod|mu'_s-1/2-u_i| / prod|mu'_s-1-mu'_t| <= beta_0^4` was asserted ("uses only Num") behind `lowering_bound`. The real argument is `Formalism.HermitianLatticeCounting.P.first_operator_norm_bound` (235 lines: interlacing pairing, exp factors, <=3 unpaired factors) | Pairing argument written (cloud and node cases; constant e(4beta_0)^3 <= beta_0^4) |
| L28 | REPAIRED | blocker | (d) was an outline at its essential step. Non-negativity of hh' on cloud summands ("the eigenvalue forces positive components to dominate"), the norm 18/13 and the node bound 3(6v_0)^{N-k} were pointer plus phrase, and the stated reason ("gaps >= v_0/2" between node eigenvalues) is inaccurate: they are only 1 apart. Lean: `cloud_node_projection_norm`, `cloud_node_projector_bound`, `hhJ_nonneg_of_cloud_eigen`, `splitCasimir_resolvent_circle_bounds` | Written: spectral positions; resolvent bound on circle \|zeta+v_0/16\|=9v_0/16; Riesz projection (18/13); Lagrange factors (6v_0 each, N-k of them); coordinatewise eigen-equation giving hh' >= 0. (c): off-diagonal identity and the sharper N-factor form stated (minor) |
| L29 | SOUND (minor fixed) | minor | A displayed chain contained a placeholder `\cdots` | Replaced by the actual chain via rho(x)^{-1} omega |
| L30 | REPAIRED | major | The Lie element X (`exists_lie_unitary_element_simple_root`, dom 41) was described only as "a root vector normalised by Gram--Schmidt data" | Construction from `UnipotentElement.exists_element` written: X = e'v'^*H - v'e'^*H, norm bound, nilpotent conjugate in Lie N, character value |
| L31 | SOUND | -- | Hoelder + Schur reduction to highest weight; constants re-derived (A beta_0^{4r_S} <= T_z beta_0^{12r_S+14}) | none |
| L32 | REPAIRED | major | Step 1 cited (K3), which is not a hypothesis of L32 (only Hyp_0; Lean `momentPieriNumerics_of_sizeHyps` uses HypZ). Step 4 had two faults: it cited L26(a) for an identity about an arbitrary Bessel map, and stated it only for translates, while the pairing needs it on their span (Lean: closable-intertwiner argument in `besselQuotientMass_eq_const_mul_norm_sq_translates`); and its double integral was garbled | Citation to Hyp_0 clauses (R07.L3(d)); closed-intertwiner/Schur argument (A.6.24(a)) plus polarization; double integral F(g,y) written and evaluated in both orders |
| L33 | SOUND | -- | Assembly from R43d(ii), R43e.L2/L3/L5, A.6.13/A.6.15 | none |
| L34 | SOUND | -- | Chebyshev; thresholds checked in `tailP_of_gap` | none |
| L6 | SOUND | -- | Pass-4 changes (Step 1, constants) consistent with L33, L34(b) hypotheses | none |
| L7 | SOUND | -- | Step 4 now cites L25; Steps 5--6 as before | none |

## LEDGER REMARKS

- There is no remark titled "Ledger" in the file, before or after this referee.
- Pass 4 removed `rem:P8.S6.R05.ledger`, whose two items were the good local Bessel data and the two-sided majorant-length tail bound. The removal is upheld:
  - the local data are proved in L33;
  - the tail bound is proved in L26--L32 and L34.
  - Some of these proofs were outlines at essential steps: L27(c), L28(d), L30 and L32 Step 4. They are now written out (see the table above), so no item remains open.
- Restored: none.
- Inherited items: none. The inputs cited from other files are theorems there, not Ledger items:
  - `res:P8.S5.R14.L4`;
  - `res:P6.S6.R43d`;
  - `res:P6.S6.R43e.L2`, `L3`, `L5`;
  - `res:A.6.*`.
- Remaining dense but acceptable sketches with pointers (not counted as open):
  - L27(c), the Capelli comatrix value of c_s (`dual_tensor_bessel_moment`, cone 675);
  - L28(b), the compact-Casimir tensor-operator bound;
  - L21 Step 3(i), the Gram-projection identity (`flagGram_eq_gramDetProjection_normalForm`, dom 31);
  - L22 Step 1, the one-side bound (`DegSide.side_bound`, dom 199, sketched with its intermediate inequality).

## CHANGED BY THE REFEREE

(no printed statement was changed and no result was added; proofs changed: L20, L21, L27, L28, L29, L30, L32; one parenthesis added to the definition paragraph "Bessel setting, rank-one functionals and Pieri families")

## REQUESTS TO OTHER FILES

1. `reviews/label_index.tsv`:
   - register `res:P8.S6.R05.L26`--`res:P8.S6.R05.L34` (lemmas, file P8_S6_a) and `rem:P8.S6.R05.local` (remark);
   - remove `rem:P8.S6.R05.ledger`, which no longer exists.
2. `sections/P16_S15.tex` (Ledger summary): it still refers to `rem:P8.S6.R05.ledger`. P8_S6_a now has no Ledger remark, so that entry should be dropped.
3. `sections/P8_S6_a.tex`, `res:P8.S6.R05.D1` (outside this referee's list, not changed): the `\Lean` line contains a token `Hb` that does not resolve to a declaration. This is pre-existing and was noted by passes 3 and 4.
