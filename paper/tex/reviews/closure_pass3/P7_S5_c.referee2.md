# Pass 2 Referee Report: `P7_S5_c` (unit `P7.S5.R11`, kernel entries at inert places)

Independent Pass 2 Referee review of `E:/Riemann Hypothesis/paper/tex/sections/P7_S5_c.tex` against the Lean 4 formalization.

## STATEMENT AUDIT

| Label | Status (Pre-repair) | Status (Post-repair) | First Lean Root | Notes |
|---|---|---|---|---|
| `res:P7.S5.R11.D1` | EXACT (minor notation) | EXACT | `Formalism.L2.Ker.KerRead` (and `Seam`, `Amb`, `LamC`, `AC`, `BC`, `thC`, `xiL`, `xiS`, `hatS`, `LatInt`, `IntOff`, `SNum`, `TorS`, `area`) | Unfolded all structures/definitions via `rhq.py src`/`file`. Fixed minor undefined notation `\operatorname{Spec}_1(\cO_{E_{\mathcal F}})` in (d) to "non-zero prime ideals of $\cO_{E_{\mathcal F}}$" and added explicit "(for $N,N'\in\N$)" in (c). |
| `res:P7.S5.R11.L16` | EXACT | EXACT | `Formalism.L2.Ker.reading_is_kernel` | Checked against `ReadIsKer`, `KerRead.Hyp`, `KerRead.Th`, `theta_coset_kernel`, `twist_lattice_kernel`, `half_periods_torsion`, `kernel_comparison_holds`, `snum_relIdx`, `push_opU`, `HV_push`. Matches Lean statement and `(Hyp*)` conclusion. |
| `res:P7.S5.R11.L8` | EXACT | EXACT | `GlobalTheory.Ggeo.KerComb.comb_of_tied` | Only proof updated to cite `res:P7.S5.R11.L16`; statement unchanged. |
| `res:P7.S5.R11` | EXACT | EXACT | `GlobalTheory.T.admissibleKernelSeries_inertPrime_nonConjugateFrobenius` | Parenthetical updated to cite `res:P7.S5.R11.D1`~(e), `res:P7.S5.R11.R1`~(d), and `res:P7.S5.R11.L16`; theorem statement unchanged. |
| `res:P7.S5.R11.R1` | EXACT | EXACT | *(remark)* | Item (d) states `(Hyp)` matching `KerEntTied.Hyp` and `ambOf` (`ThDistC.lean:477-485`, `FirstKernelLawReading.lean:447-449`) and cites `res:P7.S5.R11.L16`. |

Label uniqueness check: `res:P7.S5.R11.D1` and `res:P7.S5.R11.L16` each appear once in `label_index.tsv` (`P7_S5_c`). All 55 unique `\cref`/`\Cref` targets in `P7_S5_c.tex` resolve to local labels or `label_index.tsv` (`Missing: []`).

## PROOF AND POINTER FINDINGS

- **No blockers, no majors.**
- **`res:P7.S5.R11.L16` proof (PROOF-READ against `PeriodLatticeFinitelyGenerated.lean:34-334`)**:
  - Step 1 (`IntOff` subring, roots of unity `IntOff.of_pow`/`exp_rat`, `IntOff.inv_nat`): mathematically sound and follows Lean lines 34–98.
  - Step 2 (`half_periods_torsion` via `tw_nsmul_mem` and `nsmul_mem_tw`): Dedekind-domain ideal argument ($I=\{r\in\cO_{E_{\mathcal F}}:r(\ell_{\mathrm{rd}}x)\in W_0\}$ not contained in any maximal/non-zero prime ideal $\mathfrak Q$) is valid and follows Lean lines 217–257.
  - Step 3 (`snum_relIdx` and $S_0$-torsion of $S_X,S_A,S_B$): Cauchy's theorem on the finite quotient $(\Lambda_C\cap A_C)/(B_C\cap\Lambda_C\cap A_C)$ killed by $\ell_{\mathrm{rd}}$ is sound and matches lines 260–275.
  - Step 4 (Heisenberg expansion `twist_lattice_kernel`): commutator $U^H_v(U^H_y e)=\exp(-\pi i\operatorname{alt}_H(v,y))U^H_{v+y}e$ and algebraic integrality of $c_{v,y}$ outside $S_0$ verified.
  - Step 5 (pushforward `HV_push`, `push_opU`, `kernel_comparison_holds`): verified against `formV`/`formV_apply` (`LateralTheory.lean:43-60`) and `PeriodLatticeFinitelyGenerated.lean:298-334`. **Minor repair**: replaced the shorthand "$z/0=0$" (where $z$ is a vector) with "division by $0$ taken as $0$".
- **New `\LeanRef` pointers**: None added in Pass 2; `L16` is written out in full.
- **Ledger status**: `res:P7.S5.R11.LG` removed cleanly (`ledger_remarks_before = 1`, `ledger_remarks_after = 0`).
- **LaTeX hygiene repairs**: Fixed `\operatorname{Spec}_1` in `D1`~(d) and added `\allowbreak` hints on lines 777, 787, 814, 965 to ease line breaking.

## FINAL BUILD

Command: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S5_c.tex" --name P7_S5_c_g`
Result: `OK  P7_S5_c_g  pages=27` — `0` undefined control sequences, `0` multiply defined labels, `8` overfull boxes > 10pt (max 40pt; 4 pre-existing, 4 minor line-break overflows in `D1`/`L16`/`R1`), `89` expected external undefined references (all present in `label_index.tsv`).
