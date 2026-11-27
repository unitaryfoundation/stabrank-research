---
id: S41123
aliases: [S41123]
kind: theorem
title: non-NORM-BASED common-Pauli covering rigidity and zero-intersection distance bound (exponentially dominates S41042 and S41043(a) on S40964(b)-type families at all ranks K)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S35500, S35821, S36780, S37700, S40720, S40721, S40964, S41042]
assumes: []
concludes: []
related: [S38018, S38297, S38980, S40727, S41043, S41124]
proofs: [attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md]
referees: [attacks/round62-dicke-beyond-32-25/22-referee-19.md]
superseded_by:
tags: [W-tower, directional, common-Pauli, covering, rigidity, PBIL, TG, second-layer, non-NORM-BASED, round62]
lean:
statement_sha: 939f2b079e9941b0
---

## Statement

All parts of this theorem are completely **non-NORM-BASED** (zero dependence on [[S2303]], [[S36820]], or $\Lambda(K)$) and valid at all ranks $K$, including $K \ge m^{2+\epsilon}$. For a finite set $T$ of stabilizer states on $B \sqcup R$ ($B = \bigsqcup_{r=1}^J B_r$), a Lagrangian $L_0 \le \mathbb F_2^{2|R|}$, and an integer $P \ge 0$, use $T^{(0)}(L_0), M_w^{L_0}, d_B^{L_0}, \bar\kappa_B^{(0),\mathrm{avg}}, D_B^{(0),\mathrm{avg}}$ from [[S40721]] and [[S41042]]. Define the directional common-Pauli covering number $\mathcal C_{\mathrm{cp}}(T^{(0)}(L_0); P)$ as the minimum integer $q \ge 0$ such that $T^{(0)}(L_0)$ is covered by $q$ nonempty subsets $Y_1, \dots, Y_q \subseteq T^{(0)}(L_0)$ satisfying $|B| - \dim(\bigcap_{w \in Y_i} M_w^{L_0}) \le P$ for all $1 \le i \le q$ (with $\mathcal C_{\mathrm{cp}}(\emptyset; P) = 0$), and put $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T; P) := \mathbb E_{L_0}[\mathcal C_{\mathrm{cp}}(T^{(0)}(L_0); P)]$.
- (a) *(Zero-intersection distance bound and exponential separation from MST covering.)*
  1. For every Lagrangian $L_0 \le \mathbb F_2^{2|R|}$ and all (arbitrarily entangled) $u, w \in T^{(0)}(L_0)$,
     $$d_B^{L_0}(u, w) \ \le \ \dim\big(\pi_B(V_u) + \pi_B(V_w)\big) \ \le \ \pi_u^B + \pi_w^B.$$
  2. For every finite $T$ and every integer $M \ge 1$,
     $$\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T; 2 M) \ \le \ \bar\kappa_B^{(0),\mathrm{avg}}(T; M) \ \le \ D_B^{(0),\mathrm{avg}}(T),$$
     whereas on the $N$-qubit set $T$ of size $K = 2^{\lfloor (N - 2)^2 / 4 \rfloor}$ from [[S40964]](b) ($R = \emptyset$, $N \ge 10$), $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T; N - 2) = 1$ while every MST cover at weight $\le N$ requires at least $K / 10 = \frac{1}{10} 2^{\lfloor (N - 2)^2 / 4 \rfloor}$ sets.
- (b) *(Non-NORM-BASED common-Pauli covering rigidity at all ranks $K$.)*
  1. *(Master non-NORM-BASED common-Pauli cluster lemma.)* For any finite set $T$ on $B \sqcup R$, any nonempty $T_0 \subseteq T$, and any integer $P \ge 0$: if every $w \in T_0$ satisfies $\pi_w^B \ge P + J + 1$, then some Hermitian Pauli operator whose $X$-part has at least two ones in some block $B_r$ fixes at least $\frac{|T_0|}{48\,\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T; P)}$ elements of $T$.
  2. *(`PBIL_\eta` stage, all $K$.)* Let $\Psi \ne 0$ on $R$ ($g = \chi(\Psi)$), $f(c) = \chi(\Psi \otimes W_c)$, $c \ge 6$, $\eta \in (0, \frac{1}{4}]$, $K = f(c) < (1 + \eta) g$, and $P_c := \lfloor c/2 \rfloor - 2 \ge 1$. Every optimal decomposition $T$ of $\Psi \otimes W_c$ satisfies
     $$f(c) - f(c - 2) \ \ge \ \frac{g}{96\,\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T; P_c)}.$$
  3. *(`TG''` stage, all $K$.)* Let $\ell \ge 2$, $m \ge 10$, $K = \chi(\Psi \otimes W_m^{\otimes \ell}) < 2 g$. At some active shape $\phi_i = \Psi \otimes W_{a_1} \otimes \dots \otimes W_{a_r}$ ($r \in [\max(2, \lceil \ell/2 \rceil), \ell]$, $a_j \in [\lceil m/2 \rceil, m]$), with $P_i := \lfloor 0.7 r \lceil m/2 \rceil - 2 r \rfloor \ge \frac{\ell m}{20}$, every optimal decomposition $T$ of $\phi_i$ satisfies $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T; P_i) > \frac{\ell m}{19200}$.
  4. *(Fixed layer $W_m \otimes \Phi$.)* For every integer $m \ge 8$ and nonzero $\Phi$ on $R$ ($g = \chi(\Phi) \ge 1$, $K = \chi(W_m \otimes \Phi)$): if $K \le \frac{m g}{24}$, then at some $a \in [\lceil m/2 \rceil, m]$ every optimal decomposition $T$ of $W_a \otimes \Phi$ satisfies
     $$\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T; P_a) \ \ge \ \frac{m g}{768 K}, \qquad P_a := \left\lceil \frac{a g}{2 |T|} \right\rceil - 3 \ \ge \ \frac{m g}{8 K} \ \ge \ 3.$$

## Description

Operationalizes the exponential separation of [[S40964]](b) inside the 100% non-NORM-BASED directional rigidity framework of [[S41042]] and [[S41043]](a). Part (a.1) observes that for every $u, w \in T^{(0)}(L_0)$ (where $\dim M_u^{L_0} = \dim M_w^{L_0} = |B|$), the pure-$Z$ subspace $(\pi_B(V_u) + \pi_B(V_w))^\perp \times \{0\}$ sits inside $M_u^{L_0} \cap M_w^{L_0}$, forcing $d_B^{L_0}(u, w) \le \dim(\pi_B(V_u) + \pi_B(V_w)) \le \pi_u^B + \pi_w^B$ (which also immediately explains why all bounded-dimension constructions — pair, spread, box, [[S0319]] — have $\kappa_{2 r_0} \le 1$). Part (b) replaces Kruskal's MST covering in [[S41042]](d) directly by true common-Pauli codimension covering $\mathcal C_{\mathrm{cp}}(T^{(0)}(L_0); P)$ certified by [[S40720]](b.2), unconditionally killing [[S40964]](b)-type common-Pauli-clustered stalls even at $K \ge m^{2+\epsilon}$ (where $m_{\max} = 1$, $D_B^{(0),\mathrm{avg}} = \Theta(K)$, and MST covers fail completely) while quadrupling the fixed-layer codimension budget $P_a \ge \frac{m g}{8 K}$ relative to [[S41043]](a.1)'s $M_a \ge \frac{m g}{32 K}$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md`, Section 1.4 (Theorem 1.4).

## History

- 2026-11-25 created in round 62 (wave 4) by line 19.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
