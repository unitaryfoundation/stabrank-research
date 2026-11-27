---
id: S2182
aliases: [S2182]
kind: proposition
title: Disjoint-Support 0/1 Slice Partitions and Carry Rank-Attainment Under Ancilla Lifts
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0164, S1320, S1321, S1680, S4212]
related: [S1322, S1546, S2180, S2181, S2183]
proofs: [attacks/round30-structure/26-general-lossless-lifts.md]
referees: [attacks/round30-structure/31-referee26-off-support-lifts.md]
superseded_by:
tags: [lossless-lift, disjoint-slices, carry-rank-attainment, ancilla-contraction, round30]
statement_sha: de44f3bb23ef8a86
---

## Statement

1. **Unconditional no-rank-drop for disjoint-support $0/1$ slice partitions.** Let $f \in \{0,1\}^{2^n}$ be a Boolean target and let $\tilde{f} \in \{0,1\}^{2^{n+k}}$ be any $k$-ancilla Boolean vector whose slices $f_a := \tilde{f}(\cdot, a) \in \{0,1\}^{2^n}$ ($a \in \mathbb{F}_2^k$) partition $\mathrm{supp}(f)$, i.e. $f(x) = \sum_{a \in \mathbb{F}_2^k} \tilde{f}(x,a)$ for all $x \in \mathbb{F}_2^n$. Then $f = \Phi_{\mathbf{1}_k} \tilde{f}$ and
   $$\chi(f) \le \chi(\tilde{f}).$$
   If equality $\chi(\tilde{f}) = \chi(f) = M$ holds, then for every $z \in \mathbb{F}_2^k$ the scaled Walsh slice $2^k b_z(x) = \sum_{a \in \mathbb{F}_2^k} (-1)^{z\cdot a}\tilde{f}(x,a) \in \{0, \pm 1\}$ satisfies $|2^k b_z(x)| = f(x)$, i.e. $2^k b_z$ is a $\pm 1$-signing of $f$ on $\mathrm{supp}(f)$.
2. **Carry rank-attainment under unit-scalar and general lifts in $V$.** Let $c \in \mathbb{Z}[i]^{2^n}$ have $\chi(c) = M$ attained by $c = \varpi^{-e}\sum_{l=1}^M \beta_l r_l$ in a rank-attaining web $V = \mathrm{span}(r_1,\dots,r_M)$ with valuations $v_l = v_\varpi(\beta_l)$, filtration $W_j = \{l \in [M] : v_l \le j\}$, and carries $c_j = \varpi^{-j}\sum_{l \in W_j} \beta_l r_l \in \mathbb{Z}[i]^{2^n}$ satisfying $\chi(c_j) = |W_j|$ (`S0165`(2)). Suppose $\tilde{t} = \sum_{l=1}^M (\varpi^{-e}\beta_l / \sigma_l)\tilde{s}_l \in \{0,1\}^{2^{n+k}}$ is a lift of $c$ in $V$ through $\varphi$ with $\Phi_\varphi \tilde{s}_l = \sigma_l r_l$ and $\sigma_l = i^{a_l}\varpi^{h_l}$ ($0 \le h_l \le k$):
   - **Unit-scalar lifts ($h_l = 0$ for all $l$, `S1321`(2)):** The upstairs exchange depth is $\tilde{e} = e$, the upstairs filtration is $\tilde{W}_j = W_j$, and the upstairs carries $\tilde{c}_j = \varpi^{-j}\sum_{l \in W_j} (\beta_l/\sigma_l)\tilde{s}_l \in \mathbb{Z}[i]^{2^{n+k}}$ satisfy
     $$\Phi_\varphi \tilde{c}_j = c_j \qquad \text{and} \qquad \chi(\tilde{c}_j) = \chi(c_j) = |W_j| \qquad \forall j \in \{0,\dots,e\}.$$
   - **General mixed-scalar lifts ($h_l \in \{0,\dots,k\}$):** Put $\tilde{e} := \max_l (e - v_l + h_l)$, $\tilde{v}_l := v_l - h_l + (\tilde{e}-e) \ge 0$, and $\tilde{W}_j := \{l \in [M] : \tilde{v}_l \le j\}$. If $\tilde{t}$ is lossless ($\chi(\tilde{t}) = M$), then the upstairs carries $\tilde{c}_j \in \mathbb{Z}[i]^{2^{n+k}}$ satisfy
     $$\chi(\tilde{c}_j) = |\tilde{W}_j| \qquad \text{and} \qquad \Phi_\varphi \tilde{c}_j = \varpi^{-j + \tilde{e} - e}\sum_{l \in \tilde{W}_j} \beta_l r_l \qquad \forall j \in \{0,\dots,\tilde{e}\}.$$

## Description

(1) Since $\mathbf{1}_k \in \mu_4^{2^k}$ is an unnormalised stabilizer state (`S0144`) and $f = \Phi_{\mathbf{1}_k}\tilde{f}$, `S1320`(1) gives $\chi(f) \le \chi(\tilde{f})$. Moreover, since $f(x) \in \{0,1\}$ and $\tilde{f}(x,a) \in \{0,1\}$, at each $x \in \mathrm{supp}(f)$ there is a unique $a(x) \in \mathbb{F}_2^k$ with $\tilde{f}(x,a(x)) = 1$, so $2^k b_z(x) = (-1)^{z\cdot a(x)}$ on $\mathrm{supp}(f)$ and $0$ outside.

(2) By `S0164` applied to $\tilde{t} \in \{0,1\}^{2^{n+k}} \subset \mathbb{Z}[i]^{2^{n+k}}$, every upstairs carry $\tilde{c}_j = \varpi^{-j}\sum_{l \in \tilde{W}_j} \tilde{\beta}_l \tilde{s}_l$ (where $\tilde{\beta}_l = \varpi^{\tilde{e}-e}\beta_l / \sigma_l \in \mathbb{Z}[i]$ has $v_\varpi(\tilde{\beta}_l) = \tilde{v}_l$) belongs to $\mathbb{Z}[i]^{2^{n+k}}$. Applying $\Phi_\varphi$ term-by-term with $\Phi_\varphi \tilde{s}_l = \sigma_l r_l$ yields $\Phi_\varphi \tilde{c}_j = \varpi^{-j+\tilde{e}-e}\sum_{l \in \tilde{W}_j} \beta_l r_l$. Whenever $\chi(\tilde{t}) = M$, `S0165`(2) applied to the $M$-term rank-attaining decomposition of $\tilde{t}$ gives $\chi(\tilde{c}_j) = |\tilde{W}_j|$ for all $0 \le j \le \tilde{e}$; in the unit-scalar case $h_l \equiv 0$, $\tilde{W}_j = W_j$ and $\Phi_\varphi \tilde{c}_j = c_j$, so `S1320`(1) and `S0165`(2) for $c$ directly sandwich $|W_j| = \chi(c_j) \le \chi(\tilde{c}_j) \le |W_j|$. $\square$

## Evidence

Proved in `attacks/round30-structure/26-general-lossless-lifts.md` (Proposition 3.1).

**Referee Note (`31-referee26-off-support-lifts.md`):** In general $h_l = v_\varpi(\sigma_l)$ ranges in $\{0, 1, \dots, 2k\}$ (`S1320`(1)).

## History

- 2026-10-14 created in round 30 by Agent 5 (Route 26).
- 2026-10-14 refereed Correct by round 30 route 31 (attacks/round30-structure/31-referee26-off-support-lifts.md Section 1.4). Status set to refereed.
- 2026-10-31 Edge S0165 re-pointed to S4212: clause 2 cites part (2), unchanged and same label; see attacks/round36-referee/Y5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
