# Referee report: P9_S7_d, fourth closing pass (independent check, 9 Dec 2026)

Scope: the 18 results that the fourth closing editor changed or added today: `res:P9.S7.R15.L20`--`L33`, `L17`, `L17.Rem`, `L8.Rem` and `L6`. The definitions paragraph (e)--(h) that these results use was also checked. Everything else in the file was refereed earlier today (`P9_S7_d.referee4.md`) and was not redone.

Statements were audited blind. For each one I first ran src on the first root and on every structure the statement uses, then compared the printed text. Proofs were read against the Lean proof bodies.

All 129 Lean names in the new block exist in `decls.sqlite`, and none is private (`build/scratch_referee4c_P9_S7_d/check_names.py`).

Build `P9_S7_d_ref4`:
- 69 pages;
- 0 undefined control sequences;
- 0 multiply defined labels;
- 30 distinct undefined references, all to labels of other files that are listed in `label_index.tsv`.

The file has 1140 CRLF line ends and 0 non-ASCII bytes.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P9.S7.R15.L20 | GlobalTheory.T.multiplication_by_p_factors_frobenius | EXACT | none (V without constant term, [p] = V(X^[p]), L(V) = hw_p; g axis-normalised with pow1_p = g(X_1^[p], X_2) and bil(g) = am_p) | none |
| res:P9.S7.R15.L21 | GlobalTheory.T.alpha_beta_adjoint_exact | EXACT | none | none |
| res:P9.S7.R15.L22 | GlobalTheory.T.formal_hermitian_action_pairing | DEVIATION | Part (iii) quantifies over p in N, but definition (e) defined hw_p and am_p only "for a prime p". In the Lean, `hw`, `am` are defined for every `p : ℕ`, and `formal_data_base_change` says `∀ p` | definition (e) now reads "For p in N (in the results below usually a prime) put ..."; the printed statement is unchanged |
| res:P9.S7.R15.L23 | GlobalTheory.T.alpha_equivariant_frobenius | EXACT | none ((rho(a*)^T)^(p) = entrywise p-th power of the transpose) | none |
| res:P9.S7.R15.L24 | GlobalTheory.T.local_matrix_coprime_decomposition | EXACT | none | none |
| res:P9.S7.R15.L25 | GlobalTheory.T.family_hodge_lattice_data | EXACT | none (`stdLat` of a K-linear T is T(O^d x O^d); `Nonempty C.I` is I nonempty) | none |
| res:P9.S7.R15.L26 | GlobalTheory.T.alpha_kernel_derivative_vanishes | EXACT | none (g is not assumed axis-normalised, as in the Lean) | none |
| res:P9.S7.R15.L27 | GlobalTheory.T.geometric_to_tangent_power_free | EXACT | none (PowFns, k any field of characteristic p) | none |
| res:P9.S7.R15.L28 | GlobalTheory.CompanionTheory.Ar.Coc.Pf.pfold | EXACT | The Lean hypothesis `h` in (i) is implicit on the page; it always holds, because mu_y and pr_2 restrict to the inclusion along s_0 when y(0) = 1. No PowFns hypothesis, as in the Lean | none |
| res:P9.S7.R15.L29 | PositivityTheory.HtPt.Qam.core_firstOrder | EXACT | none (Ym = J_p x_{X0} G = J_p x_k G_x; the normalisation hypothesis `h` is automatic in the same way) | none |
| res:P9.S7.R15.L30 | GlobalTheory.T.formal_germ_jet_lift | EXACT | none | none |
| res:P9.S7.R15.L31 | GlobalTheory.T.tangent_power_free_conj_injective | EXACT | none (k algebraically closed; no PowFns) | none |
| res:P9.S7.R15.L32 | GlobalTheory.T.fibre_power_free_conj_injective | EXACT | none (PowFns; k any field of characteristic p) | none |
| res:P9.S7.R15.L33 | GlobalTheory.T.fibre_curve_germ_powers | EXACT | none (all clauses of the conclusion rendered). Minor notation: X denotes both the scheme and the tuple of indeterminates in O_{X,q_0}[[X]], following the usage of (a) | none |
| res:P9.S7.R15.L17 | GlobalTheory.T.eigen_line_p_adic_bound | NOT CHECKED | The root's hypotheses (Irreducible, Prime, divisibility, injective beta, valuation-ring condition, SplitFibres, N3) and its conclusion (`HodgeLat ... (D.p + D.q)`, `DegZero σ (Z.inc (β ϖ))`) match. `Model`, `CptOver` and `HodgeLat` were not re-unfolded in this run; the statement is unchanged since today's earlier blind audit | none |
| res:P9.S7.R15.L17.Rem | (remark) | EXACT | Accurate: L25, L33 and L32 (through L26--L31) supply the former Ledger items | none |
| res:P9.S7.R15.L8.Rem | (remark) | DEVIATION | `\cref{L13}--\cref{L33}` prints "0.12--0.29", because L20--L33 stand between L16 and L17 in the file. This leaves out L17 (0.30), L18 (0.32) and L19 (0.33), which prove the Hodge lattice, its numerical triviality and the CM-type constant that the sentence claims are proved | range changed to `\cref{L13}--\cref{L19}` (prints 0.12--0.33) |
| res:P9.S7.R15.L6 | (remark) | DEVIATION | same wrong printed range in "using L13--L33 for the Hodge lattice ... and the uniform CM-type constant" | range changed to `\cref{L13}--\cref{L19}` |

Lean evidence for the L22 finding (pasted):
```
    35| def hw (B : FB R d O) (p : ℕ) : Matrix (Fin d) (Fin d) R := lin (B.A.act (p : O)) p
    36| 
    37| def am (B : FB R d O) (p : ℕ) : Matrix (Fin d) (Fin d) R := bil (pow1 B p) p 1
```
```
     6| theorem _root_.GlobalTheory.T.formal_data_base_change : ∀ (R R₂ : Type) [CommRing R] [CommRing R₂] (f : R →+* R₂) (d : ℕ) (O : Type) [CommRing O] [StarRing O] (B : FB R d O) (B₂ : FB R₂ d O), IsMapOf f B B₂ → (∀ a, rho B₂ a = (rho B a).map f ∧ bil (B₂.ad a) 1 1 = (bil (B.ad a) 1 1).map f) ∧ bil B₂.sy 1 1 = (bil B.sy 1 1).map f ∧ ∀ p, hw B₂ p = (hw B p).map f ∧ am B₂ p = (am B p).map f := by
```

Definitions (e)--(h), compared field by field with:
- `lin`, `bil`, `AxOne`, `pow1`, `pow2`, `hw`, `am`, `rhoH`, `pairH`, `alpha`, `beta`, `IsMapOf`, `IsIso`, `transH`, `ConjInj`, `Family`;
- `GermSys.iso`;
- `TanPF`, `Out.translDiff`, `Jet`, `jetSubstP`, `LB.Gen`, `LB.Gen.IsGen`;
- `germ_univ`.

Everything matches apart from the L22 point above. Order and direction checked: `IsIso B B₂` is "from B to B'"; `law` gives phi(X ⊕' Y) = phi(X) ⊕ phi(Y).

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P9.S7.R15.L20 | SOUND | none | Matches `mulp_V`, `d_act_p`, `first_power_char_p` and `deriv_first_power_char_p`. The X_2-derivative of pow1_p(X_2, X_3) vanishes at 0, because phi_1 = 1 when its first or second argument is 0 | none |
| res:P9.S7.R15.L21 | SOUND | none | Steps 1-2 follow `Isotropy.am_mul_hw` line by line. Recomputed: bil(g') = S hw + am^T; bil_{p,p} comparison gives am hw = hw^T(S hw + am^T); beta(alpha(u)) = (hw^T am^T - am hw + hw^T S hw)u = 0 | none |
| res:P9.S7.R15.L22 | SOUND | none | All intermediate coefficient identities are on the page (bil(ad(ab)), S^T = -S, bil(ad(a+b)), the ad/sy relation; the lambda relations). Recomputed: multiplicativity of rho_H; invariance of the pairing (needs S' = Phi^T S Phi + Lambda^T - Lambda); inverse of trans_H. Pointers `rhoH_hom` (18) and `iso_rho` (5) are small | none |
| res:P9.S7.R15.L23 | SOUND | none | Recomputed with bil_{p,1} of `first_power_adjoint` at n = p: (rho(a)^(p))^T am + hw^T bil(ad a) = am rho(a*). The beta-parts follow by adjointness (L21, L22(i)/(ii)); (L(psi)^T)^(p) is the inverse of (L(phi)^(p))^T | none |
| res:P9.S7.R15.L24 | SOUND | none | All six block identities recomputed; follows `split_local` | none |
| res:P9.S7.R15.L25 | SOUND | none | Follows `family_conj_H_eq`/`locSplit`. Recomputed: r alpha = id, beta s = id, alpha r + s beta = id from L24 with s(z) = (-s_1 z, -s_2 z). Membership criteria and exactness at one place transported through g^(p), T_i, (L(psi)^T)^(p); the hypothesis I nonempty is used | none |
| res:P9.S7.R15.L26 | SOUND | none | Follows `germKill`: `identity`, `additive` (c' = 0 by L(V)u = hw u = 0), `dz`, `linc` (coefficient of x_j in D_u is (bil(g)^T u)_j = (am^T u)_j), `inv` | none |
| res:P9.S7.R15.L27 | SOUND | minor | Follows `geompf_tan`. Steps 1-4 have every key step on the page; the degree-0 part of the cocycle identity (sigma(theta,z) = f_0(z) - f_0(theta z)) was recomputed. The existence of a formal germ (`PositivityTheory.HtPt.Cd.germ_local`) is a pointer, with the same status in this file as `exists_formal_germ_local` (L15) and `exists_germ_system` (L17 Step 2) | none |
| res:P9.S7.R15.L28 | SOUND | none | Follows `pfold`. Steps 1-4 have the construction kappa_n, tau, C = kappa_p^{-1} tau^p, and the chart computation (g_s(w^[p] eps^p, X) = 1 + eps^p [D]_m; e^p = 1 + e_1^p eps^p; eps^{2p} = 0). All pointers have their own part at most 19 | none |
| res:P9.S7.R15.L29 | SOUND | none | Follows `core_firstOrder` (`tr_coef`, `chart_coef`, `overlap`, `artin_schreier_cocycle_root`, `second`). Recomputed the eps^p-coefficient u_{jj',1}^p = c_{j,p} - c_{j',p} and the gluing (1 + sigma_j eps) n_j | none |
| res:P9.S7.R15.L30 | REPAIRED | minor | Part (iii) passed from "all partial derivatives of F vanish" straight to the classical ker d = K^p. The bridge "therefore df = 0 in Omega_{K/k}" was missing; it is a short real step, and the Lean proves it inside `exists_pow_eq_fractionRing_of_pderiv_eq_zero` (lines 96-109, pasted below) | wrote the bridge: F = G^p; a_m with j(a_m) = G mod (X)^{m+1}; a_m^p - f_e in m^{m+1}; df_e in m^m Omega_{A/k}; Krull for the finitely generated Omega_{A/k}; then ker d = K^p. The index j is avoided, since j is also the map A -> k[[X]] |
| res:P9.S7.R15.L31 | SOUND | minor | Follows `tanpf_inj` = `tanpf_inj_of cocycle_p` (cone 249). Every step of `cocycle_p` (L28, L29, L30, L26, `delta_expansion_restriction`, `pderiv_zero_of_jet_pth_power_diff`) is on the page. Minor notation: x_m/x_p (jet charts) and x_j/x_l (indeterminates) share the letter x; context disambiguates | none |
| res:P9.S7.R15.L32 | SOUND | none | Follows `fib_inj_of` (`exists_common`, `geompf_bc`, `formal_germ_base_change`, `conjInj_map`) | none |
| res:P9.S7.R15.L33 | SOUND | none | Follows `germ_family`. Biextensions (`exists_residue_germ` = L32 at the residue germ); isomorphisms (`S.gen`, `intersection_first`, `isMapOf_cancel`/stalk square); integrality off a finite set (argument printed; `integral_at` recomputed: T' maps R^{2d} into itself, so L(phi'), L(psi') and bil(lambda') = L(phi')^T (L(psi')^T bil^T) are integral) | none |
| res:P9.S7.R15.L17 | SOUND | none | Step 3 now builds the datum by L33, then L32, then L25, as `hodgeLat_model`/`hodge_lattice_dvr_degree` do. All hypotheses of L33 are supplied: proper over O (separated, locally of finite type), PowFns from Step 2, fibrewise power-free at characteristic-ell_0 points from Step 1 | none |
| res:P9.S7.R15.L17.Rem | SOUND | none | the note's claims are true | none |
| res:P9.S7.R15.L8.Rem | REPAIRED | major (wrong pointer) | the printed range of cross-references leaves out L17--L19 (see statement audit) | range L13--L19 |
| res:P9.S7.R15.L6 | REPAIRED | major (wrong pointer) | same | range L13--L19 |

Outlines found: none. Every new proof is a sketch with each key step and intermediate identity on the page. Every pointer is small (own part at most 19, except `pfold`, `tanpf_inj`/`cocycle_p` and `geompf_tan`, whose content is written out as L26--L31 and L27).

Lean evidence for the L30 repair (pasted):
```
    96|   obtain ⟨g, hg⟩ := exists_pow_eq_of_pderiv_eq_zero p (j f) hf
    97|   have hd : KaehlerDifferential.D k A f = 0 := by
    98|     have key := Ideal.iInf_pow_smul_eq_bot_of_isLocalRing (M := Ω[A⁄k])
    99|       (IsLocalRing.maximalIdeal A) (IsLocalRing.maximalIdeal.isMaximal A).ne_top
   100|     rw [← Submodule.mem_bot A, ← key, Submodule.mem_iInf]
   101|     intro m
   102|     obtain ⟨a, ha⟩ := hsurj (m + 1) g
   103|     have h1 : a ^ p - f ∈ IsLocalRing.maximalIdeal A ^ (m + 1) := by
   104|       rw [← hj, map_sub, map_pow, ← hg, ← sub_pow_char]
   105|       exact Ideal.pow_mem_of_mem _ ha p (Nat.pos_of_ne_zero hp)
   106|     have h2 := derivation_mem_pow_smul_top (KaehlerDifferential.D k A) _ m _ h1
   107|     rw [map_sub, Derivation.leibniz_pow, ← Nat.cast_smul_eq_nsmul A, CharP.cast_eq_zero,
   108|       zero_smul, zero_sub] at h2
   109|     exact (neg_mem_iff).mp h2
   110|   apply GlobalTheory.T.exists_pth_root_of_derivation_zero
```

Printed numbers behind the L8.Rem/L6 finding (from `build/P9_S7_d_ref4/main.aux`):
- L13 -> 0.12, L20 -> 0.16, L33 -> 0.29;
- L17 -> 0.30, L18 -> 0.32, L19 -> 0.33.

## LEDGER REMARKS

There are no remarks titled "Ledger" in the file, before or after this run.

The former Ledger `res:P9.S7.R15.L17.Rem` had two items:
- (a) residue conjugate-map injectivity at power-free fibres;
- (b) the conjugate filtration datum.

Both are now on the page:
- (a) is L32, proved through L26--L31 and L27;
- (b) is L25, with L20--L24 and L33.

I checked these proofs (above), so the conversion of `L17.Rem` to a Note is justified and nothing was restored.

Inherited items: none. The only cross-file remark cited is `res:P9.S6.R11.Rem`, which is a Note and is outside the listed results.

## CHANGED BY THE REFEREE

res:P9.S7.R15.L8.Rem
res:P9.S7.R15.L6
res:P9.S7.R15.L22

L22's printed statement is unchanged; the definition (e) it uses now defines hw_p, am_p and the conjugate maps for all p in N. The proof of L30 was changed (part (iii)); its statement was not.

## REQUESTS TO OTHER FILES

- Generated index files (`label_index.tsv`, `P16_S13_c.tex`, `P16_S15.tex`, `reviews/ledger_index.md`): on regeneration, add `res:P9.S7.R15.L20`--`L33`, and drop `res:P9.S7.R15.L17.Rem` from the open Ledger lists (it is a Note now). This repeats the closing editor's request.
- Editors (cosmetic, not changed here):
  - (i) The new lemmas L20--L33 sit between L16 and L17, so any `\cref{L13}--\cref{Lxx}` range must end at L19 to cover the block. Two such ranges were fixed here.
  - (ii) The letter x serves both the jet charts x_m and the indeterminates x_j (definition (h), L27, L28, L31). The letter X serves both the scheme and the indeterminates in L33. A future edition may rename the jet charts.
  - (iii) The existence of formal germs (`germ_local`, `exists_formal_germ_local`, `exists_germ_system`) is used throughout this file as a pointer. If the chief editor wants it on the page, it belongs to the file that sets up formal germs.
