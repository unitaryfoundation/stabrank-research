---
id: S2961
aliases: [S2961]
kind: theorem
title: "Deeper-subflat zero-Lambda_k-obstruction Reed-Muller law and phantom-vacuum degree drop inside E_ker^(0)(x_0)"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S2142, S2240, S2303, S2341, S2421, S2545, S2620, S2621, S2622, S2760, S2761, S2762, S2781, S2782, S2960]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2962, S2963, S2964, S2965]
proofs: [attacks/round31-argon/34-singleton-pinning-downward-cascade.md]
referees: []
tags: [Dicke, singleton-pinning, deeper-subflat, phantom-cluster, reed-muller, sinha-lovitz, kraft-inequality]
superseded_by: S3854
statement_sha: 5b58b5839e3fb6eb
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with arbitrary non-zero complex coefficients $c_l \in \mathbb{C} \setminus \{0\}$. Fix $T_* \ge 0$, and let $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = [M] \setminus L$, and $U_{\le T_*} = \bigcup_{l \in L} A_l$. For any non-empty $S \subseteq H$ and any non-empty affine subflat $F \subseteq A_S$, let $\rho_S(F) := \dim_{\mathbb{C}} \mathrm{span}\{\tau_l|_F : l \in S\} \le |S|$ and define the hybrid uncertainty exponent (`S2620`, `S2781`, `S2782`):
$$b^*(S, F) := \begin{cases} 0 & \text{if } |S| = 1, \\ 2 & \text{if } |S| = 2, \\ \min\big(2(\rho_S(F) - 1) + r_{\lambda,\mathrm{rel}}(S, F),\; 12\sqrt{\rho_S(F)\log_2(2\rho_S(F))}\big) \le b^*(|S|) := \min\big(3(|S| - 1),\; 12\sqrt{|S|\log_2(2|S|)}\big) & \text{if } |S| \ge 3. \end{cases}$$
Suppose $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ is an active in-layer cell point, and let $E_0 := E_{\ker}^{(0)}(x_0) \subseteq A_T$ have dimension $d_0 := \dim E_0$ (the identical statements hold for $E_0 = E_{\mathrm{pair}}^{(0)}(x_0)$ with $\mathrm{Ref}_H(A_T, x_0)$ replaced by $\mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T))$). Then:

1. **(Base-Level Forced Non-Vanishing and Singleton-Overhead Refining Kraft Law on $E_0$):** On $E_0$, $g_T^H(x_0) = 1 \ne 0$ and $E_0 \cap \Lambda_k = \{x_0\}$ (`S2761(2)`), so $P_{T, E_0}^{\ne 0}(y) := \mathbf{1}_{g_T^H(y) \ne 0}$ is non-zero at $x_0$ and supported inside $\{x_0\} \cup (E_0 \cap U_{\le T_*}) \cup \bigcup_{l' \in \mathrm{Ref}_H(A_T, x_0)} (E_0 \cap A_{l'})$. Consequently:
   $$2^{d_0 - b^*(T, E_0)} \le \big|\mathrm{supp}\big(P_{T, E_0}^{\ne 0}\big)\big| \le 1 + |L| \cdot 2^{\min(d_0, T_*)} + \sum_{\substack{l' \in \mathrm{Ref}_H(A_T, x_0) \\ E_0 \cap A_{l'} \ne \emptyset}} 2^{d_0 - c_{E_0}(A_{l'})},$$
   $$\sum_{\substack{l' \in \mathrm{Ref}_H(A_T, x_0) \\ E_0 \cap A_{l'} \ne \emptyset}} 2^{-c_{E_0}(A_{l'})} \ge 2^{-b^*(T, E_0)} - \frac{1 + |L| \cdot 2^{\min(d_0, T_*)}}{2^{d_0}} \ge 2^{-b^*(|T|)} - \frac{1 + |L| \cdot 2^{\min(d_0, T_*)}}{2^{d_0}}.$$

2. **(Deeper-Subflat Total $\Lambda_k$-Emptiness and Zero-In-Layer-Overhead Kraft Law for All $T' \supsetneq T$):** For every proper superset $T' \supsetneq T$ in $H$ with $E_{T'} := E_0 \cap A_{T'} \ne \emptyset$ ($d_{T'} := \dim E_{T'}$), `S2761(3)` gives $E_{T'} \cap \Lambda_k = \emptyset$, so $\mathbf{1}_{\Lambda_k}(y) = 0$ on all of $E_{T'}$ and $g_{T'}^H(y) = 0$ identically on $(E_{T'} \cap C_{T'}^H) \setminus U_{\le T_*}$. Thus $\mathrm{supp}(P_{T', E_{T'}}^{\ne 0}) \subseteq (E_{T'} \cap U_{\le T_*}) \cup \bigcup_{l'' \in \mathrm{Ref}_H(A_{T'}, x_0)} (E_{T'} \cap A_{l''})$ has zero $\Lambda_k$ contribution, and whenever $g_{T'}^H|_{E_{T'}} \not\equiv 0$:
   $$2^{d_{T'} - b^*(T', E_{T'})} \le \big|\mathrm{supp}\big(P_{T', E_{T'}}^{\ne 0}\big)\big| \le |E_{T'} \cap U_{\le T_*}| + \sum_{\substack{l'' \in \mathrm{Ref}_H(A_{T'}, x_0) \\ E_{T'} \cap A_{l''} \ne \emptyset}} 2^{d_{T'} - c_{E_{T'}}(A_{l''})},$$
   $$\sum_{\substack{l'' \in \mathrm{Ref}_H(A_{T'}, x_0) \\ E_{T'} \cap A_{l''} \ne \emptyset}} 2^{-c_{E_{T'}}(A_{l''})} \ge 2^{-b^*(T', E_{T'})} - |L| \cdot 2^{\min(d_{T'}, T_*) - d_{T'}} \ge 2^{-b^*(|T'|)} - |L| \cdot 2^{\min(d_{T'}, T_*) - d_{T'}}.$$

3. **(Phantom-Vacuum Cancellation and Relative-Degree Drop When $g_{T'}^H|_{E_{T'}} \equiv 0$):** Suppose $T' \supsetneq T$ satisfies $g_{T'}^H|_{E_{T'}} \equiv 0$ identically on $E_{T'} = E_0 \cap A_{T'} \ne \emptyset$. Then:
   - **(a) Complementary Cluster Locking:** $g_{T' \setminus T}^H(y) = -g_T^H(y)$ for all $y \in E_{T'}$, so $\rho(g_T^H|_{E_{T'}}) \le \min(\rho_T(E_{T'}), \rho_{T' \setminus T}(E_{T'})) \le \min(|T|, |T' \setminus T|)$, and $g_{T' \setminus T}^H(y) \ne 0$ for all $y \in E_{T'} \cap \mathrm{supp}(P_{T, E_0}^{\ne 0})$. If $|T' \setminus T| = 1$ ($T' = T \cup \{l'\}$), then $g_T^H(y) = -c_{l'}\tau_{l'}(y) \ne 0$ is nowhere zero on $E_0 \cap A_{l'}$.
   - **(b) Vacuum Degree Drop on All Supersets $T'' \supsetneq T'$:** For every proper superset $T'' \supsetneq T'$ in $H$ with $E_{T''} := E_0 \cap A_{T''} \ne \emptyset$, the phantom cluster $T'$ cancels identically on $E_{T''}$ (`S2622(3)`): $g_{T''}^H(y) = g_{T'' \setminus T'}^H(y)$ for all $y \in E_{T''}$. Thus whenever $g_{T''}^H|_{E_{T''}} \not\equiv 0$, its support on $E_{T''}$ satisfies the zero-$\Lambda_k$-overhead Kraft inequality with reduced exponent $b^*(T'' \setminus T', E_{T''}) \le b^*(|T''| - |T'|) < b^*(|T''|)$:
     $$\sum_{\substack{l''' \in \mathrm{Ref}_H(A_{T''}, x_0) \\ E_{T''} \cap A_{l'''} \ne \emptyset}} 2^{-c_{E_{T''}}(A_{l'''})} \ge 2^{-b^*(T'' \setminus T', E_{T''})} - |L| \cdot 2^{\min(d_{T''}, T_*) - d_{T''}} \ge 2^{-b^*(|T''| - |T'|)} - |L| \cdot 2^{\min(d_{T''}, T_*) - d_{T''}}.$$
     In particular, for every 1-step extension $T'' = T' \cup \{l''\}$ ($|T'' \setminus T'| = 1$), $g_{T''}^H(y) = c_{l''}\tau_{l''}(y) \ne 0$ everywhere on $E_{T''}$ ($b^*(1) = 0$), forcing $(E_{T''} \cap C_{T''}^H) \setminus U_{\le T_*} = \emptyset$ and $\sum_{l''' \in \mathrm{Ref}_H(A_{T''}, x_0)} 2^{-c_{E_{T''}}(A_{l'''})} \ge 1 - |L| \cdot 2^{\min(d_{T''}, T_*) - d_{T''}}$.

## Description

Chains singleton Dicke-layer pinning on $E_{\ker}^{(0)}(x_0)$ (`S2761`) and the kernel refinement law (`S2960`) with the valuation-free relative-phase degree bound $3(|T|-1)$ (`S2620`), the two-cell quarter-support law (`S2781`), the hybrid Sinha-Lovitz exponent (`S2782`), and zero-sum phantom cluster cancellation (`S2622(3)`). Because $E_{T'} \cap \Lambda_k = \emptyset$ for every proper superset $T' \supsetneq T$, all deeper subflats $E_{T'}$ inside $E_{\ker}^{(0)}(x_0)$ have zero $\Lambda_k$ overhead, and any deeper subflat where $g_{T'}^H|_{E_{T'}} \equiv 0$ acts as a local vacuum that drops the effective phase count on all further supersets $T'' \supsetneq T'$ from $|T''|$ to $|T'' \setminus T'| = |T''| - |T'|$.

## Evidence

Proved in `attacks/round31-argon/34-singleton-pinning-downward-cascade.md` (Section 2, Theorem 2.1) and verified in `scripts/r31_34_singleton_pinning_cascade_check.py`.

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R10.md`, under this card.

## History

- 2026-10-22: Created and proved in Round 31 Wave 3 by Agent 34.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R10.md`): Wrong. Clause 2 and the 3(b) Kraft lines are false: $E_{T'}$ can meet pieces outside $\mathrm{Ref}_H(A_{T'},x_0)$. Counterexample $n=2$, $k=1$ gives $0\ge\tfrac14$. Clauses 1 and 3(a) hold. |
- 2026-10-30 attacks/round35-repair/W2-D-report.md: Wrong; successors S3854, S3855, S3856; $\mathrm{Ref}_H$ kept only at base level, deeper levels sum over $H\setminus T'$; complex $|T|=2$ uses R10's repair of S2781.
