# P7_S5_b evidence (chunk 2 of 6, Part 7, section "The true kernel: algebraicity, integrality, local models")

Output: `E:/Riemann Hypothesis/paper/tex/sections/P7_S5_b.tex` (body only).
Build: `build_section.py ... --name P7_S5_b`: OK, **24 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 7pt). The 6 undefined references are all to results in other chunks or sections: `res:A.8.4`, `res:P6.S2.R06a`, `res:P6.S2.R08`, `res:P7.S2.R05`, `res:P7.S5.R07`, `res:P7.S5.R08`.

## Unit written: P7.S5.R05 (theorem) "Local integrality theorems for normalised theta functions of the CM curve"

Tag: [Origin F | Mode prove | Evidence INF | Ready C | Split REQUIRED]. The split is two definitions and fourteen lemmas, then the theorem:

| label | content |
|---|---|
| res:P7.S5.R05.D1 | lattices L(a,b,lambda), sigma*, U_y, theta_0, theta spaces, semicharacters, fourfold kernel K, fourfold CM decomposition at p |
| res:P7.S5.R05.D2 | C_p, iota, integral curves, "models L via iota", E^iota_L, log_W/exp_W, phi_{W,L}, jets, Hurwitz-integral series, jet pairing, frames, pair frames, eigenframes, Gaussians beta_sigma, EmbSep |
| L1 | Steinitz extension of Qbar -> C_p to C ~= C_p |
| L2 | (a) principal powers above 2, (b) index-two chains, (c) the 2-isogeny cubic (Delta'+16 Delta)^3 = j Delta' Delta^2 |
| L3 | j is a 2-adic unit and there is a good model at 2 (Deuring form y^2+axy+y=x^3, twist) |
| L4 | arithmetic of L(a,b,lambda) |
| L5 | Heisenberg law, theta property of theta_0, CM standard data |
| L6 | fourfold identity theta^{(x)4} = kappa K |
| L7 | Gram transfer, frame composition |
| L8 | Gram forms mod iota sqrt(-d), inertia ramification, eigenframes give pair frames |
| L9 | Hurwitz-integral series (products, substitution, fourth roots, divided powers) |
| L10 | Gaussian shapes |
| L11 | fourth roots of Gaussian-shaped tensors |
| L12 | CM endomorphism data, complex and p-adic |
| L13 | one-variable inputs (a), (a'), (b), (c), (d), (e). (a), (c), (d) are the ledgered steps |
| L14 | fourfold integrality in formal coordinates |
| res:P7.S5.R05 | items (i)-(vii) |

Status of the items:
- (i) integrality of j, (ii) good model at 2, (vii) extension of embeddings: proved completely.
- (iv) jets at 2: proved completely, modulo the cited unit P7.S5.R07.
- (iii) jets at odd p not equal to d: conditional on ledger entries (L-a) and (L-c).
- (v) jets at 3 for one-variable products: conditional on (L-a) and (L-d).
- (vi) Gaussian shape at d: conditional on (L-c), and modulo P7.S5.R08.

Remark rem:P7S5R05-ledger states this exactly.

## Lean declarations read

PROOF-READ (I read the proof body):
- Root: `inputs_of_algT`, `normalisedThetaCMCurveTheorems_of_algebraicTranslates`, `Inputs` (structure, 8 fields), `locJets_all`, `cm1`.
- Fourfold/theta file `FourthPowerTheta.lean`, read in full: `data`, `jets_comb`, `shape_paired_of`, `jets_odd_of`, `tens_std`, `half_notMem`, `fourth_power_theta`, `jets_linear`, `jets_two_of`, `gram_transfer`, `fourth_power_std`, `jetsOdd`, `jetsTwo`, `shape`.
- Good model at 2: `ExistsUnitConjugateNormTwoPowerTwoAdic.lean`, read in full. Also `Deuring.lean`, the core of `ExistsNormEqTwoPow`, `chain_core`, `two_tors`.
- Jets at 2 and 3: `IntOpTwoOrth_of`, `thetaZJetsThree`, `jets_phW_three`.
- CM data: `endoDatum_of_model`, `CMDatum_proof`, `ShapeCM_of`, `JetsCM_of`, the `NormLeOneOfQuad` lemmas, `cdata` (top level).
- Frames, Gram forms, shapes: `GramTransfer_of`, `IotaOK_proof`, `FrameCompose_proof`, `JetsLin_proof` with its JL lemmas, `ShapeLin_proof`, `shape_orthogonal_holds`, `shape_congruence_holds`, `jetsIn1_rest`, `jetsIn_toZ`, `ShapeToZ_proof`, `toZ_tensor4`, `TensStd_of`, `GramBasic_of`, `EigenCompat_of`, `EigenFrame_of`, `EigenFrameE_of`, `ShapeEigenLoc_of`, `EigenLocalizationShapes.pair`, `IntNorm_proof`, `SepPairs_of`, `InertiaRam_proof`.
- Translations: `TransIntC_proof`, `quadraticSemicharacterIdentity_of_reformulated_of_taylorMv_of_repsExist_of_opUAnalytic`, `norm_coeff`, `trans_mem`.
- Embeddings: `place_extends_to_iso`, `exists_ringEquiv_extending`, `exists_ringEquiv_over`.
- Top level only: `curveJetsUnram`, which is ledgered.

STATEMENT-READ (I read the statement only):
- The definitions in the Statement A-J files, `IsSemiChar.lean`, `ProductThetaMem`, `QuadraticSemicharactersFactVersion`, `StatementS`, `StatementR`, `StatementL` (`ThetaZeroTwoCM`), `ThetaZeroAnalytic`, `CurveJetsUnram`, `CMDatum`, `JetsCM`, `ShapeCM`, `KernelTwo`, `ProdInt`, `IsEndoCurve`, `wTr`, `wpL`, `phO`.
- `quadraticSemicharacter_identity_reformulated₂`.
- `stdData_cm`. Its proof in the paper (L5 (f)) is my reconstruction, not a transcription.
- `MulRing`. Instead of `MulRing_proof`, L4 (b) cites the classical result (Cox, Lemma 7.5).
- `isogenySigma`, `hasCMByIsogeny`, `endoZInstance`.

INFERRED (the paper's argument is my own and follows the Lean route only in outline):
- L1: the standard Steinitz/transcendence-basis argument. It matches the structure of `exists_ringEquiv_over`.
- L5 (e): the theta property of theta_0, via classical sigma quasi-periodicity and Legendre's relation. Lean uses `product_theta_mem`.
- L9: divided-power arguments in place of the Lean `JetsIn` lemmas.
- L12 (a): the complex CM endomorphism datum, via the sigma-isogeny formula (res:A.8.4) and -d^2/dz^2 log. Lean uses `endoZInstance`.

## STATEMENT PASS (Ready C): 1 pass

- Every predicate in the Lean statement of `Inputs` was unfolded down to the definitions listed in D1 and D2. Each item of D1 and D2 gives the Lean name it renders: semicharacter, theta space, fourfold kernel, `LocNorm` (fourfold CM decomposition), `IntCurve`, `Unif` (models via iota: c4/12 = iota g2, c6/216 = iota g3), `curveL`, `phO`, `JetsIntegral`, jet pairing, frame, pair frame, eigenframe, Gaussian, `EmbSep`.
- `AlgTAll` (the hypothesis) is described through res:P6.S2.R08 (iii). It is not unfolded further.
- Fixed-meaning letters were renamed. a0, b0, c0 became sans-serif a, b, c. Lean epsilon became varkappa, r_k became c_kappa, t_k became y_kappa, A became Upsilon, u became varsigma, and the Bool index became sans-serif e. The index sets became script I, J, X, K, H, R, and iota sqrt(-d) is written vartheta_p.
- The letter d is used both for the CM discriminant and for the prime d = 7 mod 8. This follows the section's own convention, and the evidence records it as a proposal.

## Disagreements between the blueprint sketch and Lean

1. The sketch lists `AlgTAll` among the conclusions. In Lean it is the hypothesis of `inputs_of_algT`, and the `Inputs` field of that name is filled by passing the hypothesis through. The paper states this in rem:P7S5R05-statement (1).
2. The sketch's "shape" item is, in Lean, the implication `EmbSep -> ShapeEigenLoc`. Item (vi) is stated that way.
3. The sketch's "jets three" item is `ThetaZJetsThree`: one-variable products at p = 3 with d = 2 mod 3, not fourfold kernels. Item (v) is stated that way.
4. Tracing queue: `integral_operator_two_orthogonal` is `IntOpTwoOrth_of`, used in (iv). `GoodTwo.full_of_normPow_chain` is used in L2/L3. `ShapeLin_proof` is used in L8/L10/L11.

## Results used that are not in the unit's deps

- res:P6.S2.R06a: the j-invariant is integral, used for (i) and in L3.
- res:P6.S2.R08 (iii): cited only to describe `AlgTAll`.
- res:P7.S2.R05: cited in a remark only.
- res:A.8.4: cited for L12 (a) and in the ledger comments.

Two of the unit's deps are not used directly. P6.S2.R06b enters only through the statement of `AlgTAll`, and P7.S2.R04 is not used.

## Order issues

- Forward reference avoided: phi_{W,L} is defined in D2 directly rather than through P11.S1.R06 (`B.phO`).
- The cone of `shape` contains declarations belonging to later units: P11.S1.R09, P3.S4.R02, P2.S5.R07a, P2.S4.R01b. In this chunk only their statements enter, through D2 and L8, and no proof from them is used.

## Ledger entries (steps not reconstructed; statements used exactly)

- (L-a) `Formalism.L2.Th1.G.curveJetsUnram`, statement `CurveJetsUnram`. Its cone is about 12,500 lines. Used in L13 (a), and so in items (iii) and (v).
- (L-c) `Formalism.L2.Th1.E.th0Analytic`, statement `ThetaZeroAnalytic`, second clause. It is used through `TransIntC_proof` and `KJ.phC_eq`, and its cone is about 7,900 lines. Used in L13 (c), and so in items (iii) and (vi).
- (L-d) `GlobalTheory.ThLoc.intS_exp_mul_translate`, reached via `Formalism.L2.Th1.E.analytic_translate_model`. Used in L13 (d), and so in item (v).

## Page count

24 pages, against a target of about 25 and a limit of about 40.

## REVIEW RESPONSES (referee, chunk P7_S5_b; review in paper/tex/reviews/P7_S5_b.review.md)

This section supersedes the "Status of the items" and "Ledger entries" sections above where they conflict.

- M1 (major; ledger (L-a) not justified). **Fixed.** L13(a) is now proved. The proof re-runs the proof of P7.S5.R08 (chunk a): R08.L2 (multiplier), R07.L3(a) (for the conjugate), R08.L3 (Nm for (alpha, alpha-bar) and for (-1,-1)), A.8.4 in the f1O form (Bil), and R08.L4 (Adj). It ends with R08.L1(a), (b), (c) and |alpha - alpha-bar| = 1. This is the route of the Lean proof `curveJetsUnram`: `curveEndoR`/`endIntFromDatum`, `ptClosure`, `phNormFromDatum`, `curveNegNorm`, `weierstrass_biadditive_mod_equiv`, `adjUnitNorm`, and `jets_unramified` = `jetOne'` + `jetAdjoint'` + `third_jet_integral`. All of these were PROOF-READ by the referee. (L-a) is removed from the ledger. Items (iii) and (v) are now conditional only on (L-c), and they rest on P7.S5.R08 and its lemmas.
- m1 (the ledger entries (L-c) and (L-d) are one statement; the introduction said "two inputs" while the ledger listed three). **Fixed.**
  - L13(c) is now stated for every odd p and every integral W modelling L via iota, which is the Lean statement of `GlobalTheory.ThLoc.intS_exp_mul_translate` (STATEMENT-READ, proof body read at top level).
  - L13(d) is now the case p = 3, and the superfluous CM hypotheses on d were dropped.
  - The ledger has one entry, (L-c), with both entry points: `intS_exp_mul_translate` and the stronger `th0Analytic` route used by `jetsOdd`.
  - The introduction was corrected.
- m2 (Lean identifiers in the printed text). **Fixed.**
  - EmbSep is renamed "embedding separation (ES)" in D2(h), L8(d) and Theorem (vi).
  - "in the form CurveRamified" and "in the form ThetaZeroTwoCM" are replaced by "as stated there" and "R07 (a)(iii)".
  - The remarks after D1, D2 and the theorem were rephrased without Lean identifiers.
  - The Lean entry points of the ledger are kept, as W3 requires.
- m3 (fixed-meaning letters reused). **Fixed**, apart from the standard Weierstrass notation noted at the end of this item. Renames:
  - D1(b) and L5(e): t -> varpi.
  - L2: t, t_i -> tau, tau_i; k -> h-i-1 and sans-serif k; u, v -> y_1, y_2.
  - L3: r_i -> varrho_i; Deuring parameter a -> alpha; u -> upsilon.
  - L5(a), (b): a, b -> y_1, y_2. The L5(a) computation is now displayed.
  - D2(b), L5(d), L14: f -> F. Frame vectors f_x -> sans-serif f_x, and L8 u(B) -> sans-serif f(B).
  - L8(c): a', b', b -> y_0, y_1, z.
  - L9, L10: k, m, n, r -> sans-serif; a_kappa -> h_kappa; u -> w.
  - L13(a'): k removed.
  - Lattice vectors x -> xi, in D1(d)(e), L4(e), L5(d)(e)(f), L6, L14 and the proof of (iv). In D1(d), y -> eta.
  - jet j_2 -> jet_2, as in chunk a.
  - **Not changed:** the standard Weierstrass notation (coordinates x and y, a_i, b_2, and the j-invariant j(L)). It is used identically in chunk a; this is an editors' decision for the whole paper.
- m4 (typo in the remark after D1, item (ii): H_L should be H_{L,4xI}). **Fixed.**
- m5 (L12(b) asserted the constant term 0 of wp_W without proof, and re-derived standard facts). **Fixed.** L12(b) now cites R07.L4(b) (formal Weierstrass function), R07.L4(d) (pt is a homomorphism with kernel L) and R07.L4(e) (torsion of the formal group).
- m6 (L4(b) cited Cox, Lemma 7.5, which is not an Appendix A entry). **Fixed.** It is replaced by the two-line argument: z is in K and integral, and O_K = Z[omega_d].
- m7 ("CM by O_K" was used for non-squarefree d). **Fixed.** D1(c) now says that for non-squarefree d the term means CM by Z[omega_d].
- Wording: in the proof of L14, the phrase "with c_xi = iota(c_xi)" became "with the coefficients iota(c_xi)".
- Results now used that are not in the unit's deps: the chunk-a lemmas P7.S5.R07.L1-L4, P7.S5.R08.L1-L4 and P7.S5.R07.L11 (the last in the ledger only). All precede P7.S5.R05 in file order, as parts of P7.S5.R07 and P7.S5.R08.
- Build after repair: `build_section.py ... --name P7_S5_b`. OK, 24 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 7pt). 32 undefined reference instances, all to labels in other chunks or sections: A.8.4, P6.S2.R06a, P6.S2.R08, P7.S2.R05, P7.S5.R07 (and L1-L4, L11), P7.S5.R08 (and L1-L4).


## CLOSURE (closing editor, job P7_S5_a+1, 30 Nov 2026)

Ledger remarks before: 1 (rem:P7S5R05-ledger, one item (L-c)). After: 0. The label is kept; the remark is retitled "Sources of the one-variable inputs" and states what each item of res:P7.S5.R05.L13 rests on.

### rem:P7S5R05-ledger, item (L-c): res:P7.S5.R05.L13 (c), and with it (d). Kind (4), WRITTEN.
The proof of (c) is now printed: with varpi = omega_0/2 and the analytic translation system g_t of res:P7.S5.R07.L16, e^{phi_{W,L}} (U_s theta_0)_W = zeta c_varpi^{-1} g_{s+varpi} (R07.L16 (c), since e^{-phi_{W,L}} = E by D2 (c)); for p odd, R07.L14 applied to the restrictions of (g_t) to Z varpi and Z(s+varpi) (points of order dividing 2N, prime to p, integral by R07.L4 (e)) gives |c_varpi| = 1 and g_{s+varpi} of Gauss norm 1. The new lemmas themselves are in P7_S5_a (res:P7.S5.R07.L12-L16, written in this same job).
Lean read: `GlobalTheory.ThLoc.intS_exp_mul_translate`: PROOF-READ (body lines 136-154); the printed proof follows it (analytic_translate_model for |c_varpi| = 1, hW_sim, gW_gauss, Tor.gaussOne_C_mul). `E.analytic_translate_model` (= AnalyticTransW_of ...) and `E.th0Analytic` (ThetaZeroAnalytic, second clause, the route used by jetsOdd): STATEMENT-READ; the theory behind both is the translation-system theory written in P7_S5_a.
(d) remains "the case p = 3 of (c)".

### B. What leaned on the Ledger
- Introduction (line 6): the sentence "One one-variable p-adic input ... is not reconstructed here ... recorded in the ledger remark" is replaced by the true sources (R07.L11, L14, L16 and R07).
- The old remark said that items (iii), (v), (vi) of res:P7.S5.R05 were proved "conditionally on (L-c)": the retitled remark now says that (i)-(vii) are proved completely, modulo the Appendix A entries cited (A.8.4 (ii)).
- res:P7.S5.R05.L13 (a): the bilinearity step cited "A.8.4, in the form used for the bilinearity step of the proof of R08"; it now cites res:P7.S5.R08.L7 and L8 (proved in P7_S5_a), since 2^{-1} is in R.

### C. Flagged proofs
Review P7_S5_b.review.md: M1 was fixed by the referee; no unrepaired finding remains. No audit file flags P7.S5.R05 for "proof repair".

### D. Editors' items
- "the standard Weierstrass notation (x, y, a_i, b_2, j(L)) ... an editors' decision for the whole paper": DISMISSED for this file (paper-wide notation; used identically in P7_S5_a; no clash inside the file).
- "The letter d is used both for the CM discriminant and for the prime d = 7 mod 8 ... recorded as a proposal": DISMISSED (in the CM quadruple d is a prime that is also the discriminant parameter; one meaning inside the file).

## DELEGATED TO THE FORMALIZATION
- `GlobalTheory.ThLoc.intS_exp_mul_translate` — PROOF-READ — named as the formal proof of L13 (c); the printed argument is complete.

## Build (closure)
`build_section.py .../P7_S5_b.tex --name P7_S5_b_close`: OK, 24 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 7pt). Undefined references: labels of other files, all in label_index.tsv, except res:P7.S5.R07.L13, L14, L16, which are new labels of P7_S5_a (this job) not yet in the index.
