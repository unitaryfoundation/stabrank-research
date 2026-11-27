---
id: S4002
aliases: [S4002]
kind: theorem
title: Odd-k code-cluster even-swap contraction on a coordinate subcube
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S0041, S2560, S4000, S4001]
assumes: []
concludes: []
related: [S3185, S2362, S2764]
proofs: [attacks/round35-repair/W2-K-note.md#sec-4, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#thm-61]
referees: [attacks/round36-referee/referee-N99.md]
superseded_by:
tags: [Dicke, even-swap-contraction, odd-k, stabilizer-code, round35]
statement_sha: c5b37e190e374d47
---

## Statement

In the setting of [[S4001]], let $\emptyset \ne K \subseteq I$ and let $\mathcal{H}$ be a stabilizer group on $\mathbb{F}_2^S$ of order $2^{s_0 - \ell}$ fixing every $\phi_l$ with $l \in K$. Let $C \subseteq S$ lie in a single non-zero column class of $W_{l_1}$ for some $l_1 \in K$, with $|C| \ge \ell + k + 2$. Then:

1. There is $g = \varepsilon\, i^{a\cdot u}X^aZ^u \in \mathcal{H}$ with $a \in \mathrm{Even}(C)$ and $|a| \ge k+1$.
2. For every $J \subseteq \mathrm{supp}(a)$ with $|J| = k+1$, $\mathbf{1}_{\Lambda_k^{s_0-k-1}} = \sum_{l \in I \setminus K} c_l\, \mathcal{E}_{g,J}\phi_l$, where each $\mathcal{E}_{g,J}\phi_l$ is $0$ or $\gamma_l\tilde\phi_l$ as in [[S4000]](2).
3. If $s_0 \ge 2k+1$, then $|I| \ge \chi(D^{s_0-k-1}_k) + |K|$.

## Description

Route Theorem 6.1(2b). The sealed [[S3185]] has a different multi-piece clause: it sets $\ell = |L_{\mathrm{code}}|$, the number of pieces, drops the code, and claims a joint kernel of dimension at least $s - 1 - \ell$ for arbitrary pieces in a column class. That is false (R19's example: $k = 3$, $\ell = 1$, $s = 6$, $W = \{\sum_C x = 0\}$, $q = \sum_i x_{c_i}x_{y_i}$ has joint kernel $0$). The route's $\ell$ is the number of logical qubits of a code holding the pieces, and this card has that. The bound is for $|I|$, not $\chi(D^{s_0}_k)$, as in [[S4001]].

Proof. Clause 1 is the count in [[S2764]](2), written out here so that this card does not depend on that card's `uses`, which contain [[S2362]]. The elements of the stabilizer group of $\phi_{l_1}$ with $X$-part in $\mathrm{Even}(C)$ project onto $\mathrm{Even}(C)$, of dimension $|C| - 1$, and $\mathcal{H}$ has index $2^\ell$ in that group, so the $X$-parts inside $\mathcal{H}$ have dimension at least $|C| - 1 - \ell \ge k + 1$, and a binary code of dimension $m$ has a word of weight at least $m$. Clause 2 is [[S4000]] applied to the identity, with $g\phi_l = \phi_l$ for $l \in K$. Clause 3 counts terms.

## Evidence

- `attacks/round35-repair/W2-K-note.md`, section 4.
- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 6.1(2b).
- `attacks/round35-repair/referee-R19.md`, notes on S3185.

## History

- 2026-10-30 created in round 35 by agent W2-K, carding route Theorem 6.1(2b) in place of S3185.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N99.md`): Correct. $\mathcal{H} \le \mathcal{H}_1$ of index $2^\ell$, so the $X$-parts inside $\mathcal{H}$ have dimension $\ge |C| - 1 - \ell \ge k + 1$; RREF gives weight $\ge k + 1$; every $l \in K$ is annihilated. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
