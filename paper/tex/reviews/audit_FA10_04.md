# Statement audit FA10_04 (P10_S8_c, P10_S8_d, P10_S9)

Scope: the 14 results named in the batch. Each printed statement was compared with the first Lean root on its `\Lean` line (read with `rhq.py sig/src`), and with the further roots where a part of the statement rests on them. Structures and predicates unfolded: `InScope`, `Good`, `Level`, `Ex`, `SphericalLevelCondition`, `SphAt`, `ClauseAt`, `PlaceOK`, `Weak`, `AttC`, `AttachedSys`, `FrobEig`, `IsSplitAt`, `HChar.UnrAt`, `HChar.IsAlg`, `quadChar`, `IsLift`, `QCM`, `RepIso`, `R1`, `PlainTor`, `Unlinked`, `UnrField`, `Fld`, `Tower`, `Layer`, `SplitsIn`, `Fixes`, `KillsOn`, `Kills`, `shLift`, `nrm`/`IsNorm`, `pullθ`, `JD`, `J`, `cusp`, `Lbl`, `Lbl.Ok`, `Lbl.lift`, `liftAll`, `liftL`, `Reg`, `Inj`, `FinTrace`, `GM.Split`, `GM.Unr`, `SuppBC`, `Pt`, `Step`, `Lifts`, `WeakBC`, `ToralOver`, `DZ`, `Mixed`, `IrrGL.Inert`, `WD.inePol`, `ToTor`, `IsQg`, `LocalGlobalCompatAtIwahoriFixedPlaces`, `Apart`, `LocalGlobalCompatibilityAtPlaceClass`, `Cmp`, `IsQp`, `Tor`, `Sqf` (GalStar), `TmW`, `Row0`, `Props`, `Above`, `Away`, `recT`, `Row0b`, `PropsB`, `AboveB`, `AwayB`, `IsQpBig`, `wdOf`, `IsWDOf`, `IsWDOfWith`, `LocBridge`, `Pst.Induces`, `Pst.IsInduced`, `StableOf`.
Leaf notions (`PolarizedPair`, `IsRegAlg`, `HasSat`, `IsLocComp`, `HasSupport`, `IsRecT`, `IsLocalArtin`, `IsdRAt`, `IsCrysAt`, `IsPstAt`, `IsJumpsAt`, `wdAt`, `LocTied`) were taken as defined in P10.S1.R01/R02 and P10.S2.R01, whose Lean lines name exactly these predicates; they were not re-audited here.
Hypotheses of the Lean roots that are bundles of published inputs (`AutomorphicFormsFiniteGL` = A.6.9, `Gal.Int.Inp.Inp`, `ToralGalois.Inq`) are not printed; this follows the paper's convention for cited inputs and is not counted as a deviation.

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P10.S8.R16.L2 | `GlobalTheory.GoodCsdTwist.exists_goodCsd_twist` | EXACT (stronger form) | (a) also states that $\kappa$ is unramified at every non-split place (last conjunct of `GlobalTheory.T.exists_algebraic_hecke_char_split`, used in the Lean proof; proved in the printed proof). (b) assumes the (csd) core only over the same $(E,\ell,\iota,\mathsf n)$, weaker than `Ex .csd`/`SphericalLevelCondition .csd` over all fields; the printed proof twists over the same $E$, so the stronger form is proved. Lean root has $\ell\in\mathbb N$ arbitrary; printed $\ell$ prime is a special case. | none |
| P10.S8.R16.L3 | `GlobalTheory.GalCut.infinite_qcm_split_good` | EXACT | (i)–(iii) are the three conjuncts of the set in Lean; "strong base change" in (iii) and (b) is `IsLift` (A.12.1(a)); (b) is `GlobalTheory.CMBasePatch.main`. Lean allows rank 0; printed $\mathsf n\ge1$. | none |
| P10.S8.R17.L2 | `GalTw.GlobalTheory.T.frobenius_charpoly_of_unlinked_unramified_support` | DEVIATION | "$(P,\chi')$ … lifting $\pi$" did not say which lift; Lean concludes `IsLift π P` (strong cuspidal lift), and the proof of P10.S8.R17 uses its clause $\mathrm{inf}_{\tau_M}(P)=\mathrm{inf}_{\tau_M\vert_E}(\pi)$. Also $g'$ had two meanings (the restriction of $g$ in (i), a bound variable in (iii)). The extra parenthetical "$\varrho\vert_{G_M}$ weakly attached to $P$" is not in the root but is true (from `IsLift.sat` and weak attachment of $\varrho$, cf. `GlobalTheory.GalCut.weak_comp_res`). | "lifting $\pi$" → "that is a strong cuspidal lift of $\pi$ (in the sense fixed before P10.S8.R14.L1)"; in (iii) bound variables renamed $\gamma_0,\gamma'$. Ledger remark added after the proof. |
| P10.S8.R17 | `UpperTheory.Gal.ToralGalois.galoisCompat_unlinkedSupport_of_spherical` (`CoreAll → R1`) | EXACT | `CoreAll` is discharged by P10.S8.R16; (i), (ii)(a), (ii)(b) are the three parts of `R1`. | none |
| P10.S8.R19.L1 | `UpperTheory.Gal.UnramifiedFromSplittingCriterion.unrField_holds` (`UnrField`) | EXACT | Intermediate fields of the tower are CM and abelian over $E$ in Lean (`Fld`); this is automatic for subfields of the abelian CM field $X$ containing $E$. | none |
| P10.S8.R19.L3 | `UpperTheory.Gal.InertialTypesAlt.killsTrue_holds` (`KillsOn fun _ => True`) | DEVIATION (part (b) only) | (a) agrees with `KillsOn`/`Kills`/`shLift`/`Lbl.lift`/`liftAll`/`Reg`. (b) (`FinTrace`): "weak base change" is not defined in Part X, and the paper's only description (A.12.1(b)) includes matching infinitesimal characters and split local components; Lean `WeakBC` asks only for almost-everywhere Satake matching, so the printed hypothesis was stronger than Lean's. | (b): the hypothesis now states the Satake-only meaning in place. Proof of (b) uses only Galois invariance and Satake data; no ledger. |
| P10.S8.R19.L4 | `UpperTheory.Gal.InertialTypesAlt.suppBC_outright` (`SuppBC`) | DEVIATION | Same as above: the steps of the tower are `Step` = Galois of prime degree + `WeakBC` only. | Hypothesis on the tower now states the Satake-only meaning in place. Ledger remark added (Step 1 uses split-place local matching and Galois invariance, which must now be derived; Lean `stableOf`). |
| P10.S8.R19 | `UpperTheory.Gal.ToralGalois.R2.toTor_holds` (`ToTor`) | EXACT (stronger form) | Printed (iii) says restriction is a topological isomorphism $I_{\bar w}(X)\to I_{\bar w}(E)$; Lean only gives, for each $t$, some $t'$ with the same action. True for the constructed $X$ (inertia at $\bar w$ fixes $X$ by P10.S8.R19.L1(i); P10.S8.R19.L2(iii)). | none |
| P10.S8.R20 | `UpperTheory.Gal.ToralGalois.R2.localGlobalCompatAtIwahoriFixed_of_unlinked` | EXACT | Hypotheses `PlainTor ∨ (IsQg ∧ Apart)`, $\sigma^{K_1}\ne0$, $N_{\rc(\sigma^{\rm alg})}=0$; conclusions (a), (b) match `LocalGlobalCompatAtIwahoriFixedPlaces` (`R1` discharged by P10.S8.R17). | none |
| P10.S8.R21 | `UpperTheory.Gal.Int.Row.guard_tame` | EXACT | (a) `plainTor_of_tor`; (b) `guard_tame` + `mixed_of_tame` (generic case); (c) `charPol_of_ine`, `dim_of_ine`, `eq_of_mono0_charPol`; (d) `isGeneric_of_isLocComp`; (e) `exists_weights`; (f) `away`, `above` with the place class $Q$ taken trivial. Toral/tame/square-free agree with `Tor`/`TmW`/`Sqf` and P10.S1.R01. | none |
| P10.S8.R22.L1 | `UpperTheory.Gal.Int.rest` (`CoreAll → Row0 recT`) | EXACT | (1)–(3) are the fields of `Props`/`Above`/`Away`. | none |
| P10.S8.R22.L2 | `UpperTheory.Gal.Int.galoisLocalGlobal_of_geometry_lift` | EXACT | `GeoOne` = P10.S5.R19, `TLiftK` = P10.S8.R08. | none |
| P10.S8.R22 | `UpperTheory.Gal.Int.galoisRepresentations_of_thetaLift` (`TLiftK → Row0b recT`) | EXACT | `IsQpBig w (dim y)` in `AwayB` and `IsQpBig w a` in `AboveB` coincide since $\dim y=a$ (law (dim)). | none |
| P10.S9.R01 | `UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter` (`Row0b recT`) | EXACT | (2) uses $\dim y$ exactly as `AwayB.tame0`; (3)(b) uses $\mathsf n$ as `AboveB.nice`; `wdOf` is Frobenius-semisimplified (`IsWDOfWith` contains `IsFrobSS`); the bridge description matches `LocBridge`/`Induces`/`IsInduced`. | none |

Counts: 14 audited; 11 EXACT; 3 DEVIATION; 0 WRONG; 0 NOT CHECKED. Statements corrected: 3. Ledger remarks: P10.S8.R17.L2, P10.S8.R19.L4. Recompiled `P10_S8_c.tex` as `P10_S8_c_audit`: 0 undefined control sequences (81 undefined references to other files, expected); no overfull box at the edited lines. `P10_S8_d.tex` and `P10_S9.tex` unchanged.

## Details

### P10.S8.R17.L2 — DEVIATION

Lean (`GalTw.GlobalTheory.T.frobenius_charpoly_of_unlinked_unramified_support`, FrobeniusCharpolyOfUnlinkedUnramifiedSupport.lean:57):

```
… → ∃ (M …) (u : HeightOneSpectrum (𝓞 M)) (h' : IsPlaceOver A u) (P : CuspSub M n) (χ' …),
  InScope .all l P χ' ∧ IsLift π P ∧ (∀ x : M, (g : G E Ω) (algebraMap M Ω x) = algebraMap M Ω x) ∧
  ∃ B, (CG.mk P).HasSat u B ∧ ∀ (g₀ : Weil h) (g' : Weil h'), (∀ z, (g₀ : G E Ω) z = (g' : G M Ω) z) →
    (satWD h' n B).charPol g' = ∏ j, (X - C ((ξ j (a g₀) : ℂˣ) : ℂ))
```

`IsLift` (IsWeight.lean:80) has three fields: `sat` (Satake multisets $B^{\mathsf f}$ at every place where $q_w=q_v^{\mathsf f}$), `inf` (infinitesimal characters), `loc` (local components under continuous isomorphisms of completions). This is exactly the "strong cuspidal lift" defined in P10_S8_b before P10.S8.R14.L1. The printed "lifting $\pi$" named none of these, and P10.S8.R17 (Case (ii)) uses `inf`.

Letter clash: the printed (i) introduced $g'$ as the restriction of $g$, and (iii) re-used $g',g_0$ as universally bound variables. They are now $\gamma',\gamma_0$ in (iii); the proof of P10.S8.R17 instantiates (iii) at $(\gamma_0,\gamma')=(g,g')$, unchanged.

Ledger: the proof has to record that each prime-degree step of $M_0/E$ and $M/M_0$ is the strong base change of A.12.1(a), and that strong cuspidal lifts compose, so that $P$ is a strong cuspidal lift of $\pi$ (the archive does this inside `GalTw.GlobalTheory.T.exists_cuspidal_charLift_of_solvable_cmExtension`, whose `CharLift` contains `IsLift`).

### P10.S8.R19.L3 (b) — DEVIATION

Lean (`UpperTheory.Gal.InertialTypesAlt.FinTrace`, RegularSemisimpleFibres/NumberField.lean:126):

```
… (π : CuspSub F n) (P : CuspSub E n), (∀ g : E ≃ₐ[F] E, (Cusp.cx P).ConjIso g.toRingEquiv) →
  WeakBC (Cusp.cx π).sat (Cusp.cx P).sat → …
```

`WeakBC` (CyclicBaseChangeC.lean:46):

```
∀ᶠ w in cofinite, ∀ f, normV w = normV (w.under (𝓞 F)) ^ f → ∃ B, sat (w.under (𝓞 F)) B ∧ satE w (B.map (· ^ f))
```

Only almost-everywhere Satake matching. In the paper, "weak base change" is not defined in Part X; A.12.1(b) uses it for a $\Pi$ "matching infinitesimal characters, split local components, and almost all Satake multisets", and P10.S8.R11a(b) "lifting weakly … in the sense of (a)(i)–(iii)" also includes infinitesimal characters and local components. With that reading, the printed hypothesis was stronger than the Lean one (the result stayed true, as a special case). The hypothesis now spells out the Satake-only meaning, with $\mathsf f_u$ for the residue degree (italic $f$ is the class function of the lemma). The proof of (b) uses only Galois invariance and the Satake data in the trace-formula comparison, so it is unaffected. Part (a) agrees with `KillsOn` exactly.

### P10.S8.R19.L4 — DEVIATION

Lean (`UpperTheory.Gal.InertialTypesAlt.SuppBC`, NumberField.lean:166) quantifies over `Y : Pt E Ω n` with `Lifts (Pt.base Ω π) Y`, where

```
def Step (X Y : Pt E Ω n) : Prop :=
  ∃ (_ : Algebra X.K Y.K) (_ : IsScalarTower X.K Y.K Ω), IsGalois X.K Y.K ∧ (Module.finrank X.K Y.K).Prime ∧
    WeakBC (Cusp.cx X.π).sat (Cusp.cx Y.π).sat
def Lifts (X Y : Pt E Ω n) : Prop := Relation.ReflTransGen Step X Y
```

Same discrepancy as R19.L3(b): the printed "each a weak base change of the preceding" carried, in the paper's usage, matching of infinitesimal characters and local components. Changed to the Satake-only meaning, with $\mathsf f_u$ (italic $f$ is the residue-degree exponent $q_w=p^f$ of the lemma). All other parts agree with `SuppBC`, `ToralOver`, `Mixed` (with `IrrGL.Inert` = unramified twist and `Multiset.Pairwise`, which also excludes a repeated member of degree $\ge2$).

Ledger: Step 1 of the proof uses, at a split step, that local components correspond under $K_{v_i}\cong K'_{v_{i+1}}$, and at an inert step, that $P_{i+1}$ is Galois-invariant. With only almost-everywhere Satake matching assumed, both must be derived (archive: `UpperTheory.Gal.InertialTypesAlt.StableOf`, proved as `stableOf` from `UpperTheory.ConvolutionTheory.Sph.weakStable` and `splitStrong_holds`).

## Side observations (not changed; outside the audited statements)

- Proof of P10.S8.R19: the letter $X$ denotes both the abelian CM extension and the polynomial variable in $\prod_j(X-\xi_j(\mathrm a'(t')))$.
- P10.S8.R19.L2 (not in this batch) says only that $P$ is "obtained from $\pi$ by a sequence of cyclic prime-degree base changes"; the proof of P10.S8.R19 applies P10.S8.R19.L4 to that chain, and the corrected (Satake-only) hypothesis of R19.L4 is the one such a chain is sure to meet.
