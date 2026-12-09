# Referee report: P7_S5_e (unit P7.S5.R19, "Local models for twisted tuples")

Files: `paper/tex/sections/P7_S5_e.tex`, evidence `P7_S5_e.evidence.md`. One unit (Ready C, Split REQUIRED, est. 30 pp),
printed as definitions D1-D4, lemmas L1-L11 and Theorem P7.S5.R19 (a), (b), (c).
Build of the writer's draft (`--name P7_S5_e_ref`): OK, 21 pages, 0 undefined control sequences, 0 overfull boxes.

## Verdict for P7.S5.R19: major

The root check is correct: `GlobalTheory.T.tuplesHaveLocalModels_at_constructedPoint_over_trueColumns` is
`AdmAtEnt2 -> CurveEx -> forall K (beta : BPt K), beta.Is (positionOf HasPart) -> ModelsAt beta.D beta.O`, with
`ModelsAt D O := LatTied O.gatT O.Gx O.Gy -> 2 * rG O.L.sc <= D.R.k -> ModelsOK ...`. Part (a) states this faithfully.
The assembly of (a) is a correct reading of `modelsAt_bpt`, `modelsAt_of_part`, `modelsOK_of_joints`,
`site_cmpLite_siteAdm`, `admissible_at_each_site` (private), `joint_at_nonempty`, `std_at_served`,
`stepZero_trivial_stabilisers_trueColumns`, `modelsAt_tr`; I re-read all of these bodies. L3, L4, L7, L8, L9, L10
follow their Lean proofs step by step (L10 arithmetic redone: 2(8(4+8e)+2e) = 64+132e < 64+132/52 < 70; Lean
`two_rG_le_k_of_size`, threshold 71/eps in `two_rG_le_k_large`). Part (b) follows `Svd.rowTwU` and
`rowTwU_of_models` (`cLarge_of_fixed`: CLarge 11 1 from c6=12, dig=3, dl1=5, 0<=dl2; checked). Part (c) follows
`inert_theta_admissibility_of_complex_multiplication` and `admissible_entries_of_kernel_law`.

What keeps the unit at "major": one wrong formula in a hypothesis (LT isomorphism), an incompletely unfolded
hypothesis (CE), a ledgered step that was reconstructible, and three structural problems (unfinished proof,
forward references, incomplete statement pass) that cannot be repaired inside this chunk.

## Findings (writer's draft)

### Major

1. **D3, Lubin-Tate isomorphism: composition reversed.** Text: `theta o log_LT = eps l_g`. Lean
   `Formalism.L2.G.Pend.LTIso`: `PowerSeries.subst (map theta) (map logF) = C(eps) * g.l`; `PowerSeries.subst a f`
   is f(a) (confirmed in the archive: `g.ex = PowerSeries.subst g.ex X` by `subst_X`, CoeffOneLNe.lean:44), so the
   identity is `log_LT(theta(X)) = eps l_g(X)`, as in P7.S2.R10 (b2) (`L(theta(X)) = u' log_E'(X)`). With the printed
   order, (CE) is not the statement that P7.S2.R10 supplies. Fix: print `L(theta(X)) = eps l_g(X)` with
   `L(X) = sum p^{-i} X^{p^{2i}}` (= `logF`), citing P7.S2.R09/R10 (b2).
2. **D3, (CE)/(CI): "g is attached to the lattice delta c" is not unfolded.** Lean `GL3Theta.At D cc delta g` =
   curve ideal, `Nat.Coprime (absNorm cc) p`, twelfth root, `g.abelian2 = lamOf D cc delta` (= delta phi0(c)) and
   `g.Ok` = `IsModelU` (coefficients of W_g of norm <= 1, |Delta| = 1), `IsWq` (w_g = 1 + a1 X w + a2 X^2 w + a3 X^3 w^2 +
   a4 X^4 w^2 + a6 X^6 w^3), `exp_g(0) = 0`, `l_g(exp_g(X)) = X`. The printed hypothesis hid the coprimality and the
   good-reduction conditions. Fix: define "good" and "attached to (c, delta)" explicitly; also unfold "p inert" as the
   Jacobi symbol (-d/p) = -1 (`GL3Theta.InertK`).
3. **Theorem (b)(1): the column comparison was ledgered although it is reconstructible, and the twisted column bound
   and the re-weighted valuation were left undefined in the printed statement.** Lean: `cmpV_of_cmpLite` (6
   declarations) = `colGeTw_of_cmpLite` + `colGe0_of_colGeTw`, built on `LatticeValuationBound.exists_chain`
   (induction with KRat and the step identity), (C1), (C4), and for mu = mu0 the identifications `eMu0` (lattices,
   embeddings, `memberColumns_twistedChain_base`). Definitions `ColGe`, `ColGe0`, `ColGeTw`, `LatInst.vKge` are
   two lines each. Fix: unfold both in the statement and prove (1) in full.
4. **Unfinished proof (W5) at essential steps.** Used at statement level only: L2 Step 3 (chain-chart input, 129
   decl.; joints from chain charts, 288), L5 (iv) (adelic character laws, 708), L6 (1)-(5), (7) (about 1,500, the
   whole local analysis of the CM theta kernel at an inert prime), L11 (a) (`first_kernel_law_global_small`, 358)
   and the other clause suppliers, and in (b) the lower-bound theorem (233) and the shape theorem (21). None of these
   is carried by another unit of the blueprint (checked: no unit has them in `lean_roots`). The Ledgers are honest and
   name entry points; the gap is genuine. Reconstructible at assembly level without much work (not done here):
   (Pos) (`pos_at_site`, 4 decl., via `lamPos_of_posEmb` and the `pos_emb` field of the group compatibility) and (K1)
   (`kernelSite_seriesData_below_lastStep`, 22 decl.: (Pair) gives the admitted pairs, two site lemmas give cl > 0
   prime to p and the integrality set, (Scal), `J.rho`, `lamPosG_of_lamPos`, `isUnit_det_frameMatrix_ofCharts`,
   `orthonormal_local_bases_carry_witt_lattices`). Not repairable within this chunk.
5. **Order of dependencies (W3).** The statement and the proof of (b) use notions and results of later units:
   P7.S7.R01, P7.S7.R41a (and its D1-D3), P13.S1.R02, P14.S2.R30a, R30aa, R30ab, R30ad, R30b, R30c (rows, selections,
   closedness of rows), R31a, R31b. The writer reported this. The editors must re-run the order check (move the unit,
   or split (b) off). Not repairable here.
6. **Statement pass incomplete (W2, Ready C).** D4 (true-column structure, pin of column data, kernel family, kernel
   tie, tie of norm choices) and D2 (frame datum, (Pair), (Move), (Away), (Law), (Xi), the "standard" kernel and row
   data) are described by one sentence each and are not defined earlier in the paper; so the hypothesis "beta lies in
   the slot of parts" of (a) and the hypothesis (AE2) are not fully precise. Not repairable here (needs the statement
   pass of P14.S2.R31a/b and of the Part VI/VII records `ColT`, `KerFam`, `KerT`, `PairOK`, `MoveTie`, `AwayTie`,
   `KapLawLt`, `XiEx`).

### Minor

7. D2 (Ties_j), (Del_j): iota is printed as "an isomorphism C -> C_p extending lambda". Lean `TiesAt` takes any ring
   homomorphism `iota : C ->+* Y.Kc` (no link with lambda), and `Joint.At.Del` quantifies over ring homomorphisms
   extending lambda. The printed (AE2) premise was therefore stronger than Lean's (harmless logically, but a
   mismatch). Fixed.
8. D1 (e) and (AE2): the stabiliser bound was quantified over j <= m; Lean `Sys.dG_spec` uses `j <= Fl.mm`. The Lean
   conventions `Nat.card = 0` on infinite sets and `padicValNat p 0 = 0` (C.1 (6)) were not stated; the kernel datum's
   "positive stabiliser order" (`0 < Nat.card`) is a finiteness statement only under that convention. Fixed.
9. D1 (a): `TwForms.e0` is a linear isomorphism preserving the base lattice and compatible with the level-zero map
   epsilon^0_{u,mu} of P3.S4.R02 (P8) (`twist_preserves_base_lattice`, `embed_mul_block_embedding`); the
   identifications `eMu0 u j` exist for all j <= m (`eMu0_lat`, `eMu0_emb`). Only "an L-linear map" and j = 0 were
   printed. Fixed.
10. D2 (b): a joint was defined only at sites (used labels), but `TwV.JointsAt t mu` and L2 (a) concern every label.
    Fixed (joint at (u, mu, w) for any label with p_w not in Q_p(mu)).
11. D1 (d), D2 (a): comparisons and kernel data were defined only for levels on the fills Fl_{u,w} of the lattice
    instance; Lean `CmpLite` and `KerAtMu` take arbitrary fills, and (AE2) quantifies over arbitrary fills. Fixed.
12. D2 (K1): "the class number cl of rd(u,mu)": Lean passes `(t.rd u mu).lev` (the level, as the text says elsewhere);
    `RepRec.ClAway p cl = 0 < cl and not p | cl`. Fixed.
13. L1: H_div was "max(1, s_W + mu_max(R_row)) formed with the new data"; Lean `EX.OB.setDiv` recomputes `sFrame`
    with the new lattices and heights but keeps `D.div.RR`. Also the parenthetical "The formalization proves ... by
    returning the hypothesis unchanged" is a justification by the formalization (W3/W11). Fixed (clarified; cut).
14. L8 Step 2: "p != 0 in O_G" asserted without reason. Lean `p_ne_zero_of_place` uses an orbit (from the orbit map
    of 0), p a uniformiser of W_v and the injectivity of W_v -> Q_v -> K_G. Fixed.
15. L10: "x > 1 and 0 < eps < 1/52" uncited (Lean `Scale.one_lt_alt`, `eps_pos`, `eps_lt`). Fixed (P2.S4.R01a).
16. Theorem (b) statement: "the twisted local system row holds on cls" should be "is closed on cls" (Lean
    `Closed A (RowTwU)`); "v_w(D_Gamma)" should be v_{p_w}(D_Gamma(C_u)) (Lean `vDG`); the local operator system and
    d_G of (2) were not introduced (Lean: existential over std, vp, e, dG, om, Y5); "an assignment LC as in (M2)"
    did not say that no condition is imposed; the letter E for the bundle property clashes with the host field.
    Fixed.
17. L11: "adm_1 is the positivity condition, which holds at every point" misdescribes the clause: Lean
    `adm1 D := forall p prime, DworkLemma p` ((A1) of P7.S7.R41a.D3, Dwork's lemma), supplied by the misleadingly
    named `positivity_condition_holds` via `sx_dwork`; the clauses were named after Lean conjuncts instead of the
    labels (A1)-(A9) of P7.S7.R41a.D3; "(CM2) of P7.S2.R04" uses a label that P7.S2 does not define (Lean `CM2`:
    for squarefree d = 3 mod 4, Lambda with CM, p >= 5, p not dividing d, every iota : C = C_p, a good model exists).
    Fixed (clause correspondence checked on the definitions at (A1), (A4), (A5b); otherwise by order).
18. Notation (W6): Sigma for the local operator system clashes with the label set Sigma of P3.S4.R01 (R3) and differs
    from frak X, frak Y of P7.S7.R41a; sans-serif X was both the gain instance and the labels of a joint; a (fixed
    letter) used for a label, an element of O_E and a scalar; b (fixed) for a chart index; s for real numbers beside
    the scale s. Fixed (frak X, frak Y, Lb, alpha, zeta, beta_0, vartheta, calligraphic E).
19. Density: L6 (6) re-derives a textbook fact (C = C_p over a given embedding of Qbar). Compressed to two lines
    with the citation.
20. "The stabilisers at step 0 are trivial" was used in L7-L9 without a definition; Lean `OrbitPlaces.Stab0` asks it
    for C_u and for C_{u,mu} at used labels only, while L3 proves it at all labels. Fixed (definition in the
    conventions; L3 states the stronger form and the consequence).
21. W9 process: the writer numbered the sub-results (P7.S5.R19.D1-D4, L1-L11) and wrote the text without the editors
    numbering the lemma list of the tracing queue first. Report to the editors; not repairable by the referee.

## Ledger remarks

All six Ledgers are justified in the sense that each names its entry point, and the PROOF-READ claims were confirmed
for the assembly lemmas. Reconstructible from the Lean with little effort: the column comparison of (b) (done in the
repair), (Pos) and (K1) of L6 (assembly level, see finding 4). The large subtrees (L6 (4), (5); L5 (iv); L11 (a);
the lower-bound theorem) are not.

## Repair done

All findings 1-3 and 7-20 were repaired in `P7_S5_e.tex`; findings 4, 5, 6, 21 are reported for the editors. The
section now builds as `P7_S5_e`: 23 pages, 0 undefined control sequences, 0 overfull boxes > 10pt (72 undefined
references to other sections, expected).
