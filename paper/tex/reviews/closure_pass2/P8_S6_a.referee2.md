# Pass 2 Referee Report: P8_S6_a

## STATEMENT AUDIT

| Label | Status | First Lean root | Notes |
|---|---|---|---|
| `res:P8.S6.R05.L12` | EXACT (polished) | `Formalism.L2.SG.KappaOffDiagonal.exists_nfFull_of_relevant_of_G_eq_zero` | Checked `exists_nfFull_of_relevant_of_G_eq_zero`, `NFFull`, `NFShape`, `id_scal` (`EqualFlagsScalar`), `id_lift` (`UnitriangularFrameLift`), `l_frame`, `l_iso`, `l_adj`. Minor wording clarification in (b): "relevant pair of flags $(F,F')$". Unique label. |
| `res:P8.S6.R05.L1` | EXACT (statement unchanged) | `Formalism.L2.SG.KappaOffDiagonal.IrrVecC` | Proof of (b) updated to cite `L12` (a)–(c); checked `isIdentity_of_equal_flags`. |
| `res:P8.S6.R05.L2` | EXACT (statement unchanged) | `Formalism.L2.SG.RowsConc.NormExpDegC` | Proof rewritten to cite `res:P8.S2.R06.L4` (`P8_S2_b.tex`). Checked `P8.S2.R06.L4` and `P14.S4.D01b`. |
| `res:P8.S6.R05.L13` | EXACT | `GlobalTheory.T.exists_adaptedNormalForm_relevantTerm` | Checked `NFExC`, `LabC`, `adapt_invariants`. Unique label. |
| `res:P8.S6.R05.L14` | DEVIATION -> EXACT (repaired) | `GlobalTheory.T.adaptedNormalForm_gives_real_normal_form` | Fault (b)/(c): statement said "conjugating by $n_{2,\tau}$" instead of left multiplication (`n₂ τ *ᵥ phiV C τ y`), inverted the signs of the powers of $2\mathsf v$ compared to `IsFrameOf`, and specified `τ(c_N)` where `IsNormal0` states `∃ c : ℂ, ‖c‖ = 1`. Repaired in place. Unique label. |
| `res:P8.S6.R05.L15` | DEVIATION -> EXACT (repaired) | `GlobalTheory.T.localBound_productOverPlaces_label` | Fault (d) + forward proof reference: letter $P$ used for both the point $P$ and the scalar $P>0$ with $\Delta(\mathfrak t)=P^2$; also forward-referenced Step 7 of the proof of `L6` for $\mathrm{dB}_\tau$. Renamed scalar to $P_\Delta$ (also in `L6` Steps 8–9) and defined $\mathrm{dB}_\tau$ explicitly in `L15`. Checked `ProdC`, `prodC_holds`, `degBd`. Unique label. |
| `res:P8.S6.R05.L6` | EXACT (statement unchanged) | `GlobalTheory.TypeAsm.AmpP` | Proof Steps 1–9 checked; updated scalar $P$ to $P_\Delta$ in Steps 8–9. |
| `res:P8.S6.R05.L16` | EXACT | `GlobalTheory.Mass.MaxFormula.main` | Checked `MaxMass`, `lamMax`, `badP`, `qIn`, `IsMaxLat`, `res:P5.S3.R08`. Unique label. |
| `res:P8.S6.R05.L17` | EXACT | `GlobalTheory.T.genusMean_embeddedPairs_le_mass_mul_pairBound` | Checked `PairsRow.main`, `PairMean.main`, `FixedSpaceCount.main`, `PairNoFix.main`, `PrimGenus.main`, `FixDisc.main`, `pairBd`, `res:A.3.5`. Unique label. |
| `res:P8.S6.R05.L7` | EXACT (statement unchanged) | `GlobalTheory.TypeAsm.PairsP` | Proof Steps 4–5 checked against `L16` and `L17`. |
| `rem:P8.S6.R05.ledger` | HONEST / ACCURATE | — | Narrowed from 6 to 3 open items `(1)`–`(3)`. |

No modified or added numbered result in `P8_S6_a.tex` was omitted from `P8_S6_a.closure.md`.

## PROOF AND POINTER FINDINGS AND REPAIRS

1. **Statement polish (`res:P8.S6.R05.L12` (b), line 102):** Changed "Let $F,F'$ be relevant flags" to "Let $(F,F')$ be a relevant pair of flags", matching `Relevant K F F'`.
2. **Statement repair (`res:P8.S6.R05.L14`, line 276):** Checked `GlobalTheory.TypeAsm.FrameC`, `GlobalTheory.DegVol.IsFrameOf`, and `GlobalTheory.Amp.IsNormal0`:
   - `FrameC` applies left multiplication `n₂ τ *ᵥ phiV C τ y`, not conjugation by $n_{2,\tau}$.
   - `IsFrameOf` requires `Φ(N.F.e a) = (2v)^{r_S-a} e_a^{std}` and `Φ(N.ist b) = (2v)^{-(r_S-b)} e_b^{*,std}` (the signs of the exponents of $2\mathsf v$ were inverted in the original sentence).
   - `IsNormal0` asserts `∃ c : ℂ, ‖c‖ = 1`.
   Repaired the sentence accordingly.
3. **Statement & proof repair (`res:P8.S6.R05.L15`, lines 284–296, and `res:P8.S6.R05.L6` Steps 8–9, lines 345–357):**
   - Eliminated the symbol clash (Fault (d)) where $P$ denoted both the point $P$ and the positive scalar $\sqrt{\Delta(\mathfrak t)}$, renaming the scalar to $P_\Delta$ in `L15` (statement and proof) and `L6` Steps 8–9.
   - Removed the forward reference from `L15` into the proof of `L6` (`with \mathrm{dB}_\tau as in Step~7 of \cref{res:P8.S6.R05.L6}`) by displaying the formula for $\mathrm{dB}_\tau$ (`GlobalTheory.Amp.degBd`) directly in `L15`.
4. **Other checks:** Verified all Pass 2 pointers and formulas in `L12`–`L17`, `L1` (b), `L2`, `L6`, and `L7`. No real argument is hidden behind routine pointers.

## BUILD

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S6_a.tex" --name P8_S6_a_g`
- Result: `OK  P8_S6_a_g  pages=33`
- `undefined control sequences: 0`, `multiply defined labels: 0` (73 expected external undefined references).
