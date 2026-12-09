# Review of P3_S1_c (units P3.S1.R19a, P3.S1.R19b, P3.S1.R19c)

Referee of chunk P3_S1_c (chunk 3 of 3 of P3.S1 "Hermitian lattices over number fields").
Files reviewed: `paper/tex/sections/P3_S1_c.tex` and `P3_S1_c.evidence.md` (the writer's versions are kept in
`paper/tex/build/scratch_P3_S1_c_referee/P3_S1_c.writer.tex` and `P3_S1_c.writer.evidence.md`).

Lean read for this review (with `rhq.py src/file`):
- `GlobalTheory.UnitPerp.hasComplement_of_basis` (HasComplementOfBasis.lean 67-150): statement and the whole proof, plus the section variables (line 43: `[Field E] [NumberField E] [StarRing E]`).
- `...UnitVectorOrthogonal.HasComplement`, `.OfKind`, `.perp`, `.perpLat`, `.IsSelfDualLat`; `Formalism.BasicNotions.HSpace`, `HSpace.SigOK`, `HSpace.gram`, `HSpace.IsIsomEmb`; `Formalism.UG.HasSignature`, `Formalism.UG.Jpq`, `Formalism.UG.cT`; `Formalism.HermitianLatticesTheory.IsUnimodular`, `.dual`; `Formalism.E.hdual`; `Formalism.BasicNotions.Examples₂.stdSpace`, `diagForm`, `diagForm_isSymm`, `diagForm_nondeg`, `stdLat`, `stdLat_unimod`, `sgn`, `star_isIntegral`, `star_integral`: all read in full.
- `GlobalTheory.SplitVacAlg.frameLat`, `frameLat_unimod` (MemFrameLatticeIffIntegralCoords.lean 27-47) and `Formalism.BasicNotions.Host.cmStar`: read in full.
- `Formalism.HermitianLatticesTheory.genusCovol_dualBasis` (GenusCovol.lean 309-443), `genusCovolBound_covol_le` (GenusCovolBound.lean 25-152), `genusCovol_tdual` (GenusCovol.lean 220-237), `genusCovolBound_mem_zmap`, section variables (lines 211, 306): read in full.
- `Formalism.E.HermDual`, `Formalism.E.CovolGram`: statements read (they are the cited unit P3.S1.R19 (b), (c); compared with the text of P3.S1.R19 in P3_S1_b.tex).

Overall: all three statements are exactly the Lean statements (R19a in named rather than existential form, R19b
in a harmless generalisation recorded in the text), and all three proofs are correct and follow the Lean proofs.
No blocker, no major. Six minor findings (notation and consistency with the rest of P3.S1), all repaired.

## P3.S1.R19a — verdict: minor

STATEMENT. Lean: `hasComplement_of_basis (W : HSpace E) (b : Basis (Fin (n+1)) E W.V) (neg : Fin (n+1) → Bool)
(hb : ∀ i j, W.hT (b i) (b j) = if i = j then sgn (neg i) else 0) (k : Fin (n+1))
(hk : OfKind (stdSpace … n (fun i => neg (k.succAbove i)) p q) n p q) : HasComplement W (b k) n p q`.
Checked against the text: involution = `StarRing` on a field (ring automorphism of order ≤ 2, possibly trivial);
`hdual` = $L^\#$ with $h(w',w)\in\cO$ for $w'\in L$ (correct order of variables); `perp W x = ker (W.hT x)` =
$\{w':h(x,w')=0\}$; `IsLattice` = finitely generated and spanning; `HSpace` fields (finite dimension = rank, `IsSymm`
for a star-sesquilinear form = $\overline{h(w,w')}=h(w',w)$, `Nondegenerate` = separating on both sides, frame,
`sig`, self-dual `L0`); `HasSignature` = $\exists$ bijection onto `Fin p ⊕ Fin q` and $P\in\GL$ with
$\bar P^{\mathsf T}H_\beta P=\operatorname{diag}(1,-1)$ (`cT σ M = (M.map σ)ᵀ`); `OfKind` = rank, `SigOK`, constant
`sig`; `stdSpace` = $(E^N,\sum\bar z_i\,\mathrm{sgn}_i\,z'_i,\text{std basis},(p,q),\cO^N)$; `succAbove k` = the
increasing bijection $\theta$. `HasComplement` = $\exists L$ self-dual lattice, $x\in L$, $L=\cO x+(L\cap x^\perp)$,
$\exists W',\iota$ with `OfKind W' n p q`, isometry, range $=x^\perp$, $\iota(L_0')=L\cap x^\perp$. The text names
$L=\bigoplus\cO v_i$, $W'=\operatorname{St}$ and $\iota$ (exactly the witnesses of the Lean proof) and adds
injectivity of $\iota$; this is a correct strengthening. Edge case $N=0$ is covered. No Lean identifier printed.

PROOF. Follows the Lean proof step by step (`key` = (coord), `hperp`, `hL`, `hermDual` with $G=\operatorname{diag}(\pm1)$,
generator argument for the decomposition, `hι`, `hιk`, `hιs`, `hsur`, isometry, range, image of `stdLat`). The
paragraph on the standard datum follows `diagForm_isSymm`, `diagForm_nondeg`, `stdLat_unimod`. Computations redone:
$h(v_i,w)=\kappa_iv_i^*(w)$; $h(\iota z,\iota z')=\sum\bar z_i\kappa_{\theta(i)}z'_i$. All correct. Uses only
P3.S1.R19 (b)(ii) (in deps) and Neukirch I (2.10).

Findings:
1. (minor, notation) The letter $N$ is used for the rank in the general definitions ("$V$ of dimension $N$ (the rank of
   $W$)", "$N\times N$ matrix", "of kind $(N,\dots)$") and, in the statement, for $\dim V-1$ (basis $v_0,\dots,v_N$),
   so the datum $W$ of the statement has dimension $N+1$ while the definition reads "dimension $N$".
   Fix: write the generic rank as $\mathsf n$ (the C.1 letter for the rank of a general unitary group) in the
   definitions and keep $N$ in the statement.
2. (minor, notation; also R19b, R19c) The general number field with involution is written $E$, the C.2 letter of the
   host CM field (C.1 (1): one letter one meaning; $E/F$ for a general CM extension is allowed only in the foundation
   chapters of Parts IV, V, IX, X). The rest of P3.S1 (R01, R18, R19) writes $\mathbb K$ and $\cO_{\mathbb K}$; and the
   proof cites P3.S1.R19 (b) "with $K=E$" although R19 names its field $\mathbb K$.
   Fix: $\mathbb K$, $\cO_{\mathbb K}$, $\operatorname{Tr}_{\mathbb K/\Q}$ throughout the chunk; "with $S=\cO_{\mathbb K}$ and
   the field $\mathbb K$".
3. (minor, W6) Signature pairs are typed as $(s^+,s^-)$ although macros.tex defines `\sig` for the signature pair.
   Fix: `\sig{s^+}{s^-}` for the pairs (the triple "of kind $(\mathsf n,s^+,s^-)$" stays as is).

Completeness: label `res:P3.S1.R19a`, `\Origin{F}`, `\Lean` line with the four roots: present. Ledger: none (correct;
nothing is missing). Density: adequate (elementary verifications, no textbook re-derivation).

## P3.S1.R19b — verdict: minor

STATEMENT. Lean: `frameLat_unimod (V : HSp D) (hV : V.gram = 1) : IsUnimodular V.hT (frameLat V)`, with `HSp D` a
hermitian space datum over the host field with `cmStar` (complex conjugation of the CM field) and `frameLat V` the
$\cO$-span of the frame. The text states the generalisation (any number field with involution, any sesquilinear $h$,
any basis with Gram matrix $1$) and records the Lean form in a sentence after the proof. The Lean proof uses only
these hypotheses (`hermDual` with `GS = 1`, `det 1` a unit), so the generalisation is proved by the same proof. Correct.

PROOF. Identical to the Lean proof. Correct.

Findings: finding 2 above (field letter $E$; "with $K=E$" in the citation of R19 (b)). Fixed with the rest.

Completeness: label, origin mark, `\Lean` line with both roots: present. Ledger: none (correct).

## P3.S1.R19c — verdict: minor

STATEMENT. Lean (a): `genusCovol_dualBasis h N (ι : V →+ EuclideanSpace ℝ (Fin N)) (hι : ⟪ι x, ι y⟫ = Tr_{K/ℚ}(h x y))
M [DiscreteTopology (zmap ι M)] [IsZLattice ℝ (zmap ι M)] : ∃ bv basis, zmap ι (tdual h M) = span ℤ (range bv) ∧
covol (zmap ι M) * covol (span ℤ (range bv)) = 1`. Lean (b): `genusCovolBound_covol_le … (D : ℕ) (hD0 : 0 < D)
(hD : ∀ y y' ∈ M^†, ∃ z : ℤ, D * Tr (h y y') = z) : covol (zmap ι M) ≤ √(D^N)`. `genusCovol_tdual` carrier
$\{y:\forall x\in M,\ \operatorname{Tr}h(x,y)\in\Z\}$. The text states exactly this (no finite dimension of $V$, no
hermitian or non-degeneracy hypothesis, no injectivity of $\iota$, as in Lean). The submodule property of $M^\dagger$
is proved as in `genusCovol_tdual` (`genusBasic_hsmul_left/right`, stability of $\cO$ under the involution).

PROOF. (a) follows the Lean proof (`hgram`, `hcov`, `hdetpos`, `hGsymm`, `y = Σ Gi i j • m j`, `hdelta`, `hint`, `hyy`,
`hRdelta`, `hli`, the two inclusions, `hgv`). (b) follows `genusCovolBound_covol_le` (integral matrix $DG^{-1}$, its
determinant $D^N/\det G$ is a positive integer). The written proof builds the dual vectors once and computes all
pairings through the hypothesis on $\iota$ (so it does not need $\iota$ to commute with rational scalars, which the
Lean proof of (b) uses via `map_ratCast_smul`); equivalent. Redone: $\operatorname{Tr}h(w_\gamma,y_\alpha)=\delta$,
$\langle e^\vee_\alpha,e^\vee_\beta\rangle=(G^{-1})_{\beta\alpha}$, $\det(DG^{-1})=D^N/\det G$. All correct; the
$N=0$ case and the budget line (W10) are present.

Findings:
4. (minor, C.1 (7) one definition per object) The statement says "Covolumes are taken with respect to Lebesgue measure
   on $\R^N$, as in P3.S1.R19 (c)", but the paper's $\covol$ is defined in P3.S1.R01 (i) as the square root of the Gram
   determinant of a $\Z$-basis, and P3.S1.R19 (c) speaks of "the volume of a fundamental domain", not of $\covol$.
   Fix: "Covolumes are those of P3.S1.R01 (i); by P3.S1.R19 (c) they are the Lebesgue volumes of fundamental domains";
   in the proof $\covol(\Lambda)=\sqrt{\det G}$ is then by definition.
5. (minor, internal consistency / W3) The structure of discrete subgroups is cited from Neukirch I (4.2), although the
   paper states it as fact (G1) after P3.S1.R01 (with a reference). Fix: cite (G1) after P3.S1.R01. This adds the
   dependency P3.S1.R19c -> P3.S1.R01 (earlier in file order; reported for the order check).
6. (minor, W6) The auxiliary real matrix of the proof is called $A$, the C.2 letter of the group
   $\operatorname{Gal}(E/\Q)=\{\pm1\}^2\times A$. Fix: write $e^\vee_\beta=\sum_\gamma(G^{-1})_{\gamma\beta}e_\gamma$ directly
   (checked by pairing with the basis $(e_\alpha)$), without naming the matrix.
   (Finding 2, the field letter, applies here too; the writer had renamed the Lean $K$ to $E$.)

Completeness: label, origin mark, `\Lean` line with the three roots: present. Ledger: none (correct).
Density: adequate. (The dual-basis step overlaps P3.S1.R10i, but it is needed in this form to identify
$\iota(M^\dagger)$ with the dual and to get the Gram matrix used in (b); not flagged.)

## Completeness of the chunk

All 3 units present, in file order (R19a, R19b, R19c), labelled `res:<id>`, with `\Origin{F}` (matching the
blueprint tags) and `\Lean` lines listing all `lean_roots`. No ledger remark is needed or present. No Lean identifier
in a printed statement. No forbidden phrase (W3). British spelling; no em dashes.

## Build

`build_section.py … --name P3_S1_c_ref` on the writer's draft: OK, 4 pages, 0 undefined control sequences,
0 overfull boxes, 7 undefined references (all to `res:P3.S1.R19`, chunk P3_S1_b).
After repair, `--name P3_S1_c`: OK, 4 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes,
8 undefined references (5 to `res:P3.S1.R19` in P3_S1_b, 3 to `res:P3.S1.R01` in P3_S1_a), as expected.

## Repairs made (in `P3_S1_c.tex`)

1. Generic rank in the definitions of R19a written $\mathsf n$; $N$ kept for the statement.
2. $E\to\mathbb K$, $\cO_E\to\cO_{\mathbb K}$, $\operatorname{Tr}_{E/\Q}\to\operatorname{Tr}_{\mathbb K/\Q}$ in all three
   units; the citations of R19 (b) say "the field $\mathbb K$"; the sentence after R19b now says "the host field $E$".
3. `\sig{s^+}{s^-}` for signature pairs in R19a.
4. Covolume convention of R19c re-worded (R01 (i), identification by R19 (c)); equation `eq:P3S1R19c-covM` now "by definition".
5. (G1) after R01 cited instead of Neukirch I (4.2) in R19c.
6. Matrix $A$ removed from the proof of R19c.
Each changed statement and proof was re-checked against the Lean declarations listed above; nothing else changed.
Nothing could not be repaired.
