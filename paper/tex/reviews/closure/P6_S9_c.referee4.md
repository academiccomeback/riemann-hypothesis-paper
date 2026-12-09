# Referee 4 report: `P6_S9_c` (9 Dec 2026)

Independent check of the third closing pass (5 to 7 Dec) in `E:/Riemann Hypothesis/paper/tex/sections/P6_S9_c.tex`: the added lemmas `res:P6.S9.R07.L6` to `res:P6.S9.R07.L9` and the changed proof of `res:P6.S9.R07` (Step 5 (5.3) and Assembly). Lean unfolding notes: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref4_P6_S9_c/lean_notes.md`. Every Lean fragment below is pasted from `rhq.py` output.

Build after the referee's edits (`P6_S9_c_ref4`): OK, 33 pages, 0 undefined control sequences, 0 multiply defined labels, 9 overfull boxes > 10pt (max 31pt, unchanged), 170 undefined references, all to labels of other files listed in `label_index.tsv`; 77 distinct cross-references, all resolved; all 95 Lean names of lines 331-508 exist; 0 non-ASCII characters; line ends LF as before.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S9.R07.L6` | `GlobalTheory.RowEx.GridExPf.exists_places_of_cls` | EXACT | Nothing. Hypotheses (1) `hg`, `hde`, `hde'`; (2) `hq`; (3) `hQ`; `hL : L.Is μ0`; conclusion `∃ P : Places L, P.v0 ∉ S1 D`; definitions of $p_*$, $q_0$ (`rPrAv`, `q0Av`, with the `sInf` totality remark) and $S_1$ all match. Minor: "level conditions at $\mu_0$" was not a defined term of the paper (the paper's term for `LevCh.Is` is "based at $\mu_0$", `res:P6.S6.R08.D2` (e)). | Added the pointer "that is, $\mathcal L$ is based at $\mu_0$: (L1) to (L19) of `res:P6.S6.R08.D2` (e)" (no change of meaning). |
| `res:P6.S9.R07.L7` | `GlobalTheory.GridChars.nonempty_chars` | EXACT (proved stronger form) | All nine fields of `Chars P C` rendered (`chi_eq` as the $\tilde\chi_l$ clause, i.e. `ChrEq`; `triv`, `inf` with exponent `2 * cen D C τ i`, `unr`, `lev1`, `wild`, `lev0`). Stronger than the Lean, and proved: $\chi_l$ unitary (`exists_one` gives `χ.IsUnitary`), trivial on all of $\A_{\Ep}^\times$ (Lean `TrivOn F` only asks triviality on $F^\times$ placed at each place), wild clause at every place above $S_1$. | None. |
| `res:P6.S9.R07.L8` | `GlobalTheory.ChiGridModel.nonempty_vertices` | EXACT | All fields of `Vertices L 𝔞 𝔞'` (with `LSp.IsV` = rank, `SigOK`, signature at every embedding, `IsSelfDualC`), ranks `rankV/rankP/rankX`, `stairId` and the four extension data match (V1)-(V4) of `res:P6.S6.R08.D1` (c) as modified in the statement. | None. |
| `res:P6.S9.R07.L9` | `GlobalTheory.ChiGridModel.nonempty_gridData_iff` | EXACT ((b) a proved stronger form) | (a) = `nonempty_gridData_iff` plus `exists_gridData`; the total logarithm convention for $b_0\le0$ matches `Real.log` in `sizeP`. (b) packages lines 22-26 of `twisted_grid_existence_of_identity`; the Lean uses it at `⟨1, CF, large₂.sc.b⟩`, the paper states it for every $\mathrm{sc}\in\R^3$, which `nonempty_gridData_iff` gives. Same minor terminology point as L6 in (a). | Added the pointer "that is, $\mathcal L$ is based at $\mu_0$ in the sense of `res:P6.S6.R08.D2` (e)" in (a) (no change of meaning). |

Lean evidence for the terminology point (the clauses the proof of L6 uses are (L9), (L10), (L12) of `res:P6.S6.R08.D2` (e)):
```lean
[structure] Formalism.IndefR.Links.LevCh.Is  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:444-466, outside-cone)
   444| structure Is (μ0 : T) : Prop where
   ...
   453|   Pg : ∀ PP, PP ∈ L.Pg ↔ ∃ k, L.C.P.Div k PP
   454|   Q_pl : ∀ t, IsTwistPlaces D.host.g (L.Q t)
   ...
   457|   Q_de : ∀ p ∈ ({D.host.pde, D.host.pde'} : Set ℕ), ∃ 𝔭 : HeightOneSpectrum (𝓞 D.host.K),
   458|     ∀ t, ∀ PP ∈ L.Q t, ((p : ℕ) : 𝓞 D.host.E) ∈ PP.asIdeal → PP.under (𝓞 D.host.K) = 𝔭
```

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| `res:P6.S9.R07.L6` | SOUND | minor | Every step is written out and matches `exists_places_of_cls`: $q_0$ exists and is split (`rPr_spec`, `leastSplitAuxiliaryPrimeThetaChain_spec`, `cls_eq_splitK_of_cond`, quadratic reciprocity written out), $v_0\notin S_1$; split primes give $\bar{\mathfrak P}\cap\cO_\Kd\ne\mathfrak P\cap\cO_\Kd$ (the $s_0\pm y$ argument of `under_conjugatePrime_ne_of_class`); the idempotent from Hensel's lemma (`res:A.4.16`), with $e_v=(\alpha-\rho_v)/(\tau_0-2\rho_v)$ (I re-checked $e_v^2=e_v$, $e_v+\bar e_v=1$, $e_v\bar e_v=0$); choice of $w(v)$ by Galois transitivity; (P1)-(P4) verified. Only fault: the clauses (L$_{\rm P}$), (L$_{\rm Q1}$), (L$_{\rm Q2}$) were taken from undefined "level conditions". | Step 3 now names them as (L9), (L10), (L12) of `res:P6.S6.R08.D2` (e). |
| `res:P6.S9.R07.L7` | SOUND | minor | Steps 1-5 match `exists_one`, `exists_hecke_level`, `exists_anti`, `nonempty_chars`. Re-checked: $w_E\mid Q_S$ (the $s_1\equiv2\pmod p$ argument of `wDvdQS_not_dvd`, using (R5)(a),(d),(e)), $w_E+1<q_0$; the wild character $\theta_{w'}=\psi_{w'}\circ\log_1\circ(\upsilon^{m_{w'}})$ (homomorphism, trivial on $1+\fp^2$ and on $(\mathrm N-1)$-torsion, $\theta(1+\varpi)=\psi(1)^{m}\ne1$); the tame character at $w_0$ and \eqref{eq:P6S9c.par}; $\chi(z)=\nu(z/\bar z)$ with the infinity type $(\tau(\gamma)/\abs{\tau(\gamma)})^{2\lambda}$ and the local formula $\chi_{\mathfrak Q}(\alpha)=\psi_{\mathfrak Q}(\alpha)\psi_{\bar{\mathfrak Q}}(\bar\alpha)^{-1}$. Only fault: Step 5 asserted, without citation, that $\Theta\colon\A_{\Ep}\otimes_{\Ep}E\to\A_E$ is a topological ring isomorphism; the Lean gives (and the argument needs) only a continuous ring homomorphism with two properties: `theorem exists_hom (D : D7) : ∃ Θ : AE D →+* AdeleRing (𝓞 D.host.E) D.host.E, Continuous Θ ∧` / `(∀ x, Θ (incA D x) = algebraMap D.host.E _ x) ∧` / `∀ (P : HeightOneSpectrum (𝓞 D.host.E)) (e : AE D), IsPlIdem D e P → ∀ k : D.host.Eˣ,` / `Θ (locE D e (k : D.host.E)) =` / `((localIdele D.host.E P (atFin P k) : Ideles D.host.E) : AdeleRing (𝓞 D.host.E) D.host.E)`. | Reworded to "the canonical continuous ring homomorphism ..., induced at every place $v$ by $\Ep_v\otimes_{\Ep}E\to\prod_{w\mid v}E_w$ (only two of its properties are used: ...)". |
| `res:P6.S9.R07.L8` | SOUND | none | Matches `nonempty_vertices` / `exists_sum` / `exists_line` / `exists_stair`. Re-checked the Gram values of the middle vectors $\mathsf e_p$ ($0$, $0$, $1$, $\varsigma$), the self-duality of $\mathrm{ext}(\Lambda_A;\mathfrak b)$ under $\mathfrak b_{\ell-1-p}=\overline{\mathfrak b_p}^{-1}$, the stair family identity, and every rank and negative index in Step 3 ($\floor{(m-i+1)/2}+\floor{i/2}=m/2$; $N^{\rm R}_j+m-1-j=r+jt+ms$; $\rk V_{m,m}+1=N^{\rm R}_m$); the four ranges partition the grid. | None. |
| `res:P6.S9.R07.L9` | SOUND | minor (statement wording only, see audit) | (a) ($\Rightarrow$) is `Chars.basePlace_not_mem_chiGridBadPlaces`; ($\Leftarrow$) is `exists_gridData` with `colY_isV`/`isSelfDualC_of_isSDFrame` ((L16) gives self-duality), `conj_AA_and_stA` and $d(v_0)\ge1$ (`depth0` is a `Nat.floor` plus 1). (b) re-checked against `twisted_grid_existence_of_identity` lines 22-26 and `leastSplitAuxiliaryPrime_ne_typePrime_of_sizes`: (Q14) gives the split class, (R9) $q_0\le b$, (R2)/(Z21) $(kb)^8\le g_\imath$, $b\ge1$, $k\ge2$, hence $q_0<g_\imath$. | Pointer added in (a) (statement audit). |
| `res:P6.S9.R07` | SOUND | none | Only Step 5 (5.3) and the Assembly changed: the hypothesis "every grid datum $G_0$" was removed from (5.3) and $G_0$ is now produced by `res:P6.S9.R07.L9` (b) under the Hida conditions and `TwistPlacesOffPrimeQZero` (which `twisted_data_off_base_level` supplies, Step 4(c) of `res:P14.S4.R16.L2`); the grid condition of `res:P13.S5.R06` (b) ("for every grid datum $G_0$ over $\mathcal R$ with constants $(1,C_F,b)$ there is a full grid datum $G$") then gives the admissible choice with the field condition. This matches `atDat_rowTest` (uses `testChoices_exist_largeCoeffField_adelicData`, `eventually_stages_parameterSizeConditions`, `hidaSetting_of_sizeRows`, `LedRec.exists_bare`, `DatCopy.copy_exAt`, `equalMultiplicities_rowTest_of_sameGroupTransfer`). Unchanged Steps 1-4 not re-audited beyond their interface with Step 5. | None. |

No outline was found: each of the four new proofs writes out its real arguments, cites `res:A.4.16` (Hensel), Dirichlet's theorem and quadratic reciprocity by name, and points to routine verifications whose declarations exist, say what the sentence says, and dominate at most 11 declarations.

## LEDGER REMARKS

No remark titled "Ledger" in the file before or after this review. The removed `res:P6.S9.R07.ledger` (Pass-2 item: existence of a grid datum $G_0$ over $\mathcal R_y$ with constants $(1,C_F,b)$, places, grid characters and vertex spaces) is genuinely on the page: `res:P6.S9.R07.L6` (places), `res:P6.S9.R07.L7` (characters), `res:P6.S9.R07.L8` (vertex datum), `res:P6.S9.R07.L9` (assembly and existence under the Hida conditions), used in (5.3). Not restored. Inherited items resolved: 1 (that item, by the third pass; confirmed here). What `res:P6.S9.R07` still relies on outside this file is cited as numbered results (notably `res:P13.S5.R06` (b), whose own open parts are recorded in `rem:P13.S5.R06.ledger` of `P13_S5_b`).

## CHANGED BY THE REFEREE

res:P6.S9.R07.L6
res:P6.S9.R07.L9

(Both: a definitional pointer added to the hypothesis "level conditions at $\mu_0$"; no change of mathematical content. The proof of `res:P6.S9.R07.L7`, Step 5, was reworded without changing its statement.)

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (Appendix D, gap ledger; generated by `paper/tex/appendix_BD.py`): line 80 still lists `\cref{res:P6.S9.R07.ledger}`, a label that no longer exists (removed by the third pass, item resolved). Rerun the generator so that the entry and the counts are updated.
- Optional, `P6_S6_a.tex`: the new lemmas (and `P13_S5_b`) use "level conditions at $\mu_0$" for what `res:P6.S6.R08.D2` (e) calls "based at $\mu_0$"; if the editor prefers one term, (H5) of `res:P6.S6.R08` (a) could name (L1)-(L19) "the level conditions" explicitly.
