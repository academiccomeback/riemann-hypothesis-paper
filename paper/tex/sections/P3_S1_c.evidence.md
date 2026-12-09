# Evidence for P3_S1_c (units P3.S1.R19a, P3.S1.R19b, P3.S1.R19c)

Written by the writer of chunk P3_S1_c. Lean source read with `rhq.py sig/src/file`. All three units are Ready B (R19a, R19c) or A (R19b); no statement pass was formally required, but every predicate in the printed statements was unfolded (see STATEMENT PASS notes per unit). No Lean identifier remains in the printed statements.

## P3.S1.R19a: Unit vectors of a diagonal hermitian space have self-dual complements

Lean declarations read:
- `GlobalTheory.UnitPerp.hasComplement_of_basis` (HasComplementOfBasis.lean 67-150): statement and full proof (83 lines) PROOF-READ. The printed proof follows it step by step: `key` (h(b_i,v) = sgn_i * coordinate_i) = equation (coord); `hperp` (perp = {coordinate_k = 0}); `hL` (membership in L iff integral coordinates); self-duality via `Formalism.E.hermDual` (= P3.S1.R19 (b)(ii)) with G = diag(sgn), det a unit; decomposition `L = span{b_k} + perpLat` by generators; ι = linear combination along `k.succAbove`; isometry, range, and image of `stdLat` exactly as printed.
- `GlobalTheory.IndefiniteRowSideFullHecke.UnitVectorOrthogonal.HasComplement`, `.OfKind`, `.perp`, `.perpLat`, `.IsSelfDualLat` (UnitVectorOrthogonal.lean 15-31): PROOF-READ (definitions).
- `Formalism.BasicNotions.HSpace` (DataSpaces.lean 26-47), `HSpace.SigOK`, `HSpace.IsIsomEmb`, `HSpace.gram`: read in full (definitions).
- `Formalism.UG.HasSignature`, `Formalism.UG.Jpq`: read in full (definitions).
- `Formalism.HermitianLatticesTheory.IsUnimodular`, `.dual`, `Formalism.E.hdual`: read in full (definitions).
- `Formalism.BasicNotions.Examples₂.stdSpace`, `diagForm`, `diagForm_isSymm`, `diagForm_nondeg`, `stdLat`, `stdLat_isLattice`, `stdLat_unimod`, `sgn`, `star_isIntegral`, `star_integral` (Spaces.lean 18-141): PROOF-READ. The paragraph "The standard datum" of the printed proof follows `diagForm_isSymm`, `diagForm_nondeg`, `stdLat_isLattice`, `stdLat_unimod`.
- `Formalism.E.HermDual` (statement of P3.S1.R19 (b)): STATEMENT-READ; used as stated in that unit.

STATEMENT PASS (done although Ready B): `HasComplement W x M' P' Q'` unfolded to: a lattice L (fg, E-span = V) with dual(L) = L, x in L, L = O_E x + (L ∩ x^perp), and W', ι with `OfKind W' M' P' Q'`, `IsIsomEmb` (h(ιz,ιz') = h'(z,z')), range ι = x^perp, ι(L0') = L ∩ x^perp. `OfKind` = rank = M, `SigOK` (for every τ, gram.map τ has signature sig τ in the sense of `HasSignature`: a re-indexing bijection onto Fin p ⊕ Fin q and P in GL with P^* J P = diag(1,-1)), sig τ = (P,Q) for all τ. `sgn b` = -1 if b else 1. `diagForm`(x,y) = Σ star(x_i) sgn_i y_i. Lattice = Mathlib `Submodule.IsLattice` (finitely generated, spans).

Disagreements / changes relative to the sketch:
- Letters renamed to respect C.1/W6: basis b -> v, signs ε -> κ, rank n -> N, index k -> i_0, signature (p,q) -> (s^+,s^-), involution variable a -> c, the signature function "sig" -> sg (the macro `\sig` is the pair notation). The skip map `Fin.succAbove k` is named θ (the increasing bijection onto {0..N}∖{i_0}).
- The printed statement additionally says ι is injective (immediate from the coordinates; Lean's `IsIsomEmb` does not include injectivity) and that W' is a hermitian space datum (in Lean this is the existence of the structure instance `stdSpace`, proved by the lemmas listed above; included in the proof).
- In Lean the lattice L and the datum W' are existential; the printed statement names them (L = O_E-span of the basis, W' = St(N,κ';s^+,s^-)), as the proof does.
- The note's MISPLACED remark stands: the notion of hermitian space datum belongs to P4.S4.R00a; it is restated inside the statement so that the unit is self-contained. Only consumer (index): `GlobalTheory.UnitPerp.over_of_bases`. Editors may move the unit.
- Evidence upgraded from SR (blueprint) to PR.

Results used not in deps: Neukirch, Algebraic Number Theory, Ch. I (2.10) (O_E free of rank [E:Q]); the fact that a field automorphism preserves algebraic integers (one line in the text).

Ledger: none.

## P3.S1.R19b: The lattice spanned by an orthonormal frame is unimodular

Lean declarations read:
- `GlobalTheory.SplitVacAlg.frameLat_unimod` (MemFrameLatticeIffIntegralCoords.lean 35-47): statement and proof PROOF-READ: `hermDual` (P3.S1.R19 (b)(ii)) with GS = 1, det 1 a unit.
- `GlobalTheory.SplitVacAlg.frameLat` (line 27): PROOF-READ (definition, O_E-span of the frame).
- `HSp D := HSpace D.host.E` (DataTheta.lean 489, abbrev not in the index) and `Formalism.BasicNotions.Host.cmStar` (complex conjugation of the CM host field): read.

Disagreements: the Lean statement is for `V : HSp D` (hermitian space datum over the host field of a point, complex conjugation) with `V.gram = 1`. The printed lemma is the general statement of the sketch (any number field with involution, any sesquilinear h, a basis with Gram matrix 1); the Lean statement is a special case, and the Lean proof uses only these hypotheses. A sentence after the proof records the Lean form. Consumer: `GlobalTheory.SplitVacAlg.stdLatSp`.

Results used not in deps: as for R19a (integrality of conjugates, O_E free of finite rank), cited from the proof of R19a.

Ledger: none.

## P3.S1.R19c: Trace-dual lattice: basis, covolume, and a covolume bound from an exponent

Lean declarations read:
- `Formalism.HermitianLatticesTheory.genusCovol_dualBasis` (GenusCovol.lean 309-444): statement and full proof (135 lines) PROOF-READ.
- `Formalism.HermitianLatticesTheory.genusCovolBound_covol_le` (GenusCovolBound.lean 25-153): statement and full proof (128 lines) PROOF-READ.
- `Formalism.HermitianLatticesTheory.genusCovol_tdual` (GenusCovol.lean 220-237): PROOF-READ (definition and its submodule proof, which uses `locBasic_sigma`, `genusBasic_hsmul_left`, `genusBasic_hsmul_right`: h(r x, y) = σ(r) h(x,y) with σ(r) = star r, read).
- `Formalism.HermitianLatticesTheory.zmap` (DefsCS.lean 10-13: the additive image ι(M) as a Z-submodule), `genusCovolBound_mem_zmap`: read.
- `Formalism.E.CovolGram` (statement of P3.S1.R19 (c)): STATEMENT-READ; used as stated.

Route: the Lean proofs of (a) and (b) each build the dual basis separately ((a): rows of G^{-1}, symmetry of Tr h derived from symmetry of the real inner product; (b): columns of G^{-1}, and ι(y_j) = Σ Hq_kj b_k via `map_ratCast_smul`). The printed proof builds the dual vectors once and derives both parts from them; it computes the pairings ⟨e_γ, ι y_α⟩ and ⟨ι y_α, ι y_β⟩ directly from the hypothesis on ι, so it does not need ι to commute with rational scalars. Positivity of det G is taken from positive-definiteness of a Gram matrix of a basis (as in the Lean proof of (b); the Lean proof of (a) derives it from covol > 0 and covol = sqrt det G). Equivalent routes; all steps of the Lean proofs are covered.

Disagreements with the sketch: none in substance. The Lean hypotheses "DiscreteTopology (zmap ι M)" and "IsZLattice ℝ (zmap ι M)" are printed as "ι(M) is a discrete subgroup spanning R^N". Lean's covolume is `ZLattice.covolume` for the Lebesgue measure on EuclideanSpace ℝ (Fin N), printed as "covolumes with respect to Lebesgue measure, as in P3.S1.R19 (c)". The basis of (a) is indexed by the index set of a Z-basis of ι(M) in Lean, of cardinality N; printed as indexed by 1..N. The sketch's expected proof of (b) ("D ι(M†) ⊆ ι(M†)* = ι(M)") is not the Lean route; the Lean route (integral matrix D G^{-1}, determinant ≥ 1) is printed. No hermitian or non-degeneracy hypothesis on h, no injectivity of ι and no finite dimensionality of V are needed (as in Lean). Letters: field K renamed E (K is the imaginary quadratic field in C.2), preimages m_i renamed w_α (m fixed in C.1), indices α, β, γ.

Results used not in deps: Neukirch, Algebraic Number Theory, Ch. I (4.2) (a discrete subgroup of R^N is generated by linearly independent vectors); positive-definiteness of the Gram matrix of a basis (standard linear algebra).

Budget line: added after the inequality of (b) (exact, no error term), per W10.

Ledger: none.

## Build

`build_section.py` on P3_S1_c.tex: OK, pages = 4 (harness count, standalone amsart), 0 undefined control sequences, 0 overfull boxes > 10pt; 7 undefined references, all to `res:P3.S1.R19` (another chunk), as expected.

## REVIEW RESPONSES

Referee review: `paper/tex/reviews/P3_S1_c.review.md` (all findings minor; statements and proofs of R19a, R19b, R19c confirmed against the Lean, PROOF-READ by the referee). Writer's draft kept in `paper/tex/build/scratch_P3_S1_c_referee/`.
- F1 (R19a, generic rank letter N clashing with dim V = N+1): fixed; the definitions of hermitian space datum, signature, kind and standard datum now use the rank letter $\mathsf n$ (C.1 letter for a rank of a general unitary group); the statement keeps N.
- F2 (R19a/b/c, field letter E = C.2 host CM field; R19 (b) cited "with K=E" while R19 names its field \mathbb K): fixed; \mathbb K, \cO_{\mathbb K}, Tr_{\mathbb K/Q} throughout, consistent with R01, R18, R19; citations say "the field \mathbb K"; the sentence after R19b names "the host field E" (now correctly the C.2 object). This supersedes the letter note "field K renamed E" of R19c above.
- F3 (R19a, signature pairs not typed with the macro \sig): fixed; \sig{s^+}{s^-} used for every signature pair.
- F4 (R19c, covolume defined "w.r.t. Lebesgue measure as in R19 (c)" against the one definition of \covol in R01 (i)): fixed; statement now says covolumes are those of R01 (i), identified with Lebesgue volumes of fundamental domains (the quantity of the formalization, ZLattice.covolume) by R19 (c); eq. (covM) is by definition.
- F5 (R19c, Neukirch I (4.2) instead of the paper's fact (G1) after R01): fixed; (G1) after P3.S1.R01 cited. NEW DEPENDENCY to report for the order check: P3.S1.R19c -> P3.S1.R01 (earlier in file order).
- F6 (R19c, auxiliary matrix named A, a C.2 letter): fixed; the identity e^vee_beta = sum_gamma (G^{-1})_{gamma beta} e_gamma is now checked directly by pairing with the basis, no matrix named.
- Build after repair (`build_section.py --name P3_S1_c`): OK, 4 pages, 0 undefined control sequences, 0 overfull boxes, 8 undefined references (5 to res:P3.S1.R19 in P3_S1_b, 3 to res:P3.S1.R01 in P3_S1_a), as expected.


## REVIEW 2 (PASS 3)

Stage B proof-level second read of `P3_S1_c.tex` (units `res:P3.S1.R19a`, `res:P3.S1.R19b`, `res:P3.S1.R19c`). Report written to `paper/tex/reviews/P3_S1_c.review2.md`.

Lean declarations read in this pass (via `rhq.py sig`/`src`/`file` and `rhx.py deps`):
- `GlobalTheory.UnitPerp.hasComplement_of_basis` (HasComplementOfBasis.lean:67-150, `dom=1`): **PROOF-READ** (plus file context lines 1-70, including section variables `[Field E] [NumberField E] [StarRing E]` at line 43).
- `GlobalTheory.IndefiniteRowSideFullHecke.UnitVectorOrthogonal.HasComplement` (UnitVectorOrthogonal.lean:26-32, `dom=2`), `.OfKind` (15-17, `dom=1`), `.perp` (18-19), `.perpLat` (20-22), `.IsSelfDualLat` (23-25): **PROOF-READ** (definitions).
- `Formalism.BasicNotions.HSpace` (DataSpaces.lean:26-47, `dom=1`), `.SigOK` (59-61), `.IsIsomEmb` (70-72), `.gram` (54-56): **PROOF-READ** (structure and definitions).
- `Formalism.UG.HasSignature` (SatakeDualWeyl/Statement.lean:483-487), `.Jpq` (104-105), `.cT` (13-14): **PROOF-READ** (definitions).
- `Formalism.BasicNotions.Examples₂.stdSpace` (Spaces.lean:128-141, `dom=1`), `sgn` (18), `star_sgn` (20-21), `sgn_mul_self` (23-24), `sgn_ne_zero` (26-27), `map_sgn` (29-30), `diagForm` (32-42), `diagForm_apply` (44-45), `diagForm_single` (47-54), `diagForm_isSymm` (56-61), `diagForm_nondeg` (63-80), `stdLat` (88-89), `stdLat_isLattice` (91-95), `star_isIntegral` (97-98), `star_integral` (100-102), `stdLat_unimod` (104-120): **PROOF-READ**.
- `Formalism.HermitianLatticesTheory.IsUnimodular` (StatementLat.lean:37-39), `.dual` (31-33), `Formalism.E.hdual` (StatementHerm.lean:9-13): **PROOF-READ** (definitions).
- `Formalism.E.HermDual` (StatementHerm.lean:14-29): **STATEMENT-READ** (cited unit `res:P3.S1.R19`~(b)).
- `GlobalTheory.SplitVacAlg.frameLat_unimod` (MemFrameLatticeIffIntegralCoords.lean:35-47, `dom=1`), `frameLat` (27-28, `dom=1`), `frameLat_isLattice` (29-33), `stdLatSp` (48-49): **PROOF-READ**.
- `Formalism.BasicNotions.TH.HSp` (DataTheta.lean:489), `Formalism.BasicNotions.Host.cmStar` (DataHost.lean:117-118): **PROOF-READ** (definitions).
- `Formalism.HermitianLatticesTheory.genusCovol_dualBasis` (GenusCovol.lean:309-444, `dom=1`): **PROOF-READ**.
- `Formalism.HermitianLatticesTheory.genusCovolBound_covol_le` (GenusCovolBound.lean:25-153, `dom=1`): **PROOF-READ**.
- `Formalism.HermitianLatticesTheory.genusCovol_tdual` (GenusCovol.lean:220-237, `dom=1`), `star_algebraMap_ringOfIntegers_mem_range` (214-215), `genusCovol_hinj` (217-218), `zmap` (DefsCS.lean:10-13), `genusCovolBound_mem_zmap` (GenusCovolBound.lean:20-23), `locBasic_sigma` (LocBasic.lean:119-130), `genusBasic_hsmul_left` (GenusBasic.lean:45-51), `genusBasic_hsmul_right` (GenusBasic.lean:41-44): **PROOF-READ**.
- `Formalism.E.CovolGram` (StatementLat.lean:75-79): **STATEMENT-READ** (cited unit `res:P3.S1.R19`~(c)).

Findings and repairs applied to `P3_S1_c.tex` (0 blockers, 0 majors, 4 minors; 0 statement changes; 0 `\LeanRef` pointers in chunk, all 9 `\Lean` roots verified; 0 Ledger remarks needed):
1. (`res:P3.S1.R19a`, minor, W3 style): Replaced `Clearly $v_{i_0}\in L$` with `By definition, $v_{i_0}\in L$` in Part (1) of the proof.
2. (`res:P3.S1.R19c`, minor, C.1/W6 notation): Removed the auxiliary vector name $u_\beta$ (reusing the C.1 reserved letter $u$, introduced during Review 1's fix of Finding 6); the identity $e^{\vee}_\beta=\sum_\gamma(G^{-1})_{\gamma\beta}e_\gamma$ is now verified directly by pairing with every basis vector $e_\alpha$.
3. (`res:P3.S1.R19c`, minor, explicitness): Explicitly noted in Part (a) that $\bigoplus_\alpha\Z e^{\vee}_\alpha$ is discrete by (G1) after `res:P3.S1.R01` (as $(e^{\vee}_\alpha)$ is a basis of $\R^N$), so `res:P3.S1.R01`~(i) directly yields $\covol(\bigoplus_\alpha\Z e^{\vee}_\alpha)=(\det G)^{-1/2}$.
4. (`res:P3.S1.R19c`, minor, section consistency): Removed the orphaned trailing `Budget line:` sentence from Part (b), which contradicted the opening statement of Section 1 (`P3_S1_a.tex` line 6: "No inequality of this section carries an error term, so no budget lines occur").

Build check (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P3_S1_c.tex" --name P3_S1_c_rev2`): OK, `pages=5`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes > 10pt (`max 0pt`), `10` undefined references (5 to `res:P3.S1.R01` in `P3_S1_a`, 5 to `res:P3.S1.R19` in `P3_S1_b`), all verified in `label_index.tsv`.
