---
id: S41125
aliases: [S41125]
kind: proposition
title: exact-optimal chain barrier refuting universal SC(eta) on W_m and W_a (x) W_m, exact-size m^2/4 saturation of BJ^(4), and odd-parity canonicalization (non-NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0301, S0318, S0319, S36780, S38680, S40841]
assumes: []
concludes: []
related: [S0339, S40802, S40803, S40841, S41040, S41121, S41124]
proofs: [attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md]
referees: [attacks/round62-dicke-beyond-32-25/22-referee-19.md]
superseded_by:
tags: [W-state, second-layer, exact-optimality, coordinate-support, junk-excess, barrier, construction, canonicalization, non-NORM-BASED, round62]
lean:
statement_sha: 8ea4a09b6257752c
---

## Statement

All parts of this proposition are completely **non-NORM-BASED** (pure linear algebra). For a stabilizer state $w$ with support $A_w = a_w + V_w$ ([[S36780]]) on disjoint blocks $A, R$, write $I_w^A := \{i \in A : e_i \in \pi_A(A_w)\}$, $\pi_w^A := \dim \pi_A(V_w)$, $\Delta_w^A := \pi_w^A - \max(|I_w^A| - 1, 0)$, and $C(\pi_A(V_w)) := \{i \in A : \exists v \in \pi_A(V_w),\, v_i = 1\}$ (omitting the superscript when $R = \emptyset$).
- (a) *(Exact optimal chain decomposition $T_{\mathrm{chain}}(m)$ of $W_m$ — unconditional disproof of universal `SC(\eta)` on layer-1 exact optima.)* For every integer $m \ge 4$, $W_m$ admits an exact optimal decomposition $T_{\mathrm{chain}}(m)$ of size $|T_{\mathrm{chain}}(m)| = \lceil m/2 \rceil = \chi(W_m)$ in which every term satisfies $\Delta_w \le 1$ and $\dim V_w \le 2$, yet
  $$\frac{1}{|T_{\mathrm{chain}}(m)|}\sum_{w \in T_{\mathrm{chain}}(m)} |C(V_w)| \ = \ \begin{cases} \frac{m}{2} + 2 - \frac{2}{m} > \frac{m}{2} & \text{if } m \text{ is even,} \\[4pt] \frac{m^2 + 2 m - 3}{2(m + 1)} > \frac{m - 1}{2} & \text{if } m \text{ is odd.} \end{cases}$$
- (b) *(Exact-size $\lceil a/2 \rceil \lceil m/2 \rceil$ layer-2 separation of `SC(\eta)` from `BJ^{(4)}`.)* For all integers $a, m \ge 4$, $T := T_{\mathrm{chain}}(a) \otimes T_{\mathrm{chain}}(m)$ is a linearly independent decomposition of $W_a \otimes W_m$ of exact size $\lceil a/2 \rceil \lceil m/2 \rceil$ ($= \frac{a m}{4}$ for even $a, m$) in which every term satisfies $\Delta_w^A \le 1$ and $\Delta_w^B \le 1$, yet simultaneously
  $$\frac{1}{|T|}\sum_{w \in T} |C(\pi_A(V_w))| \ > \ \frac{a - 1}{2} \qquad \text{and} \qquad \frac{1}{|T|}\sum_{w \in T} |C(\pi_B(V_w))| \ > \ \frac{m - 1}{2}.$$
  In particular, if $\gamma(a, m) = a m / 4$ for even $a, m$, universal sublinear average coordinate support fails even on exact optimal decompositions of $W_a \otimes W_m$ for every $\eta > 0$.
- (c) *(Pure-junk excess at layer-1 exact optimality and exact-size $m^2 / 4$ saturation of `BJ^{(4)}`.)*
  1. For every integer $r \ge 1$: $W_{6 r}$ admits an exact optimal decomposition (size $3 r$) in which $\frac{1}{3}$ of all terms satisfy $I_w = \emptyset$ and $\Delta_w = 1$, and another exact optimal decomposition (size $3 r$) in which $\frac{2}{3}$ of all terms satisfy $\dim V_w = 4$; and $W_{10 r}$ admits an exact optimal decomposition (size $5 r$) in which $\frac{1}{5}$ of all terms satisfy $I_w = \emptyset$ and $\Delta_w = 2$.
  2. For every integer $r \ge 1$ and $m = 18 r$, $W_m \otimes W_m$ admits a linearly independent decomposition $T$ of exact size $K = m^2 / 4$ in which $\frac{2}{27} K = 6 r^2$ terms satisfy $I_w^A = \emptyset$ and $\Delta_w^A = 4$ (and $\frac{4}{81} K = 4 r^2$ terms satisfy both $\Delta_w^A = 4$ and $\Delta_w^B = 4$ simultaneously). Thus at exact size $m^2 / 4$, universal bounded-junk-excess fails for every constant floor $c_{\mathrm{fl}} < 4$ and tightly saturates the floor $c_{\mathrm{fl}} = 4$ of [[S40841]].
- (d) *(Exact-optimality odd-parity canonicalization.)* For every integer $a \ge 1$, every nonzero vector $\Phi$ on a disjoint register $R$, and every exact optimal decomposition $T$ of $W_a \otimes \Phi$, no term $w \in T$ satisfies $\pi_A(A_w) \subseteq \mathrm{Even}_A$; moreover, applying $\Pi_{\mathrm{odd}}^A := \frac{1}{2}(I - \bigotimes_{i \in A} Z_i)$ termwise yields an exact optimal decomposition $T'$ ($|T'| = |T|$) in which every term $w' \in T'$ satisfies $\pi_A(A_{w'}) \subseteq \mathrm{Odd}_A$ (hence $\pi_{w'}^A \le a - 1$ and every $v \in \pi_A(V_{w'})$ has even weight), while keeping $I_{w'}^A = I_w^A$, $\pi_{w'}^A \le \pi_w^A$, $\Delta_{w'}^A \le \Delta_w^A$, and $C(\pi_A(V_{w'})) \subseteq C(\pi_A(V_w))$.

## Description

Complements the near-optimal staircase barrier [[S41040]] and the exact-optimality dimension caps [[S41121]](b) by testing exact optimality directly. In (a), telescoping a single junk vector $j_r = \sum_{i=1}^{2r+1} e_i$ across dimension-2 flats $F_r = \{e_{2r}, e_{2r+1}, j_{r-1}, j_r\}$ with phases $(-1)^{(r-1) x_1}$ builds an exact optimal decomposition $T_{\mathrm{chain}}(m)$ of $W_m$ with $\Delta_w \le 1$ yet linear average coordinate support $> \frac{m-1}{2}$; part (b) tensors it to exact size $a m / 4$ on $W_a \otimes W_m$, sharply separating `SC(\eta)` ([[S40803]]) from `BJ^{(4)}` ([[S40841]]) and proving only existential forms of `SC(\eta)` can hold at exact optimality. Part (c) shows exact layer-1 optima permit pure-junk $\Delta_w = 2$ ($W_{10r}$, cancelling a $2$-flat of $4$ junk points from three $O_3$'s and a pair) and $\dim V_w = 4$ ($W_6 = \frac{1}{2} u_5|0\rangle + \frac{1}{2} v_5|0\rangle + (|e_6\rangle - |1^5 0\rangle)$), and inserting $T_{\mathrm{opt}}^{(5)}(W_6)$ into one block step of [[S0319]] produces an exact-size $m^2/4$ linearly independent decomposition of $W_{18r} \otimes W_{18r}$ with $\frac{2}{27} K$ terms at $I_w^A = \emptyset, \Delta_w^A = 4$ (upgrading [[S40802]](b.1)'s $\Delta_w^A = 3$ and saturating $c_{\mathrm{fl}} = 4$). Part (d) refines [[S38680]](3) for $\Pi_{\mathrm{odd}}^A$ to record simultaneous monotonicity of $\pi_w^A, \Delta_w^A, C(\pi_A(V_w))$ and invariance of $I_w^A$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md`, Section 1.6 (Proposition 1.6).

## History

- 2026-11-25 created in round 62 (wave 4) by line 19.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
