# Round 65 · How large is the exact stabilizer-rank exponent?

Let $c_T=\inf_{n\ge 1}n^{-1}\log_2\chi(T^{\otimes n})$. A lower bound on $c_T$ gives a lower bound on the exact rank at **every** input size. Liu and Zhou proved $c_T>0$. The project's partial-swap construction gives the explicit bound $c_T\ge312059745/23309949007=0.013387405734\ldots$.

| Question | Ledger status |
| --- | --- |
| Does the exact rank grow faster than $n^{2+\epsilon}$ for some $\epsilon>0$? | Settled. [S41570](../../ledger/cards/S41570-Conj-c-T-positive-exponential-stabilizer-rank-of-T-powers.md) gives exponential growth, which implies the original [S0023](../../ledger/cards/S0023-Conj-superquadratic.md). |
| Can we improve the explicit exponent? | Open. [S41809](../../ledger/cards/S41809-explicit-exponent-from-partial-swaps.md) is the project's certificate. [S41810](../../ledger/cards/S41810-Q-improve-the-exact-T-exponent.md) sets $0.014$ as a first target. |
| Does superquadratic growth persist at fixed error? | Open. [S41800](../../ledger/cards/S41800-Conj-fixed-error-superquadratic-rank-of-T-powers.md) collects the reductions for approximate rank. |

The [source check](liu-zhou-source-check.md) explains which three results in the Euclidean tensor-geometry preprint supply the inputs to the Liu–Zhou argument.

## Reading the partial-swap proof

Start with [S41809](../../ledger/cards/S41809-explicit-exponent-from-partial-swaps.md) for the theorem or [S41807](../../ledger/cards/S41807-rate-from-a-weighted-swap-code.md) to try a different code. The [full derivation](exponent-proof.md) follows the cards in order.

| Cards | What they contribute |
| --- | --- |
| [S41801](../../ledger/cards/S41801-compatible-planar-raw-tensor-prices.md), [S41802](../../ledger/cards/S41802-partial-swap-character-projector-price.md) | Place the data wires on a rectangle. A swap shortens the wires, lowering their spectral value. If the combined contribution of the competing swaps is small, a character projector retains nearly the full value of the identity. |
| [S41803](../../ledger/cards/S41803-random-linear-subcode-for-weighted-partial-swaps.md) | A random outer linear code gives many independent swap choices while keeping that combined contribution small. The controlling quantity is the inner code's weighted enumerator. |
| [S41804](../../ledger/cards/S41804-preparing-a-partial-swap-character-sector-from-T-states.md), [S41805](../../ledger/cards/S41805-compressing-Bell-labels-with-linear-hashes.md) | Prepare a three-party witness using a postselected Clifford circuit. Hashes shorten the Bell-label register while preserving enough spectral value. The number of input magic states is explicit. |
| [S41806](../../ledger/cards/S41806-tripartite-stabilizer-cap-and-transport-to-the-rectangle.md), [S41807](../../ledger/cards/S41807-rate-from-a-weighted-swap-code.md) | Contract two copies on the label register. The rectangle gives a lower bound on the witness price. The tripartite stabilizer normal form [S41567](../../ledger/cards/S41567-tripartite-stabilizer-normal-form-BFG.md) caps the price of each term in its decomposition. The gap becomes an exponent per input magic state. |
| [S41808](../../ledger/cards/S41808-reed-muller-weighted-moment.md), [S41809](../../ledger/cards/S41809-explicit-exponent-from-partial-swaps.md) | Specialize to a weighted Reed–Muller code on 128 coordinates. Its 225 pairs cost 578 magic states per block. An exact weighted-enumerator estimate gives the rational bound above. |

The 578 counts input states **per inner block**. The asymptotic argument uses arbitrarily many such blocks. It selects the outer codes and the hashes by averaging. To reproduce the finite arithmetic from the repository root, run

~~~sh
python3 scripts/run_capped.py --gib 0.25 --floor 1 attacks/round65-exponent/verify-exponent.py
~~~

## Connections to the earlier frontier

The fixed-error goal inherits the robust spectral-gap, robust Dicke, tiny-error and span-capture reductions. [S41811](../../ledger/cards/S41811-rank-extent-implies-fixed-error-lower-bound.md) adds the fixed-error consequence of the rank–extent conjecture [S39565](../../ledger/cards/S39565-Conj-EXT-gamma-rank-extent-exponent-below-one-half.md). For the exact exponent, [S41812](../../ledger/cards/S41812-sharp-capture-implies-explicit-exact-exponent.md) records how the open sharp span-capture conjecture [S41673](../../ledger/cards/S41673-Question-SA-T-is-the-capture-of-T-powers-by-stabilizer-spans-subadditive.md) would exceed $0.014$. The fifth Dicke layer [S0045](../../ledger/cards/S0045-Conj-exact-D5-superquadratic.md) remains an independent open milestone.

Round 65 uses S41800–S41812, above the blocks allocated in the Round 64 brief.
