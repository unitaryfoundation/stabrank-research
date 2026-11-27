---
id: S40727
aliases: [S40727]
kind: theorem
title: directional-diversity rigidity and multi-block window shrinking - non-NORM-BASED D_B^avg > ell m / 4300 at all stalls (even above m^(2+eps)) and NORM-BASED D_B^* >= (ell m)^2 K^(-1/2-o(1)) lifting S40523 and S40447 to 4/(3 - 2 alpha) (partly NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S35500, S35821, S36660, S37700, S40523, S40720, S40721, S40722, S40723]
assumes: []
concludes: []
related: [S38018, S38297, S38299, S38683, S38980, S40447, S40604, S40725]
proofs: [attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md]
referees: [attacks/round62-dicke-beyond-32-25/12-referee-09.md]
superseded_by:
tags: [W-tower, directional, stall, rigidity, multi-block, PBIL, TG, lower-bound, NORM-BASED]
lean:
statement_sha: f2b3339f903a8d69
---

## Statement

For a finite set $T$ of $K = |T|$ stabilizer states on disjoint blocks $B = \bigsqcup_{r=1}^J B_r$ and $R$, define its average directional diversity $D_B^{\mathrm{avg}}(T) = \mathbb E_{L_0}[|\{M_w^{L_0} : w \in T\}|]$ (uniform Lagrangian $L_0 \le \mathbb F_2^{2|R|}$, notation of [[S40721]]) and $t_K$-good directional diversity $D_B^*(T) = \min\{|\{M_w^{L_0} : w \in T\}| : L_0 \text{ is } t_K\text{-good for } T\}$ (both $\le |\bar T| \le K$). Let $\Psi \ne 0$ be a vector on $R$ with $g = \chi(\Psi)$, and write $f(a) = \chi(\Psi \otimes W_a)$ on a disjoint block $C$ of size $a$.
(a) *(Purely algebraic / non-NORM-BASED — valid at all ranks $K$, including $K \ge m^{2+\epsilon}$)*
(1) Let $c \ge 12$, $\eta \in (0, \frac{1}{4}]$, and $K = f(c) < (1 + \eta) g$. Then every optimal decomposition $T$ of $\Psi \otimes W_c$ satisfies $f(c) - f(c - 2) \ge \frac{3 g}{64 D_C^{\mathrm{avg}}(T)}$; in particular, [[S38980]] (`PBIL_\eta`, with $r = 2$ and constant $c_0$) holds at every partial-block stall where some optimal decomposition has $D_C^{\mathrm{avg}}(T) \le \frac{3}{128 c_0} m$.
(2) Let $\ell \ge 2$, $m \ge 12$, and $K = \chi(\Psi \otimes W_m^{\otimes \ell})$. If $K < 2 g$ and every active shape $\phi_i = \Psi \otimes W_{a_1} \otimes \dots \otimes W_{a_r}$ ($r \in [\max(2, \lceil \ell/2 \rceil), \ell]$, $a_j \in [\lceil m/2 \rceil, m]$) admits an optimal decomposition $T_i$ with $D_B^{\mathrm{avg}}(T_i) \le D_*$, then $K \ge g + \frac{3 \ell m g}{12800 D_*}$; hence at some active shape every optimal decomposition satisfies $D_B^{\mathrm{avg}}(T) > \frac{3}{12800}\ell m > \frac{\ell m}{4300}$.
(b) *(NORM-BASED — breaks $(\ell m)^{4/3}$ continuously up to $(\ell m)^2$ under directional multiplicity)* There exist absolute constants $C, C' > 0$ such that:
(1) for $\ell \ge 2$, $m \ge 3$, $K = \chi(\Psi \otimes W_m^{\otimes \ell})$, if $K < 2 g$ and $K \le (\ell m)^2 2^{-C\sqrt{\log_2(2 \ell m)}}$, then at some active shape $\phi_i = \Psi \otimes W_{a_1} \otimes \dots \otimes W_{a_r}$ ($r \in [\max(2, \lceil \ell/2 \rceil), \ell]$, $a_j \in [\max(3, \lceil m/2 \rceil), m]$) every optimal decomposition $T$ of $\phi_i$ satisfies $D_B^*(T) \ge \frac{(\ell m)^2}{K^{1/2}} 2^{-C\sqrt{\log_2(2 \ell m)}}$. In particular, if every active shape admits an optimal decomposition with $D_B^*(T) \le |T|^{1 - \alpha}$ ($\alpha \in [0, \frac{1}{2}]$), then $\chi(\Psi \otimes W_m^{\otimes \ell}) \ge 2\chi(\Psi)$ whenever $\chi(\Psi) \le (\ell m)^{\frac{4}{3 - 2\alpha}} 2^{-C'\sqrt{\log_2(2 \ell m)}}$;
(2) for $c \ge 12$, $\eta \in (0, \frac{1}{4}]$, $K = f(c) < (1 + \eta) g$, and $K \le c^2 2^{-C\sqrt{\log_2(2 c)}}$, every optimal decomposition $T$ of $\Psi \otimes W_c$ satisfies $f(c) - f(c - 2) \ge \frac{c g}{D_C^*(T) K^{1/2}} 2^{-C\sqrt{\log_2(2 c)}}$; hence [[S38980]] (with $r = 2$) holds at every stage with $D_C^*(T) \le c^2 K^{-1/2} 2^{-C'\sqrt{\log_2(2 c)}}$.
(c) *(Multi-block $W$-tower beyond $(J m)^{4/3}$ under directional multiplicity; NORM-BASED)* There exists an absolute constant $C'' > 0$ such that for every $m \ge 3$, $J \ge 10\log_2(2 m) + 130$, and $\alpha \in [0, \frac{1}{2}]$, setting $s = \lceil 2\log_2(2 J m) \rceil$ and $\ell = \lfloor J / s \rfloor \ge 2$, if for every $t \in \{1, \dots, s - 1\}$ every active shape $W_m^{\otimes(t \ell)} \otimes W_{a_1} \otimes \dots \otimes W_{a_r}$ ($r \in [\max(2, \lceil \ell/2 \rceil), \ell]$, $a_j \in [\max(3, \lceil m/2 \rceil), m]$) admits an optimal decomposition $T$ with $D_B^*(T) \le |T|^{1 - \alpha}$, then
$$\chi\big(W_m^{\otimes J}\big) \ \ge \ (J m)^{\frac{4}{3 - 2\alpha}}\, 2^{-C''\sqrt{\log_2(2 J m)}}.$$

## Description

Weaponizes symmetric directional closure ([[S40721]]–[[S40723]]) and Half-Set Sign-Refined Lemma P ([[S40720]]) against the shrunk `TG''` ([[S38297]]) and `PBIL_\eta` ([[S38980]]) stall windows. Part (a) is completely non-NORM-BASED and uniform in $\Psi$, $|R|$, and $K$ (using [[S40721]](b.2) at $s = 3$ so $O(1)$ projection loss replaces $t_K$!): it kills every low-directional-diversity stall ($D_B^{\mathrm{avg}} \le \frac{\ell m}{4300}$, or $D_C^{\mathrm{avg}} \le c m$ for `PBIL_\eta`) even above $m^{2+\epsilon}$. Part (b) glues seamlessly to (a) at $K = (\ell m)^2$: via Weighted Directional Kruskal ([[S40723]](b)), polynomial directional multiplicity $D_B^* \le K^{1-\alpha}$ continuously raises the doubling threshold of [[S40523]] from $(\ell m)^{4/3}$ ($\alpha = 0$) to $(\ell m)^2$ ($\alpha = 1/2$). Part (c) lifts [[S40447]] to $(J m)^{\frac{4}{3 - 2\alpha} - o(1)}$ by $s$-step doubling of (b.1). Part (a) is non-NORM-BASED; parts (b)–(c) are NORM-BASED via [[S40723]] / [[S40722]].

## Evidence

`attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md`, Section 1.7 (Theorem 1.9).

## History

- 2026-11-25 created in round 62 (wave 2) by line 09.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
