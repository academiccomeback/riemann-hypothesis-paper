# Closure report: P9_S7_d (units P9.S7.R14--R16)

Ledger remarks: 2 before, 1 after. Build `P9_S7_d_close`: 24 pages (was 21), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 49 undefined references, all to labels of other files present in the label index. All 155 Lean names used in `\Lean`/`\LeanRef` exist in the declaration index. `res:P9.S7.R16.L1` keeps its label (Appendix D cites it) but is no longer a Ledger: it is now the remark "Local inputs of Step 1 of the proof of P9.S7.R16".

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S7.R15.L6 | good-reduction local model (`T.good_reduction_dvr_model_exists`) | (2) | New paragraph "Integral models" in the proof of R15(ii): the model is described in ordinary terms (normal flat projective, semi-abelian extension, split torus fibres, Mumford uniformisation at complete normal local points); cited as integral toroidal compactification at good primes (Faltings--Chai Ch. III--IV; Lan Ch. 6); the formalization proves it from semistable reduction (res:A.9.7(e)) via `partI_of_semistableReduction` (about 1300 decls). Appendix A request 1. |
| res:P9.S7.R15.L6 | flat line function: existence, uniqueness (`T.flat_zero_from_resolution_and_gaga`) | (5) | Chain of six steps written in the proof (paragraph "The flat line function"); step (1) cited as classical (Appendix A request 2); steps (2)--(5) kept in the narrowed Ledger with entry points and sizes. |
| res:P9.S7.R15.L6 | archimedean constancy (`T.flat_first_from_resolution_and_gaga`) | (5) | Step (6) written ($\varphi=\kappa\Phi$, $\Phi$ has Hodge norm 1, conjugation); its inputs (`flat_eq_const_mul_unitAn`, `Cmp.ext_frames`, `inf_norm_conjugate_invariant`) kept in the Ledger. |
| res:P9.S7.R15.L6 | finite-place constancy (`T.finite_constant_all_holds`) | (5) | Paragraph "Finite places" with steps (i)--(v) on the page; (ii), (iv), (v) kept in the Ledger (about 10, 15, 380 decls). |
| res:P9.S7.R15.L6 | reading sections (`T.flat_on_model_exists_rul_sections`) | (5) | Construction of $s_0$ described; its regularity core `T.flat_line_idempotent_sections` (about 70 decls) kept in the Ledger. |
| res:P9.S7.R15.L6 | `T.finite_norm_local_bound` | (3) | One sentence (embeddings inducing one place differ by an isometry of $\C_{\ell_0}$) and pointer. |
| res:P9.S7.R15.L6 | `T.local_valuation_log_norms_existence` | (3) | One sentence (local degrees sum to $-\log Nw$; degree formula) and pointer. |
| res:P9.S7.R15.L6 | `T.line_fn_reads_local_height_sum` | (3) | One sentence (evaluate the reading identity at a DVR point on an integral frame) and pointer. |
| res:P9.S7.R15.L6 | `T.unf_section_norm_bound_at_height` | (3) | One sentence (unfolding of the archimedean norm condition) and pointer. |
| res:P9.S7.R15.L6 | note on `flatDeg_of_scholzeWeinstein_of_prints` | none | Informational, not a gap; removed from the printed remark, kept in the evidence file. |
| res:P9.S7.R16.L1 | integral points (`RF.pointEx`) | (2) | Item (a) of the remark: number-field point of the dense interior, extension of the embedding, valuative criterion of properness (Hartshorne, Ch. II, Thm 4.7). Appendix A request 3. |
| res:P9.S7.R16.L1 | frame values (`RF.valuePhi`) | (3) | Item (b): unfolding of the wedge representation and frame-change law; pointer. |
| res:P9.S7.R16.L1 | integral frames (`RF.intFrames`) | (3) | Item (b): base change of Lie modules along cartesian squares; pointer. |
| res:P9.S7.R16.L1 | fibrewise sandwich (`RF.fibSandwich`) | (1) | Item (c): the Hodge--Tate sandwich is res:P9.S6.R11.L5 (now also cited in Step 1); the good-prime case is written (integral eigen-projector built from trace-dual elements, multiplication by disc E on eigenspaces). |
| res:P9.S7.R16.L1 | smooth metric (`RF.Smooth.exists_unit_metric`) | (4) | Item (d): explicit metric $A^2=(\sum_t\nu(g_t)\nu(h_t))/(\sum_t\nu(h_t)^2)\cdot\prod_k\beta_k^{a_k}$ and the reason $|g_t|=A|h_t|$ on the variety. |
| res:P9.S7.R16.L1 | place weights (`T.exists_place_weight_conj_invariant`) | (3) | Item (d): separation of fibres over distinct embeddings, locally constant smooth weight, conjugation average; pointer. |
| res:P9.S7.R16.L1 | height of the flat section (`T.birational_lattice_height_formula`) | (4) | Item (e): choice of $(M,\alpha)$ by finiteness of the class group, unit section $(c_0e_0)^M/\alpha$, archimedean scale, product formula; height formula displayed. |

## CHANGED OR ADDED RESULTS

None. No printed statement of a numbered result was changed and no numbered result was added. (The remark `res:P9.S7.R16.L1` was retitled and rewritten; it has no statement in the sense of a theorem.)

## STILL OPEN

- res:P9.S7.R15.L6 (1) archimedean comparison for flat line functions: analytic unit function (`GlobalTheory.CompanionTheory.Ar.Flat.anUnit`, about 60 decls), eigen-lattices as vector bundles (`...Flat.isVBOn_eig_genFib`, about 10), algebraisation of $\Phi$ along algebraic eigenframes using resolution and GAGA (`...Flat.exists_gen_of_unitAn`, about 240), flat line function from wedge generators and uniqueness (`T.wedge_eigen_line_generator`, `T.frame_functions_flat_agree`, about 50 and 35), $\varphi=\kappa\Phi$ and conjugation invariance (`...Flat.flat_eq_const_mul_unitAn`, `...Flat.Cmp.ext_frames`, `T.inf_norm_conjugate_invariant`, about 35, 30, 65).
- res:P9.S7.R15.L6 (2) finite-place constancy: integral lattice $\mathcal H$ with numerically trivial eigen-determinants (`T.eigen_line_p_adic_bound`, about 10 above shared material), constancy of the order of the wedge ratio (`T.hodge_lattice_valuation_agree`, about 15), passage to the $\ell_0$-adic norm condition (`T.eigen_line_p_adic_frame`, about 380).
- res:P9.S7.R15.L6 (3) regularity of the reading section (`T.flat_line_idempotent_sections`, about 70).

## APPENDIX A REQUESTS

1. **Integral toroidal compactifications of unitary PEL moduli at primes of good reduction.** Let $E$ be a CM field, $D$ a unitary PEL datum of signature $(p,q)$ with $p+q\ge1$, $l$ a level with moduli scheme $X_o$, coefficient field $F$, $\ell$ a prime at which $l$ is good, and $\kappa\colon F\hookrightarrow\C_\ell$. Then there are a discrete valuation ring $O\subset F$ with fraction field $F$ and $O=\{x:|\kappa(x)|_\ell\le1\}$, and a normal, flat, projective $O$-scheme $Y$ containing $(X_o)_F$ as a dense open subscheme of its generic fibre, with a semi-abelian scheme over $Y$ extending the universal abelian scheme and abelian exactly over $(X_o)_F$, such that (i) at every point of $Y$ the fibre becomes an extension of an abelian variety by a split torus after a finite separable extension of the residue field, and (ii) every point of $Y$ with values in a complete Noetherian normal local domain of characteristic $0$, generically in $(X_o)_F$ and with split torus part at the closed point, is uniformised by Mumford's construction (a PEL uniformisation datum with the torsion-isomorphism property). Reference: G. Faltings and C.-L. Chai, *Degeneration of Abelian Varieties*, Ch. III--IV; K.-W. Lan, *Arithmetic Compactifications of PEL-Type Shimura Varieties*, Ch. 6. (The formalization proves it from semistable reduction, res:A.9.7(e), as `GlobalTheory.partI_of_semistableReduction`.)
2. **Complex uniformisation of PEL moduli.** For a unitary PEL datum of signature $(p,q)$, a level $l$ and an embedding $\sigma$ of the reflex field with $\sigma(\mathrm{rt})=\mathrm{rt}_0$, and a type $\mathrm{ty}$ satisfying the $(p,q)$-signature type condition, $X_o(\C)_\sigma$ is the disjoint union of finitely many quotients of the space of period maps of type $\mathrm{ty}$ of PEL data level-isogenous to $D$, with analytic isomorphisms $\C^g/P(\Lambda_i)\cong$ fibre of the universal object compatible with $\cO_E$-actions, Weil pairings and level structures. Reference: G. Shimura; R. Kottwitz, *Points on some Shimura varieties over finite fields*, J. Amer. Math. Soc. 5 (1992). (Formalized as `GlobalTheory.familyUnif_of_laws`.)
3. **Valuative criterion of properness.** If $X\to\operatorname{Spec}\Z$ is proper, $V$ a discrete valuation ring with fraction field $L$, then every $L$-point of $X$ extends uniquely to a $V$-point. Reference: R. Hartshorne, *Algebraic Geometry*, Ch. II, Thm 4.7; EGA II, 7.3. (Used in `RootFieldNumerics.RF.pointEx`.)

## REQUESTS TO OTHER FILES

- P16_S13_a (Appendix D), row for `res:P9.S7.R16.L1` (line about 1974): the remark is no longer a Ledger; it is now "Local inputs of Step 1 of the proof of P9.S7.R16" and contains the justifications. The status column "PR/SR+L" should no longer mark an open Ledger.
- P16_S13_a, row for `res:P9.S7.R15.L6`: the Ledger is narrowed to three open steps (archimedean comparison, finite-place constancy, regularity of the reading section); the description, if any, should follow.
- reviews/ledger_index.md: update the two entries accordingly.

## EDITORS' ITEMS

None: the evidence file contains no line addressed to the editors. No flagged proofs for P9.S7.R14--R16 in the statement audits; no status sentences in the file.
