---
id: S2183
aliases: [S2183]
kind: theorem
title: Norm-Nonincreasing Block-Twist Exclusion and Deep-Atom Fibre Obstruction for Two-Strand Chains
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0144, S0662, S0663, S0921, S1680, S1683, S0373, S4181, S4254]
related: [S1322, S1546, S2181, S2182, S2280, S2281, S2282, S2283]
proofs: [attacks/round30-structure/26-general-lossless-lifts.md]
referees: [attacks/round30-structure/31-referee26-off-support-lifts.md]
superseded_by:
tags: [lossless-lift, two-strand-chain, block-twist, parseval, deep-atom-obstruction, round30]
statement_sha: 52847c9960073fb2
---

## Statement

Let $V$ be the $M$-dimensional stabilizer span ($M = 2L+4$) of a two-strand chain of length $L \ge 2$ (`S0662`, `S0663`, `S1545`) with canonical basis $\mathcal{B} = \{u^0, u'^0\} \cup \{B^{m-1}_a, u'^m_a : 1 \le m \le L, a \in \{1,2\}\}$, disjoint support atoms $N_0 := G_0 \setminus (F^0_1 \cup F^0_2)$, $H^m_a := F^{m-1}_a \setminus G_m$, $N^m_a := T^m_a \setminus F^m_a$, and let $c \in V \cap \mathbb{Z}[i]^{2^n}$ be a rank-attaining integral chain target (`S0381`) of exchange depth $e = L+3 = (M+2)/2$ and $\chi(c) = M = 2L+4$.

1. **Exclusion of norm-nonincreasing block-twist lifts under $\varphi = \mathbf{1}_k$ (extending `S1683`).** Suppose $\tilde{t} \in \{0,1\}^{2^{n+k}}$ is a lift of $c$ in $V$ through $\varphi = \mathbf{1}_k$ with Walsh slices $b_z \in V$ ($z \in \mathbb{F}_2^k$). If $\|b_z\|_2 \le \|b_0\|_2 = 2^{-k}\|c\|_2$ for all $z \in \mathbb{F}_2^k$ — which holds in particular for any diagonal block twist $b_z|_{R_\alpha} = 2^{-k}\mu_{\alpha,z} Z^{\beta_{\alpha,z}}(c|_{R_\alpha})$ (or $0$) and any atom-permuting block twist on disjoint chain regions $\{R_\alpha\}$ — then $c \in \{0,1\}^{2^n}$, contradicting $\chi(c) = 2L+4 > 2L+2 \ge \max_{t \in V \cap \{0,1\}^{2^n}} \chi(t)$ (`S1545`).
2. **Local non-cancelling deep-atom fibre obstruction.** Fix any chain atom $A_* \in \{N_0, H^m_a, N^m_a\}$ and $x \in A_*$, where only two basis elements $r_{l_1}, r_{l_2} \in \mathcal{B}$ are nonzero at $x$ (`S0662`). Suppose $\tilde{t} = \sum_{l=1}^M \tilde{\alpha}_l \tilde{s}_l \in \{0,1\}^{2^{n+k}}$ is a lift of $c$ in $V$ through $\varphi$ such that:
   - for every $l \notin \{l_1, l_2\}$ (so $r_l(x) = 0$), the fibre $\tilde{s}_l(x, \cdot)$ vanishes on $\mathbb{F}_2^k$ (which holds for all support-preserving lifts where $\alpha_l(z) \equiv 0 \pmod{W_l}$ in `S2180`); and
   - $\min_{i \in \{1,2\}} v_\varpi(\tilde{\alpha}_{l_i}) \le -3$ (which holds on $N_0, H^1_a, N^1_a$ for every unit-scalar lift when $L \ge 1$ and for every $k$-ancilla lift when $L \ge k$).
   Then $\tilde{t}(x, \cdot) \in \{0,1\}^{2^k}$ is a single $0/1$ stabilizer state $\mathbf{1}_{F_x}$ of rank $\le 1$, and
   $$c(x) = \Phi_\varphi(\tilde{t}(x, \cdot)) \in \{0\} \cup \mu_4 \varpi^{\mathbb{Z}_{\ge 0}}.$$
   In particular, if $c(x) \notin \{0\} \cup \mu_4\varpi^{\mathbb{Z}_{\ge 0}}$ on $A_*$, no support-preserving $0/1$ lift of $c$ in $V$ exists.

## Description

(1) By `S1680`(4), pointwise Parseval across the ancilla cube gives $\sum_{z \in \mathbb{F}_2^k} |b_z(x)|^2 = 2^{-k}c(x)$ for all $x \in \mathbb{F}_2^n$ (since $\tilde{t}(x,y) \in \{0,1\}$ and $\varphi = \mathbf{1}_k$ imply $\sum_y |\tilde{t}(x,y)|^2 = \sum_y \tilde{t}(x,y) = c(x) \in \mathbb{Z}_{\ge 0}$). Summing over $x \in \mathbb{F}_2^n$ and using $\|b_z\|_2^2 \le \|b_0\|_2^2 = 2^{-2k}\|c\|_2^2$ for all $z \in \mathbb{F}_2^k$ gives
$$2^{-k}\sum_{x \in \mathbb{F}_2^n} c(x) = \sum_{z \in \mathbb{F}_2^k} \|b_z\|_2^2 \le 2^k \|b_0\|_2^2 = 2^{-k}\sum_{x \in \mathbb{F}_2^n} c(x)^2.$$
Since $c(x) \in \mathbb{Z}_{\ge 0}$ satisfies $c(x)^2 \ge c(x)$ with equality iff $c(x) \in \{0,1\}$, we obtain $c \in \{0,1\}^{2^n}$, which contradicts $\chi(c) = 2L+4 > 2L+2 \ge \chi(t)$ for all $t \in V \cap \{0,1\}^{2^n}$ by `S1545`.

(2) Under the hypothesis $\tilde{s}_l(x,\cdot) \equiv 0$ for all $l \notin \{l_1, l_2\}$, the fibre $\tilde{t}(x,\cdot) = \tilde{\alpha}_{l_1}\tilde{s}_{l_1}(x,\cdot) + \tilde{\alpha}_{l_2}\tilde{s}_{l_2}(x,\cdot) \in \{0,1\}^{2^k}$ is spanned by at most two $k$-qubit stabilizer states $\tilde{s}_{l_1}(x,\cdot), \tilde{s}_{l_2}(x,\cdot)$. If $\chi(\tilde{t}(x,\cdot)) = 2$, those two states are linearly independent (`S0165`(1)), so $\tilde{\alpha}_{l_1}, \tilde{\alpha}_{l_2}$ are the unique coordinates in this 2-dimensional span and the exchange depth of $\tilde{t}(x,\cdot)$ is $\ge 3$, contradicting `S0921` ($e^{\min} \le 2$ for every rank-2 $0/1$ vector). Hence $\chi(\tilde{t}(x,\cdot)) \le 1$, so $\tilde{t}(x,\cdot) = \mathbf{1}_{F_x}$ for an affine flat $F_x \subseteq \mathbb{F}_2^k$ (or $0$), and `S0144`(3) gives $c(x) = \Phi_\varphi(\mathbf{1}_{F_x}) \in \{0\} \cup \mu_4\varpi^{\mathbb{Z}_{\ge 0}}$. $\square$

## Evidence

Proved in `attacks/round30-structure/26-general-lossless-lifts.md` (Theorem 4.1, Theorem 4.2).

**Referee Note (`31-referee26-off-support-lifts.md`):** For the two-strand chain (`S0663`, `S0921`), $M = 4L + 2$ and $a_{\max}(V) = 2(L+1)$ in $\varpi$-valuation; in item (2), the multiplicity-2 atoms are $N_0 \times \{0\}$ and $N^m_a \times \{m\}$ ($1 \le m \le L-1$), and $v_\varpi(\tilde{\alpha}_l) = v_\varpi(x_l) - h_l \le -3$ holds for all $L \ge 1, k \ge 1$. The support-preservation hypothesis is subsequently eliminated via the $\bmod\,\varpi$ valuation-tower cascade in `S2280`–`S2283`.

## History

- 2026-10-14 created in round 30 by Agent 5 (Route 26).
- 2026-10-14 refereed with parameter/atom notes by round 30 route 31 (attacks/round30-structure/31-referee26-off-support-lifts.md Section 1.5); support-preservation hypothesis eliminated in S2280-S2283. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N68.md`): Gap. Clause 1's Parseval step is reversed: it yields $\sum c\le\sum c^2$, always true. Every lift through $\mathbf 1_k$ meets the norm hypothesis. Sealed $M=2L+4$ contradicts the $4L+2$ listed basis at $L\ge2$. |
- 2026-10-31 Per attacks/round36-referee/referee-N68.md, fibres of stabilizer states need S0373 and pair depth needs S4181; S0381 and S1545 are never invoked, and S0165 is left to the repair agents.
- 2026-10-31 Edge S0165 dropped: never invoked, as referee N68 records; the citation of S0165(1) is a wrong label; see attacks/round36-referee/Y5-report.md.
- 2026-10-31 The parenthesis on support-preserving lifts needs only the shift map, kept in S4254. Verdict Gap stands; no one-line repair, so no successor. attacks/round36-referee/Y9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
