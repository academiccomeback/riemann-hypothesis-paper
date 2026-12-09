# Referee report: chunk P8_S4_b (unit P8.S4.R16, "Lemma E: cut-off energy of a word")

Files reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_b.tex`, `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_b.evidence.md`.
Build of the draft: `OK P8_S4_b_ref pages=16`, 0 undefined control sequences, 5 undefined references (other chunks).
All 140 Lean names of the draft (`\Lean` lines and `\LeanRef` pointers) exist (checked one by one with `rhq.py sig`).

## Unit P8.S4.R16 (with sub-results D1-D5, L1-L6, Ledger). Verdict: BLOCKER (before repair)

### 1. Statement (theorem `res:P8.S4.R16`): correct

Checked against `Formalism.FourierDecayAlt.MA.LemmaEModel` (src), `MA.HidaSetting`, `MA.JDecay`, `MA.JAdj`, `MA.JEigen`,
`MA.cutoffEnergyForm`, `MA.chiJ`, `LE.Cut`, `LE.Cut.sc`, `LE.SmoothLog`, `LE.ld`, `MA.sysQ`, `LE.Sys.admitted`, `LE.Sys.size`,
`MA.startM` (QQ = (-1)^(k-l) QQr), `Wd.C0`, `MA.sites`, `R.LevelData.*`, `M.Par`, `M.Par.OK`, `M.lo/hi/wid/rho/xC/xEx/qC/aC/Nrm/wNum/wC`,
`M.t11..t22`, `MA.hatSet`, `MA.bddSet`, `I.OnCut`, `C7.LamInterlaces`, `MA.mu0`, `MA.Gq`, `MA.Wq`, `MA.Qset`, `MA.actA`, `MA.ipA`, `MA.ip0`.
Every hypothesis, the quantifier order, the limit (`nhdsWithin 0 (Ioi 0)` to `size w * integral sum_pi |j_pi|^2`), the
Boolean labels (unused) and the totality conventions (0 for non-integrable pairings, sqrt of negative = 0, x/0 = 0, Nat.floor)
are rendered correctly. The constants are existential in Lean; the printed values are those of the proof:
`P.lemma_model_of_parts` (PROOF-READ: C2 = 64(1+2e sqrt C7), C6 = 6 C2), `P.induction_imports_of_parts` (CP = e^3),
`P.MAx3.R.residues` (CR = sqrt(176e^7+2e^14)), `P.MAx3.R.weightRatio` (Cd = e^12); C7 = Cd CP (1+CR)^2 = e^15(1+CR)^2. Correct.
Sub-statements L1 (`LE.Leibniz`), L2 (`LE.StepClaim`), D3 (`LE.Step`, `LE.Step.Imports` = (H1)-(H12)), D4 (`LE.Sys`, `LE.Fam`,
`LE.Fam.Imports` = (F1)-(F6)), L3 (`LE.LemmaE`: the printed version is the label-free specialisation, implied by Lean), L5
(`MA.StepImportsQ` via `MA.ForSteps`, `MA.Hyps`), L6 (`MA.FamImportsQ`, `MA.EnergyPolynomialInPoints`, `MA.ThmPQ`,
`MA.SourceSquareIntegrable`, `MA.JnNorm`), D5 (`MA.stepQ`, `MA.famPre`, `MA.famQ`, `MA.gL`, `MA.gstL`, `MA.g1`, `MA.g2`, `MA.dwW`,
`MA.Xw`, `Fr.cs`, `Fr.xs`, `Fr.phiL`, `Wd.qw`, `MA.wordS`) all match.

### 2. Proof

- L1, L2 (Steps 1-6), L3 (Steps A-D): correct. Key computations redone: Cauchy bound on the disc of radius 1/(4 sigma)
  (|1+t e^{-w}| >= (1+t) e^{-4|w|} for |w| <= 1/16 gives the factor e); (b+CR a)^2 <= (1+CR)(b^2+CR a^2) and
  a^2+(1+CR)(b^2+CR a^2) <= (1+CR)^2(a^2+b^2); Markov rescaled to length L with degree r+1; xi = 8 sigma (r+1)^2/L <= 1/(2(1+2e sqrt C7));
  geometric sum <= M/2; absorption M <= 2 A0; constants of Step A (6NL <= beta-alpha, (k+2r+1)L <= beta-alpha via 2r+1 <= 2N);
  boxes in the middle third; grid of k+2r+2 points per box. Each step agrees with the statements of `LE.Adj`, `LE.CSTerm`,
  `LE.ShiftBound`, `LE.MarkovTerm`, `LE.TermBound`, `LE.GeomSum`, `LE.EnergyStep`, `LE.Absorb`, `LE.Uniform`, `LE.FatouStep`,
  `LE.DomConv`, `LE.Constants`, `LE.BoxesFit`, `LE.ClaimInduction`, `LE.LimitA`, `LE.CutoffLimitInL2`, `LE.PairLimit`,
  `LE.InterpolationCoefficientsInL2`, `LE.GridConvergence`, `LE.ConstSign` and with the assembly `P.LEx2.le_eFromConstituents_proof` (PROOF-READ).
- L5: (H1), (H2), (H3), (H12) (sign rule redone: k+2r+2-l negative factors), (H9) (G^{-s} p_i G^s = p_i + s,
  G^{-s} nabla G^s = nabla + s [zeta-bar] Gamma^{-1}), (H6), (H7): correct. (H4), (H5), (H8), (H10): Ledger.
- Theorem: assembly correct (matches `P.lemma_model_of_parts`).

### 3. Findings

**F1 (BLOCKER) - the word frames are undefined and the frame theorem is attributed to a result that does not contain it.**
Where: paragraph before `res:P8.S4.R16.D5`, the construction D5, L4 and its proof.
The text says "The frame of the word y (R12) provides matrices F_y and E_y(Y) ... and the vectors u_y(e) obtained from the
transfer matrices of the letters", and the proof of L4 begins "By the frame theorem of R12 for the model start at level l ... the
frame of the cut word y is a frame, its coefficient matrix is diag(c_y) ... and the word matrix R_y factors as F_y^*([W]^n diag c_y) F_y".
But R12 as written (P8_S4_a.tex, `res:P8.S4.R12`) states only that the model start datum is a level start (Hermitian, RTT,
quantum determinant, lower-left commutation, coordinate and frame relations of the start; Lean root `P.start_admissible`,
`MA.StartOKD`). Neither R12 nor any other place of the paper defines the frame of a word (Lean `Fr.FrameData`, `Fr.Start.frame`,
`Fr.FrameData.plus`, `Fr.ofWord`), the vectors u_y (`Wd.uw`, `Wd.bT`, `Wd.vlet`), or the word matrix R_y (`Wd.RRw`, `Wd.TTw`, `Wd.Rh0`),
and none states the frame theorem for cut words (`MA.ModelFrameAn`, `MA.FrameConcl`, proved by `P.model_frame_analytic`).
Consequences: the model energy system of D5 is not defined (its step maps use E_y(Y)), and L4 (hence (H2), (H4), (H5), L6(a),(c), (S4))
rests on an unstated theorem. The evidence file notes the dependency for the editors, but the text asserts it as proved in R12.
Fix: (i) define, before D5, word matrices, the insertion ins_a, the start frame and the raising-letter recursion for F_y, E_y(Z),
X_y(Z), the vectors u_y(e), the word matrix R_y and g_{y,e}, following the Lean definitions just listed; (ii) state the frame
theorem as part of L4 (coefficient matrix positive, factorisation of R_y), say explicitly that it is not in R12 as written, and record
it as a Ledger item with entry point `P.model_frame_analytic` (`MA.ModelFrameAn`; proved by `P.model_frame_algebra` from the
level-start property of R12). The proof of the frame theorem remains unreconstructed: editors must either add `MA.ModelFrameAn` to R12
or keep the Ledger item.

**F2 (MAJOR) - a real argument hidden behind the pointer `P.theorem_P_weight`.**
Where: proof of L6(c), last sentence. The draft delegates `theorem_P_weight` as "rewriting with L4(a),(b) and Fubini for finite sums".
Its proof (PROOF-READ, 81 lines, dom 39) also proves the integrability of every term W^{N'} c_Y(e,pi) |X_Y(e,pi)|^2 with
X_empty = chi_kappa(G) Psi (needed since the pairing assigns 0 to non-integrable functions), by `P.MAx3.PG.term_integrable`, which rests on
`P.MAx3.PG.chi_bound` (W^N |x(chi Psi)|^2 <= C sum_t |t Psi|^2 for x in the normal form of `P.MAx3.I4.Xw_rep`, words t of length N in
hat operators) and on the decay hypothesis. This is an estimate, not bookkeeping.
Fix: state the integrability step in the text and record it as a Ledger item (merged with the integrability item of (H8)).

**F3 (MINOR) - existence of the model level not mentioned.** Remark after D1: Lean quantifies over all level data L with
`IsModelLevel`; omitting L is faithful only if such L exists (otherwise the Lean statement would be vacuous). Uniqueness
(`P.MAx3.F.level_unique`) is cited, existence is not. Fix: cite `P.level_exists_alt` with `P.analytic_laws` (laws of the model algebra).

**F4 (MINOR) - polynomiality of C(Y) for complex Y.** Remark after D1: C(Y) = sum v(Y)_a^* Q(Y)_ab v(Y)_b (as in `Wd.C0`, with `star (v0 sites Y k)`)
contains conj(Y) for non-real Y, so it is not a polynomial in Y on C; it is one for real Y, the only case used. Fix: say "for real Y".

**F5 (MINOR) - sign rule in the remark after D2** omits the hypothesis that lambda interlaces upsilon and upsilon' (`C7.PSign`)
and refers forward. Fix: add the hypothesis; phrase as a pointer to the later proof.

**F6 (MINOR) - Ledger misuse: the weight-ratio estimate (H11) is reconstructible.** `P.MAx3.R.weightRatio` (read in full) is:
cancel W^{n+1} c_y(e,pi) > 0; letter products in [1,e] and [1,e^2] since Z - y >= L >= 2 and n <= L; sign facts on the cut give
x_0(Z), x_0(Z+1), q(Z) > 0 and all their roots outside (alpha,beta); the middle-third argument of (H12) gives ratios e^3, e^3, e^6;
total e^6 e e^3 e^2 = e^12 for bit 0 and e^5 for bit 1. Fix: write the argument; the Ledger keeps only the residue estimate (H10).

**F7 (MINOR) - D5, description of G^sharp.** "replacing each operator by the first component of its adjoint and transposing the matrix
E_y(Y) (that is, by the formal adjoint ...)" is imprecise; Lean `MA.gstL` applies the involution of word matrices to the two
coefficient word matrices. Fix: G^sharp U = sum_b gamma_b(Y)^* U(b,.) with gamma_0, gamma_1 explicit.

**F8 (MINOR) - pointer `P.LEx2.thetaLimit` covers less than the sentence.** "theta_kappa(y) increases to 1 ... (formalized as thetaLimit)":
`LE.ThetaLimit` gives only the limits; monotonicity in kappa (`LE.ThetaMono`) is evident from the formula. Fix: separate the two.

**F9 (MINOR) - notation (C.1, W6).** The model integers are written k, r (letters with fixed meaning) while P8_S4_a, P8_S4_d, P8_S4_e
write \mathsf k, \mathsf r; the draft defines \mathsf T := TT', which clashes with P8_S4_a where \mathsf T, \mathsf T' are the two factors;
a_pi uses the fixed letter a (P8_S4_a: \mathsf a(pi)). Further local reuse of fixed letters (a as box index, b, f, m, n, q, u) remains.
Fix: k -> \mathsf k, r -> \mathsf r, T,T' -> \mathsf T,\mathsf T', product -> \mathsf T\mathsf T', a_pi -> \mathsf a_pi. The remaining local letters
need a section-wide decision by the editors (not changed here).

### 4. Completeness
The single unit is present, labelled `res:P8.S4.R16`, with origin mark and `\Lean` line; its split (D1-D5, L1-L6, Ledger) covers the
whole main line (abstract energy identity, abstract Lemma E, model verification, assembly). Ledger items 1-4 and 6-7 of the draft are
real arguments not reconstructed (sizes: `model_words` dom 68, `third_identity_frame` dom 78, `adjoint_bounded` dom 90,
`fourth_identity_dual` dom 69, `factor_exists` dom 117, `first_identity_of_form` dom 60); item 5 is half reconstructible (F6).

### 5. Rules and density
W7 respected (Lean names only in `\Lean` lines, `\LeanRef` pointers and the Ledger). No em dashes. British spelling. The abstract part
(L1-L3) is at research-paper density; no textbook re-derivation to cut (Markov's inequality, Cauchy's estimate, Fatou, dominated
convergence are cited, not reproved). The model part is thin where it is ledgered; that is declared.

### 6. Pointers checked (statement read with sig; proof or size inspected)
Routine and correct: `P.MAx3.F.level_unique`, `P.cauchy_theta_identity` (`E.CauchyTheta`), `P.LEx2.thetaLimit`, `P.LEx2.coefIntegrable`,
`P.LEx2.cutTheta`, `P.LEx2.A.shiftBound`, `P.markov_inequality_vector` (`E.MarkovVector`), `P.LEx2.markovTerm`, `P.LEx2.le_constants_proof`,
`P.LEx2.le_boxesFit_proof`, `P.LEx2.le_claimInduction_proof`, `P.LEx2.coefficient_L2`, `P.LEx2.limitA`, `P.LEx2.cutBound`,
`P.LEx2.limit_L2`, `P.LEx2.pairLimit`, `P.LEx2.le_constSign_proof`, `P.LEx2.gridConvergence`, `P.measure_regular`, `P.weight_positive`,
`P.roots_outside`, `P.polynomial_sign` (`C7.PSign`), `P.polynomial_regular`, `P.probability_ratio`, `P.MAx3.G.hat_Gs`, `P.MAx3.G.conjS_gL`,
`P.MAx3.G.polynomial_shift_identity`, `P.jet_module_closed`, `P.factor_chosen`, `P.family_restriction`, `P.theorem_P_form` (16 lines, uses
`model_frame_analytic` and `model_words`: routine given L4), `P.jacobi_square_integrable`, `P.jacobi_norm`, `P.lemma_model_of_parts`.
Not routine: `P.theorem_P_weight` (F2).

### 7. Build
`python build_section.py ... --name P8_S4_b_ref`: OK, 16 pages, 0 undefined control sequences.

## Repairs made (see REVIEW RESPONSES in the evidence file)
F1: definition `res:P8.S4.R16.D6` (word frames) added before D5; L4 restated with the frame theorem as (d); Ledger item (1) added for it,
with the note that R12 as written does not contain it. NOT REPAIRED in substance: the proof of the frame theorem (`P.model_frame_analytic`)
is not reconstructed; it stays a Ledger item until R12 carries `MA.ModelFrameAn`.
F2: integrability step stated in L6(c), Ledger item added (`P.MAx3.PG.term_integrable`, `P.MAx3.PG.chi_bound`).
F3-F8: fixed in place. F9: fixed for k, r, T, T', a_pi; remaining local letters left to the editors.

Final build after repair: `build_section.py ... --name P8_S4_b`: OK, 19 pages, 0 undefined control sequences, 0 overfull boxes > 10pt,
undefined references only to `res:P8.S4.R12`. All 171 Lean names of the repaired file exist (checked with `rhq.py sig`).
