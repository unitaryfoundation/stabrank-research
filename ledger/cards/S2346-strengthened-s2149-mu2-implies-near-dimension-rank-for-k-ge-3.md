---
id: S2346
kind: theorem
title: "Conditional near-dimension stabilizer rank lower bound for all k >= 3 under S2149 at mu_0 = 2"
status: deprecated
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S0052, S0065, S0620, S1620, S1920, S2102, S2140, S2142, S2241, S2242, S2243, S2244, S2342, S2343, S2345]
assumes: [S2149]
concludes: [S0622, S0023]
related: [S4062, S4063]
proofs: [attacks/round31-argon/03-dicke-code-merging-multiplicity.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke-state, stabilizer-rank, conditional-reduction, S2149, near-dimension-bound]
superseded_by: S4062
statement_sha: b2b19403a57908a5
---

## Statement

Assume the $\mu_0 = 2$ instance of the high-deep multiplicity-truncation conjecture S2149: for fixed $k \ge 3$ and $\delta > 0$, any stabilizer decomposition of $D^n_k$ with shallow threshold $e_{\mathrm{sh}} = 0$ and dimension cutoff $T_* = a_2 - 1 + \lceil 5k/2 \rceil$ satisfies
$$
h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}.
$$
Then for **every** integer $k \ge 3$, the exact stabilizer rank $\chi(D^n_k)$ satisfies the explicit finite-$n$ lower bound
$$
\chi(D^n_k) \ge |L| \ge \frac{\delta \binom{n}{k}}{D_k\bigl(a_2 - 1 + \lceil 5k/2 \rceil\bigr)},
$$
where $a_2 = O(k \log n)$ is the $N=2$ threshold of S0052 and $D_k(T) = \sum_{j=0}^{\lfloor k/2 \rfloor} \binom{k}{2j}\binom{T-k+j}{j} \le 2^{k-1}\binom{T}{\lfloor k/2 \rfloor}$. Consequently,
$$
\chi(D^n_k) = \Omega_{k,\delta}\!\left(\frac{n^k}{(\log n)^{\lfloor k/2 \rfloor}}\right) \qquad \text{for every } k \ge 3,
$$
which for $k = 3$ gives $\chi(D^n_3) = \Omega_\delta\bigl(n^3 / \log n\bigr)$ and for $k = 4$ gives $\chi(D^n_4) = \Omega_\delta\bigl(n^4 / (\log n)^2\bigr)$.

## Proof / Evidence

Fix $e_{\mathrm{sh}} = 0$ and $T_* := a_2 - 1 + \lceil 5k/2 \rceil$, where $a_2 = O(k \log n)$ is the $N=2$ threshold from S0052. Let $t = \mathbf{1}_{W_k} = \sum_{l \in L} c_l s_l + \sum_{l \in H} c_l s_l$ be an optimal stabilizer decomposition of $D^n_k$ of rank $r = |L| + |H| = \chi(D^n_k)$, with $L = \{l : \dim A_l \le T_*\}$ and $H = \{l : \dim A_l > T_*\} = \{l : \dim A_l \ge a_2 + \lceil 5k/2 \rceil\}$.

Partition $H = H_{\mathrm{sh}} \sqcup H_{\mathrm{deep}}$ where $H_{\mathrm{sh}} = \{l \in H : e_l \le 0\}$ and $H_{\mathrm{deep}} = \{l \in H : e_l \ge 1\}$. By Theorem S2343 (applied with $e_{\mathrm{sh}} = 0$), there exist modified coefficients $\{\tilde{c}_l\}_{l \in H_{\mathrm{deep}}}$ on the **exact same original high pieces** $\{s_l\}_{l \in H_{\mathrm{deep}}}$ such that:
1. $\tilde{c}_l \in \varpi^{-2} R$ for all $l \in H_{\mathrm{deep}}$;
2. $\sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l s_l(x) = \sum_{l \in H_{\mathrm{deep}}} c_l s_l(x)$ for every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$;
3. No auxiliary low intersection flats are created ($\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, 2, T_*) = \emptyset$).

Therefore, on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, the high sum $\sum_{l \in H_{\mathrm{sh}}} c_l s_l(x) + \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l s_l(x)$ has all coefficients in $\varpi^{-2} R$, which corresponds to $e_* = 2$ and $N_{\mathrm{eff}} = \lfloor 2/2 \rfloor + 2 = 3$ (or $N_{\mathrm{eff}} = 2$ after dividing by $\varpi^{-2} = -i/2$, i.e., $2 \tilde{c}_l \in R$), and every flat $A_l$ ($l \in H$) has dimension $\ge T_* + 1 = a_{N_{\mathrm{eff}}} + \lceil 5k/2 \rceil$.

Applying Theorem S2345(1) with $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, 2, T_*) = \emptyset$ and $E_{\mathrm{ov}} = \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ yields
$$
\binom{n}{k} \le |L| D_k(T_*) + h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k).
$$
Substituting the hypothesis $h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) \le (1-\delta)\binom{n}{k}$ gives $\delta \binom{n}{k} \le |L| D_k(T_*)$, and therefore
$$
\chi(D^n_k) \ge |L| \ge \frac{\delta \binom{n}{k}}{D_k(T_*)}.
$$
Since $T_* = O_k(\log n)$ and $D_k(T_*) = \Theta_k\bigl(T_*^{\lfloor k/2 \rfloor}\bigr) = O_k\bigl((\log n)^{\lfloor k/2 \rfloor}\bigr)$ by S2140 while $\binom{n}{k} = \Theta_k(n^k)$, we obtain
$$
\chi(D^n_k) = \Omega_{k,\delta}\!\left(\frac{n^k}{(\log n)^{\lfloor k/2 \rfloor}}\right).
$$

## Obstructions / Notes

- **Major improvement over S2244:** In S2244, replacing the deep sum on 2-cells introduced $\binom{|H_{\mathrm{deep}}|}{2} \le r^2/2$ pairwise intersection pieces, which turned the linear inequality in $r$ into a quadratic inequality $\binom{n}{k} \le (r + r^2/2) D_k(T_*) + h_{E_{\mathrm{ov}}}(k)$ (giving only $\sqrt{n^k / (\log n)^{\lfloor k/2 \rfloor}}$ and leaving $A_l \cap A_{l'}$ of uncontrolled dimension). Because S2343 eliminates the $\binom{m}{2}$ blowup completely, the linear dependence on $|L| \le r$ is preserved intact, yielding the full $n^k / (\log n)^{\lfloor k/2 \rfloor}$ lower bound for **every** $k \ge 3$ directly from the $\mu_0 = 2$ case of S2149.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X4.md`): Overclaimed. The proof gives S0041's $D_k$, Hilbert $h$, rate $(n/\log n)^k$. The sealed $D_k$ and the rate $(\log n)^{\lfloor k/2\rfloor}$ are extra. S2149 does not imply the sealed hypothesis. |
- 2026-10-30 attacks/round35-repair/W3-D-report.md: Overclaimed (X4). Correct form S4062, rate $(n/\log n)^k$. S2149 does not imply its hypothesis, so the reduction lapses; S4063 with S3221 replaces it.
