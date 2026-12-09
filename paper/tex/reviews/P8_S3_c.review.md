# Referee report: chunk P8_S3_c (unit P8.S3.R14 with lemmas L1 to L7)

Files reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P8_S3_c.tex` and `P8_S3_c.evidence.md` (writer's draft; a copy is kept in `E:/Riemann Hypothesis/paper/tex/build/scratch_P8_S3_c_referee/`).
Build of the draft: `build_section.py ... --name P8_S3_c_ref`: OK, 15 pages, 0 undefined control sequences, 11 undefined references (other chunks), 14 overfull boxes (max 51pt).

## Unit P8.S3.R14: verdict MINOR (no blocker, no major)

Completeness: the one unit is present, labelled `res:P8.S3.R14`, origin mark F, `\Lean` line. The split (REQUIRED by the note) is delivered as lemmas `res:P8.S3.R14.L1` to `.L7`, each with an origin mark and a `\Lean` line. No Ledger remark. All key steps of the main line are on the page. The blueprint's `lean_roots` contains a false root (`Formalism.CohomologicalDescent.ShortWeightBounds.LatticeLink`: it is about Frobenius period change, `WLat`, `NInputs`; STATEMENT-READ by me). The writer rightly does not state it. This is a blueprint issue for the editors, not a defect of the text.

### Statement (checked against the Lean)

- First root `Formalism.L2.SG.Pf.localModelAt_holds : LocalModelAt D` (PROOF-READ: `localModelAt_of_KS` of `localModelK_holds`, `localModelS_holds`, with `localModelT_holds`, and energies by `rfl`). `DataInst.LocalModelAt` quantifies over a Hida setting `S`, local data `δ, M` with `∀ p, Agree δ M p`, and words `u, u'` with `Compat S u u'`. Its conclusion is `PB.LocalModel (dOf S δ M u u')`, with four conjuncts (`ClK`, `ClS`, `ClT`, energies). I read all of them in full, together with `IsPull`, `IsTopSys`, `IsOut`, `SameKernels`, `J.sysOf`, `scaleSys`, `prodSys`, `phaseSys`, `pullSys` (whose `B` is `A5.N0 = A5.Kp`), `topSys` (`L' = ⊥`), `PB.Place`, `A5.LocalDatum`, `A5.Kp`/`pairTerm`/`Cos`/`orbZ`/`phase`/`isoZZ`, `Loc.Model`/`LocE`/`SplitG`/`Model.R`/`psiR`/`trR`/`OK`/`HaarOK`/`bbIntegrand`/`BB`/`Kk`, `LocalSplitGroups.{gpart,uP,qE,twist,nu,tMod,tau0,blkMod,nSh,blkTop,modBlocks,modPt,locK,Dmin,kind,dfac,KtopP,KtopG,Kglob,Agree}`, `DataInst.{dOf,KrOf,Compat,ptOfList,signAux,phi,blockWeightPhi,nrm,gNorm}`, `HidaSetting.mkData`, `J.LaB/LapB`, `S6.perLat/liftLat/twLat/idl/dd/nuBlock/conjZ`, `Ranks.rS = m/2-1`, `Ranks.f = 2n`, `Lat.gS = g0*g1`, `Host.rdE`. Every hypothesis, every quantifier order, every constant agrees with the text. In particular: `nu r i j = 2(r+1)-i-j`, sign `(-1)^(r+1-γ)`, `nrm ν t = g^{-2f} rdE^{-2fν} |N t|` (that is, `nr_κ` once `[E:Q] = 2f`, used in `deltaProd_holds`), the top shift `nSh` (an arbitrary choice, as the text says), and the phase `dfac` at a last block of size 2.
- `PB.LatticeLink` (8 conjuncts) and its proof `t_LatticeLink` (PROOF-READ). Clause (v) states the conjuncts faithfully. In (d) to (g) a field `K` must have characteristic 0, because there is a ring map from `E'`; so `σz/c` is defined.
- Edge cases: `∏ᶠ` (a product of finite support) and `∑'` (an infinite sum) are made explicit, and so are `Ring.inverse` (applied only to units) and `Nat.card`.

### Proof (checked against the Lean)

I redid every key computation and found all of them correct. L1: Steps 1 to 4 against `kk_of_ct`, `transferPt`, `Dec.main`, `A5x4.isoCount`. L2: the duality route is correct; it differs from the Lean (`locGen_diff`, `delta_unit` argue globally). L3: `good_place`, `good_cofinite`, `modPt_low`. L4: `modK_delta`, `modK_tMod`, `modNorm_of`, `pf_det`, `head_prod`. L5: `lat_L_mem`, `lat_L'_mem`, `laIsPeriod_of`, `loc_iff`; I checked the split-place valuation computation. L6: `krOf_join`, `krOf_head`, `B_eq`, `pullS_N`, `locK_join`, `kglob_join`, `phi_join`, `dmin_last_big`. L7: `kind_ptOfList_join`, `krOf_top`, `locK_top`, `exists_shift`, `top_same`, `isTopSys_topS`. Theorem: `clK_core`, `clS_pull`, `clS_top`, `isOut_outS`, `isOut_outT`, the `outS`/`outT`/`X1`/`Qf` constructions, and the eight conjuncts of the lattice link. I checked each of the 34 delegated pointers of class (A) with `sig`; each states what its sentence says and is routine. One wording is loose (finding F6).

### Findings (all minor)

**F1 (minor, W6: one definition per object).** The setting paragraph redefines, in a new and conflicting notation, objects that are already defined earlier in the same section:
- the local data and places of E (`R11.D1`, `R11.D4`) are called "place data `(K,R,ψ,σ)`";
- the points, standard matrix, integral-unit points, cosets and the kernels 𝒢, 𝒢_s, 𝔠 (`R11.D2`) are called "local block points", `Z(h)`, `h ∈ GL(R)`, Kp, Ns, cs;
- the local systems `(𝒩,ℋ,ℬ,ℒ,ℒ')` with products, scalings, phase twists, "same kernels", Pull and Top (`R11.D4`) are called `(𝖭,𝖳𝗁,𝖡,𝖫,𝖫')`, "agree", "pull system", "top system";
- the pull-back, top and outside systems on Y and the local model (LM1) to (LM4) (`R11.D5`), which are exactly clauses (i) to (iv) of the theorem, are defined again;
- the tower points, their level and the operation * (`R05.D1`, as recalled in R11) are called "lists" and ⊔.

Worse, "tower point" means an arbitrary list in R05/R11 but a list with s ≥ 1 and z ≠ 0 here, and "block anti-diagonal" is used for what R11 calls block diagonal with antidiagonal blocks. The defined objects agree in substance with R11, but the terms clash within one section. Fix: use the notation of R11.D1 to D5 and refer to those definitions; state (i) to (iv) as "𝒟 satisfies the local model (R11.D5)", written out; call the lists with s ≥ 1, z ≠ 0 "non-degenerate tower points"; cut the recollections (this also answers F12).

**F2 (minor, W2/W6).** The theorem's hypothesis "𝓗 a Hida setting compatible with (u,u')" uses a notion that no unit of the paper defines before Part VIII. The writer's evidence notes that P3.S4.R21a and P14.S4 use different structures with the same name. Only the rank and the two level primes of 𝓗 enter the conclusion (`mkData`: `r := S.G.r`, `La b s := LaB S.g S.G.r b s`; `lat_L_mem` uses only `hr`, `hg`). Fix: state the theorem for every tower datum 𝒟 whose rank, kernels, theta kernels, energies and lattices are the listed ones (the other components arbitrary). Then say in the scope remark that the tower datum of the formalization, built from a compatible archimedean record, is of this form. The restated theorem contains the Lean statement, and the Lean proof proves it, since it uses no other component.

**F3 (minor, notation).** The letter ψ is used for the additive characters ψ^E_𝔭, ψ^0_𝔭, ψ_{F,𝔭}, ψ_𝔭, ψ. In the paper ψ is the primitive character under study (C.2), and R11 uses 𝐞 for additive characters precisely to avoid this clash. Further collisions inside the chunk:
- 𝒦_𝔭 (the model kernel) against 𝒦 (R11's local ring);
- 𝒫 (the set of places) against 𝖯 (the point) and 𝖯^{(i,s)}_𝔭 (the pull systems);
- e_𝔭 (the split isomorphism) against 𝐞;
- 𝖳_𝔭 (the top systems) against the theta kernels 𝖳_{i,s} of a tower datum;
- α_{i,s} against the functions α_1, …, α_f of R05.D1.

Fix: write 𝐞 for the characters and sp_𝔭 for the split isomorphism; write 𝒢^{mod}_𝔭 for the model kernel, 𝒬_𝔭 for the local factor and 𝒱 for the set of places; write 𝒮^{pull,(i,s)}_𝔭, 𝒮^{top}_𝔭 for the systems and wt_{i,s} for the weights.

**F4 (minor, W7 and the level-of-detail rule).** Of the 78 inline `\LeanRef` pointers, 43 (class (B) of the evidence file) do not delegate a routine verification. They cross-reference the formal proof of steps whose argument the text writes out: in L1 `transferPt`, `grp`, `dec`, `BB_eq_sum`, `isoCount`, `gram_kernel_identity`; in L2 `locGen_diff`, `delta_unit` and the two admissibility conditions; and so on through L7 and the theorem. The inline pointer is allowed only for routine verifications of kind (c); otherwise Lean names belong in the `\Lean` line. Fix: remove them from the running text and add them to the `\Lean` lines.

**F5 (minor, missing reference).** "The extension E/F is unramified at all finite places (a property of the host), so 𝔡 = 𝔡_F 𝒪_E and |disc_E| = disc_F²". No result is cited. The fact is `res:P2.S1.R08`(iv), disc E = (disc F)² (Lean `LeadingMinorIntegrality.discr_sq`, from the host). The relation 𝔡 = 𝔡_F 𝒪_E then follows from the tower formula for discriminants and the transitivity of the different. Fix: cite P2.S1.R08(iv) and derive 𝔡 = 𝔡_F 𝒪_E in one sentence.

**F6 (minor, pointer wording).** In L3(a), "a non-zero element of E is a unit at almost all places (formalized as `LM.iotaIntegral_almost_all`)" does not match the pointer. Its statement (`IotaIntCof`) is integrality at almost all places. Fix: "integral at almost all places; apply this to z and z⁻¹".

**F7 (minor, statement of (v)(d) to (h)).** These clauses speak of "the pull system at (K×K, R, ψ, σ^±)" and "at (K,R,ψ,σ)". But the data there are not place data: there is no local axiom, ψ is arbitrary, and in (h) K is any commutative ring. A pull system was defined only for place data. The Lean statements (`J.PullLatticeTyped`, …, `PB.PullLatticeOrdinary`) concern `(pullSys R ψ s σ u η Θ).L`, which is `{t : uσt ∈ R}` by definition. Fix: state (d) to (h) for the sets ℒ(R,σ,ω) = {z : ωσ(z) ∈ R} and ℒ'(R,σ,ω) = ℒ(R,σ,ω⁻¹), and remark that these are the ℒ, ℒ' of every Pull at a place. In (h) also allow the zero prime ideal (the Lean has `P.IsPrime`).

**F8 (minor, definition).** η^{(i₀)}_𝔭 is defined only on lists of level i₀, but the η of a pull system must be defined on all tower points. The Lean `hpt m h = (ptOfList m h).getD (onesPt m)` is defined on all lists. Fix: put ĥ = ((1,1),…,(1,1)) for every tower point that is not a non-degenerate tower point of level i₀.

**F9 (minor, statement).** L3(c) is stated for w, w' "of the same level" without the bound ≤ r_S + 1 of L3(b), on which its proof relies. The reduction and κ are defined only up to that level. Fix: add the bound.

**F10 (minor, gap in a routine step).** L1 asserts that 𝔓_𝔭 is a place datum, which includes "non-zero integers are units". The proof does not mention this axiom (`placeOf`, field `char0`). Fix: one clause (F_𝔭 has characteristic 0).

**F11 (minor, completeness of a definition).** The definition of local model data omits three axioms of the formal local model (`LocE`): E_𝔭 reduced, the conjugation fixing exactly F_𝔭, and free of rank 2 with the module topology. They concern only the datum and hold for it (E_𝔭 = E ⊗_F F_𝔭 is étale, the conjugation is conj ⊗ id), but the text should say so. This is needed for the unfolded hypothesis to be equivalent to `Agree`.

**F12 (minor, density).** The setting paragraph runs about five pages (lines 4 to 57), mostly recollections of R05/R11 definitions. It is cut by F1. In L3(c) the argument "𝒢 = 1 on integral-unit points of equal size" re-derives R11.L1(d). Fix: cite R11.L1(d).

### Rules W1 to W12

- W1, W2, W5: the statement pass is done in the evidence; the Lean statement is followed where the sketch differs, and the differences are reported.
- W3: no forbidden phrase; every step is justified.
- W4: origin F, with L2 by a classical route that is said to differ from the formal one; acceptable.
- W6: F1, F3. W7: F4. W8: the writer's index-miss report (`t_LatticeLink` is on the path through `pbApplied`) is correct; I PROOF-READ `pbApplied`, line 47.
- W9: the lemma list is delivered. W10: no em dashes; British spelling; complete sentences. W11: no novelty claim.

### Exact fixes

All applied in the repaired file; see "REVIEW RESPONSES" in the evidence file. Summary: rewrite in the notation of R11.D1 to D5 (F1, F3, F12); generalise the hypothesis on 𝒟 and move the Hida setting to the remark (F2); keep only routine pointers in the running text (F4); cite P2.S1.R08(iv) (F5); fix the pointer wording (F6); restate (v)(d) to (h) via ℒ(R,σ,ω) (F7); define η^{(i₀)} everywhere (F8); add the level bound in L3(c) (F9); give the char-0 clause (F10); list the automatic axioms (F11).
