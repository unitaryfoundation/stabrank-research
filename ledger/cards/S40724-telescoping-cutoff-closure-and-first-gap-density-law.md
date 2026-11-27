---
id: S40724
aliases: [S40724]
kind: theorem
title: telescoping-cutoff closure and first-gap density law - a first gap Delta forces a closing prefix of size Delta^(2-o(1)) vanishing on Y with N and reaching pi_u^B - O(log K) (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S35820, S36660, S36780, S36820, S37300, S40400, S40401, S40406, S40721, S40722]
assumes: []
concludes: []
related: [S40407, S40525, S40725]
proofs: [attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md]
referees: [attacks/round62-dicke-beyond-32-25/12-referee-09.md]
superseded_by:
tags: [closure, Lagrangian-distance, directional, zero-sum, density, NORM-BASED]
lean:
statement_sha: f51b3b3db39d07fb
---

## Statement

(a) *(Full Lagrangian metric $\delta$)* In the setting of [[S40401]] ($B = \bigsqcup_{r=1}^J B_r$, $\phi \equiv 0$ on $Y = \bigcup_{r=1}^J Y_{B_r}$, zero-sum-free $(T, c)$ of size $K = |T|$), let $u \in T$, let $I' \subseteq B$ be an information set of $\pi_B(V_u)$ ($I'_r = I' \cap B_r$), and let $\rho \ge 0$ be an integer with $N = B(u, \rho)$ ($n = |N|$) satisfying $\rho \le \pi_u^B - J - \lfloor \log_2 n \rfloor - 2$. Put $H^*(m) = \lfloor \Lambda(m) + \log_2 K \rfloor + 2$ ($1 \le m \le K$), and order $T \setminus N = \{w_1, \dots, w_M\}$ with $1 \le d_1 \le \dots \le d_M$ where $d_j = \delta(u, w_j) - \rho$ ($d_0 = 0$). Then $M \ge 1$ and there exists $m_* \in \{1, \dots, M\}$ such that:
(1) $\sum_{w \in N \cup \{w_1, \dots, w_{m_*}\}} c_w w \equiv 0$ on $\bigcup_{r=1}^J Y_{I'_r}$;
(2) $d_{k+1} - d_k \le H^*(m_* - k)$ for every $k \in \{0, 1, \dots, m_* - 1\}$;
(3) in particular, $d_1 \le H^*(m_*)$ (so $B(u, \rho + \Delta) = B(u, \rho)$ for $\Delta \ge 1$ forces $m_* \ge \Delta^2 2^{-C\sqrt{\log_2(2 K)}}$ for an absolute constant $C > 0$);
(4) $\rho + d_{m_*} \ge \pi_u^B - J - \lfloor \log_2(n + m_*) \rfloor - 1 \ge \pi_u^B - J - \lfloor \log_2 K \rfloor - 1$.
(b) *(Symmetric directional metric $d_B^{L_0}$)* Under the hypotheses of [[S40722]] (with $t_K$-good $L_0$, $x \in T$, information set $B' \subseteq B$ of $X_B(M_x)$, $N = B_{\mathrm{dir}}(x, \rho)$ with $\rho \le \widetilde{\pi}_x^B - J - \lfloor \log_2 n \rfloor - t_K - 1$, $d_j = d_B^{L_0}(x, w_j) - \rho \ge 1$, and $H_{\mathrm{dir}}^*(m) = \lfloor \Lambda(m) + \log_2 K \rfloor + 4 t_K$), the exact same conclusions (1)–(4) hold with $B'$ in place of $I'$, $H_{\mathrm{dir}}^*$ in place of $H^*$, and $\widetilde{\pi}_x^B - J - \lfloor \log_2(n + m_*) \rfloor - t_K$ in (4).

## Description

Sharpens single-annulus closure ([[S40401]], [[S40722]]) by peeling Lemma Q ([[S36820]]) / Block-Directional Lemma Q ([[S40406]]) top-down over all prefix cutoffs $k < m$: whenever $d_{k+1} - d_k > H^*(m - k)$, all $m - k$ outer terms are eliminated simultaneously on every codimension-$2$ face of $\bigcup_r Y_{I'_r}$, preserving vanishing of the prefix on $\bigcup_r Y_{I'_r}$ without needing a radius bound on $d_m$. Because the loop cannot reach $m = 0$ ([[S40400]]), it stops at a minimal closing prefix of size $m_* \ge 1$ whose first gap obeys $d_1 \le H^*(m_*)$ and whose outer radius reaches the budget boundary $\pi_u^B - O(\log K)$. Shows that a single term cannot balance $N$ on $Y_{I'}$ at distance $\Delta \gg 1$, while [[S40725]] proves that this full telescoping hierarchy still admits sparse stabilizer-Lagrangian configurations with no dense clusters above $O(N/\Lambda(K))$. NORM-BASED via [[S36820]] / [[S40406]] / [[S2303]](2).

## Evidence

`attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md`, Section 1.5 (Theorem 1.5).

## History

- 2026-11-25 created in round 62 (wave 2) by line 09.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
