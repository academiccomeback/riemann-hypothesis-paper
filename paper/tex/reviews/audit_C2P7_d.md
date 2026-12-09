# Statement audit C2P7_d (P7_S7_g, P7_S8): 18 results

Scope: the 18 results named by the batch (Pass-2 additions and changes of 1 Dec 2026). Every first Lean root was checked with `rhq.py sig/src`; all 18 first names exist. Builds after the edits: `P7_S7_g_audit` OK (42 pp., 0 undefined control sequences, 0 multiply defined labels); `P7_S8_audit` OK (36 pp., 0 undefined control sequences, 0 multiply defined labels). Undefined references are only to other files.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| res:P7.S7.R13.L25 | `flipOneThree.Pf.model_identification_of_explicit_map` (`TiePsi → TwoLetterModelIdentification`) | DEVIATION | (c)(ii) used "$\mathrm{HL}(\Lambda)$" for an $O$-lattice $\Lambda\subseteq\mathcal K_O^k$; $\mathrm{HL}$ is defined only for $W$-lattices in $\mathcal K_W^k$ (all letters, twisted). Lean: `H0 R.O m (wtPQ m a b) Λ`. Rest EXACT (stronger form with the explicit $\Psi$, $\alpha=\Psi^{-1}$, $\beta=\delta\circ\Psi$, $g'=g^{-1}$, all as in `tiePsi_of` and the proof of the root). | (c)(ii) now says "the $O$-lattice $\mathrm{HL}_{a,b}(\Lambda)$ of sections of $\nabla(a,0,\dots,0,-b)$ attached to $\Lambda$". |
| res:P7.S7.R13.L26 | `single_weight_of_model_identification` (`→ SingleWeightLatticeComparison`) | EXACT | `lgA p a m = logb p (8a+m)+1`, exponent `⌈(m+2)·lgA⌉ = ⌈(k+1)(log_p(8â+k−1)+1)⌉`; hypothesis `P+Q+1 ≤ 8a`, `2 ≤ m`; $j\le\min(P,Q)$ so no truncation. | none |
| res:P7.S7.R13.L27 | `functor_comparison_of_single_weight_facts` (`→ LatticeFunctorComparison`) | DEVIATION | Statement began "In the situation of L9", a forward reference: $E_{\mathrm h}$, $\phi_l$, $N$ and the hypotheses were defined only in the later L9. Content otherwise matches `LatticeFunctorComparison` (box `piFinset range(min+1)`, exponent `TT.card·⌈(m+2)lgA⌉`, all lattice families `M`). | Hypotheses and definitions of $N$, $E_{\mathrm h}$, $\phi_l$ stated inline (box $B(\alpha,\beta)$ of L7). |
| res:P7.S7.R13.L9 | `lattice_maps_of_functor_comparison` (`→ RhoSumLatticeMaps`) | EXACT | `CCe/CCe'/CCL/CCL'` unfold to the paper's clean lattices; dual exponent `2E_h + AHH − Ar 1 (flatW …)`; $A^{\mathrm{HH}}-A(\phi_l)=\sum l_y$ checked with `hhDeg`, `lamAt`, `Ar`. | none |
| res:P7.S7.R13.L28 | `contraction_of_pairing_GL` (`QPh → CartanOnto → ContractionStandardLattice`) | EXACT | (a) is `QPh` (`PhInv` with `rowAct`, `intO`, `kappaOneExponent p a (r+1)=(r+1)^2(log_p(8a+r+1)+1)`, `nb = weylDim r α`); (b) is `ContractionStandardLattice` (`mm ≥ 1`, middle bound `0<i<mm+1`, `Row0 … (2ccl)`, `nb = weylDim mm (λ_2..λ_{k−1})`, exponent `(k−1)^2(…)`). | none |
| res:P7.S7.R13.L29 | `restCloudLat_of` (`CloudOne → CartanOnto → CloudIsoP → RestCloudLat`) | WRONG | (a) and (c) put $\Lambda_{g,c}=g\,\mathrm{diag}(c,1,\dots,1)O^k$, $M_{g,c,y}=g_y\,\mathrm{diag}(c,1,\dots,1)O^k$. Lean uses `colSpan (g * lb_D _ 1 c)` and `famD`, with `lb_D k 1 c = diagonal (if a<1 then c⁻¹ else 1)`, i.e. $\mathrm{diag}(c^{-1},1,\dots,1)$. Not what Lean proves; for Lean's $\tilde z_0$ the printed membership is false for non-units $c$ (see details). | $\mathrm{diag}(c,1,\dots,1)\to\mathrm{diag}(c^{-1},1,\dots,1)$ in (a) and (c); Ledger after the proof. |
| res:P7.S7.R13.L12 | `cloud_maps_of_contraction` (`→ RestCloudMaps`) | EXACT (proof needs repair) | Statement matches `RestCloudMaps` (`IsBaseWeight`, `IsDominant`, zero off `TT`, `A=aw−ccl`, `B=bw−ccl`, `dimCl` via `cloudAt` = letter-weight middle entries, `ka ≤ TT.card·⌈…⌉`, `2·TT.card·ccl ≤ c₂`, dual level `c₂ − 2Nc_cl`). The proof states that $G_y\mathrm{diag}(c,1,\dots,1)O^k$ at $c=1,w,w^2$ are src/edge/tgt lattices: false as written (`cc_edge` uses `famD`, i.e. $\mathrm{diag}(c^{-1},\dots)$). | statement unchanged; Ledger after the proof. |
| res:P7.S7.R13.L30 | `G.extended_windows_theorem` (`ExtremalProjectorTools → Loc8All → (D : D7) → Closed (ExtendedAllConclusions D)`) | DEVIATION | (a) named "five covariant-degree and unit-product conclusions", "seven column-family splitting conclusions" and a "hyperplane basis" that the paper never defines (Lean: `CovariantDegrees.Conclusion1 D`, `Conclusion2 D`, `HyperplaneRank D`). (b) = `ColumnSystems.admitted D` (20 conjuncts), (c) = `Closed (ExtendedAllConclusions D)` (10 conjuncts; `Closed` = the definition in R40.D2): top-level structure EXACT. | (a) rewritten: the seven are (Adm5)–(Adm11) (`Conclusion2` = `adm5 ∧ … ∧ adm11` definitionally), the basis is (Adm15) (`adm15 := HyperplaneRank`), the derivative lemma is (Adm14) (`adm14 := DerivativeLemma`); the other four parts named and declared not unfolded. |
| res:P7.S7.R13.L31 | `G.first_theorem_admitted_closed` (`… → (D : D7) → AdmBE D`) | DEVIATION | Quantifier chain = `ClosedA` (EXACT). The clause "all auxiliary admissibility clauses of the package" was undefined in the paper (Lean: half of `admB3`, `ColumnFamilyLowerSet`, `AdmT D` with twelve conjuncts); $C_c$ was called an error constant in ($\mathcal A$1). | Last clause replaced by a description of the remaining clauses (model-rank and total-order bounds, counterparts of (C6), (C7); twelve tool clauses including (Adm3), (Adm5), (Adm6), (Adm15)–(Adm18)), declared not unfolded and not used; $C_c$ wording fixed. |
| res:P7.S7.R13.L24 | `G.first_theorem_admitted_closed` | DEVIATION | Printed statement was only hypothesis $(\mathcal A)$ of L23, a specialisation ($C_c=4$, $C_{E1}=C_{E2}=C_m=T_1$, $C_H=T_2$) of the root `AdmBE D`; weaker but true. | Statement now: "The closed admissibility package of L31 holds; in particular hypothesis $(\mathcal A)$ of L23 holds." The proof is unchanged and still covers it. |
| res:P7.S8.R08.D1 | `Formalism.BasicNotions.ColLevel` (with `LevelData`, `Herm0`, `GLevTie`, `LocId`, `HypAtP`, `gatOfLevelP`, `CmpTied`, standard setting defs) | DEVIATION | (a) `stabI_inj` + `stabI_range` make $\mathrm{stab}_{0,c}\to U_0(E)\cap y_cUy_c^{-1}$ an isomorphism, but the print said "injective homomorphisms ↪"; tie: `gamI_inj` + `gamI_range` (isomorphism) printed as an injection, and `spl_alg` (splitting restricts to the diagonal on $\Ep_{\mathfrak v}$) was missing; (c) `FrRat` printed only as "compatibility of the local frames with $B$"; (d) `LocId.spl_alg` missing, and the representatives of `gatOfLevelP` (`repP = trivP …`) are trivial above $p$, which was not said (the proof of L9(b) uses it). | Isomorphisms in (a) and in the tie; diagonal-restriction clause in the tie and in (d); `FrRat` stated; representatives trivial at all places above $p$ in (d). |
| res:P7.S8.R08.L7 | `L2.G.Model.operators_preserve_lattices` (`∀ D G, adm12 D G`) | EXACT | `adm12`: `∀ v, y_v Mna ⊆ Mna` and `y_v M ⊆ M`. Lean has no `p ≥ 5`; for `nV ≥ 1` the `HidaSetting` fields force `p` prime, `p ≥ 5`; for `nV = 0` the claim is vacuous. So the printed hypothesis loses nothing. | none |
| res:P7.S8.R08.L8 | `L2.G.settingStd` (with `exists_emb`, `IntCl.*`, `stdSubAt_of_ring`) | EXACT | (a) = `settingStd (5 ≤ p) (2 ≤ n) (Even n)`; (b) is `exists_emb` (`placeOf τ = w`) plus `IntCl.isDVR/finite/complete`, restated through valuations and proved in print (restriction $n'\ge1$ harmless); (c) = `stdSubAt_of_ring` with `RingCompatibleAt` = (GC)(iv). | none |
| res:P7.S8.R08.L9 | `L2.G.Triv.trivStabU` (`(gp i).Prime`, `gp 0 ≠ gp 1`) | EXACT | (a) `TrivStabU`; (b) `Cmp.trivStab`, `Cmp.finClasses` need `HypAtP I` (printed) and `IsUnit gram0.det` (non-degeneracy of $\mathsf G_0$ in the preamble of D1); (c) `gatE_of_gatIs`. | none |
| res:P7.S8.R08.L10 | `L2.G.Cmp.yvRat_of_valRat` | EXACT | (a): hypothesis `ValRat` (coefficients in `embW(LL)` on lattice tuples), conclusion `∃ yL` LL-linear with `y_v ∘ cmp = cmp ∘ yL`; print uses the hypothesis only at the given $(u,w)$ (stronger form, proved). (b): `npDesc_of_valRat` / `npDescF_of_valRatF`, with `VramDef` from the compatibility bundle (`lat.vram`). | none |
| res:P7.S8.R08.L2 | `L2.G.gatEF_of_tied` (+ `stdSubF_of_tied`, `npDescF_of_tied`) | EXACT | `GroupCompatibilityFamily` = (GC) eventually with `x1 < x`; (E) `TrivialStabiliserFiniteClasses`, (S) `Joints.StdSubAt`, (N) `NPDescF`. | none |
| res:P7.S8.R08 | `L2.G.linkG_concrete5` (`Closed 𝒞 GroupCompatibilityFamily → Closed 𝒞 Adm2F → Closed 𝒞 LinkG`) | DEVIATION | Main implication EXACT (`Closed` as unfolded; (AD) = `Adm2F` = `adm2` with `BTT`). The gloss in (GC)(i) said "the rank of $G$ is $k$"; the tie field is `rk : G.P.m + 1 = R.k`, i.e. $\operatorname{lg}(G)+1=k$, while the "rank" of a local gain datum is $\operatorname{rk}(G)=\mathsf r$ elsewhere (D1(d), L7): one word with two meanings. | "(the rank of $G$ is $k$;" → "($\operatorname{lg}(G)+1=k$;". |
| res:P7.S8.R08.gc | remark (Lean line: `L2.Herm.Herm0`, …) | DEVIATION | Claimed that (iii) is unfolded in D1, apart from auxiliary fields of (ii). In fact `CmpTie.pos_emb`, `val_emb` and `chi` are described in D1(c) only in words. | Sentence added saying so, and that these fields do not enter L2 or the proof of R08. |

Counts: 18 audited; EXACT 9 (L26, L9, L28, L12, S8.L7, S8.L8, S8.L9, S8.L10, S8.L2); DEVIATION 8 (L25, L27, L30, L31, L24, D1, R08, gc); WRONG 1 (L29). Statements corrected: 9. Proofs needing repair: L29, L12 (Ledger remarks added).

## Details (Lean evidence)

### res:P7.S7.R13.L29 (WRONG)
`CloudOne` (CloudDefs.lean:18-46): `∀ c ≠ 0, (c ^ (2*ccl)) • z0 ∈ H0 … (wtPQ (mm+1) (2ccl) (2ccl)) (colSpan R.O (g * lb_D _ 1 c)) ∧ ¬ ∃ z' ∈ H0 …, (c^(2ccl)) • z0 = R.w • z' ∧ (c^ccl) • s b ∈ … ∧ (c^ccl) • s' a' ∈ …`. `RestCloudLat` (CloudDefs.lean:47-72) uses `famD R.O gs c`, defined as `colSpan O (gs s * lb_D k 1 c)`. `lb_D` (LatticeSystems.lean:1598): `Matrix.diagonal fun a => if a.val < r then c⁻¹ else 1`. So the lattice is $g\,\mathrm{diag}(c^{-1},1,\dots,1)O^k$.

Why the printed version is not a harmless reparametrisation. `H0` unfolds via `nablaLTw`/`nablaL` (StatementD.lean:19-23, 126-130) to $\det(h)^{-\lambda_k}\{f(h^{-1}Y):f\in\nabla_O(\nu(\lambda))\}$ for $\Lambda=hO^k$. Take $h=g\,\mathrm{diag}(d,1,\dots,1)$ and $\mathrm{hw}$, which has degree $4c_{\mathrm{cl}}$ in the first row, with $\lambda_k=-2c_{\mathrm{cl}}$. Then the section of $hO^k$ coming from $\mathrm{hw}$ is $d^{2c_{\mathrm{cl}}-4c_{\mathrm{cl}}}\tilde z_0=d^{-2c_{\mathrm{cl}}}\tilde z_0$, and it is primitive. For the $\tilde z_0$ built in the proof, the printed claim $c^{2c_{\mathrm{cl}}}\tilde z_0\in H^0\smallsetminus wH^0$ for $\Lambda_{g,c}=g\,\mathrm{diag}(c,\dots)O^k$ would make two primitive vectors of one lattice differ by the scalar $c^{4c_{\mathrm{cl}}}$. That is impossible when $v(c)\ne0$ and $c_{\mathrm{cl}}>0$. The specialisations $c=w,w^2$ used in L12 also need $\mathrm{diag}(c^{-1},\dots)$: `cc_edge` gives `LeAt … = famD R.O G w` and `tgt = famD R.O G (w*w)`.

Correction: $\mathrm{diag}(c^{-1},1,\dots,1)$ in (a) and (c). Ledger: the proof of (a) must use $h=g\,\mathrm{diag}(c^{-1},1,\dots,1)$, which gives $\det h=c^{-1}\det g$ and the stated factors $c^{2c_{\mathrm{cl}}}$, $c^{c_{\mathrm{cl}}}$. Rest of L29 EXACT. (b) is `CloudIsoP` specialised to the setting's $O,w$, a weaker form that holds; `ct` in (a) is the map of L28(b) (`cloudOne_of` reuses the `abelian₂` of `ContractionStandardLattice`); `dimCl`, `dualW`, `ze`, `Hp` match.

### res:P7.S7.R13.L12 (statement EXACT, proof Ledger)
`cloud_maps_of_contraction (hQ : ContractionStandardLattice) (hCD) (hCO) (hIncl) : RestCloudMaps`. The statement matches `RestCloudMaps` (CloudPropOfMapsRetractionBasis.lean:10-33) clause by clause. The proof's first paragraph identifies the families $G_y\,\mathrm{diag}(c,1,\dots,1)O^k$ at $c=1,w,w^2$ with src, edge and target lattices. As written this is false, because $G_y\mathrm{diag}(w,\dots)O^k\subseteq G_yO^k$ while the edge lattice contains the source lattice. `cc_edge` (CcDualWtAnti.lean:226-243) proves it for `famD` ($\mathrm{diag}(c^{-1},\dots)$). A Ledger was added.

### res:P7.S7.R13.L25 (DEVIATION)
`TwoLetterModelIdentification`, last clause: `y ∈ H0 R.O m (wtPQ m a b) Λ ↔ ∃ f : PolAB … a b, f ∈ latOf g' (GaussLat …) ∧ β a b f = y`. The print wrote $\mathrm{HL}(\Lambda)$, which is undefined for an $O$-lattice $\Lambda$; it now names the single-weight lattice $\mathrm{HL}_{a,b}(\Lambda)$ (the notation L26 uses). The rest checks out: `PsiXY` ($u_i\mapsto\mathbf y^+_{i,1}$, $v_i\mapsto$ `covY` $=(-1)^{i}\det$ of rows $\ne i$, first $m$ columns, 0-based); `deltaB = rename Prod.snd`; `twoSp`/`twoLat` via `letterWt`; `glAct` ($u\mapsto gu$, $v\mapsto g^{-T}v$); `TiePsi` via `tiePsi_of` with `g' = g⁻¹` (`mk'' g⁻¹`); `2 ≤ m` ⇔ $k\ge3$. With truncated subtraction the kernel clause gives $\ker=0$ at $a=0$ or $b=0$, as printed.

### res:P7.S7.R13.L27 (DEVIATION)
The statement referred forward to L9 for its hypotheses and for $E_{\mathrm h}$, $\phi_l$, $N$. `LatticeFunctorComparison` (LatticeMapsOfFunctorComparison.lean:10-28) has the hypotheses `2 ≤ m`, `TT`, `a`, `A B : TT → ℕ`, `A s + B s + 1 ≤ 8a`. They are now stated inline.

### res:P7.S7.R13.L30 (DEVIATION)
`tool_statements_hold h D : CovariantDegrees.Conclusion1 D ∧ Conclusion2 D ∧ HyperplaneRank D`. In the formalization:
- `Conclusion1 = ProjectionTheorems ∧ ValuationLemmaField ∧ ConclusionE ∧ UnitProductLemmas ∧ DerivativeLemmaField`;
- `Conclusion2 = AutomorphicSideConclusion ∧ DefiniteRankOne ∧ RotatedSumBound ∧ PathWeightComponents ∧ ConclusionB3 ∧ CoefficientDependence ∧ CanonicalTranslateJetIdentity`;
- in ColumnSystems.lean, `adm5 … adm11` are exactly these seven, `adm14 := DerivativeLemma` and `adm15 := HyperplaneRank`.

(a) is now precise for these parts. The remaining four parts (projection theorems, valuation lemma, conclusion E, unit-product lemmas) are still statements of the formalization that the paper does not unfold. This is stated in (a) and is an open editorial item; its proof is already in Ledger (L3) of `res:P7.S7.R13.Ledger`. Checked: `admitted` = 20 conjuncts; `Closed` (ColumnSystems.lean:272-277) = the definition in R40.D2; `ExtendedAllConclusions` = 10 conjuncts.

NOT CHECKED: that each of the 20 `adm` and 10 conclusions matches its wording in R40.D1/D2 (these are definitions of P7_S7_e, outside this batch).

### res:P7.S7.R13.L31 (DEVIATION)
`AdmBE D := ClosedA (AdmB D)`, with `AdmB = PathPairCorrespondence ∧ admB2 ∧ admB3 ∧ ColumnFamilyLowerSet ∧ AdmT` (ProjectionLemmaBaseLevel.lean:135-257):
- `admB3` is the model-rank bound ∧ `kp ≤ Cs·card·N₁/Y`;
- `AdmT` has 12 conjuncts, among them `GlobalSectionsSchur` (= (Adm5), (Adm15), (Adm6)), `NestedTypeBound` (= (Adm16)–(Adm18)) and `PairedPathIndependence` (= (Adm3) ∧ `WeylV`).

The undefined clause is now described and declared not unfolded and not used. ($\mathcal A$1)–($\mathcal A$3) were compared with `PathPairCorrespondence`, `admB2` and `admB3`. In particular, `cleaningBudget` $=\Lambda b'/k=J_0$ and `totalDegreeBudget` = `numSeg·DjI + 4 kap0I` $=D_0$.

NOT CHECKED: the unfolding of `meanKapT`, `kapTI`, `kapPI` against L16 (outside batch).

### res:P7.S7.R13.L24 (DEVIATION)
The root is `AdmBE D`, i.e. the content of L31. The old statement was its specialisation $(\mathcal A)$, which is weaker and documented in R13.R0(iii). The statement now asserts the package via L31, together with $(\mathcal A)$.

### res:P7.S8.R08.D1 (DEVIATION)
Lean evidence:
- `ColLevel` (DataLevel.lean:94-183): `stabI_inj`, and `stabI_range : … ∈ (stabI c).range ↔ … ∈ U.map (conj (y c))`.
- `GLevTie` (CompletionIntegersIff.lean:20-62): `spl_alg : spl w h (1 ⊗ a) = (a, a)`, `gamI_inj`, `gamI_range` (range $=U_0(E)\cap y_iU^{(p)}y_i^{-1}$), `yG_p` (trivial above $p$).
- `LocId.spl_alg`.
- `gatOfLevelP … = gatOfLevel … (repP L p) e` with `repP = trivP sp p (Quotient.out i)`.
- `FrRat` (TiedRec.lean:40-46): `fr w' h = bc (fst ∘ spl ∘ inclE) B`.

All of these are now in D1. NOT CHECKED: `CmpTie.pos_emb/val_emb/chi` beyond the words of D1(c); the field-by-field form of `Ot/Lt/tauRec` of the standard extension (top level checked: `Om = AlgebraicClosure (KO p n)`, `OO = W2[ω]/(ω²−p)`, `jO`, `iota`, `wU`).

### res:P7.S8.R08 (DEVIATION)
`linkG_concrete5 𝒞 hT h2 : Closed 𝒞 LinkG`. Checked:
- `Closed` (ParamsHeightRankConstant.lean:159-162) has the printed form;
- `GroupCompatibilityAll` fields `herm`, `forms`, `cmp`, `ring`, `gat` = (i)–(v);
- `GatIs` = (v);
- `Adm2F`/`adm2`/`BTT`/`primesResidueBelow` = (AD).

The gloss "rank of $G$ is $k$" was corrected to `G.P.m + 1 = R.k`. The "more precisely" clause ($\delta(x)=x^{-\eps/2}$, constant $4C+1$) is stronger than `LinkG` (`∃ C x0 δ`, `δ → 0`) and is carried by the printed Step 3. NOT CHECKED against `linkG_fam_noKer`.

### res:P7.S8.R08.gc (DEVIATION)
`CmpTie` (ValRat.lean:64-85) has the fields `pos_emb`, `val`, `val_cmp`, `val_emb`, `chi`. Only `val_cmp` (the coefficient property) is stated precisely in D1(c). The remark now says so.

## Notes for the editors (no edit made)
1. Master datum. The Lean roots of L25 (through `tiePsi_of … (D : D7) (adm3 D)`), L7, L30, L31 and L24 take `D : D7`. L30 prints "for every master datum"; L25, L7, L31 and L24 drop it, following R13.R0(ii) (the arguments are dummies `_D`). Lean proves these D-free statements only when a master datum exists. The print supports the D-free form only if the proofs used (L30, R40) are themselves D-free; L30's statement is quantified over master data. A uniform decision is needed (compare P7_S7_f: "Assume that a master datum exists"). R13 (outside this batch) is affected in the same way.
2. The `\Lean` lines of D1 and of the remark after gc list `Formalism.L2.Herm.awayFrom\_2`, which does not exist. The declaration is `Formalism.L2.Herm.awayFrom₂`; referee2 replaced `\textsubscript{2}` with `\_2`. Not a first name. Lean lines were left untouched.
3. L29(b) re-binds $n'$ ("Let $n'\ge1$") after "Fix a setting for $(p,n')$". It is harmless (Lean `CloudIsoP` holds for every $n'$ and every DVR), but the letter should not be re-bound.
4. The L24 proof sets $C'_s=C_s+C_\kappa$. With L31 as stated, ($\mathcal A$3) already holds with $C_s$; the larger constant is still valid (the bound is monotone).
