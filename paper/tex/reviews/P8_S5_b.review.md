# Review of chunk P8_S5_b (unit P8.S5.R24)

Referee pass on `tex/sections/P8_S5_b.tex` (writer's draft) and `P8_S5_b.evidence.md`.
One unit, written as seven lemmas L1 to L7 and the proposition `res:P8.S5.R24` (parts (i) to (vi)), plus three remarks.

Overall verdict on the unit: **major**. I found no blocker. Most statements match the Lean, and the fully written proofs are correct: L4 Steps 1 to 5 (I redid the algebra), L1 Steps 2 and 4 (I redid the powers of 2), and the assembly of (i), Steps 1 to 3. The major findings are these:
- part (i) is missing hypotheses;
- the hypothesis (SW) is stated in a weaker form than Lean's;
- L5 claims a convergence that its Lean statement does not contain, and derives a' > 0 from that claim;
- the sketch for L3 does not work as a sketch;
- the hypothesis (G2) is not stated precisely.

Build (writer's draft, `--name P8_S5_b_ref`): OK, 17 pages, 0 undefined control sequences, 0 multiply defined labels, 29 undefined references (all to other sections), 7 overfull boxes.

## Per lemma

### L1 (covolume reference): minor
- Statement: `Formalism.L2.SG.Pf.NcReal.JX.CovolRef`, proved by `Formalism.L2.SG.Closed.CovolRef_outright`. Lean: (pi refNX X u)(FdN).toReal * (pi refNX X u)(FdN').toReal = |d_F|^{eDF k rS} under HypX. The "more precisely" sentence is `covol_refN` (hypothesis IsSFund only), with exponent `covolumeExponent` = eDF/2. Both match. The `toReal` convention is harmless here because the right side is positive.
- Proof: Step 4 follows `covol_refN` (I checked the exponent of 2: -f(rho k + rho(rho-1)/2) - f rho(rho+1)/2 + f(rho k + rho^2) = 0). Step 2 follows `covolN_of_four`. Steps 1 and 3 (`CoordCovol`, `RefNBox`) are Ledger (1), which is justified: the block covolumes are real computations.
- Finding F16 (minor): the pointer `covolN_of_four` covers only the combination step. The two inputs it combines are proved separately (`Formalism.L2.SG.Pf.NcReal.JX.lebHaar_holds`, `Formalism.L2.SG.Pf.NcReal.JX.haarUnique_holds`) and get no pointer. Fix: add both pointers.

### L2 (local disintegration at a real place): major
- Statement: `Formalism.L2.SG.Pf.NcReal.JX.placeStep`. All frame hypotheses, the masses, kappa and kappa', the reference measure of the frame (e, f, w, T^{-1/2} z) (checked in the body: `z0v T z` = T^{-1/2} z), `IsSecLoc` with scale 1, `DisintLoc` and the constant match the text. The order of the pairing in `Zhat` is h(phi_a, h(c) phi'_b), as in the text.
- Finding F6 (major): the hypothesis (G2) is not stated precisely. The text says "for the explicit constant wb of the formalization", calls the object "the weighted orbit measure of the double coset map of U(J_eps)", and does not give the ball, the weight or the section. In the formalization the hypothesis of `placeStep` is `JacGauge`. `Formalism.L2.SG.Closed.JacGauge_holds` derives it from the instance `Formalism.L2.SG.Pf.WB.RhsWLim`, which concerns the rank-one double cosets W(z) iota(mu(zeta)) W(z'). That measure has the weight (|zeta|^2 - T T')^{k-1}, is tested on the balls m_0 exp(B_t) of the Lie algebra of the subgroup fixing the hyperbolic vectors, and has the limit wbConst^{-1}, where wbConst = 2 volU(k)^2 / ((T T')^k volU(k-1) a a'). Fix: state (G2) with these data and this constant, and say that L2 is obtained from (JG) = `JacGauge`, which follows from (G2).
- Proof (minor, part of F6): the "standard statement" `DisintG` is not written in the coordinate c. It integrates over big-cell coordinates q = (q', zeta) in C^rho x C, with a weight and the big-cell representative b(q', mu(zeta)). The transport in `jacLocX_of` changes variables from q to c and replaces the representative by an arbitrary element diagonal at c (`disint_switch`). Fix: describe it that way. This stays Ledger (2), which is justified.

### L3 (A' at infinity): major
- Statement: `Formalism.L2.SG.Pf.NcReal.AprimeInf`, proved by `PI.AprimeInfAsm.aprime_infinite_real` and `Formalism.L2.SG.Closed.AprimeInf_holds`. The conclusion is a' = gaugeU * volU(k)^f * T_{u'}^{-kf} / (X.muH u' univ).toReal.
- Finding F7 (minor): `X.muH u'` is mu_{H,u'} of (C10). The text writes mu_{H(u')_infty}, which in its own notation is the (C11) measure (X.measW u').muHinf. The two agree under the measure tie contained in (M1) (`HidaSetting.MeasTie`, last clause), and L4 Step 4 already uses mu_{H,u'}. Fix: write mu_{H,u'}.
- Finding F8 (minor): `AprimeInf` (and `RealBracket`, L4) require only `IsStdChar psi` (standard at infinity), not `IsCharAF`. Calling psi "admissible" adds hypotheses. Fix: "a character of A_F that is standard at infinity".
- Finding F5 (major): the sketch of the comparison of densities does not follow the formalization, and as written it is not an argument. Testing (A_inf) on small balls c exp(B_rho) does not localise the right side: the section s is arbitrary, so f(s(y)h) depends on s, and the H-integral does not reduce to a density. Lean (`PI.AprimeInfW.GrpLim`, `PI.AprimeInfW.TupJac`, `PI.AprimeInfAsm.aprimeInf_of_std`) tests on H(u')_infty-saturated tubes TubeG(kappa(B_rho)) = {g : g P = g' P for some g' in kappa(B_rho)}, where kappa is a chart transverse to H(u')_infty. On such a tube the integrand does not depend on s. The group-side limit is mu_{G_inf}(tube)/vol(B_rho) -> gVal = g(X) volU(k)^f, and (G1) enters here (`grpStd_full expProdU_holds hV`). The tuple side is `TupJac`, whose last clause is c_mu |det Psi'| / c_nu = tVal = T_{u'}^{kf}. So T^{kf} is STATEMENT-READ, not INFERRED as the evidence file says. Fix: rewrite the sketch following GrpLim and TupJac. It stays Ledger (3).
- The compactness pointer `hinfCompact_holds` is correct (3-line assembly).

### L4 (real bracket): minor
- Statement: `Formalism.L2.SG.Pf.NcReal.RealBracket`, proved by `RealBracket_holds` with the instances (G1), (G2) and the hypothesis `CovolRef` (supplied by L1). It matches the text, apart from F8.
- Proof: it follows `realBracket_of` and `placeSplit_of` line by line (PROOF-READ). I redid Step 5: C_v a_v b_v kappa_v kappa'_v = g(eps_v) V^2 / ((TT')^k W). Then g(X)/prod b_v = a' T'^{kf} V^{-f} (by L3), which gives a' (V/W)^f T^{-kf} |d_F|^{e_DF}, and V/W = (2 pi)^k / (k-1)!. Correct. The pointers `muN_eq`, `muH_eq`, `ProdExact_holds`, `cooOf_eq` and `gauge_density_exists` are correct; `gauge_density_exists` is a classical fact (a Haar measure has a smooth positive density in the exponential chart), so the pointer is acceptable.

### L5 (splitting of the orbit measure): major
- Statement: `Formalism.L2.SG.Pf.NcSplitS.SplitOm`.
- Finding F4 (major): the text says that "the product over the finite places [converges] to a positive number". The conclusion of `SplitOm` contains `∏' v, (omAt ... (K_v . Y)).toReal`, a Lean tprod (value 1 when the family is not multipliable) of `toReal` values (value 0 for an infinite measure). Convergence is not part of the statement. The proof then obtains a' > 0 from this convergence claim (Step 1, filed in the Ledger). Lean (`Formalism.L2.SG.Pf.NcS.SplitSk.splitOm_of`, lines 306-351) obtains Pi > 0 and fib_inf(S) != 0 differently: it proves the core identity first and then tests it with f = 1, where the left side mu_{G_inf}(G_inf) mu_{G_f}(K_f) is non-zero. Fix: state the conventions explicitly, drop the convergence claim, and reorder the proof to follow `splitOm_of` (the positivity of Pi is reconstructed).
- Finding F11 (minor): "formed by rho hyperbolic pairs and one further vector". A `Frame` (`Formalism.L2.SG.Sub.Frame`) is just three families e, f, z with no relations imposed; the only hypothesis is det S != 0. Fix: drop "hyperbolic pairs".
- Finding F12 (minor): Step 3 says that an admissible section exists "because the orbit map is open and K_f acts with compact open stabiliser". `IsCompatT` holds for every section, with no measurability required, so a section with s_f(y_f) in K_f on K_f . Y exists by choice. Fix: say so.
- Finding F18 (minor): hypothesis (a) of L5 refers forward to (SW) as defined in the statement of the proposition that follows. Fix: define (SW) in the setting paragraph.

### L6 (local orbit volumes): correct
- Statement: `Formalism.L2.SG.Pf.NcVal.OmV`, proved by `omV_holdsX`, with `aP` and `etaV` unfolded. It matches: psi admissible (`IsCharAF` and `IsStdChar`); the `toReal` convention is harmless because the right side is positive; i_0 = k when T is in the prime ideal v, and i_0 = k+1 otherwise.
- The proof is Ledger (5). The exponents of the scaling in Step 1 are consistent with self-dual measures for an unramified E_v/F_v. Ledger (5) is justified: the local densities are real computations.

### L7 (archimedean mass data): correct
- Statement: `Formalism.L2.SG.RealObj.EnergyConvJ.BM.realObj_inInfinityX_jsz`, with `InInfinityX`, `CoordOK`, `intOOe`, `nuM`, `OOInt`, `TermOp.OO`, `GapHyp` and `UniqGap` unfolded. All of them match: the constant 120 n^3, r >= 1801 and gaps >= 16 r^19, sc > 0, the scaling of e_a by sc^{-(r_S - a)} (`famSc`), and the convention h(c) = 1 when no diagonal element exists.
- The proof is a sketch plus Ledger (6), which is justified.

### Proposition res:P8.S5.R24: major
- Statement of (i): `Formalism.L2.SG.Pf.NcAllC.ncTieC_of_closed`, with `NcTieC`, `cExpl`, `cMass`, `ngFac`, `kapN`, `lValEtaF` and `massRows` unfolded and checked. The constants are right: |d_F|^{-2 r_S (r_S+1)(k-1)}, prod_{i=k}^{r} L(i, eta^i), ng = |N(g_S^m)|^{(k-1)/2}, kappa_N = rd_E^{2 r_S (r_S+1)(k-1) f} g_S^{-2 f r_S (r_S+1)}. eta (`etaF`) is -1 at inert primes and +1 otherwise; this is the quadratic character because the extension is unramified at the finite places.
- Finding F1 (major): the hypothesis `hStd : StdHyp`, i.e. that psi is admissible, is missing from the statement of (i) ("psi with (M1) and (M2)") and from the wording of (ii). Steps 2 and 3 need it. Fix: add it.
- Finding F2 (major): Step 1 of the proof uses the eight conditions on the mass datum (Pos, InMass, InMasses, InLevelS, InOrdinary, InTyped, InVolumes, vol_{Ha'} = vol_G) and calls them "named hypotheses, discharged in R06", but they are not hypotheses of the printed statement. In Lean they are proved inside `ncTie0All_of` (`pos_bCF`, ..., `volHa'_eq`), and the note of the unit prescribes P8.S5.R06 as a named hypothesis. As printed, (i) is proved from facts that are neither assumed nor proved before it. Fix: add them to the statement of (i) as hypothesis (MD), and say in the Ledger/evidence where Lean proves them.
- Finding F3 (major): (SW) is weaker than `SWXS`. First, (b) (`StabilizerFirstChernCompatibility`) quantifies over all psi with `IsCharAF` (non-trivial, continuous, unitary, trivial on F), not only over admissible psi. Second, `AllSome` makes (a) and (b) also assert existence (of a Haar measure, of a fundamental domain for every Haar measure, of a character, and of the self-dual measures). Stated with weaker hypotheses, the printed theorems claim more than the formalization proves. Fix: state (SW) exactly.
- Finding F9 (minor): "Let u != u'". `ncTieC_of_closed` has no such hypothesis (u != u' is a hypothesis of `NormalizingConstantPositiveAll` only). Fix: drop it.
- Finding F10 (minor): "at a point P of a design". The Lean statements hold at every point (D : D7). Fix: drop "of a design".
- Finding F13 (minor): the field dictionary (D) of Step 4 is incomplete. It omits |d_v|_v = 1 at the typed places, alpha_v(k,n,T_{u'}) = alpha_v(k,n,T_u) at the typed places, and prod_{typed} g_v = g_S^f (all part of `FieldDict`). It also has no justification. It is routine (transport of the field identification and re-indexing of the Euler product). Fix: list everything and add the pointer `Formalism.L2.SG.Pf.AlTieLG.fieldDict_holds`.
- Finding F14 (minor): the pointer `standard_gram_nondegenerate` (statement `GramStdND`) needs the frame to be standard. That is `Formalism.L2.SG.Pf.Rescale.frame_stdX`, which is not mentioned. The hypothesis `hLat` of `ncTieC_of_closed` is dropped without comment; it is automatic, since L is finitely generated and spans (`normalizing_constants_all`, line 39). Fix: mention both.
- Proof of (i), Steps 2 and 3, follows `ncTieAllS_of` (PROOF-READ). Step 5 stays Ledger (7). That is justified: Step 5 depends on the definitions of R06 and on the row mass formula, which is a real argument.
- Remark "leaves": consistent with `normalizing_constants_all` and `NormalizingConstantPositiveAll`, except that Lean asserts that the product c_0 c_0' is positive. Minor wording.

### Global / definitions
- Finding F17 (minor): two definitions leave out Lean conventions. The local fibre family omega_v is the zero measure when no self-dual measure or fibre family exists (`dX`, `dT`, `omFam`); the text does not say so. The volume vol(B_rho) in the gauge density is the Lebesgue measure of the real subspace Lie U(J_eps), normalised by the induced Euclidean inner product (`gLie`, a `Submodule` of `EuclideanSpace`); the text leaves this unspecified. Fix: state both.
- Finding F15 (minor): the evidence file marks the T^{kf} of L3 as INFERRED; it is STATEMENT-READ (`TupJac`, `tVal`). Fix the evidence.
- Rules W1 to W12: no em dashes, no forbidden phrases, no Lean names in printed statements (the Lean names in the Ledger remark are the prescribed entry points). Density is appropriate: L4 and the assembly are written in full, and the deep layers are filed in the Ledger with entry points. There are no textbook re-derivations to cut.

## Ledger remarks: justified?
- (1) Coordinate and box covolumes: real computations of lattice covolumes (dominated subtree of `CovolRef_outright`: 696 declarations). Justified.
- (2) Jacobian of the gauge: real. Justified.
- (3) The A' density comparison: real. Justified once the sketch is corrected (F5).
- (4) Orbit-measure decomposition and finite volume: real (Witt's theorem, the integral Witt theorem almost everywhere). Justified. The positivity of the product is now reconstructed (F4).
- (5) Local densities: real. Justified.
- (6) Existence of the disintegration, diagonal elements, energy inequality: real. Justified.
- (7) Normalising arithmetic and the volume ratios: the arithmetic is long bookkeeping, but it depends on R06 definitions that are not available here, and the row mass is a real argument. Justified.

## Fixes applied
See the section "REVIEW RESPONSES" of the evidence file. All findings were fixed in place.

## After repair
All 18 findings were fixed in place (see REVIEW RESPONSES in the evidence file). Rebuilt with `--name P8_S5_b`: OK, 19 pages, 0 undefined control sequences, 0 multiply defined labels, 34 undefined references (other sections only).
