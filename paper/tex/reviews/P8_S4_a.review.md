# Referee report: P8_S4_a (Part VIII, Section 4, chunk 1 of 7, "The archimedean carrier")

Files reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_a.tex`, `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_a.evidence.md`.
Units in the chunk (file order): P8.S4.R12 only. The text writes it as D1, D2, L1, L2, D3, L3 to L10 and then the theorem
`res:P8.S4.R12`. All labels, origin marks and `\Lean` lines are there.

Build of the draft (`build_section.py ... --name P8_S4_a_ref`): OK, 19 pages, 0 undefined control sequences, 2 undefined
references (`res:P8.S4.R07`, `res:P8.S4.R16`, both in later chunks), 18 overfull boxes (single long Lean names; not fixable
without breaking names).

## Unit P8.S4.R12: verdict MINOR (statement and proof correct; style and precision findings only)

### (1) Statement, checked against the Lean

- The root `Formalism.FourierDecayAlt.P.start_admissible : MA.StartOKD` (CoordinateCommuteRaisingConstant.lean:6160). I
  unfolded `MA.StartOKD`, `Fr.IsLevelStart` (fields start, lowerLeftEntry_commute, x_xi, x_commute, x_fn, x_nab, x_star,
  ee_fn, tau, low), `Wd.IsStart` (herm, rtt, det, q_real), `W.IsRTT`, `W.IsDet`, `T.J`, `T.Pf`, `T.E1`, `T.E2`,
  `R.LevelData` (with `LevelData.l0`), `MA.IsModelLevel`, `MA.startM`, `M.sgn`, `M.x0`. Items (a) to (f) of the theorem state
  exactly these fields: Hermitian for real y; RTT in the matrix form with R(y'-y) = (y'-y)1 - P; the two quantum
  determinant identities and q real on the reals; commuting (2,1) entries; x x^{-1} = 1 on O, commutations of x with x,
  with zfns L and with nab, x* = x for real y, ee commutes with zfns L; Q_22 = Gamma x, and Q_21 = Gamma x (l0 +
  zeta-bar zeta^{-1} Gamma^{-1} e) on O. Correct.
- Definitions checked field by field: `M.Par`, `Par.OK` (k >= 1, T, T' > 0, u_i - u_1 and u'_i - u_1 in Z for i in
  [1,k], lo_i <= hi_i on [1,k-1]), `Par.lo/hi/wid` (Nat.floor is the text's max(floor, 0)), `M.Ty`, `M.rho`, `M.Up`,
  `M.xC`, `M.xEx`, `M.qC`, `I.qpoly`, `M.aC`, `M.Nrm`, `M.NrmDown`, `M.wNum`, `M.coordinatePolynomial`, `M.wC` (divByMonic
  quotient); `MA.DAlg`, `DAlg.Laws`, `DAlg.Pr` (algebra map z -> (z, op conj z), star (X, op Y) -> (Y, op X)), `fnP`,
  `zP`, `zbP`, `ggP`, `ggiP`, `dzP`, `dzbP`, `MA.nabA`, `nabsA`, `SS`, `l0A`, `m0A`, `xA`, `weightedSumBis`, `S12`, `S4`,
  `t11`, `t12`, `t21`, `t22`, `QQr`, `eeA`. D1 and D3 render them correctly. The replacement of Lean's quotient definition
  of `Nrm`/`NrmDown` (value 0 on a zero denominator) by a case definition is correct and stated (remark after D1; L1(b),(c)
  prove the agreement). The convention z^{-1} = 0 (used by `xi` and `eeA`) is stated.
- Second root `Q.CapParam` (StatementQ.lean:619) with `capRep`, `qmF` (foldr: leftmost factor applied last; shift
  (w - k) at the 0-indexed position k), `EcRep`, `dRep` (Mathlib `deriv`), `unitB`, `IsFrameOf`, `Hpk`, `herm`
  (= w* H v), `bvec`, `inWb`, `hpart1`, `hpart2`: D2 is exact (signature (r+k, r+1), frame conditions, column-determinant
  order, the product of (w - k/2 + 1/2 + alpha_i)).
- The text states the theorem directly for the model elements and drops Lean's quantifier over level data L with
  `IsModelLevel`. This is legitimate: `IsLevelStart` only reads fields of L fixed by `IsModelLevel`, so (a) to (f) imply the
  Lean statement for every such L, and a model level exists (`Formalism.FourierDecayAlt.P.MAx1.levelExists`), so the two
  statements are equivalent. The closing remark calls them "exactly" the same without saying this (finding F4).

### (2) Proof, checked against the Lean (key computations redone)

- L1 (a) to (e): every inequality redone (interlacing; sign count 2(k-l) for the numerator; the signs of the denominator
  factors; |delta| >= 2; theta = (delta+1)/(delta-1) > 0; the adjacent case l' = l+1 with the double root). Correct.
  The pointers `Mx4.wid_eq` and `Mx4.sq_lemma` match their signatures (sq_lemma: a(d-1) = b'(d+1), a'(d+1) = b(d-1),
  |d| >= 2 give the two square-root identities; mapped a = N_l(pi), b' = N_l(pi+e_l'), a' = N_l'(pi), b = N_l'(pi+e_l)).
- L2: (a) is right. The residue proof of (b) is right: D'(y0) at the two kinds of simple roots, the residues -N^down_l
  and N_l, the double roots handled by L1(e), and s1 - s2 = 1 + 2a. (c) and (d) agree with
  `WB.scalar_partial_fraction_identity` and `D7.pf` (which have the stronger hypothesis "good"). The route differs from
  the formalization (Euclidean division); the remark says so. Acceptable.
- L3: (R2) and its consequences for beta, beta* redone; (R5) entries redone (including pi_3 in I in the mixed case);
  (R6) at the entry (pi+e_l, pi) using a(pi+e_l) = a(pi) - 1; (R7) redone (zeta^{-1} theta_zeta(zeta Gamma^{-1}) =
  -TT' Gamma^{-2}). Correct, but see F7: (R1) does not say why diagonal matrices and S_l commute with scalar matrices
  (their entries lie in the central image of C), and the pointer for (R4), `MAx1.sSShift`, only states the first identity.
- L4: all five terms of t11 checked, including l0(y)* = Gamma m0(conj y) Gamma^{-1} via Gamma nabla* Gamma^{-1} = nabla* +
  beta*. Correct.
- L5: the expansion of t12 l redone (the l' = l terms by (R4), (R5); the l' != l terms give S4); m(y+1) = l(conj y)* redone
  (in Lean `QQNormal` has only the real case, `mt_eq` the general one). Correct.
- L6: hypotheses equal those of `GA.gauss_rtt`; the example (2,1,2,2) redone; the rewriting rules (D-1) l'l = ... and
  (D+1) m'm = ... equal `o1`, `o2` of the Lean proof. The remaining cases are `fin_cases` plus `simp` rewriting: routine,
  so the pointer is valid.
- L7: (Xi1), (Xi2) redone (shift function g(pi) = (u + rho_l - 1) x_{pi,hat l}(u), as in `L3.Lam1`); (Xi3) redone:
  e_ll = 0 and e_ll' = kappa (rho_l' - rho_l + 1) with kappa = -(u-v)^2 / prod; the moving of the diagonal factor across
  S_l' S_l is correct because rho_l' - rho_l does not change under +e_l + e_l'; (Xi4) redone (`L4.Lam4`). (D1), (D2) and
  (D3) redone. The (D3) commutator formula (u-v) beta^2 + 2 beta Gamma^{-1}(Xi_v - Xi_u) + Gamma^{-2}[Xi_u,Xi_v] is correct,
  but the pointer attached to it, `raising_pair_relation`, states the whole implication "(Xi3) implies (D3)", not this
  intermediate formula (F8). (E1) to (E3) by the star of (D1) to (D3) at (conj u, conj v) are redone. (D4): the formula
  for [m,l'] equals the conclusion of `commutator_identity_four` with N = nabla, Ns = nabla*, c = beta, cz = beta*,
  G = Gamma^{-1}, t = TT'; then `WB.scalar_partial_fraction_identity`; the last line redone. Correct. Notation: the letter l
  is used for the summation index of S_l and for the Gauss coordinate l = l(u) in the same proof (F6).
- L8: correct (`PC.IsPoly`, `IsPoly.eq_zero` by dual vectors).
- L9: correct; the same route as `generic` and `PC.entries_of_generic` (primed relations from (v,u) times -1; extension in
  u at fixed good v, outside non-good points and {v, v+1, v-1}, then in v). The last sentence is imprecise (F3): the entry
  ((i,k),(j,n)) of the matrix form at (u,v) is the entrywise identity at the pair (v,u), not at (u,v). Lean's
  `PC.ofEntries` applies the entry hypothesis at (Y', Y). The conclusion still holds because both forms quantify over all u, v.
- L10: the eight relations agree with `D7.isSymplectic_of_eight_relations`, and the reduction agrees with `D7.det_abs`
  (hypotheses Y1, Y1', Y3, inverses, commuting iota). I redid all eight relations by hand from (Y1), (Y1'), (Y3): each one
  is a two-line computation, so the pointer for the seven not shown is valid. (Y1) and (Y3) are redone
  ([m0(z), l0(z)] = K Gamma^{-2} + 2z TT' Gamma^{-2}, as in `D7.absC` with cu = z - 1/2, cv = z + 1/2; `D7.UmUl`; L2(d) at z).
- Theorem: (a) to (c) as `startIsStartAssemble` and `isStart_smul`; (e) and (f) as `WeylSymmetry.startOK_of` (with
  `low_sum` for X Xi = sum S_l X_hat-l). (d) is derived from L9 at (2,1,2,1) together with L8. This is valid and uses only
  earlier results; it is not the formal route (`D7.lower_left_commute_of_laws`), and the text says so.
- Pointers of kind (c): all 28 were checked with `sig`. Each exists and states what its sentence says (apart from F7 and
  F8). None hides a real argument: in every case the idea is on the page, and the pointer covers bookkeeping (entrywise
  comparison, rewriting, closure under products, finitely many cases).

### (3) Completeness

The single unit is present, labelled `res:P8.S4.R12`, with `\Origin{F}` and a `\Lean` line. The ten lemmas and three
definitions of the split are labelled. There is no Ledger remark, and none is needed. The writer's correction of the
tracing queue is right: `P.transfer_rtt_entries`, `P.plus_letter_maps_frames` and `P.minus_letter_maps_frames` are not in
the proof of `start_admissible` (its body calls only `startOK`, whose only dominator child is itself; `transfer_rtt_entries`
is the RTT statement for the Hahn-series model `M`). The whole main line is on the page.

### (4) Rules W1 to W12 and density

- F1 (W6, C.1 principle 1). Letters with a fixed meaning are reused: u (spectral parameter in L2(c), L7, L9 and the proof
  of the theorem); a, b, d (entries of Q in L10; frame indices a, b in D2; a as a generic point in L7); b (element of B in
  D3(iii), (R1), L8); f (functions in D3(iii), (R1), (R3), (R4), L8; also in the Leibniz rule in D3(i)); m (Gauss
  coordinate in L6, L7, L9, L10; index of c_m in the closing remark); n (in "good", L8, L10); i, j, k, n (indices in L6, L9
  and the proof of the theorem); q (matrix index in D2); t (real variable in D2); x (coordinates x_v in D3(i); also
  [x,y] in L6). The Conventions paragraph says that "the letters k,r,q,a,u,t,x,j ... do not occur in this chunk", which is
  false.
- F2 (W7, C.1 principle 9). Lean identifiers appear in running text: "\texttt{Up}" (remark after D1);
  "\texttt{Formalism.FourierDecayAlt.Q.IsType}" (remark after D2); "\texttt{WB.quad}", "\texttt{WB.model\_root}",
  "\texttt{D7.pf\_abs}" (remark after L2); "\texttt{D7.lower\_left\_commute\_of\_laws}" (proof of (d)); and about fifteen
  in the closing remark ("P.OK", "D.Laws P.TT", "IsModelLevel", "IsLevelStart", "IsStart", "IsRTT", "IsDet",
  "transfer\_rtt\_entries", "Mx6.entries\_of", ...).
- F5 (W11). The closing remark says that realisations of Yangian actions by Capelli-type determinants "go back to Olshanski
  and to Nazarov--Tarasov". This is a historical attribution with no precise reference; the census marks these references
  "to verify", and W11 confines historical remarks to the Introduction and the Part openers.
- Density is that of a research paper. There is no textbook re-derivation to cut. No proof is too thin: every step that
  carries an idea is written out.

### (5) Build

As reported above.

## Findings and exact fixes

| # | sev | where | finding | fix |
|---|---|---|---|---|
| F1 | minor | Conventions, D2, D3, L2(c), L3, L6 to L10, theorem, closing remark | fixed letters u, a, b, d, f, m, n, j, k, q, t, x reused; the Conventions paragraph says otherwise | rename: spectral parameters u, v -> y, y'; RTT indices (i,j,k,n) -> (p_1,s_1,p_2,s_2); L10 entries -> t_{ps}(y), t^+_{ps} = t_{ps}(y+1); Gauss coordinates l, m -> lambda, mu; generic point a -> w; frame indices a, b -> iota, iota'; matrix index q -> s; real variable t -> theta, d phi -> \mathrm d phi; b in B -> omega; f -> g, g_1, g_2, F; n -> s; coordinates x_v removed (index by the coordinates themselves); rewrite the Conventions sentence |
| F2 | minor | remarks after D1, D2, L2; proof of (d); closing remark | Lean identifiers in running text | rephrase in words; move the full names into `\Lean` lines after the remarks or the theorem |
| F3 | minor | L9, last sentence | the matrix form at (u,v), read at entry ((i,k),(j,n)), is the entrywise identity at (v,u) | say so explicitly |
| F4 | minor | closing remark | "the Lean statement is exactly (a)--(f)" | (a)--(f) imply the formal statement for every model level; they are equivalent because a model level exists (formalized) |
| F5 | minor | closing remark | unreferenced historical attribution (Olshanski, Nazarov--Tarasov) | delete the sentence; keep the citation of Molev's book for the form of the relations |
| F6 | minor | L7 statement and proof | l is both the index of S_l and the Gauss coordinate l(u) | rename the Gauss coordinates lambda, lambda' (and mu, mu'), and the summands of Xi to xi_l(w) |
| F7 | minor | L3 proof of (R1) and (R4) | the centrality of the entries of diag(g) and S_l is not stated; the pointer for (R4) covers only its first identity | add the reason; derive the second identity of (R4) from the first by (R3) (formalized as `ModelAlgebraRelations.Ss_shift`) |
| F8 | minor | L7 proof of (D3) | the pointer `raising_pair_relation` is attached to an intermediate formula that it does not state | move the pointer to the conclusion "(Xi3) gives (D3)" |

No blocker. No major finding. No Ledger remark is needed.

## Repair (done by the referee)

F1 to F8 are fixed in `P8_S4_a.tex`, one line per finding under "REVIEW RESPONSES" in `P8_S4_a.evidence.md`. Every changed
statement and proof was re-checked against the Lean. The only mathematical change is in L9: its last sentence now states
the exchange of the two spectral parameters between the matrix form and the entrywise form, which I recomputed by hand. A
new pointer, `ModelAlgebraRelations.Ss_shift` (PROOF-READ), now justifies the second identity of (R4).

Rebuild under the name P8_S4_a: OK, 20 pages, 0 undefined control sequences, 2 undefined references (later chunks),
15 overfull boxes > 10pt. All of them are single long Lean names; there are no display overflows.

Not repaired: the overfull boxes caused by long Lean identifiers, which cannot break without changing the names. The
shared label scheme `res:P8.S4.R12.D1`..`D3` for definitions inside a unit still awaits the editors' decision.
