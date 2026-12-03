# auto-S42216-heavy-pauli-padding

Claim opened 2026-12-03 from the owner's session (not one of the lettered loop agents).

## Card

S42216 (Conj EXT_lin). It reaches the goal S41800 through S42217 (refereed). The work also bears on S42120 (Q, polynomial rank-extent), which implies S42216 through S42121 and S42218.

## Why

The audit `attacks/audit-2026-12-03-chain-cards/README.md` (same pull request) found that the attempts on S39565, S42125, S42216, S42900 and S4581 stall at the same place: lists of stabilizer states in which no Pauli fixes a constant fraction of the members. It proposed a dichotomy conjecture HP, "every list has a Pauli fixing a fraction $\alpha$ of its members, or its span has polynomial extent", and an induction on the number of qubits that derives EXT_lin from HP by the syndrome split of `attacks/auto-S42216-n-aware-conditioning/README.md#01-halving`.

The owner asked for HP to be carded with a referee.

## Method

1. Before carding HP, test whether it is weaker than S42120. The test: enlarge a list by generic stabilizer states. This cannot lower the span extent, and it may remove every heavy Pauli.
2. If the test shows HP is equivalent to S42120, card the equivalence as a barrier and do not card HP.
3. If not, card HP, the single-Pauli syndrome split, and the reduction HP $\Rightarrow$ EXT_lin.

## Reserved ids

S44420-S44459. No card on `main` has an id above S43999. The open pull requests reserve blocks up to S44380-S44419 (PR 137).

## Overlap

- PR 134 (open) claims S43380 (MC) and shows that MC is equivalent to a capture bound with no Pauli in it. This round does not touch S43380.
- PR 127 (open) states a capture-side case split, SYN_16. It is named in text only.

## Files

- `01-padding.md`: the proof.
