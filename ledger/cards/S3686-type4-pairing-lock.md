---
id: S3686
aliases: [S3686]
kind: theorem
title: Type 4 pairing lock at depth e_sh + 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2400, S2860, S4122]
assumes: []
concludes: []
related: [S3344, S2943]
proofs: [attacks/round35-repair/succ-05a-note.md#type4, attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md#thm-22]
referees: [attacks/round37-referee/referee-R17.md]
superseded_by:
tags: [gaussian-integers, quadric-atoms, 4-overlap, valuation-stratification, parity-lock]
lean:
statement_sha: d5156a67dbf1d737
---

## Statement

In the setting of [[S2240]], with phases normalized as in [[S2342]](1), let $T = \{l_1, l_2, l_3, l_4\} \subseteq H_{\mathrm{deep}}$ with $A_T \ne \emptyset$ and all four depths equal to $e \ge e_{\mathrm{sh}} + 3$. Let $x \in \Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$. Then, with $\ell_{ab}, \beta_{ab}$ as in [[S2860]]:

1. for each pairing $\{a, b\} \sqcup \{c, d\} = \{1, 2, 3, 4\}$, $\ell_{ab}(x) = \ell_{cd}(x)$;
2. some pairing has $\ell_{ab}(x) = \ell_{cd}(x) = 0$, and every such pairing satisfies $\beta_{ab}(x) \oplus \beta_{cd}(x) = 0$.

## Description

Successor of refuted S3344(1). The sealed card has three faults.

1. Branch A carries a spurious term: it reads $\beta_{12} \oplus \beta_{34} \oplus \ell_{13} = 0$, false at $\tau = (1, -1, i, -i)$; route Thm 2.2 has no such term.
2. Branch B has the wrong constant: it reads $\beta_{13} \oplus \beta_{24} = 1$, false at $\tau = (1, i, 1, i)$. The review does not list this one. The correct value is $0$, the same law as Branch A with the pairing changed.
3. The depth $e_* \ge e_{\mathrm{sh}} + 2$ is too weak for the quadratic clause, as $\tau = (1, 1, 1, -1)$ shows.

This is S2683(2) in pair notation: $\ell_{ab} \oplus \ell_{cd} = \Lambda_T$, and where $\ell_{ab} = \ell_{cd} = 0$ the pair bits are $\beta_{ab} = \tilde{q}_{l_a} \oplus \tilde{q}_{l_b}$. An even-weight vector $(\tilde{\lambda}_{l_j}(x))_j$ has a pairing with equal values inside each pair, one at weight 2, all three at weight 0 or 4.

All three points are realized in decompositions of $\mathbf{1}_{\Lambda_k}$ by S3688, so these are true counterexamples to S3344 and not only local patterns.

## Evidence

Note section 4, with realizations in section 5 (E4). Route Thm 2.2(2), first bullet.

## History

- 2026-10-30 created in round 35 by agent succ-05a, as a successor to S3344.
- 2026-10-30 Round 36: needs S2683 (2), which stands; re-pointed to S4122; attacks/round36-referee/Z5-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R17.md`): Correct. Balance mod $\varpi^3$ gives even $\lambda$-weight and even $q$-sum; pairing with $\lambda_a=\lambda_b$, $\lambda_c=\lambda_d$ exists and there $\beta_{ab}\oplus\beta_{cd}=Q_T(x)=0$. Rederived from S2240(1), S2342(1). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
