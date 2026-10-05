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
| `Dicke/Layer/*.lean` | the finite part of the layer-constant theory (paper Section 4, `thm:layerconst`, `prop:records`, `thm:tile16`): `Hypergraph` (edge indicators `edgeInd`, `layer` with `layer_card`, the padding map along a coordinate injection, `dicke_tiling_le` and `dicke_packing_le`: if the weight-`k` layer is a disjoint union of `b` copies of `H` and a leftover `R`, then `χ(D(n,k)) ≤ b χ(H) + |R|`), `Copy` (`stabRankP_edgeInd_image_eq`: a copy of a hypergraph under a coordinate injection has exactly the rank of the original, by a wire permutation and iterated slices), `Restrict` (coordinate restriction `edgeRestrict`, `edgeRestrictMany`, slice monotonicity `stabRankP_edgeRestrictMany_le`, `stabRankP_dickeVec_le_of_restrict`), `Product` (the join `edgeJoin` of two hypergraphs on disjoint coordinate blocks, `stabRankP_edgeJoin_le`: `χ(H1 * H2) ≤ χ(H1) χ(H2)` with `|E| = |E1| |E2|`), `Tile16` (`K_6` plus a pendant edge, 16 edges, `tile16_stabRankP_eq_three`), `Tile36` (`K^{(3)}_7` plus one edge through an eighth vertex, 36 edges, `tile36_stabRankP_eq_three`), `Records` (the `k = 4, 5, 6` records `tile16 * tile16`, `tile16 * tile36`, `tile16 * tile16 * tile16` with 256, 576, 4096 edges and rank at most 9, 9, 27, through the product inequality), and `Audit` (`#print axioms`); no `sorry`; the limit and the packing theorem stay prose |
| `Dicke/Slice/*.lean` | the slice lemma of the paper (`lem:slice`, Appendix "Slices and lifts") in full generality against `IsStabP 2`, the sliced qubit last: `Basic` (`glueP a b = |0⟩ ⊗ a + |1⟩ ⊗ b`, item 1 `slice_item1`, the restriction of decompositions `slice_decomp`, `χ(a), χ(b) ≤ χ(t)`), `Pauli` (item 2 `IsStabP.sliceP_one_eq_pauli`: `v = μ X^α Z^z u` with `μ⁴ = 1`, from a generator with last digit one; the exchanged form; `stabRankP_glueP_comm`), `Controlled` (item 3 `isStabP_glueP_pauli`: the lift is a stabilizer state, by the controlled Pauli), `Optimal` (item 4 `slice_item4`: every `r`-term decomposition of `t` with `χ(a) = r` restricts to an optimal decomposition of `a` with the same coefficients, all terms visible and distinct; the lifting criterion `stabRankP_glueP_eq_iff`; both with the slices exchanged), and `Audit` (`#print axioms`); no `sorry` anywhere |
| `Dicke/Common/SpanRank.lean` | the spanning number `stabRankSub p U` of a subspace `U` (the paper's `χ(U)`), shared by `Dicke/Span/` and `Dicke/Lift/`: agreement with `stabRankP` on a line, monotonicity, `χ(ψ) ≤ χ(U)` for `ψ ∈ U`, the dimension lower bound |
| `Dicke/Span/*.lean` | Section 3 of the paper: `Sym` (the symmetric subspace `symSpace m`, its dimension `m + 1`, the product vectors `phiPow z m`), `Spanning` (Theorem `thm:spanning`, upper direction, and `χ(span v_i) ≤ Σ χ(v_i)`), `Submult` (Proposition `prop:submult`, `stabRankSub_symSpace_add_le`), `Middle` (Corollary `cor:middle`, `middle_layer` and `stabRankP_dickeVec_le_middle`), `Small` (Lemma `lem:small`, `stabRankSub_symSpace_small`: `χ(Sym_m) = m + 1` for `m ≤ 4`), `Generic` (the converse direction of `thm:spanning`: finitely many stabilizer lines, `isGreatest_stabRankSub` (`χ(U)` is the largest rank of a vector of `U`) and `thm_spanning_generic` (attained off a finite union of proper subspaces of `U`)), `Finite` (Corollary `cor:finite` under the hypothesis `LiftStep`, the one-step lift `S(n+4) ≤ 3 S(n)` of `thm:lift`: the integer bound `finiteBound n = 3^⌊(n-1)/4⌋ ((n-1) mod 4 + 2)` and the real form `4 × 3^{(n-3)/4}`, for `Sym_n` and for every symmetric vector), `Bound` (the lift discharged from `Dicke.Lift.Lift`: `stabRankSub_symSpace_le_real`, the bounds for layers, products, the middle layer, and `T^{⊗ m}`, `S(5) = 6`, and `S(6..14) ≤ 9, 12, 15, 18, 27, 36, 45, 54, 81`), `Audit` (`#print axioms`); no `sorry` |
| `Dicke/Sym/*.lean` | the symmetry layer (2026-10-05): `PauliAlg` (composition and commutation of `X^a Z^z`, common eigenvectors commute), `Commutant` (`IsStabP.eigen_or_anticomm_kill`: a Hermitian Pauli has a stabilizer state as a `±1`-eigenvector or anticommutes with a Lagrangian element of it), `Symmetry` (Lemma `lem:symmetry`: `stabRankP_pauliProj_eq_of_anticomm`, `symmetry_terms`), `Block` (the block class `WBlock` on a fixed `Fin n`, the additive bound `WBlock.blockBound_le` = Theorem `thm:wproduct` item 1 for any number of blocks), `Gamma` (`gamma a b := stabRankP 2 (tensorP 2 (wVec a) (wVec b))`, `gamma_additive_lower`: `⌈a/2⌉ + ⌈b/2⌉ - 1 ≤ γ(a, b)`, `two_block_lower`, `tensorP_wVec_terms_odd_odd`), `Parity` (`dicke_terms_parity`: every term of an optimal decomposition of `δ_{n,k}` is supported on weight `≡ k (mod 2)`), `Bipartite` (Proposition `prop:bipartite`: `gamma_le_dicke_two`, `γ(a, b) ≤ χ(δ_{a+b,2})`, and `dicke_two_double_le`, `χ(δ_{2m,2}) ≤ 2 χ(δ_{m,2}) + γ(m, m)`), `Audit` (`#print axioms`); no `sorry` anywhere |
| `Dicke/Lift/*.lean` | the five-block identity and the lifting theorem (paper Section 3.1, `lem:fiveblock`, `thm:lift`), namespace `StabRank.Lift`: `Phi` (on `phiPow` = `φ_z^{⊗n}` and the symmetric subspace `symSpace` of `Dicke/Span/Sym.lean`, the only definitions of these objects: the expansion over `Finset.range`, `phiPow_add`, `sliceP_phiPow`, `symSpace_le_iff_nat`, and the coefficient comparison `symSub_le_of_forall_phiPow_mem`), `FiveBlock` (the slot vectors `slot`, the maps `blockMap` = `A_p` and `pauliJ` = `J_p`, `fiveblock`), `LiftMap` (`liftLast` = `I ⊗ A_p J_p` on the last qubit, `IsStabP.liftLast`, the one-qubit case `isStabP_blockMap_pauliJ`), `Lift` (`symSub_le_span_liftSet`, `stabRankSub_symSub_add_five_le`, `symSpan_lift` : `S(5a + q) ≤ 3^a S(a + q)`, the names `symSub_*` kept from the merged local copy of `Sym_n`), `Basis` (the six slots are a basis of `Sym_5`: `span_slotFam_eq`, `slotFam_linearIndependent`; `blockMap_injective`), `Audit`; no `sorry`; the spanning number is `stabRankSub` of `Dicke/Common/SpanRank.lean` |
| `Dicke/UpperD/*.lean` | the upper bound of `thm:upper-d` (the first inequality of `thm:universal`) for every `d`: `upper_d` in `Transfer`, `χ(ψ^{⊗ m}) ≤ binom(m + 2^d - 1, 2^d - 1) χ(T^{⊗ 4(2^d - 1)(m - h(m))})` for every vector `ψ` on `d` qubits and `m ≥ 1`, with `ψ^{⊗ m}` the blockwise power `blockPow d m ψ` on `m d` qubits: `Letters` (blocks, letter counts, the Walsh injectivity of `lem:parity` `eq_of_par_sums`, the expansion `blockPow_eq_sum`, the count through `Sym`), `Shift` (the counting circuit on `ℕ` wires: one parity register and one shifted `weightCircuitN m` per nonzero letter, `(2^d - 1) tN m` Toffolis, the classical invariant `groupsInv`), `Transfer` (`transfer_of_circuit_pred`, the circuit on `Fin`, the final operations `opsD`, `opsD_class`, item 2 `stabRankP_deltaMu_le`, `upper_d`), and `Audit` (`#print axioms`); no `sorry` anywhere |
| `Dicke.lean` | root importing every module, so that `lake build Dicke` builds all |
| `TRANSFER_PLAN.md`, `status.json` | the plan and the per-module status of the transfer modules, as migrated; `status.json`'s `how_compiled` describes the old raw-`lean` compilation and is superseded by this README |
| `tools/` | `remote_sync.sh`, `remote_build.sh`, `remote_pull.sh`, `remote_env.sh` (builds on Perlmutter, see below), `build_all.sh` (sequential local build, legacy), `module_order.txt` (import order), `gen_dicke_lean.py` and `gen_weight_circuit.py` (generators of the witness and weight-circuit modules), `compile_legacy.sh` (the old `LEAN_PATH` compiler, kept for reference, not used) |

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

Builds run on Perlmutter (NERSC project gen0030), not on the laptop. The
rule for agents: edit locally, sync, build remotely, and never run
`lake build` on the laptop except for a single module under nice 19
(`LEAN_NUM_THREADS=2 nice -n 19 lake build --no-cache Dicke.W.Statement`).

### Remote layout

`/global/cfs/cdirs/gen0030/vrusso/lean/` on Perlmutter (CFS) holds the
sources and bookkeeping: `stabrank/` (the public checkout at the commit
above), `stabrank-research/` (a checkout of this repository, the workspace
`main`), `ws/<name>/` (further workspaces, each a checkout of this
repository), `env.sh` (sourced before any Lean command there), `jobs/`,
`logs/`, and `LOG.md` (one row per build, with node-hours). The private
repository reaches Perlmutter only by `git bundle` over scp (no GitHub
credentials there). The toolchain (elan, user-local, Lean `v4.29.1`) is in
`/global/common/software/gen0030/vrusso/lean/elan`, the project software
area, which compute nodes mount with client caching; a toolchain on CFS
pages through DVS uncached and ran about 15 times slower in a queue job.

Lake runs in rsync copies of these projects under `$PSCRATCH/lean/`
(Lustre), laid out the same way (`stabrank/lean_proofs`,
`stabrank-research/lean`, `ws/<name>/...`), because Lake locks its build
directory and the DVS mount of CFS on compute nodes refuses file locks
(`lake` fails at once with error 524). The Mathlib cache lives there, in
`stabrank/lean_proofs/.lake`, fetched by `lake exe cache get`, never
compiled; the public library builds in place next to it, shared by every
workspace. Scratch is purged after eight weeks without access:
`remote_sync.sh` recreates the copies from the CFS checkouts on every run
and refetches the Mathlib cache when it is missing (about five minutes).
Nothing of value lives only on scratch; edits made there are brought back
to the checkout by `remote_pull.sh` (which copies files newer on scratch
into the checkout first), and `remote_sync.sh` refuses to overwrite them
until then.

### Commands

From anywhere in this repository (ssh to `perlmutter.nersc.gov` must work
without a prompt):

    lean/tools/remote_build.sh Dicke.W.Audit          # sync, then build
    lean/tools/remote_build.sh --clean Dicke.W.Audit  # from a clean lean/.lake/build
    lean/tools/remote_build.sh --queue Dicke         # shared queue directly
    lean/tools/remote_sync.sh                         # sync only
    lean/tools/remote_pull.sh                         # bring remote edits back

`remote_sync.sh` mirrors the local HEAD and the local working tree of
`lean/` to the remote workspace (commits by incremental bundle, uncommitted
changes by patch) and is idempotent. It refuses to overwrite edits made on
Perlmutter since the last sync; `remote_pull.sh` copies such edits back
(and fetches remote commits to `refs/remotes/perlmutter/<workspace>`),
after which the sync goes through; `--force` discards them instead.

`remote_build.sh` builds on the login node with `LEAN_NUM_THREADS=4` at
nice 19 under a 20-minute wall limit; if the limit is hit, the same build
continues in the shared queue (`-A gen0030 -C cpu -q shared`, 16 physical
cores, 32 GB, 4 hours by default, `--time` to change) with the job output
streamed back. `--login` and `--queue` force one leg. Lake is incremental
across the two legs. A shared-queue hour costs 32/256 of a node-hour.

Several agents build in parallel by using separate workspaces, one
`lake build` per workspace at a time:

    STABRANK_REMOTE_WS=w-lower lean/tools/remote_build.sh Dicke.W.Lower

A workspace is created on first sync (about 60 MB) and reuses the shared
Mathlib and public-library builds. Two concurrent `lake build` runs in the
same workspace race on `lean/.lake/build`; two workspaces that both need
an unbuilt public module race on the shared public build, which only
happens after the public library changes (build any module once in one
workspace first). Measured on 2026-10-05: `Dicke.W.Audit` from a clean `.lake/build` (16
private modules, public dependencies already built) took 365 s on the
login node and 237 s in a shared-queue job (728 s on the login node when
the build directory was still on CFS).

## Consolidated audit

`AUDIT_2026-10-05.md` lists every declaration printed by the eight
`Dicke.*.Audit` modules in a clean root build of the committed tree on
2026-10-05, with its module and the paper label it serves; all depend only
on `propext`, `Classical.choice`, and `Quot.sound`.

## Status of the W theorem

Complete as of 2026-10-05: see the status table at the end of `PLAN.md`
and `Dicke/W/Audit.lean` (every theorem depends only on `propext`,
`Classical.choice`, `Quot.sound`). A theorem is claimed only when its module has no `sorry`
and `Dicke/Audit.lean` lists its axioms.
