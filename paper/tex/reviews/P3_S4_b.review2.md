# Review 2 (Stage B, Pass 3): `P3_S4_b.tex`

## SUMMARY

All 18 numbered results (`res:P3.S4.R08a` through `res:P3.S4.R21b`, including `res:P3.S4.R21b.L1` and `res:P3.S4.R21b.L2`) and all 5 remarks (`R08a.ledger`, `R09a.ledger`, `R12.rem`, `R17.rem`, `R21a.rem`) were audited at the proof and statement level directly against the Lean 4 archive via `rhq.py`. Every proof in the file (`R11`, `R12.rem`, `R15` (b) & (d), `R16`, `R17.rem`, `R21a.rem`, `R21b.L1`, `R21b.L2`, `R21b`) is mathematically sound, genuinely proves the statement as printed without hidden cones or disguised outlines, and has every cross-reference verified against `P3_S4_a.tex`, `label_index.tsv`, and the cited external sections.

Tally: **0 blockers, 0 majors, 5 minors** (4 repaired in place; 1 harmless internal notation observation left unedited to avoid needless statement changes). No mathematical statement was altered and no Ledger remark was added.

Build after repair (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P3_S4_b.tex" --name P3_S4_b_rev2`): **OK**, 28 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines in `main.log`, 0 overfull boxes > 10pt (max 6pt), 0 non-ASCII characters in `P3_S4_b.tex`, 211 `\cref` occurrences (58 unique targets) all resolving locally or in `label_index.tsv`, 258/258 unique `\Lean` declaration names verified present via `rhq.py sig`.

## PROOF REVIEW

### Verified sound with no issues
- `res:P3.S4.R09`, `res:P3.S4.R09a` (and `R09a.ledger`), `res:P3.S4.R10`, `res:P3.S4.R12` (and `R12.rem`: Legendre's formula proof checked against `dGamSize_of_dvd`, `log_minkM_fN`, `minkM_dvd_factorial`, `Ranks.two_le_fN`, `S6.minkowskiM/minkowskiExp`), `res:P3.S4.R13` (including non-emptiness justification in (D3)), `res:P3.S4.R15` (inline proof of (b) verified against `iotaQ_inj`, `sec_iota`; proof of (d) verified against `D7.periodIdentity_iff_period_kills`, `perCol_add`, `perCol_zero`; term-by-term index shift of `(H)` verified against `hExpl6`, `logHook`, `aPlusQ`, `nuRow`, `SZbP`), `res:P3.S4.R16a`, `res:P3.S4.R16b` (including $L_2 \le 2L_1(3)$ since $2 \mid Q_S$), `res:P3.S4.R17` (and `R17.rem` verified against `G.served_orbits_in_set`), `res:P3.S4.R21`, `res:P3.S4.R21a`, `res:P3.S4.R21b.L1` (all bounds in (a) and (W0)--(W6) independently recomputed and verified against `wts_of_params`, `base_sizes`, `base_sizes2`, `lam_top`, `lam_mid`, `lam_off`, `bT_le_five_quarters_alt`, `wts_lam`, `wts_w`, `wts_first`, `wts_last`, `weights_in_short_window`, `wJ_real`, `hc_u_step`, `lamCol_anti`), `res:P3.S4.R21b.L2` (entry bound, (i) (H1)--(H4), and (ii) independently recomputed and verified against `levelPrime_setting_of_sizes`, `Alc.alcove_of`, `fifthLevelSizes_of_weights`, `amax_le`, `card_VV_le`).

### Findings

1. **Unit `res:P3.S4.R08a` (`\Lean` line, L38) -- severity: minor**
   - **Issue:** Raw non-ASCII Unicode subscript `₂` (`U+2082`) appeared in `Formalism.BasicNotions.LocalToGlobal₂` on line 38 (whereas lines 259 and 327 already escaped `SizeData$_2$`).
   - **Verbatim `rhq.py` output:**
     ```text
     [structure] Formalism.BasicNotions.LocalToGlobal₂  (Formalism/LocalRingCardinality/DataKerP.lean:26-68, dom=1)
         26| structure LocalToGlobal₂ (D : D7) (Gt : GatTies D) (c : LatCmp D) (Tw : TwForms D) (u : D.what₂.Word) (w : D.what₂.places.Pl)
     ```
   - **Fix applied:** Replaced `Formalism.BasicNotions.LocalToGlobal₂` with `Formalism.BasicNotions.LocalToGlobal$_2$` in the `\Lean` line of `res:P3.S4.R08a`. Zero non-ASCII characters remain in `P3_S4_b.tex`.

2. **Unit `res:P3.S4.R11` (enumerate label, L104--105) -- severity: minor**
   - **Issue:** `res:P3.S4.R11` used `\begin{enumerate}[label=(\roman*),leftmargin=*]` followed by `\setcounter{enumi}{-1}\item`. In LaTeX `\roman{0}` expands to empty, so the first item printed `()` instead of `(0)`, whereas the proof (L114) and other sections (`P14_S3_a.tex:23`, `P8_S6_d.tex:70`) cite `(0)`. The underlying proof of `(0)` and `(i)`--`(iv)` matches Lean exactly:
   - **Verbatim `rhq.py` output:**
     ```text
     [theorem] Formalism.MainNotions.FamP.large_sup  (Formalism/SharpRestriction/ParamsHeightRankConstant.lean:147-156, outside-cone)
        147| theorem FamP.large_sup {eps : ℝ} (Fm : FamP eps) (K K' : TransportedAlt) (CH : ℝ) :
        148|     Fm.Large (K.sup K') CH ↔ Fm.Large K CH ∧ Fm.Large K' CH := by
        149|   constructor
        150|   · intro h
        151|     exact ⟨h.mono ⟨le_max_left _ _, fun _ => le_max_left _ _, fun _ => le_max_left _ _, fun _ => le_max_left _ _⟩,
        152|       h.mono ⟨le_max_right _ _, fun _ => le_max_right _ _, fun _ => le_max_right _ _, fun _ => le_max_right _ _⟩⟩
        153|   · rintro ⟨h, h'⟩
        154|     exact ⟨fun c hc => max_le (h.1 c hc) (h'.1 c hc), trivial,
        155|       fun c hc => max_le (h.2.2.1 c hc) (h'.2.2.1 c hc), fun c hc => max_le (h.2.2.2 c hc) (h'.2.2.2 c hc)⟩
     ```
   - **Fix applied:** Replaced `\setcounter{enumi}{-1}\n\item` with `\item[(0)]` (pure LaTeX formatting fix; `(0)` now renders as `(0)` and `(i)`--`(iv)` remain unchanged; no mathematical change to the statement).

3. **Unit `res:P3.S4.R16` (proof of (ii), L263) -- severity: minor**
   - **Issue:** The final sentence of the proof of (ii) wrote `\gain_D` instead of `\gain_{\mathcal D}` (the symbol defined in `res:P3.S4.R03`) and reused the fixed lift index $j$ from the lemma preamble as the summation index in $\operatorname{sg}(u,w)=\sum_{j=1}^m(\dots)$ without noting that the vanishings hold for every $1\le j'\le m$.
   - **Verbatim `rhq.py` output:**
     ```text
     [theorem] Formalism.MainNotions.J.sg_eq_zero  (Formalism/SharpRestriction/AdmissibleParameterJoins/SumLogPrimeFactorsLe.lean:431-447, dom=2)
        431| theorem sg_eq_zero (D : D7) (L : SizeData₂ D) (hZ : L.ZeroAbove) (u : D.what₂.Word) (w : D.what₂.places.Pl)
        432|     (h1 : L.sc.X'' D.R.n < (D.what₂.places.resChar w : ℝ))
        433|     (h2 : D.what₂.places.resChar w ≠ (D.mem u).A.T)
        434|     (h3 : D.what₂.places.resChar w ∉ ({D.host.g 0, D.host.g 1} : Finset ℕ))
        435|     (h4 : D.what₂.places.resChar w ≠ D.host.d)
        436|     (h5 : ¬ D.what₂.places.resChar w ∣ (D.mem u).C.DGam) : L.sg u w = 0 := by
        437|   unfold SizeData₂.ZeroAbove at hZ
        438|   unfold SizeData₂.sg
        439|   apply Finset.sum_eq_zero
        440|   intro j hj
        441|   obtain ⟨hg, hE⟩ := hZ u j hj w h1 h2 h3 h4 h5
        442|   have hF := L.F_above j w h1 h3 h4
        443|   have hgD : L.gainD j w = 0 := by
        444|     unfold SizeData₂.gainD
        445|     simp [hg]
        446|   simp [hgD, hF, hE]
     ```
   - **Fix applied:** Rewrote the sentence in the proof of (ii) to state explicitly that the vanishings hold for every $1\le j'\le m$, using `\gain_{\mathcal D}(j',w)` and summation index $j'$.

4. **Unit `res:P3.S4.R21b` (proof, L454) -- severity: minor**
   - **Issue:** The opening sentence of the proof deduced $0<\eps<\tfrac1{52}$ from "The scale of every point of $\Fam$ has exponent $\eps$ (`res:P3.S4.R09`~(F2))" without explicitly citing that $\Fam$ has at least one point ($I(0)\ne\emptyset$ from `res:P3.S4.R09`~(F1), Lean `FamCore.Ix_zero`).
   - **Verbatim `rhq.py` output:**
     ```text
     [structure] Formalism.MainNotions.FamCore  (Formalism/SharpRestriction/FamCore.lean:71-137, dom=2)
         81|   Ix_zero : Nonempty (Ix 0)
         82|   D : ∀ x, Ix x → D7
         83|   L : ∀ x (i : Ix x), SizeData₂ (D x i)
         85|   L_eps : ∀ x i, (L x i).sc.eps = eps
     [structure] Formalism.BasicNotions.Scale  (Formalism/LocalRingCardinality/DataParams₂.lean:9-18, dom=1)
         13|   eps_pos : 0 < eps
         14|   eps_lt : eps < 1 / 52
     ```
   - **Fix applied:** Cited `res:P3.S4.R09`~(F1) ($I(0)\ne\emptyset$) at the start of the proof of `res:P3.S4.R21b` so the existence of a point witnessing $0<\eps<\tfrac1{52}$ is explicit.

5. **Units `res:P3.S4.R14` (L176) and `res:P3.S4.R21a.rem` (L368) -- severity: minor (noted, unedited)**
   - **Issue:** `res:P3.S4.R14` and `res:P3.S4.R21a.rem` denote the frame tuples of $\Nu u$ and $\Lambda_0(u)$ by $X_u, X_0(u)$, whereas `P3_S4_a.tex` (`res:P3.S4.R02`~(P7),(P9) and `res:P3.S4.R01d`~(I6)) denotes them by $\Xi_u, \Xi_0(u)$ (matching `\Xi` in `res:P3.S4.R08a`~(A9)(f),(g)).
   - **Verbatim `rhq.py` output:**
     ```text
     [theorem] Formalism.BasicNotions.D7.ram_slopes  (Formalism/LocalRingCardinality/Lemmas.lean:59-67, outside-cone)
         59| theorem ram_slopes (u : D.what₂.Word) :
         60|     ({ D.div.Nu u with L := DV.MramL D u } : HLat D.what₂.LL).mu = (D.fm u).ramLat.mu ∧
         61|     ({ D.div.Nu u with L := DV.MramL D u } : HLat D.what₂.LL).muMax = (D.fm u).ramLat.muMax ∧
         62|     ({ D.div.Nu u with L := DV.MramL D u } : HLat D.what₂.LL).muMin = (D.fm u).ramLat.muMin ∧
         63|     ({ D.div.Nu u with L := DV.MramL D u } : HLat D.what₂.LL).lcv = (D.fm u).ramLat.lcv ∧
         64|     ({ D.div.Nu u with L := DV.MramL D u } : HLat D.what₂.LL).rank = (D.fm u).ramLat.rank :=
     ```
   - **Fix applied:** Left unedited to avoid touching a verified definition statement for a harmless local symbol choice ($X_u, X_0(u)$ are never reused inside `R14` and are internally consistent with `R21a.rem`).

## LEANREF POINTER AUDIT

- `\LeanRef{...}` pointers checked: **0** (there are no `\LeanRef` pointers in `P3_S4_b.tex`; every proof in the chunk is written out in full without delegating steps to `\LeanRef`).
- Invalid or misleading `\LeanRef` pointers found and fixed: **0**.
- Supplementary `\Lean{...}` line audit: all **258** unique declaration names across all 19 `\Lean{...}` lines were batch-checked via `rhq.py sig`; all 258 exist in the archive and match their respective results.

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
