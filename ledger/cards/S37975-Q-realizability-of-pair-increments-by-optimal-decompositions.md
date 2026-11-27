---
id: S37975
aliases: [S37975]
kind: question
title: Q realizability R(kappa) - does some optimal decomposition of W_m (x) W_m (x) W_c have pair-contraction drop at least kappa (chi(phi_c) - chi(phi_(c-2)))? the exact content ESM adds to the two-step increment law
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37970]
assumes: []
concludes: []
related: [S37942, S37941, S37852, S0373, S37971]
proofs: []
referees: []
superseded_by:
tags: [third-layer, W-state, move, existence-form, realizability, open]
lean:
statement_sha: b09a0bae6b664d1b
---

## Statement

Let $\phi_c=W_m\otimes W_m\otimes W_c$, $K_c=\chi(\phi_c)$, and $\{i,j\}$ two qubits of the third block. Is there $\kappa>0$ such that for all large $m$ and every integer $c$ with $\lceil m/2\rceil+2\le c\le m$ some optimal decomposition $T$ of $\phi_c$ satisfies
$$|T|-\dim\operatorname{span}\{\langle00|_{ij}t:t\in T\}\ \ge\ \kappa\,(K_c-K_{c-2})\ ?$$

## Description

By [[S37970]](d) the left side is at most $K_c-K_{c-2}$ for every optimal $T$, so the question asks whether the two-step increment is realized, up to a constant, as the drop of one optimal decomposition. A positive answer together with the two-step increment law $K_c-K_{c-2}\ge\frac{2c_0}\kappa m^{1+\epsilon}$ on the window gives ESM ([[S37942]]) with $r=2$; ESM in turn implies the increment law along a walk. So the realizability ratio is the only thing ESM adds to the increment law, and the only thing an exchange argument can prove without proving a lower bound ([[S37970]]).

Restatement check. Not a statement that finishes: it holds trivially at a stage with $K_c=K_{c-2}$ and implies no lower bound. Not implied by a lower bound on $\chi$. Holds with $\kappa=1$ at every stage where the split decomposition $\{t\otimes|00\rangle\}\cup\{s\otimes|0^{c-2}\rangle\otimes(|01\rangle+|10\rangle)\}$ or the product decomposition is optimal. At increment $0$ every optimal decomposition realizes it (slice lemma [[S0373]](4) is the one-qubit analogue). If the answer is negative, the existence-form template [[S37941]] is strictly weaker than the increment law at layer 3, and ESM should be replaced by the increment law itself as the target. No example of non-realizability (for any target and any pair contraction) is known to this line.

## Evidence

`attacks/round57-layer-three/10-exchange-sharing.md`, Sections 2.1 and 2.3(a).

## History

- 2026-11-23 created in round 57 by line 10 (exchange and sharing).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
