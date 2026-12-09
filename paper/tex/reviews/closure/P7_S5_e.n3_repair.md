# Audit N3 Repair Report for `P7_S5_e.tex`

## FIXES APPLIED

1. **`res:P7.S5.R19.D2`~(c), `res:P7.S5.R19.L15`~(a), and `res:P7.S5.R19.L18` (`PairOK` & concrete `\mathrm{len}_v`)**:
   - **Defect**: `(Pair)` in `res:P7.S5.R19.D2`~(c) (and its proof in `res:P7.S5.R19.L15`~(a)) asked for frame matrices $\mathrm{frM}_j(\Lambda,v)$ to have "unit determinants in $W_v$", whereas Lean `GlobalTheory.TwU.PairOK` requires only `IsUnit (fd.frM j La v).det` over the field $Q_v$ (i.e., invertible / non-zero determinant in $Q_v$). Furthermore, $\mathrm{len}_v$ was used in `ex`, `(Away)`, `(Xi)`, `L18`, and `L25` without a concrete definition for a local operator system.
   - **Fix**:
     - Defined the concrete lattice length $\mathrm{len}_v(j,L)$ explicitly in `res:P7.S5.R19.D2`~(c) as numbered equation `\eqref{eq:P7.S5.R19.len}` (`-\operatorname{ord}_p(\det g_0)` if $L_v = g_0 W_v^{\mathsf N_j}$ for $g_0\in\GL_{\mathsf N_j}(Q_v)$, and $0$ if $L_v$ is not a $W_v$-lattice), together with the concrete volume exponent $\mathrm{volE}_v(j,L,L') = \mathsf N_j\,\mathrm{len}_v(j+1,L') - \mathsf N_{j+1}\,\mathrm{len}_v(j,L)$, before `ex`, `(Away)`, `(Xi)`, `L18`, and `L25`.
     - Replaced "have unit determinants in $W_v$" in `(Pair)` of `res:P7.S5.R19.D2`~(c) (and "has unit determinant in $W_v$" in `res:P7.S5.R19.L15`~(a) proof) by "are invertible over $Q_v$ (have non-zero determinant in $Q_v$)". Verified all lemmas invoking `(Pair)` (`L15`, `L17`, `L18`, `L19`, `L6`, `L7`) remain sound: in particular `L18` Step~3 applies `L25` to $M=\mathrm{frM}_j(\Lambda_0,v)$, $M'=\mathrm{frM}_{j+1}(\Lambda'_0,v)$, which needs only invertibility over $Q_v$.
     - Clarified `(Xi)` in `D2`~(c) and Step~3 of `L18` to use the explicit away-class set/map $\mathrm{Aw}_{v,j},\mathrm{aw}_{v,j}$ of `D2`~(d) and the concrete $\mathrm{len}_v,\mathrm{volE}_v$ of `\eqref{eq:P7.S5.R19.len}`.
   - **Verbatim Lean evidence**:
```lean
[def] GlobalTheory.TwU.PairOK  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/NatCastMemOfPlace.lean:56-70, dom=1)
    56| def PairOK : Prop :=
    57|   ∀ j < X.mm, ∀ (La : X.Lt j) (La' : X.Lt (j + 1)), (X.Pj j).IsLatTup La.2 → (X.Pj (j + 1)).IsLatTup La'.2 →
    58|     TaylorLogMetric.admitted D _ _ (fd.kerN j La) (fd.kerN (j + 1) La') ∧
    59|     DatLoc D cc SS cl (fd.kerN j La) (fd.kerN (j + 1) La') (xiM X fd Ξ₀ j La La') ∧
    60|     Differentiable ℂ (kerTh B χ SS cl (fd.kerN j La) (fd.kerN (j + 1) La') (xiM X fd Ξ₀ j La La')) ∧
    61|     TaylorLogMetric.CoefIn D (kerTh B χ SS cl (fd.kerN j La) (fd.kerN (j + 1) La') (xiM X fd Ξ₀ j La La')) TaylorLogMetric.Qbar ∧
    62|     scal0 X fd χ muT j La La' ∈ TaylorLogMetric.Qbar ∧
    63|     Base.chiFac χ _ _ (fd.kerN j La) (fd.kerN (j + 1) La') ∈ TaylorLogMetric.Qbar ∧
    64|     Base.chiFac χ _ _ (fd.kerN j La) (fd.kerN (j + 1) La') ≠ 0 ∧
    65|     ∀ v : X.Pl, IsUnit (fd.frM j La v).det ∧ IsUnit (fd.frM (j + 1) La' v).det ∧
    66|       Submodule.span (X.G.P.W v) ((fun x k => ρ v (x k)) '' (fd.kerN j La : Set (Fin ((X.Pj j).m + 1) → D.host.E))) =
    67|         (X.latAt v j La.2).map (((fd.frM j La v).mulVecLin).restrictScalars (X.G.P.W v)) ∧
    68|       Submodule.span (X.G.P.W v) ((fun x k => ρ v (x k)) '' (fd.kerN (j + 1) La' : Set (Fin ((X.Pj (j + 1)).m + 1) → D.host.E))) =
    69|         (X.latAt v (j + 1) La'.2).map (((fd.frM (j + 1) La' v).mulVecLin).restrictScalars (X.G.P.W v))

[def] Formalism.L2.G.Pend.ordP  (Formalism/LocalToGlobal/GroupLattices/PendingLemmas/DetOfColSpanEq.lean:14-16, dom=1)
    14| def ordP (p : ℕ) (x : Qq) : ℤ := by
    15|   classical exact if h : ∃ n : ℤ, ∃ u : Wˣ, x = algebraMap W Qq u * (p : Qq) ^ n then h.choose else 0

[def] Formalism.L2.G.Pend.lenLat  (Formalism/LocalToGlobal/GroupLattices/PendingLemmas/DetOfColSpanEq.lean:17-19, dom=1)
    17| def lenLat (p : ℕ) {k : ℕ} (L : Submodule W (Fin k → Qq)) : ℤ := by
    18|   classical exact if h : IsLattice W L then -ordP W p h.choose.det else 0

[def] Formalism.L2.G.Pend.len  (Formalism/LocalToGlobal/GroupLattices/PendingLemmas/DetOfColSpanEq.lean:189-191, dom=1)
   189| def len (v : X.Pl) (j : ℕ) (L : (X.Pj j).Tup) : ℤ :=
   190|   lenLat ((X.Pj j).W (X.vJ j v)) p (L (X.vJ j v))
```

2. **`res:P7.S5.R19.L25` (`homLattice_volume_completion_splitPlace`)**:
   - **Defect**: `volE_v` in the statement referred to `\mathrm{len}_v`, which was previously undefined for a local operator system.
   - **Fix**: Made the concrete definition of `\mathrm{len}_v(j,L)` explicit directly inside the statement of `res:P7.S5.R19.L25` and cited `\eqref{eq:P7.S5.R19.len}`.
   - **Verbatim Lean evidence**:
```lean
[def] Formalism.L2.G.Pend.volE  (Formalism/LocalToGlobal/GroupLattices/PendingLemmas/XiOfSpec.lean:13-15, dom=1)
    13| def volE (v : X.Pl) (j : ℕ) (L : (X.Pj j).Tup) (L' : (X.Pj (j + 1)).Tup) : ℤ :=
    14|   (NN X.G.P.m X.t j : ℤ) * len X v (j + 1) L' - (NN X.G.P.m X.t (j + 1) : ℤ) * len X v j L
```

3. **`res:P7.S5.R19.L22` (`pending_tuple_admissible` — statement deviation + outline proof)**:
   - **Defect**: (a) The statement restricted `F` to lattice tuples and left the concrete pending data `pendT` ("formed as in (AE2)") unconstructed; (b) Step~1 left frame construction from basis matrices unargued; (c) Step~4 left `\operatorname{ord}_p(\det m_{j,b}(g_v)) = -\mathrm{len}_v(j,L)` unargued (and $m_{j,b}(g_v)$ has entries in $K$, not $Q_v$); (d) the proof used undefined notations `\mathrm{Low}_{i_0}(j,\Psi_0)` and `P^{(0)}_{i_0}(I^\ast)`.
   - **Fix**:
     - Added part **(d)** to `res:P7.S5.R19.D2` explicitly constructing every component of `Formalism.L2.G.Pend.pendT` from $(\iota_E,\text{finiteness},(\epsilon,\theta),\mathrm{pos},F)$: coefficients $(K_c=\C_p, O_c=\{z\in\C_p:\abs z\le1\})$, $\beta=\beta^\flat_{\mathsf g_1}$, representatives $\mathrm{Rep}_j$, frames $\mathrm{Frm}_j(\Lambda,\Lambda')$ as pairs of tuples of basis matrices $((g_v)_v,(g'_v)_v)$, block Kronecker coordinate change $\mathrm{bc}_\varphi$, theta series $\Theta_j$ and framed series $\Theta_\varphi$ from an arbitrary family $F$ over all pairs `(component, tuple)`, difference operator $\Delta_j$, concrete length $\mathrm{len}_v$ of `\eqref{eq:P7.S5.R19.len}`, away-classes $\mathrm{Aw}_{v,j},\mathrm{aw}_{v,j}$, and $\Xi_{v,j,\alpha}$. Referenced `res:P7.S5.R19.D2`~(d) from `D2`~(c), `D3`~(AE2), and `L22`.
     - Updated `res:P7.S5.R19.L22` statement to state $K=\operatorname{Frac}(O)$ (`IsFractionRing`), allow $F$ to range over all pairs `(component, tuple)` (noting arbitrary extension off lattice tuples), and cite `res:P7.S5.R19.D2`~(d) with explicit summary of `(Frm, bc_\varphi, \Delta_j, \mathrm{len}_v)`.
     - Completed Step~1 of `L22`: fixed $L''$ to be an arbitrary tuple satisfying the edge condition (matching `adm7`), proved existence of $(g'_v)_v, (h'_v)_v$ in both cases $i_0(v)=0$ and $i_0(v)\ge1$ (`frame_edge_identity_holds`), extracted $(g_v)_v$ from $L$ being a lattice tuple (`exists_frm`), and deduced $\varphi=((g_v)_v,(g'_v)_v)\in\mathrm{Frm}_j(\Lambda,(c',L''))$ directly from `res:P7.S5.R19.D2`~(d).
     - Completed Step~2 & Step~3 of `L22`: cleanly defined $\mathrm{Low}_{i_0}(j,\Psi_0)\ge g$ as the (A7) hypothesis $[\mathbf x^n]\langle P^{(i_0)}(I),\Psi_0\rangle\in\mathfrak O_c(g)$ for all $I,n$; introduced the source rescaling $s_0$ in Step~2; replaced `P^{(0)}_{i_0}(I^\ast)` by $P^{(i_0)}(I^\ast)$ (matching `res:P7.S7.R41a.D2`); and displayed the exact product formula for $c_{\mathrm{num}}$.
     - Completed Step~4 of `L22`: defined the $O_c$-order relation $x\sim_{O_c}p^{r_0}$ (`FrameUnitLemmas.Sim`), proved $\iota_E(\iota_v(\sigma_v^s(x)))\sim_{O_c}p^{\operatorname{ord}_p(x)}$ from $\sigma_v^s(W_v)\subseteq W_v$, $\iota_v(W_v)\subseteq O$, $\iota_E(O)\subseteq O_c$ (`sim_tw`), deduced $\iota_E(\det m_{j,b}(g_v))\sim_{O_c}p^{\ell_v}$ with $\ell_v=\operatorname{ord}_p(\det g_v)=-\mathrm{len}_v(j,L)$ (`mF_det`, `sim_mF`, `len_eq`) and $\iota_E(\det h_b)\sim_{O_c}p^{\ell'_v-i_0(v)}$ (`det_DgX`), established the box-counting identity (`boxes`), and exhibited the exact per-$(v,s)$ cancellation of the total $p$-order of $\iota_E(s_1 s_0 (s')^{-1})c_{\mathrm{num}}$ to $0$ (`place_arith`, `lattice_shape_unit_holds`).
   - **Verbatim Lean evidence**:
```lean
[theorem] Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible  (Formalism/LocalToGlobal/PairingIndexBounds/RowActionCoefficients/LatticeShapeMiddleHolds.lean:21-28, dom=419)
    21| variable {p : ℕ} [Fact p.Prime] (X : Sys p) [IsFractionRing X.G.O X.G.Kf] (E : CEmbC X.G)
    22|     (hfin : ∀ j c, (X.Lv.lev j c).FinClasses) (hst : FinStab X.Lv)
    23|     {g : Formalism.MainNotions.GL3Theta.G1 p} (hLT : LTIso g) {T : Type} (pos : (Σ v : X.Pl, Fin (X.G.P.n' v)) ≃ T)
    24|     (F : ∀ j, X.Lt j → X.Lt (j + 1) → MvPowerSeries (T × Fin ((X.Pj (j + 1)).m + 1) × Fin ((X.Pj j).m + 1)) ℂ_[p])
    25|
    26| theorem pending_tuple_admissible (D : Formalism.BasicNotions.D7) : Formalism.MainNotions.FormalGroupSystem.adm7 D X (pendT X E hfin hst hLT pos F) :=
    27|   pending_tuple_admissible_of_shape X E hfin hst hLT pos F frame_shape_identity_holds branching_source_identity branching_target_identity frame_change_injective_holds lattice_span_normal_holds lattice_shape_middle_holds lattice_shape_unit_holds
    28|     frame_edge_identity_holds D

[structure] Formalism.L2.G.Pend.Frm  (Formalism/LocalToGlobal/GroupLattices/PendingLemmas/SubstZOfXCoordZA.lean:20-25, dom=1)
    20| structure Frm (j : ℕ) (La : X.Lt j) (La' : X.Lt (j + 1)) where
    21|   g : ∀ v : X.Pl, GL (Fin ((X.Pj j).m + 1)) (X.G.P.Qq v)
    22|   g' : ∀ v : X.Pl, GL (Fin ((X.Pj (j + 1)).m + 1)) (X.G.P.Qq v)
    23|   hg : ∀ v, X.latAt v j La.2 = colSpan (X.G.P.W v) (g v : Matrix _ _ (X.G.P.Qq v))
    24|   hg' : ∀ v, X.latAt v (j + 1) La'.2 = colSpan (X.G.P.W v) (g' v : Matrix _ _ (X.G.P.Qq v))

[theorem] Formalism.L2.PairingIndexBounds.Ent.FrameUnitLemmas.sim_mF  (Formalism/LocalToGlobal/PairingIndexBounds/RowActionCoefficients/AdmissibleInterpolation/SumIccEqRange.lean:220-226, dom=5)
   220| theorem sim_mF (hO : ∀ o : X.G.O, algebraMap X.G.Kf Kc (algebraMap X.G.O X.G.Kf o) ∈ Oc) (j : ℕ) (b : BX X)
   221|     (g : GL (Fin ((X.Pj j).m + 1)) (X.G.P.Qq b.1)) :
   222|     Sim Oc (p : Kc) (algebraMap X.G.Kf Kc (mF X j b (g : Matrix _ _ (X.G.P.Qq b.1))).det)
   223|       (ordP (X.G.P.W b.1) p (g : Matrix (Fin ((X.Pj j).m + 1)) (Fin ((X.Pj j).m + 1)) (X.G.P.Qq b.1)).det) := by
   224|   rw [mF_det]
   225|   exact sim_tw X Kc Oc hO b ((Matrix.isUnit_iff_isUnit_det _).1 (Units.isUnit g)).ne_zero
```

- **Build check**: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S5_e.tex" --name P7_S5_e_n3` -> `OK P7_S5_e_n3 pages=70`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes `> 10pt` (max `9pt`), `0` non-ASCII characters, `0` missing `\cref`/`\Cref`/`\eqref` targets, `507/507` unique `\Lean`/`\LeanRef` identifiers verified in `decls.sqlite`.

## CHANGED OR ADDED RESULTS

res:P7.S5.R19.D2
eq:P7.S5.R19.len
res:P7.S5.R19.D3
res:P7.S5.R19.L15
res:P7.S5.R19.L25
res:P7.S5.R19.L18
res:P7.S5.R19.L22

## LEDGER REMARKS

All four pre-existing `[Ledger]` remarks are retained unchanged (`res:P7.S5.R19.L2.ledger`, `res:P7.S5.R19.L5.ledger`, `res:P7.S5.R19.L6.ledger`, `res:P7.S5.R19.ledger`). No Ledger remark was added or removed: every repaired step of `res:P7.S5.R19.L22` (Steps 1--4) is now proved completely on the page from the verified Lean proof bodies.
