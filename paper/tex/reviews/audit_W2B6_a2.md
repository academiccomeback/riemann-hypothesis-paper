# Statement audit W2B6_a2: `sections/P6_S9_b.tex`

Scope: the ten results named in the batch (L2, L9, L15 to L22 of unit P6.S9.R06), as they stand after the second closing pass of 2 Dec 2026 and the FA6_07 corrections of 1 Dec. For each result the first Lean root of its `\Lean` line was read with `rhq.py sig/src`, and every structure and predicate in it was unfolded down to definitions whose meaning is plain (listed under each result below).

File changed: `sections/P6_S9_b.tex` (statements of `res:P6.S9.R06.L9` and `res:P6.S9.R06.L16`, plus a one-symbol rename in the proof of L9 so that it matches). Recompiled with `build_section.py ... --name P6_S9_b_audit`: OK, 49 pages, 0 undefined control sequences, 141 undefined references (other files), 0 multiply defined labels. No proof became incomplete; no Ledger was added.

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| res:P6.S9.R06.L2 | `GlobalTheory.T.exists_models_of_separating_data` (= `SepRows.RowModels`; (b) is `T.exists_separating_models` = `SepRows.CoreModels`) | EXACT (stronger form: weaker hypothesis) | The Lean roots assume the whole `FunPr.ThetaLocalInputs`; the paper assumes only A.6.1. Both Lean proofs use only the field `discreteSeriesUpqExists` (= A.6.1), so the paper's form is proved. The FA6_07 rename U(p,q) to U(s+,s-) is right. | none |
| res:P6.S9.R06.L15 | `GlobalTheory.GridParD.pairPar_X` | EXACT (stronger explicit form, case j = 0) | Lean gives only the existential `PairPar`. The paper also names the witness (block relation of length s, α = γ = ∅, second alternative of (B3)), and the printed proof shows it. The definitions (B1) to (B4) and the definition of a paired step match `ThetaPar`, `DataAR`/`DataARm`, `HypA`, `HypG`/`HypGm` and `PairPar`. | none |
| res:P6.S9.R06.L16 | `UpperTheory.Lit.Branch.packEx_of_eigen` (`SepPer.PackEx`; (b) is `SepPer.DepthPays`) | DEVIATION (fault (d), notation only) | One letter had two meanings in the statement: g_0 was the new archimedean element in (a), and g_0 g_1 were the level primes of D1 in (b). In content, (a) = `PackEx` (the root's hypothesis `RealInputE` is proved by `UpperTheory.Lit.realInputE_holds`). (b) is `DepthPays` with the explicit threshold x ≥ C+1, which is the witness the Lean proof `SepPer.depth_pays` uses (`refine ⟨C + 1, …⟩`). | renamed the element of (a) to g_a (two places in the statement) |
| res:P6.S9.R06.L17 | `GlobalTheory.T.norm_cuspForm_le_of_shortLine` | EXACT | -- | none |
| res:P6.S9.R06.L18 | (a) `UpperTheory.Lit.Cusp.exists_multT_eq_poin`; (b) `T.unipotentPeriod_adelic_clauses_of_real`; (c) `T.poincareSeries_pairing_ne_zero_of_large_level` | EXACT | (a): Lean also assumes `Nonempty Tau`, which always holds (`card_Tau = f ≥ 1`). (b) is the Lean root specialised to the data of L16 (a). (c) adds the hypothesis b ≥ 0, which follows from sup\|φ\| ≤ b. | none |
| res:P6.S9.R06.L19 | `GlobalTheory.T.tame_functional_vacuum_irreducibility` (`Asc.Irr`); (b) `T.thetaLift_periods_isTameThetaFunctional` | EXACT | The Lean hypothesis `IsStdChar D ψ (-1)` is the axiom `ψ_std` of the Weil datum, whose character is the fixed **e**. Lean (b) holds for every ψ. | none |
| res:P6.S9.R06.L20 | `GlobalTheory.T.fourierJacobi_period_gives_bessel_period_of_lift` (`Asc.UpBF`; (b) `Asc.UpFB`, (c) `Asc.UpLast`, with `Asc.Loc`, `Asc.LastLat`) | EXACT | The Lean statements hold for every ψ; the paper states the case **e**. The character bookkeeping of (b) agrees once `StFB ψ J B = Step ψ J.W J.W₀ B.V B.V₀` is read (Lean `s.χV` is the paper's χ_W and `s.χW` is χ_V). | none |
| res:P6.S9.R06.L21 | `GlobalTheory.T.gridConjugation_weilData_inverseCharacter` (`Asc.ConjRead`; (b) `Asc.PartFixed`, (c) `Asc.FockTot`) | EXACT | `ConjRead` has one more conclusion (a Haar measure and a fundamental domain at V_{i,0}), which the paper does not print. Lean states the dependence equivalence for all functions; the paper states it for theta functions. (b) is conditional in Lean on `DepFixed` and `DatumDep`, both proved (`T.dependence_fixed`, `T.firstRow_data_have_depth`). | none |
| res:P6.S9.R06.L22 | `GlobalTheory.T.existsGoodGridFrames_of_depthFixed` (`Asc.TowerEx`: `Frames`, `Frames.Ends`, `Frames.Good`) | EXACT | The root is conditional on `DepFixed`, which is proved (`T.dependence_fixed`). | none |
| res:P6.S9.R06.L9 | `UpperTheory.Lit.burGapPos` (`Bur.BurGapPos`) | DEVIATION (fault (d), notation only) | One letter had two meanings in the statement: h was the gap bound ("gap ≥ h for some h ≥ 120 N_1^3") and also the element of U(J_0) in clause (ii) of a Bessel form. The content matches Lean, and the FA6_07 corrections (ι for the flag index, c_l ∈ ℂ^×) are right. | renamed the element of U(J_0) in (ii) to h_0 (three places in the statement) and its one use in the proof ("with h_0 = Ag'A^{-1}") |

Counts: 10 results audited; 8 EXACT; 2 DEVIATION (both of kind (d), letters only); 0 WRONG; 0 NOT CHECKED.

## Details for the DEVIATIONs

### res:P6.S9.R06.L16 (letter g_0)

Before the change, the statement read: (a) "... an element $g_0\in\U(P_0)_\infty$ ... with $v_\tau=\pi_\tau(g_{0,\tau})v^0_\tau$"; (b) "$e^{Q}\,r^2\abs\Pl\,g_0g_1\,\rd_E\,(2\mathsf s)^{1/m}\le\tfrac12$". In (b), g_0 g_1 are the level primes of D1. Lean has two different objects here:

- `SepPer.Pack` has a field `g₀ : GA D V`, with `Pack.Base.real : p.g₀ ∈ GinfC V` and `Pack.v p = fun τ => M.rep τ (cmp θ τ p.g₀) (p.v₀ τ)`. This is the archimedean element.
- `SepPer.Pays D Q N` contains `Real.exp Q * ((D.R.r : ℝ) ^ 2 * Fintype.card D.what₂.Tau * (D.host.g 0 * D.host.g 1 : ℕ) * rdisc D * (2 * s) ^ ((1 : ℝ) / D.R.m)) ≤ 1 / 2`. These are the level primes `D.host.g 0`, `D.host.g 1`.

Change: the element of (a) is now $g_{\rm a}$. Nothing else changed. The proof of (a) never names the adelic element: its "$v=\pi(g_0)v_0$" is the local element of the branching input in the L6 Ledger, so the proof is unaffected.

Content check (unchanged, recorded for completeness):

- `PackEx := ∃ C, 0 ≤ C ∧ Ev (… ∀ M₀ : DSModel (Yc D 0) (parB (Ptw D) 0), ∀ MP : DSModel (G.V (.core 0)) (Node.par D sc.cGap (.core 0)), ∃ p : Pack M₀ MP, p.Is W.θ G.sp.dec0 (loss D C sc.b))`.
- `Ev` = for all ε and all C_F ≥ 6510 there is x₀ such that, for all size data with `eps = ε`, `x₀ ≤ x` and `SizeRows`, and for all L based at μ0, G with constants `⟨1, CF, b⟩`, W and M with `IsRow`, the property holds.
- `loss D C b = C · |Tau| · (r+1)^4 · log b`, and log b = Lx (`Real.log_exp`).
- `Pack.Is` = `Base` (`Adapted` = (Pk1), `real`, `dec` = K-finite and `DecayAt … (2·rank²+1)` = (Pk2), `ne`: w_τ ≠ 0), and for every Haar measure m there is c with `RealAt` (`ne`, `act`, `far` with exponent `2·V.rank+5 = 2r+7`, `lip`).
- `DepthPays := ∀ C ≥ 0, Ev (Pays D (loss D C sc.b) (absNorm G.modul))`.

All of this matches the printed (a), (b) and (Pk1) to (Pk3).

### res:P6.S9.R06.L9 (letter h)

Before the change, the statement used h for the gap bound ("a discrete series with gap $\ge h$ for some $h\ge120\,N_1^3$ … $\abs{\lambda_l-\lambda_{l'}}\ge h$") and again for an element of U(J_0) in (ii) ("$\beta(\pi_0(h)w_0,\sigma(g)y)=\beta(w_0,y)$ whenever $h\in\U(J_0)$, …, $gF=Fh$"). Lean keeps them apart:

- `Bur.BurGapPos` has `∀ h : ℝ, 120 * (n : ℝ) ^ 3 ≤ h → IsGapDS J σ h`.
- `RealBessel.IsBesselForm.inv : ∀ h ∈ UH J₀, ∀ g ∈ UH J, IsEmb J F g h → … β (π₀ h w) y = β w x`. Here h is bound separately.

Change: in (ii) the element of U(J_0) is now h_0. The gap keeps the letter h, as in D1 (f) and in Lean. The proof's one reference to (ii), "with $h=Ag'A^{-1}$", now reads "with $h_0=Ag'A^{-1}$". The proof is otherwise untouched and still complete.

Content check (unchanged): `IsFrame` (J hermitian and invertible, J_0 invertible, m+2r+1 = n, F^H J F = J_0, e^H J e = 0, F^H J e = 0, F^H J z = 0, e^H J z = 0, e independent, z^*Jz ≠ 0), with `1 ≤ m`, Re z^*Jz < 0 and J_0 positive. `IsGeneric` = there are c_j ≠ 0 with `IsCharWith`, where `flagVec e z = Fin.snoc (columns of e) z`. So e_{ϱ+1} = z and the condition is on (ϖ−1)e_{l+1} for l = 1,…,ϱ. `unipRad`; `IsGapDS` (ε, λ, fr with fr^H diag(ε) fr = J, `IsHCParam`, `GapAtLeast`, `IsDS`); `IsContIrred`; `besselForms` and `IsBesselForm` (`cont` = Sobolev-continuous via `Sobolev₂`, `inv` with `IsEmb` = gF = Fh and g fixes F^⊥, `equiv`); and `Module.rank ≤ 1`. All agree with the printed statement.

## Evidence for the EXACT verdicts (definitions unfolded)

- **L2**: `SepRows.RowModels := Gap (… ∀ i ≤ m, ∃ MV : DSModel (G.V (.grid i 0)) (parRow D sc.cGap i), cart MV = W.cart (.grid i 0))`. `SepRows.Gap` = OffQ, `CuspAlongSmoothLifts.Sizes` (= (Gap): 1800 < r and 2·bigN³ < b_{j+1} − b_j), L based at μ0, `sc.cGap = 1`, and `IsRow`. `parRow D C i = dualPar (Node.par D C (.grid i 0))`. `CoreModels := All (…)`, with `Node.par D sc.cGap (.core i)`. `parRow_zero : parRow D C 0 = parB (Ptw D) 0`, which is the parameter of `RealDat.MY 0`. Proofs: `separating_models_of_separating_data` and `separating_family_has_models` use only `hP.discreteSeriesUpqExists` (= `Published.DiscreteSeriesUpqExists`, i.e. A.6.1).
- **L15**: The parameters are `Grid.parV D i j τ = dualPar (shift … ((grid D τ).parD i j))`. By `ListedTypeConj.parV_eq`, `Grid.parV D i j τ = dualPar (ChiGrid.parV D 1 i j τ)`, which is P^row_i. By `GridJoin.gap_eq_chiGap` (`Grid.gap D = ChiGrid.gap D 1`) and `grid_eq_num`, c = `Grid.cen D τ (m−i)` = cen_1(τ, m−i). The exponents are `att c n = if Odd n then c − 1/2 else c` with rk V_{i+1,0} odd iff i odd, which gives the printed (a_S, a_T).
  - The relation: `PairPar S S' aS aT := ∃ t P P', S = dualPar P ∧ S' = dualPar P' ∧ ((ThetaPar t P P' aT aS ∧ FarFrom aT ((t+3)/2) P) ∨ ThetaPar t P' P aS aT)`. `ThetaPar` uses `signed` (true = +1), `DataAR`/`DataARm` (`HypA`: t ≥ 1, not all empty, sorted, Nodup, signs, the half-integrality and the size bound of the entries; `HypG`/`HypGm`: gap > (n+t)³ for λ and for λ' or λ'_M, and gap ≥ 120 n min(…)^{3/2}). `TH.block t` is Bl_t.
- **L17**: `IsSelfDualC` means Λ is a full lattice and self-dual. `IsAutFun` = left invariance under U(X)(F), right invariance by the finite part of an open subgroup, and continuity. `IsCuspFun` = vanishing constant terms along every isotropic frame. The level condition is via `levA (congLev Λ (g))`. `Lip`, `Long` and `latAt` agree with the notation paragraph. The conclusion is `c·(rank²·|Tau|·g·rdisc·(2s)^{1/q})`.
- **L18**: `KDecay` (K-finite, decay exponent 2·rank²+1, against every K-finite a). `poin` is a `tsum`; the 0 convention is stated in the notation paragraph. `MultT θ M (levA (congLev Λ 𝔪)) 1`. `Pack.AdelicAt` has `ne`, `one` and `term`; the exponent 2·rank+5 = 2r+7 holds at V = P_0. `HermitianOrthogonalExtensionData.lat Λ 1 = ι(Λ) + O_E z_0`. `Unf.Vol` is a Haar measure with a fundamental domain. `Unf.IsContAut` = left invariance and continuity.
- **L19**: `Asc.Tame` has the fields `add`, `smul` (T1); `cont`, `bdd` (T2); `sup` (T3). Theta functions are continuous and quasi-periodic, hence bounded, so the integrals in (T3) exist. `VacG` = theta function and `IsLatVac`, with `IsHalf e u := e·u = u` and `IsSplitIdem`. `Ann` is as printed. (b): `BesL.per` = `besPer`, `JacL.per` = `fjSrc`, with integrand φ(h)·f(n·emb₀ h)·conj(theta)·conj(ψ_flag). This agrees with P6.S6.R13 (i), since P_FJ conjugates Y and Y contains conj φ.
- **L20**: `UpBF`, `UpFB` and `UpLast` were matched hypothesis by hypothesis. `IsLineVec` = rank 1 and ζ^*Gζ ≠ 0. `Lnk`. `Loc` fields: `theta`; `real` = (Lc1); `core` = (Lc2); `vac`, `ne` = (Lc3); `fix` = (Lc4); `supp` = (Lc5); `fin`, `cpt`, `opn` for K. `LastLat.ann` and `LastLat.ex` = (ann) and (ex).
- **L21**:
  - `ConjRead`: `omRow`, `omCore` = `cjOm` of the Weil data at the pairs (−V_{i+1,0}, V_{i,0}) and (−P_{i+1}, P_i). Their characters are (chrS⁻¹, chrT⁻¹) and (χ_{m−i}⁻¹, χ_{m−i}⁻¹), with `chrS/chrT = attChr (G.chr p) η rank`, `G.chr (.chi i _) = G.chr (.core i) = χ_{m−i}`, and `chr_core`.
  - The ConjRead clauses: odd and even i; `Dep (.core i) f ↔ VacG (latCore) (star f)`; `star (dn …) = liftT (omCore) … (star Ψ) (star f)`; the `part` identity with `W.datum ρ Φ i = W.fock (.chi i 0) (W.cosVec i (Φ i)) (ρ i)`; and the dependence on the first i components.
  - `depLat` agrees with the printed description of the dependence lattices. `lev G X = levA (congLev Λ_X 𝔪)`.
  - `PartFixed` is right invariance of `part … (i+1)` under `lev G (.grid (i+1) 0)`. `FockTot` is as printed.
- **L22**: `TowerEx := All (… ∀ v : CoreVol G, ∃ F : Frames G, F.Ends v W M ∧ ∃ ΓL, F.Good v W ΓL)`.
  - `Frames`: L_z of rank 1, `oz` with P_0 = Y_0 ⊥ L_z, ζ_ρ with `IsLineVec (negSp Lz)`, links `Lnk (−L_z) ζ_{ρ+1} (−L_z) ζ_ρ`, and the hyperbolic and orthogonal decompositions behind `bes` (V = V_{2ρ+2,0}, A = P_{2ρ+2}, L = −L_z, ζ = ζ_{ρ+1}, vA = v_{2ρ+2}) and `jac` (W = V_{2ρ+1,0}, W₀ = P_{2ρ+1}, v0 = v_{2ρ+1}).
  - `Ends.bot` = (F1), `Ends.top` = (End), `Good.bf` = (G1), `Good.fb` = (G2) (h : 2(σ+1)+2 ≤ m), `lineNe` = (G3), `last` = (G4).

## Notes (no change made; outside the scope or not a statement fault)

1. **Proof of res:P6.S9.R06.L6 (not in this batch).** In Step 1, g_0 is the archimedean element taken from L16 (a) ("Let A, B, v^0, g_0, … be given by L16 (a)"), and in step (v) it is also a level prime ("$\mathsf g=g_0g_1$"). After this audit L16 calls the element g_a, so L6's "be given by" now renames it. The editors may want to write g_a there too.
2. **Notation paragraph before L19 (not a numbered result).** It says that ρ keeps its meaning from D1 (the real vector), but the same paragraph ("index ρ") and L20 (a) ("of the same level ρ") use ρ for the level or index of a step. Inside the statement of L20 (a), ρ has only this one meaning.
3. **L18 (a).** "$K=K_\Lambda(\mathfrak n)$" and the term "$K$-finite" occur in the same sentence. "K-finite" is the fixed term for the maximal compact subgroup, used across the paper, so this was not treated as a reuse of the letter K.
4. **L21 (a).** "all functions $F$ on $\U(P_{i+1})(\A_F)$" follows the usage of D1 (e) ("functions $F$ on $\U(P_0)(\A_F)$"). It was left as it is.
5. **L16 (a).** It is stated unconditionally, while its printed proof rests on the archimedean branching input recorded in the L6 Ledger. In Lean that input is `UpperTheory.Lit.realInputE_holds`, so the statement is true as printed.
