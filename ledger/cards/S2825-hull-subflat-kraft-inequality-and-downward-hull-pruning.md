---
id: S2825
aliases: [S2825]
kind: theorem
title: "Hull-subflat Kraft inequality, Sinha-Lovitz outside-subflat sparsity, and downward-induction hull pruning without exponential side conditions"
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S2142, S2303, S2820, S2824]
related: [S0023, S0045, S0338, S0351, S2149, S2826, S4142]
proofs: [attacks/round31-argon/27-layer-hull-compression-k2-k3.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [Dicke, layer-hull, kraft-inequality, downward-induction, sinha-lovitz, outside-layer-vanishing]
superseded_by: S4142
statement_sha: 46cf3803c0217d54
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition on $\mathbb{F}_2^n$ ($k \ge 2$), fix a low-dimension threshold $T_* \ge 1$, let $L = \{l \in [M] : \dim A_l \le T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H = [M] \setminus L$. Let $T \subseteq H$ be any non-empty subset such that $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, and let $A_T = \bigcap_{l \in T} A_l$ have $k$-layer hull $A_T^{(k)} = \mathrm{aff}(A_T \cap \Lambda_k)$ of dimension $d_T^{(k)} := d^{(k)}(A_T)$.

1. **(Automatic Hull Flat-Closure and Outside-Subflat Kraft / Sinha–Lovitz Inequality):** Fix $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \subseteq A_T^{(k)}$. Then:
   - for every $l' \in H \setminus T$, $x_0 \in A_T^{(k)} \setminus A_{l'}$, so $A_T^{(k)} \not\subseteq A_{l'}$ and $\mathrm{codim}_{A_T^{(k)}}(A_T^{(k)} \cap A_{l'}) \ge 1$;
   - $g_T^H(x_0) = \sum_{l \in T} c_l \tau_l(x_0) = 1 \ne 0$, so the cell non-vanishing indicator $P_T^{\ne 0}|_{A_T^{(k)}} : A_T^{(k)} \to \mathbb{F}_2$ (`S2142`) is non-zero of degree $r \le 3|T|$;
   - if $d_T^{(k)} \ge k + 1 + 3|T|$, then by `S2824` there exists a codimension-$(k+1)$ pivot-pinned subflat $F_* := F_{I_+}(A_T^{(k)}) \subseteq A_T^{(k)} \setminus \Lambda_k$ of dimension $d_T^{(k)} - (k + 1)$ with $F_* \cap \Lambda_k = \emptyset$ on which $P_T^{\ne 0}|_{F_*}$ has density $\ge \max(2^{-3|T|}, 2^{-12\sqrt{|T|\log_2(2|T|)}})$, forcing the Outside-Subflat Kraft Inequality:
     $$\sum_{\substack{l' \in H \setminus T \\ F_* \cap A_{l'} \ne \emptyset}} 2^{-\mathrm{codim}_{F_*}(F_* \cap A_{l'})} \ge \max\!\left(2^{-3|T|},\; 2^{-12\sqrt{|T|\log_2(2|T|)}}\right) - |L| \cdot 2^{T_* - (d_T^{(k)} - k - 1)}.$$

2. **(Downward-Induction Hull Pruning Without Exponential Side Conditions):** Fix $\mu_0 \ge 1$ and define for $1 \le m \le \mu_0 + 1$:
   $$d_{\mathrm{cut}}^{\mathrm{hull}}(m) := T_* + (\mu_0 - m + 1)(k + 1) + \frac{3}{2}(\mu_0 - m + 1)(\mu_0 + m) + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 1\big).$$
   Suppose $T \subseteq H$ ($1 \le |T| \le \mu_0$) has $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, and every superset $T' \supsetneq T$ in $H$ meeting $(A_T^{(k)} \setminus \Lambda_k) \setminus U_{\le T_*}$ satisfies $\dim(A_{T'} \cap A_T^{(k)}) \le d_{\mathrm{cut}}^{\mathrm{hull}}(|T| + 1)$. Then
   $$d^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{hull}}(|T|).$$
   In particular, if every active cell $T \subseteq H$ with $|T| = \mu_0 + 1$ and $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ satisfies $d^{(k)}(A_T) \le T_*$ (or is absorbed into $U_{\le T_*}$), then by downward induction from $m = \mu_0$ to $m = 1$, every active cell $T \subseteq H$ ($1 \le |T| \le \mu_0$) with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ satisfies $d^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{hull}}(|T|) = O_{\mu_0, k}(\log(n M))$.

## Description

Upgrades `S2422` and `S2545` by restricting any active cell $C_T^H$ meeting $\Lambda_k \setminus U_{\le T_*}$ to a codimension-$(k+1)$ pivot-pinned subflat $F_* = F_{I_+}(A_T^{(k)}) \subseteq A_T^{(k)} \setminus \Lambda_k$ (`S2824`). Because $F_* \cap \Lambda_k = \emptyset$, the target $\mathbf{1}_{\Lambda_k}$ vanishes identically on $F_*$, completely eliminating the $\Lambda_k$-puncture term $D_k(d)$ and the side condition $2^{d - 3|T| - 1} > D_k(d)$ of `S2422(2)`.

## Evidence

Proved in `attacks/round31-argon/27-layer-hull-compression-k2-k3.md` (§5, Theorem 5.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N11.md`, under this card.

## History

- 2026-10-22 created in Round 31 Wave 2 by Agent 27.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N11.md`): Wrong. "In particular" fails at $n=18$, $k=2$, $M=171$, $T_*=\mu_0=1$: the only active cell is $\mathbb{F}_2^{18}$, hull dimension $17>d^{\mathrm{hull}}_{\mathrm{cut}}(1)=16$. Clause 1 and the first implication of clause 2 stan
- 2026-10-30 attacks/round36-referee/Z7-report.md: the In particular sentence fails at $n=18$, $k=2$ (attacks/round36-referee/referee-N11.md); clause 1 and the first implication are S4142.
