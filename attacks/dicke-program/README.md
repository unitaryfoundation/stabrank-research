# Dicke-state program: proofs, certificates, pipelines

Material of the Dicke-state program (Russo), moved here from the private
folder `genesis/dicke` and the local branch `private-dicke` of the `stabrank`
checkout on 2026-10-02. The vetted statements live in `writeup/series/` (one
note per result, index in its README); the manuscript in
`writeup/dicke-proxy/`. Cards in `ledger/` should cite the series notes for
statements and the records below for computations.

| path | content |
|---|---|
| `proofs/` | source proof write-ups (`.tex`, `.md`) with their exact-arithmetic check scripts, and the exact certificates and search records: `gamma_3b_data/` (gamma(3,b) chain), `structured_rank/` (complete optimal-decomposition lists at (3,4) and (4,4), the gamma(4,5), gamma(3,5), gamma(3,6) lifts), `spanning_certificates/`, `spanning_search/`, `spanning_vetting/` (S(7..20) certificates, the five-block identity, independent verifier), `w_tensor_w_data/`, `w_product_additive_data/`, `quadratic_weight2_data/` |
| `pipelines/` | the exclusion pipelines of the private branch: `NOTES.md` (running log, sections 1 to 8.14), `RANK5_DESIGN.md`, `H2_SOUNDNESS.md`, the matchers and census code, `results/` (the rank-4 exclusion at D(7,2), the D(8,2) witnesses, witness-search logs), `pod/` and `cpp/`. The Lean sources (transfer, converse, witnesses, `status.json`, `TRANSFER_PLAN.md`) moved to the Lake project `lean/` at the top level of this repository on 2026-10-05 |

Not included: third-party PDFs (`references/`), the 18 GB tile-search scratch
directory, Lean build outputs, and agent transcripts. Paths inside the notes
that say `genesis/dicke/...` refer to this tree.
