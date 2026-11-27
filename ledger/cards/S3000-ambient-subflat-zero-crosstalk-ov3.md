---
id: S3000
slug: ambient-subflat-zero-crosstalk-ov3
title: Ambient relative-phase subflat zero-crosstalk elimination of high-dimension deep 3-cells closing the low-hull high-flat gap
kind: theorem
status: refereed
priority: archived
tags: [Dicke, fixed-k, 3-overlap, zero-crosstalk, ambient-subflat, smith-normal-form, round31]
uses: [S0001, S0047, S0100, S0420, S2240, S2260, S2343, S4060, S4080, S4170]
related: [S0023, S0045, S0351, S0622, S2803, S2804, S2805, S2801]
proofs: [attacks/round31-argon/36-leader-pair-absorption-k3-k5.md]
created: 2026-10-22
date: 2026-10-22
referees: [attacks/round35-repair/referee-R11.md]
statement_sha: 1b1c9980022cbdc4
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix $e_{\mathrm{sh}} \ge 0$ and $T_* \ge k$, and define $L, H, U_{\le T_*}, H_{\mathrm{sh}}, H_{\mathrm{deep}}$ as in `S2240` and `S2802`. For each triple $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ ($e_1 \ge e_2 \ge e_3 \ge e_{\mathrm{sh}} + 1$) with intersection flat $A_T = A_{l_1} \cap A_{l_2} \cap A_{l_3}$ and each $(b, a) \in \{0, 1\}^2$, define the **ambient relative-phase subflat**
$$A_{T,(b,a)} := \bigl\{x \in A_T : \lambda_{l_1}(x) - \lambda_{l_2}(x) \equiv b \pmod 2,\; \lambda_{l_1}(x) - \lambda_{l_3}(x) \equiv a \pmod 2\bigr\}$$
and $\Omega_{T,(b,a)}^\circ := \Omega_T^\circ \cap A_{T,(b,a)}$. When $\Omega_T^\circ \ne \emptyset$, let $b_{12} \in \{0, 1\}$ be the unique forced leader relative parity on $\Omega_T^\circ$ (`S2801(1)`), write $A_{T,a} := A_{T,(b_{12},a)}$ and $\Omega_{T,a}^\circ := \Omega_{T,(b_{12},a)}^\circ$ for $a \in \{0, 1\}$, and define the **ambient-low 3-cell residual locus**
$$\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*} := \bigsqcup_{T \in \binom{H_{\mathrm{deep}}}{3}} \ \bigsqcup_{\substack{a \in \{0,1\} \\ \dim A_{T,a} \le T_*}} \Omega_{T,a}^\circ.$$
Then:
1. **(Pointwise Indicator Identity Outside $U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$):** For every $T \in \binom{H_{\mathrm{deep}}}{3}$ and $(b,a) \in \{0,1\}^2$, $A_{T,(b,a)} \setminus (U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})) = \Omega_{T,(b,a)}^\circ$, so $\mathbf{1}_{A_{T,(b,a)}}(x) = \mathbf{1}_{\Omega_{T,(b,a)}^\circ}(x)$ holds identically for all $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}}))$.
2. **(Depth-$(e_{\mathrm{sh}}+2)$ High Web Eliminating All Ambient-High 3-Cells):** Supporting the 3-term Smith normal form corrections $\tilde{h}_{T,a}^{\mathrm{amb}}(x) = \sum_{l \in T} (f_{l,T,a} - \tilde{c}_l)\tau_l(x)\mathbf{1}_{A_{T,a}}(x)$ ($f_{l,T,a} - \tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$) on the **ambient subflats** $A_{T,a}$ with $\dim A_{T,a} > T_*$ yields a depth-$\le (e_{\mathrm{sh}}+2)$ high web $\widetilde{G}_H^{(2,3\text{-amb-hi})}$ of flats of dimension $\ge T_* + 1$ that equals $\mathbf{1}_{\Lambda_k}(x)$ at every point outside $U_{\le T_*} \cup (\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}) \cup (\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*})$. In particular, **every** triple $T$ with $\dim A_T \ge T_* + 3$ (or $\dim(A_{l_3} \cap H_{12}^{(b_{12})}) \ge T_* + 2$) is unconditionally eliminated at zero closure cost, even when $\dim F_*(T,a) \le T_*$.
3. **(Unconditional Slicing Bound):** For $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}}+5)\rceil$ and any covers $E_{\mathrm{ov},3}^{\mathrm{amb\text{-}lo}} \supseteq \mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}$ and $E_{\mathrm{ov},4} \supseteq \mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}$, $\binom{n}{k} \le |L| D_k(T_*) + h_{E_{\mathrm{ov},3}^{\mathrm{amb\text{-}lo}}}(k) + h_{E_{\mathrm{ov},4}}(k)$.

## Proof Summary

Because $A_{T,(b,a)} \subseteq A_T$, any $x \in A_{T,(b,a)} \setminus (U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}}))$ has $T \subseteq T_{\mathrm{deep}}(x)$ and $|T_{\mathrm{deep}}(x)| \le 3$, forcing $T_{\mathrm{deep}}(x) = T$ and $x \in \Omega_{T,(b,a)}^\circ$. Supporting $\tilde{h}_{T,a}^{\mathrm{amb}}$ on $A_{T,a}$ instead of $F_*(T,a)$ therefore introduces zero crosstalk outside $U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$, while `S0420` ($s_{\mathbb{R}}(3) = 2$) bounds the coefficients in $\varpi^{-(e_{\mathrm{sh}}+2)} R$ and `S0052` annihilates all pieces with $\dim A_{T,a} > T_*$. See Theorem 2.1 of `attacks/round31-argon/36-leader-pair-absorption-k3-k5.md`.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R11.md`): Minor. Thm 2.1 proves every clause with route's $\Omega_T^\circ=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, which the card omits. Passes the S0052 pairing; no S3261 defect. `uses: S2802` is not a real depende
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2802 entry dropped, edge only per R11; must be done first, since S3876-S3879 rest on S3000.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: S2802 entry dropped, R11 says it is no real dependency; S3908, S3912 rest on S3000(2) and would taint.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801 edge dropped; $b_{12}$ is S2401 on $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, the route's $\Omega_T^\circ$ (R11, S3870); on S2801's in-layer set the lock is false (X1, E6).
- 2026-10-30 attacks/round35-repair/W3-D-report.md: route 36 never names S2346; clause 3 closes the ambient web off the covers in $\mathbb F_2^n$ (R11), which is S4060 at $e=e_{\mathrm{sh}}+2$.
- 2026-10-30 attacks/round36-referee/Z1-report.md: hierarchy and $b_{12}$ are S4080(1), (5).
- 2026-10-30 $k\ge2$: route 36 Theorem 2.1 ends with closure off covers, S4170(3); attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
