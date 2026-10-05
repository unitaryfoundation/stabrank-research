# Lean project of the Dicke program

Private. The tracked home, since 2026-10-05, of every Lean module of the
Dicke program: the transfer and converse-transfer modules and the witness
modules migrated from the local branch `private-dicke` of the public
`stabrank` checkout (commit `8997d22`, previously `research/private_dicke/lean`,
then `attacks/dicke-program/pipelines/lean` of this repository), and the
new W-theorem modules under `Dicke/W/` (plan in `PLAN.md`). The
`private-dicke*` branches of the public checkout are history only.

## Layout

| path | content |
|---|---|
| `Dicke/*.lean` | migrated modules: `DickeShared` (the target `dickeVec n k`, slices, rank at least two), `Dicke*Rank*` (witness upper bounds), `PostSel`, `PlusSlice`, `WireOps`, `Injection`, `Erasure`, `Toffoli`, `Circuit`, `TransferN*`, `CarrySave`, `TransferGeneral`, `TransferCount`, `Bridge`, `Spectator`, `Catalysis`, `Concentration`, `Converse`, `Audit` (`#print axioms` of every final theorem) |
| `Dicke/W/*.lean` | the W theorem `χ(W_n) = ⌈n/2⌉` (`w_theorem` in `Pairing`), its weighted form (`w_weighted_lower` in `Lower`), and the Dicke corollary (`dicke_linear_lower` in `Lower`): `Statement` (`wVec`, the class `WLike`), the reusable Pauli layer `Pauli`, `PauliConj`, `PauliPhase`, `PauliBase`, `PauliProj` (the projector lemma), `Lagrangian` (the killing projector of a non-point term), `ProjSep` (projection separation), the W layer `Slice`, `Lower`, `Pairing`, and `Audit` (`#print axioms`); no `sorry` anywhere; plan and status in `PLAN.md` |
| `Dicke.lean` | root importing every module, so that `lake build Dicke` builds all |
| `TRANSFER_PLAN.md`, `status.json` | the plan and the per-module status of the transfer modules, as migrated; `status.json`'s `how_compiled` describes the old raw-`lean` compilation and is superseded by this README |
| `tools/` | `build_all.sh` (sequential build, see below), `module_order.txt` (import order), `gen_dicke_lean.py` and `gen_weight_circuit.py` (generators of the witness and weight-circuit modules), `compile_legacy.sh` (the old `LEAN_PATH` compiler, kept for reference, not used) |

## Dependency on the public library

`lakefile.toml` requires the public library `lean_proofs` as a path
dependency at `../../stabrank/lean_proofs` (the public `stabrank` checkout
next to this repository). The modules here build against the public
library at commit `0ba945114d9e2467faaa997016f948b53473ca78` of `stabrank`
(branch `main`, 2026-10-05), Lean `v4.29.1`, Mathlib `v4.29.1` (rev
`5e932f97`); `lake-manifest.json` pins the same Mathlib revision as the
public library. If the public library moves, rebuild here and update this
line.

Mathlib is not rebuilt: `.lake/packages` is a symlink to the public
checkout's `.lake/packages`, created by hand,

    ln -s /Users/vincent.russo/Projects/genesis/stabrank/lean_proofs/.lake/packages .lake/packages

and the public library builds in place in its own `.lake/build`, as Lake
does for path dependencies. Never run `lake update` here (it would refetch
Mathlib into the shared directory). `.lake/` and `build/` are ignored by
git.

## Building

One module at a time, two Lean threads, nice 19, so that the machine stays
responsive:

    LEAN_NUM_THREADS=2 nice -n 19 lake build --no-cache Dicke.W.Statement

or `tools/build_all.sh` for the modules of `tools/module_order.txt` (the
whole migrated set builds in under five minutes; the log is
`build/build.log`). Lake 5 has no `-j` option; concurrency is limited by
`LEAN_NUM_THREADS` and by building modules sequentially. If a build ever
starts compiling `Mathlib.*` modules instead of replaying them, stop it:
the packages symlink or the manifest is wrong.

## Status of the W theorem

Complete as of 2026-10-05: see the status table at the end of `PLAN.md`
and `Dicke/W/Audit.lean` (every theorem depends only on `propext`,
`Classical.choice`, `Quot.sound`). A theorem is claimed only when its module has no `sorry`
and `Dicke/Audit.lean` lists its axioms.
