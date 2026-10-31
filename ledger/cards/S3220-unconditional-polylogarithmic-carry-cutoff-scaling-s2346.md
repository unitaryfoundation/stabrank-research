---
id: S3220
kind: theorem
title: "Unconditional polylogarithmic carry-cutoff scaling D_k(T_*) = O_k((log n)^k) in component-collapsed deep-pair elimination"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0047, S0052, S2140, S2342, S2343, S2820, S2880]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S4147]
proofs: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, pair-web-exchange, carry-parameter, polylogarithmic-cutoff, referee-synthesis]
superseded_by: S4147
statement_sha: 6f763b5165ac2783
---

## Statement

Let $k \ge 2$ be any fixed integer, let $n \ge k$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be any exact stabilizer decomposition of the Dicke state $|D^n_k\rangle$ on $\mathbb{F}_2^n$. In the Component-Collapsed Spanning-Tree Pair-Web Exchange Theorem (`S2343`, `S2346`, `S2880`) at shallow cutoff $e_{\mathrm{sh}} = 0$:

1. **(Unconditional Polylogarithmic Carry-Cutoff Scaling):**
   The 2-adic carry parameter $a_N := \lceil \log_2 \binom{n}{k} \rceil$ of `S0052` (denoted $a_2$ in fixed-depth reductions) satisfies unconditionally
   $$a_N = \left\lceil \log_2 \binom{n}{k} \right\rceil \le k \lceil \log_2 n \rceil = O_k(\log n),$$
   so the low-dimension flat threshold $T_* := a_N - 1 + \lceil 5k/2 \rceil$ and the degree-$k$ Reed–Muller capacity $D_k(T_*) = \sum_{j=0}^k \binom{T_*}{j}$ satisfy **unconditionally for every fixed $k \ge 2$** (without requiring any bounded-carry hypothesis $a_2 \le C_k$):
   $$T_* \le k \lceil \log_2 n \rceil + \lceil 5k/2 \rceil - 1 = \Theta_k(\log n), \qquad D_k(T_*) \le \sum_{j=0}^k \binom{k\lceil\log_2 n\rceil + \lceil 5k/2\rceil - 1}{j} = \Theta_k\big((\log n)^k\big),$$
   and on the layer-hull / parity-split closure (`S2140`, `S2820`), $\tilde{D}_k(T_*) = D_{\lfloor k/2 \rfloor}(T_*) = \Theta_k\big((\log n)^{\lfloor k/2 \rfloor}\big)$.

2. **(Unconditional Linear-in-$|L|$ Layer Slicing Inequality on $\mathbb{F}_2^n$):**
   With $L = \{l \in [M] : \dim A_l \le T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H_{\mathrm{deep}} = \{l \in [M] \setminus L : v_\varpi(c_l) \le -1\}$, we have unconditionally:
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{\Delta_3(H_{\mathrm{deep}})}(k) \le |L| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k).$$

## Proof

For all $1 \le k \le n$, $\binom{n}{k} \le n^k / k! \le n^k$, so $a_N = \lceil \log_2 \binom{n}{k} \rceil \le \lceil k \log_2 n \rceil \le k \lceil \log_2 n \rceil = O_k(\log n)$. Substituting this into $T_* = a_N - 1 + \lceil 5k/2 \rceil$ gives $T_* = \Theta_k(\log n)$ and $D_k(T_*) = \sum_{j=0}^k \binom{T_*}{j} = \Theta_k((\log n)^k)$ unconditionally for fixed $k$. Claim (2) then follows directly from `S2343`(2) and `S2880`(3) at $e_{\mathrm{sh}} = 0$. $\blacksquare$

## History

- 2026-10-30 attacks/round35-repair/W3-D-report.md: the proof of clause 2 is S2880(3); S2346 is only a name in the preamble. Clause 2 is the true form at $e_{\mathrm{sh}}=0$.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N10.md`): Overclaimed. Clause 2 and the $a_N,T_*,D_k$ bounds hold. $\tilde D_k$ is defined nowhere and unproved; as a layer capacity it is false. |
- 2026-10-30 attacks/round36-referee/Z7-report.md: the $\tilde D_k$ sentence is undefined and false as a capacity (attacks/round36-referee/referee-N10.md), used nowhere; S4147 deletes it and states $c_l\in\mathbb Q(i)$.
