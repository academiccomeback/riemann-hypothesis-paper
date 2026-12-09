# Closure report: P8_S6_b (Pass 2, job P8_S6_b+1)

Ledger remarks before: 1 (`rem:P8.S6.R06.ledger`). Ledger remarks after: 0.
Build: `P8_S6_b_g` OK, 15 pages (was 9 in Pass 1; +6 pages, post-referee), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 4pt).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S6.R06.ledger | (1a) scalar corank-one relation is an equivalence on generic terms of a row | (4) real argument | Written in full in new Lemma `res:P8.S6.R06.L3` (i) (`stepClassG_of_liftIota`, `iotaDict_fwd`, `iotaBridgeARC_holds`, `BetaFree_holds`, `res:P8.S5.R06.L12`). Dropped. |
| rem:P8.S6.R06.ledger | (1b) invariant of normal classes of generic terms | (4) real argument | Written in full in new Lemma `res:P8.S6.R06.L3` (ii) (`nmlInvG_of`, `stepNormalsG_of`, citing `res:P8.S5.R11.L11` (iii) and `res:P8.S5.R11.L6` (ii)). Dropped. |
| rem:P8.S6.R06.ledger | (1c) integrality of block-end minors at occupied points | (4) real argument | Written in full in new Lemma `res:P8.S6.R06.L3` (iii) (`stepPointsG_of`, citing `res:P8.S2.R05` (a) and `res:P8.S5.R11.L11` (i)-(ii)). Dropped. |
| rem:P8.S6.R06.ledger | (1d) $N_G,N_D\ge 1$ | (4) real argument | Written in full in new Lemma `res:P8.S6.R06.L3` (iii) (`stepNormOneG_of`, citing `res:P8.S5.R11.L11` (ii)). Dropped. |
| rem:P8.S6.R06.ledger | (1e) vanishing of generic group sums where $J=0$ | (4) real argument | Written in full in new Lemma `res:P8.S6.R06.L3` (iv) (`formGC_of_rel`, `stepTermVanishG_of_form`, citing `res:P8.S5.R11.L12` (ii)). Dropped. |
| rem:P8.S6.R06.ledger | (1f) local families of the generic row | (4) real argument | Written in full in new Lemma `res:P8.S6.R06.L4` (`famGen` via `scal_symm`, `scalar_pair_trans`, `scalar_of_same_coset`, combined with `res:P8.S5.R11.L14` (i)-(iii), `res:P8.S5.R11.L4`, `stepFamG_of_fam`, `localLeG_of_fam`). Dropped. |
| rem:P8.S6.R06.ledger | (2c) uniform amplitude bound | (4) real argument | Written in full in new Lemma `res:P8.S6.R06.L5` (`ampUnif_gap` / `ampUnif_of_parts` through `ampOrb0`, `rootCmp_of_parts`, `ampNZ_of_parts`). Dropped. |
| rem:P8.S6.R06.ledger | (2d) uniform tie of the points (`ptUnifG`) | (4) real argument | Written in full in new Lemma `res:P8.S6.R06.L6` (i) (`rowPt_of`, `b_G_pos`). Dropped. |
| rem:P8.S6.R06.ledger | (2e) uniform row-data bound (`rowDataUnifN_of_6`, `uniform_restriction_bound`, `besselOfW_holds`) | (4) real argument | Written in full in new Lemma `res:P8.S6.R06.L6` (ii) (`res:P6.S6.R43d`, `uniform_restriction_of_energy`, `covariance_formula`, `uniqOfPin`, `energyFin`). Dropped. |
| rem:P8.S6.R06.ledger | (2f) joint amplitude factorisation and matching of weights (`stepThmBG_ofN`, `ties_coreN`) | (4) real argument | Written in full in new Lemma `res:P8.S6.R06.L6` (iii) (`res:P8.S5.R14`, `ampInOf`, `locOk_locB`, `jointAmplitude_bound_rotated`, `normTie_bdOf`, `ties_coreN`). Dropped. |

## CHANGED OR ADDED RESULTS

- `res:P8.S6.R06.L3` — added — geometric, normal, integrality, and vanishing inputs for the generic row (equivalence of scalar corank-one classes (G1), normal-class count (G3), integrality (G4) and $N_G,N_D\ge1$, and vanishing at $J=0$ (G2)).
- `res:P8.S6.R06.L4` — added — local families of the generic row (giving (G5) and (G7) with $C_1=39, C_0=9$).
- `res:P8.S6.R06.L5` — added — uniform amplitude bound (`CompanionTheory.Lime.BM.ampUnif_holds`).
- `res:P8.S6.R06.L6` — added — point uniformity (`ptUnifG`), uniform restriction bound (`uniform_restriction_bound`, `rowDataUnifN_of_6`), and global ``Theorem B'' (`stepThmBG_ofN`, `bDat_theoremB_global`).
- `res:P8.S6.R06` — proof updated (no statement change): Step 1 and "Theorem B in global form" now cite `res:P8.S6.R06.L3`, `L4`, `L5`, `L6`; part (b) (S2) now cites `res:P8.S2.R06.L4` directly (per `P8_S2_b.closure.md`); `rem:P8.S6.R06.ledger` removed.

## STILL OPEN

None.

## APPENDIX A REQUESTS

None (Pass 1 had none; no new Appendix A requests in Pass 2).

## REQUESTS TO OTHER FILES

- `reviews/label_index.tsv` (editors): add the new labels `res:P8.S6.R06.L3`, `res:P8.S6.R06.L4`, `res:P8.S6.R06.L5`, `res:P8.S6.R06.L6` (all `lemma`, `P8_S6_b`), and remove `rem:P8.S6.R06.ledger` if present.
- `P8_S5_e.tex` (`res:P8.S5.R11.Ledger`): items (4) and (5) in `P8_S5_e` share `ampUnif_holds`, `uniform_restriction_bound`, `ties_coreN` with `res:P8.S6.R06.L5` and `res:P8.S6.R06.L6` (which can be cited from `P8_S5_e` if desired, or vice versa).

## EDITORS' ITEMS

- Request from `P8_S2_b.closure.md` ((S2) in `res:P8.S6.R06` (b)): APPLIED (`\cref{res:P8.S2.R06.L4}`).
