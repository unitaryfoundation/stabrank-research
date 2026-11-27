---
id: S3504
title: Self-similar subcube difference and Pauli-X projector reduction of F_{B,k}
kind: theorem
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N97.md]
priority: archived
tags: [Dicke, walsh-hadamard, Clifford, subcube-difference, self-similarity]
uses: [S3502]
related: [S2323, S2545, S0001, S0004]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 4b2053d9ffcf7f33
---

## Statement

For any subset $J \subseteq [n]$ of size $|J| = r$ with complement $\bar{J} = [n] \setminus J$, let $\Pi_J^{(-)} := \prod_{j \in J} \frac{I - X_j}{2} = (-2)^{-r} \Delta_J$ be the normalized commuting Pauli-$X$ projector on $\mathbb{C}^{\mathbb{F}_2^n}$, acting as $(\Pi_J^{(-)} f)(z) = 2^{-r} \sum_{u \in \mathbb{F}_2^J} (-1)^{|u|} f(z \oplus u)$. Then for any $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, $0 \le k \le n$, and $z = (z_J, z_{\bar{J}}) \in \mathbb{F}_2^J \times \mathbb{F}_2^{\bar{J}}$:
1. If $r \le k$,
   $$
   \big(\Pi_J^{(-)} F_{B,k}\big)(z) = (-1)^{z_J \cdot \mathbf{1}_J} i^{q_B(\mathbf{1}_J)} F_{B|_{\bar{J}},\, k - r}\Big(z_{\bar{J}} \oplus (B \mathbf{1}_J)\big|_{\bar{J}}\Big).
   $$
2. If $r = k$ ($J = S \in \binom{[n]}{k}$), $\big(\Pi_S^{(-)} F_{B,k}\big)(z) = i^{q_B(\mathbf{1}_S)} (-1)^{z_S \cdot \mathbf{1}_S}$ has constant unit magnitude across all $z \in \mathbb{F}_2^n$.
3. If $r > k$, $\Pi_J^{(-)} F_{B,k} \equiv 0$ identically on $\mathbb{F}_2^n$.

## Proof

For each $x \in \Lambda_k$, $2^{-r} \sum_{u \in \mathbb{F}_2^J} (-1)^{|u|} (-1)^{(z \oplus u) \cdot x} = (-1)^{z \cdot x} \mathbf{1}[x_J = \mathbf{1}_J]$. Writing $x = \mathbf{1}_J \oplus y$ with $y \in \Lambda_{k-r}(\bar{J})$ and expanding $q_B(\mathbf{1}_J \oplus y) \equiv q_B(\mathbf{1}_J) + q_{B|_{\bar{J}}}(y) + 2 \mathbf{1}_J^T B y \pmod 4$ yields Claim 1, with Claims 2 and 3 as immediate specializations. Verified in `scripts/r32_13_walsh_dicke_check.py` (Test 2).

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: $\Pi_J$ identity and splitting verified
- 2026-10-29 spurious `uses` entries removed: S2320 (referee review: not used by the proof).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N97.md`): Correct. Averaging gives $\mathbf{1}[x_J=\mathbf{1}_J]$; $q_B$ splits with cross term $2\,\mathbf{1}_J^TBy$. All three claims rechecked, including $r=k$, $r>k$, $r=n$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
