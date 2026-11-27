---
id: S40722
aliases: [S40722]
kind: theorem
title: Symmetric Multi-Block Directional Closure (Sym-TDAC) and Directional Prim (Theorem DCC) over M-equivalence classes in d_B^(L0) (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36660, S36780, S36820, S40400, S40406, S40603, S40720, S40721]
assumes: []
concludes: []
related: [S40401, S40403, S40407, S40723, S40724, S40727]
proofs: [attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md]
referees: [attacks/round62-dicke-beyond-32-25/12-referee-09.md]
superseded_by:
tags: [W-state, product, closure, directional, multi-block, sign-free, Prim, NORM-BASED]
lean:
statement_sha: 7dbc3eb06c719ca1
---

## Statement

Let $B_1, \dots, B_J$ be pairwise disjoint finite coordinate sets ($J \ge 1$), $B = \bigsqcup_{r=1}^J B_r$, $R = [N_q] \setminus B$, $Y = \bigcup_{r=1}^J Y_{B_r}$, $\phi : \mathbb F_2^{N_q} \to \mathbb C$ with $\phi \equiv 0$ on $Y$, and $(T, c)$ a zero-sum-free decomposition of $\phi$ into $K = |T|$ stabilizer states with all $c_w \ne 0$. Fix any $t_K$-good Lagrangian $L_0 \le \mathbb F_2^{2|R|}$ for $T$ (as in [[S40721]](b.1), $t_K = \lceil \sqrt{2\log_2(4 K)} \rceil + 1$), and write $M_w = M_w^{L_0}$, $\widetilde{\pi}_w^B = \widetilde{\pi}_w^B(L_0)$, $d_B = d_B^{L_0}$, $B_{\mathrm{dir}}(x, \rho) = \{w \in T : d_B(x, w) \le \rho\}$, and $H_n^{\mathrm{sym}} = \lfloor \Lambda(K) + \log_2 n \rfloor + 4 t_K$ ($\Lambda$ of [[S36660]]).
(a) *(Sym-TDAC)* Let $x \in T$, $\rho \ge 0$ an integer, $N = B_{\mathrm{dir}}(x, \rho)$, $n = |N|$. If either
(1) $\mathrm{codim}_{M_x}(\bigcap_{w \in N} M_w) \le \widetilde{\pi}_x^B - J - \lfloor \log_2 n \rfloor - t_K$, or
(2) $\rho \le \widetilde{\pi}_x^B - J - \lfloor \log_2 n \rfloor - t_K - 1$,
then some $v \in T$ satisfies $\rho < d_B(x, v) \le \rho + H_n^{\mathrm{sym}}$.
(b) *(Theorem DCC — Directional Prim)* Let $\bar T_B = \{M_w : w \in T\}$ and $T(\bar S) = \{w \in T : M_w \in \bar S\}$. For any $u \in T$ and integer $k \ge 1$ with
$$\widetilde{\pi}_u^B \ \ge \ k H_K^{\mathrm{sym}}(3 + h_k) + J + \lfloor \log_2 K \rfloor + t_K + 1,$$
there exists $\bar S_k \subseteq \bar T_B$ containing $M_u$ with $|\bar S_k| = k + 1$ and $\mathrm{MST}_{d_B}(T(\bar S_k)) \le k H_K^{\mathrm{sym}}(2 + h_k)$; consequently, some Hermitian Pauli operator whose $X$-part has at least two ones in some block $B_r$ fixes at least $\lceil |T(\bar S_k)|/2 \rceil$ elements of $T$ (in particular, at least $\lceil (k+1)/2 \rceil$ elements of $T$).

## Description

Upgrades Theorem TDAC ([[S40407]]) from a single-centre, single-block star bound to a simultaneous $J$-block sign-free and radius-only closure law in the single symmetric pseudometric $d_B^{L_0} \le \delta$ ([[S40721]]), enabling Prim's algorithm directly over directional $M$-equivalence classes $\bar T_B$.

Proof idea: apply one global Clifford $I_B \otimes C$ sending $L_0 \mapsto \mathcal Z_R$; at any centre $x \in T$, build an information set $I = B' \sqcup B''_1 \sqcup R_1$ of $V_x$ with $|B'| = \widetilde{\pi}_x^B$ and $|R \setminus R_1| = k_x \le t_K - 1$, and apply pure Hadamards $g_x = H^{\otimes(B''_0 \sqcup R_0)}$ to make $x'$ full-support while leaving $B'$ fixed and disturbing $\mathcal Z_R$ on only $k_x$ qubits. This gives the two-sided comparison $d_B(x, w) - 2(t_K - 1) \le \delta_B^\pm(x', w') \le d_B(x, w) + t_K - 1$, allowing [[S40406]] on all codimension-$2$ faces of $\bigcup_r Y_{B'_r}$ and [[S40400]] for extension. Because $d_B$ is a metric on $\bar T_B$ and $\widetilde{\pi}_w^B$ is $1$-Lipschitz, Prim runs verbatim as in [[S40403]], certified by [[S40720]](b.2). NORM-BASED via [[S40406]] ([[S36820]], [[S2303]](2)).

## Evidence

`attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md`, Section 1.3 (Theorem 1.3).

## History

- 2026-11-25 created in round 62 (wave 2) by line 09.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
