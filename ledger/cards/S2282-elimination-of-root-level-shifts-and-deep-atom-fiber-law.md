---
id: S2282
aliases: [S2282]
kind: theorem
title: "elimination of root level shifts and unconditional single-stabilizer fiber law on deep chain atoms"
status: refuted
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0373, S0662, S0663, S1320, S1540, S1541, S1680, S2280, S2281, S4254]
assumes: []
concludes: []
related: [S1322, S1546, S2283, S4291, S2183]
proofs: [attacks/round30-structure/31-referee26-off-support-lifts.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: S4291
tags: [chain, lossless-lifts, off-support-shifts, deep-atoms, round30]
lean:
statement_sha: 6627642815384697
---

## Statement

Let $V = \mathrm{span}_{\mathbb{C}}(\mathcal{B})$ be the span of a non-degenerate two-strand chain ([[S0662]], [[S0663]]) of length $L \ge 1$ ($M = 4L+2$), let $c \in V \cap \mathbb{Z}[i]^{2^n}$ have depth $e^{\min}(V,c) = 2L+\delta \ge 2L+1$ ($\delta \in \{1,2\}$), and let $\tilde{t} = \sum_{l \in \mathcal{B}} (x_l/\sigma_l)\tilde{s}_l \in \{0,1\}^{2^{n+k}}$ be a $k$-ancilla lift in $V$ ([[S1680]]) with respect to a full-support stabilizer functional $\varphi \in \mu_4^{2^k}$.

1. **(Universal Root Non-Vanishing):** For every $z \in \mathbb{F}_2^k$, the root Walsh slices $o_{u^0} = s'_{u^0}(\cdot, z)$ and $o_{u'^0} = s'_{u'^0}(\cdot, z)$ are non-zero ($U_{u^0} = U_{u'^0} = \mathbb{F}_2^k$).
2. **(Elimination of Root Level Shifts $k_0(z) \ne 0$):** Suppose that either:
   - (a) $\gamma := c|_{N_0 \times \{0\}} \ne 0$ and $\mathrm{supp}(b_z) \subseteq S_V$ for all $z \in \mathbb{F}_2^k$ (which holds automatically when $\varphi = \mathbf{1}_k$ or when every computational slice $\tilde{t}(\cdot, y) \in V$), OR
   - (b) $\gamma \notin B_z(0)$ for $z \ne 0$ (in particular, $\gamma \not\equiv 0 \pmod{2\mathbb{Z}[i]}$, which applies to **every** stabilizer functional $\varphi \in \mu_4^{2^k}$ since $B_z(0) \subseteq 2\mathbb{Z}[i]$ by [[S1680]](2)).  
   Then $k_0(z) = 0$ for **all** $z \in \mathbb{F}_2^k$.
3. **(Single-Stabilizer Fiber Law on Deep Complement Atoms):** Whenever $k_0(z) = 0$ for all $z \in \mathbb{F}_2^k$ and $\mathrm{supp}(s'_l(\cdot, z)) = A_l$ for all $l \in \mathcal{B}$ (by [[S2281]](2)), the opposite-sign law of [[S2280]](2) and [[S2281]](1) holds on the fixed atoms $\tilde{N}_{0,z} = N_0 \times \{0\}$ and $\tilde{N}^j_{a,z} = N^j_a \times \{j\}$ ($1 \le j \le L-1$, $a \in \{1,2\}$) across **all** $z \in \mathbb{F}_2^k$:
   $$s'_{u'^0}(x, z) = -s'_{u^0}(x, z) \quad (\forall x \in N_0 \times \{0\}), \qquad s'_{u'^j_a}(x, z) = -s'_{B^{j-1}_a}(x, z) \quad (\forall x \in N^j_a \times \{j\}).$$
   By inverse Walsh-Hadamard transform, the computational fiber $\tilde{t}(x, \cdot) \in \{0,1\}^{2^k}$ satisfies
   $$\tilde{t}(x, \cdot) = \frac{\gamma}{\sigma_{u^0}}\, \tilde{s}_{u^0}(x, \cdot) \quad (\forall x \in N_0 \times \{0\}), \qquad \tilde{t}(x, \cdot) = \frac{e^j_a n^j_a}{\sigma_{B^{j-1}_a}}\, \tilde{s}_{B^{j-1}_a}(x, \cdot) \quad (\forall x \in N^j_a \times \{j\}),$$
   and is therefore a **single stabilizer state** $\mathbf{1}_{F_x}$ ($F_x \subseteq \mathbb{F}_2^k$ an affine flat or $\emptyset$). Consequently,
   $$\gamma = c|_{N_0 \times \{0\}} \in B_0(\varphi) \subseteq \{0\} \cup \mu_4 \varpi^{\{0,1,\dots,2k\}} \quad\text{and}\quad n^j_a = c|_{N^j_a \times \{j\}} \in B_0(\varphi) \subseteq \{0\} \cup \mu_4 \varpi^{\{0,1,\dots,2k\}}.$$

## Description

This theorem completes the elimination of off-support Walsh shifts and repairs/generalizes both parts of [[S2183]]. First, if the root pair $(u^0, u'^0)$ vanished at some $z$, the $\bmod\,\varpi$ cascade of [[S2280]]–[[S2281]] would force every piece in $\mathcal{B}$ to vanish at $z$, violating leaf parity $b_z \equiv c \not\equiv 0 \pmod 2$. Second, if $k_0(z) = k_* \ne 0$, the complement set $\tilde{N}_{0,z} \subseteq \mathbb{F}_2^m \times \{k_*\}$ protrudes outside $S_V$ on at least $2^{m-2}$ points where $c(x) = 0$ while $b_z(x) = \gamma o_{u^0}(x)$ with $o_{u^0}(x) \in \mu_4$, which is impossible whenever $\gamma \ne 0$ and $\mathrm{supp}(b_z) \subseteq S_V$, or whenever $\gamma \not\equiv 0 \pmod{2\mathbb{Z}[i]}$ (for arbitrary $\varphi$). Third, once $k_0(z) = 0$ and $\mathrm{supp}(o_l) = A_l$ for all $z$, the opposite-sign relations $s'_{u'^0} = -s'_{u^0}$ on $N_0 \times \{0\}$ and $s'_{u'^j_a} = -s'_{B^{j-1}_a}$ on $N^j_a \times \{j\}$ hold identically for all $z \in \mathbb{F}_2^k$, so the inverse Walsh-Hadamard transform collapses the two-piece sum $\tilde{t}(x, \cdot)$ on those atoms to a scalar multiple of a **single** stabilizer state! This proves that $\tilde{t}(x, \cdot) = \mathbf{1}_{F_x}$ is an indicator of an affine flat of $\mathbb{F}_2^k$ for all $L \ge 1$ and all $k \ge 1$ without needing any $L \ge k$ restriction.

## Evidence

- Proved in `attacks/round30-structure/31-referee26-off-support-lifts.md` (Theorem 3.1).
- Verified in `scripts/r30_31_check.py`.

Refuted in round 36: the counterexample is in `attacks/round36-referee/Y13-report.md`, under this card.

## History

- 2026-10-14 created in round 30 by route 31.
- 2026-10-31 Clause 2 is false: Example K3, attacks/round36-referee/Y13-note.md Section 2, both regimes, $L=3$, $k_0(1)=01$. S4291 keeps clause 1 and clause 3 under support preservation. attacks/round36-referee/Y13-report.md.
- 2026-10-31 S2180 clause 2 is kept in S4254; S2183 is only a back-reference, as route 31 Theorem 3.1 proves its own fibre law. attacks/round36-referee/Y9-report.md.
- 2026-10-31 Example K3 of `attacks/round36-referee/Y13-note.md` was rechecked entry by entry in `attacks/round36-referee/referee-N120.md` and is valid.
