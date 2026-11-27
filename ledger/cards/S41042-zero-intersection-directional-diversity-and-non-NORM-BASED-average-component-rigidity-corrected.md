---
id: S41042
aliases: [S41042]
kind: theorem
title: zero-intersection directional diversity, exact Kruskal-covering identity, and non-NORM-BASED average-component rigidity at all ranks K (corrects S40962(c) product-grid hypothesis)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0319, S35500, S35821, S36780, S37700, S40523, S40720, S40721, S40723, S40727]
assumes: []
concludes: []
related: [S38018, S38297, S38980, S40962, S40963, S40964, S41043]
proofs: [attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md, attacks/round62-dicke-beyond-32-25/17-referee-15.md]
referees: []
superseded_by:
tags: [W-tower, directional, stall, rigidity, multi-block, PBIL, TG, graph-theory, symplectic, non-NORM-BASED, round62]
lean:
statement_sha: 2d776ceab9bb44f7
---

## Statement

All parts of this theorem are completely **non-NORM-BASED** (zero dependence on [[S2303]], [[S36820]], or $\Lambda(K)$) and valid at all ranks $K$, including $K \ge m^{2+\epsilon}$.
- (a) *(Exact symplectic zero-intersection transversality.)* For every integer $n \ge 0$ and every isotropic subspace $W \le \mathbb F_2^{2n}$ of $(\mathbb F_2^{2n}, \omega_n)$, a uniformly random Lagrangian $L_0 \le \mathbb F_2^{2n}$ satisfies
  $$\Pr_{L_0}\big[W \cap L_0 = \{0\}\big] \ \ge \ \prod_{j=1}^n \frac{1}{1 + 2^{-j}} \ > \ \frac{2}{5}.$$
- (b) *(Exact Kruskal-covering cancellation identity.)* Let $(X, d)$ be any finite nonempty metric space with integer-valued distances, $\kappa_s(X) := \kappa(\mathcal G_s(X))$ the number of connected components of the graph with edges $\{d(x, y) \le s\}$ ($\kappa_0(X) = |X|$), and $\mathcal C(X, 2 M)$ the minimum number of nonempty subsets $Y_1, \dots, Y_q \subseteq X$ covering $X$ with $\mathrm{MST}_d(Y_i) \le 2 M$. Then for every integer $M \ge 1$ and every integer $1 \le \rho \le M$,
  $$\mathcal C(X, 2 M) \ \le \ \frac{1}{M}\sum_{s=0}^{M-1} \kappa_s(X) \ \le \ \kappa_\rho(X) + \frac{\rho}{M}\big(|X| - \kappa_\rho(X)\big).$$
- (c) *(Zero-intersection directional diversity $D_B^{(0),\mathrm{avg}}$ and average-component diversity $\bar\kappa_B^{(0),\mathrm{avg}}$; product calibration.)* For a finite set $T$ of stabilizer states on $B \sqcup R$ ($B = \bigsqcup_{r=1}^J B_r$), using [[S40721]] ($W_w^{(Z)}, M_w^{L_0}, d_B^{L_0}$), put $T^{(0)}(L_0) := \{w \in T : W_w^{(Z)} \cap L_0 = \{0\}\}$, $\bar T_B^{(0)}(L_0) := \{M_w^{L_0} : w \in T^{(0)}(L_0)\}$, and define (with $\kappa_s(\emptyset) = 0$)
  $$D_B^{(0),\mathrm{avg}}(T) := \mathbb E_{L_0}\!\left[\big|\bar T_B^{(0)}(L_0)\big|\right], \qquad \bar\kappa_B^{(0),\mathrm{avg}}(T; M) := \mathbb E_{L_0}\!\left[\frac{1}{M}\sum_{s=0}^{M-1}\kappa_s\big(\bar T_B^{(0)}(L_0)\big)\right] \le D_B^{(0),\mathrm{avg}}(T) \le D_B^{\mathrm{avg}}(T).$$
  Then every $w \in T^{(0)}(L_0)$ satisfies $k_w(L_0) = 0$, $\dim M_w^{L_0} = |B|$, and exact zero projection loss $\widetilde{\pi}_w^B(L_0) = \pi_w^B$. For every product set $T = \{\alpha_w \otimes \beta_w\}$ across $B | R$, $D_B^{(0),\mathrm{avg}}(T) \le |\{L_{\alpha_w} : w \in T\}|$ (giving $\le \lceil m/2 \rceil = \sqrt{K}$ on pair products of $W_m \otimes W_m$ and $\le m = O(\sqrt{K})$ on [[S0319]]), whereas on any product grid $T = \{\alpha_i \otimes \beta_j : 1 \le i \le A,\, 1 \le j \le B_0\}$ with $|R| \ge 1$, **pairwise distinct** $L_{\alpha_i}$ ($L_{\alpha_i} \ne L_{\alpha_{i'}}$ for $i \ne i'$), and pairwise transverse $L_{\beta_j}$ ($L_{\beta_j} \cap L_{\beta_{j'}} = \{0\}$ for $j \ne j'$), raw $D_B^{\mathrm{avg}}(T)$ of [[S40727]] satisfies $D_B^{\mathrm{avg}}(T) \ge (1 - \prod_{k=1}^{|R|}(1 + 2^{-k})^{-1}) A B_0 \ge \frac{1}{3} |T|$ (and $> 0.58 |T|$ for $|R| \ge 10$).
- (d) *(Non-NORM-BASED average-component rigidity — strictly strengthening [[S40727]](a) at all ranks $K$.)*
  1. *(Master non-NORM-BASED cluster lemma.)* For any finite set $T$ of stabilizer states on $B \sqcup R$, any nonempty $T_0 \subseteq T$, and any integer $M \ge 1$: if every $w \in T_0$ satisfies $\pi_w^B \ge 2 M + J + 1$, then some Hermitian Pauli operator whose $X$-part has at least two ones in some block $B_r$ fixes at least $\frac{|T_0|}{48\,\bar\kappa_B^{(0),\mathrm{avg}}(T; M)}$ elements of $T$.
  2. *(Single-block `PBIL_\eta` stage.)* Let $\Psi \ne 0$ on $R$ ($g = \chi(\Psi)$), $f(c) = \chi(\Psi \otimes W_c)$, $c \ge 8$, $\eta \in (0, \frac{1}{4}]$, $K = f(c) < (1 + \eta) g$, and $M_c := \lfloor (\lfloor c/2 \rfloor - 2)/2 \rfloor \ge 1$. Every optimal decomposition $T$ of $\Psi \otimes W_c$ satisfies
     $$f(c) - f(c - 2) \ \ge \ \frac{g}{96\,\bar\kappa_C^{(0),\mathrm{avg}}(T; M_c)}.$$
  3. *(Multi-block `TG''` stage.)* Let $\ell \ge 2$, $m \ge 10$, $K = \chi(\Psi \otimes W_m^{\otimes \ell}) < 2 g$. At some active shape $\phi_i = \Psi \otimes W_{a_1} \otimes \dots \otimes W_{a_r}$ ($r \in [\max(2, \lceil \ell/2 \rceil), \ell]$, $a_j \in [\lceil m/2 \rceil, m]$), with $M_i := \lfloor \frac{\lfloor 0.7 r \lceil m/2 \rceil - 2 r \rfloor}{2} \rfloor \ge \frac{\ell m}{80}$, every optimal decomposition $T$ of $\phi_i$ satisfies $\bar\kappa_B^{(0),\mathrm{avg}}(T; M_i) > \frac{\ell m}{19200}$. Consequently, for every integer $1 \le \rho \le M_i$, either $\mathbb E_{L_0}[\kappa_\rho(\bar T_B^{(0)}(L_0))] > \frac{\ell m}{38400}$ or
     $$K \ \ge \ D_B^{(0),\mathrm{avg}}(T) \ > \ \frac{(\ell m)^2}{3.08 \times 10^6\,\rho}.$$

## Description

Corrected replacement for [[S40962]] (`17-referee-15.md` §2.3). All core breakthroughs of [[S40962]] — exact symplectic zero-intersection transversality ($\prod_{j=1}^n (1 + 2^{-j})^{-1} > 2/5$), the exact Kruskal-covering cancellation identity $\mathcal C(X, 2M) \le \frac{1}{M}\sum_{s=0}^{M-1}\kappa_s(X)$, the `S0319` calibration ($3^j = m = O(\sqrt{K_j})$), and the completely **non-NORM-BASED** average-component rigidity at all ranks $K$ (including $K \ge m^{2+\epsilon}$) in parts (a), (b), and (d) — are independently verified and completely airtight.

Repairs one missing hypothesis in part (c): [[S40962]](c) claimed $D_B^{\mathrm{avg}}(T) \ge (1 - \prod_{k=1}^{|R|}(1 + 2^{-k})^{-1}) A B_0 \ge \frac{1}{3}|T|$ on any product grid $\{\alpha_i \otimes \beta_j\}$ with pairwise transverse $L_{\beta_j}$ without requiring **pairwise distinct $L_{\alpha_i}$**. Without distinct $L_{\alpha_i}$, taking $A = 10$ distinct computational basis states $|x_1\rangle, \dots, |x_{10}\rangle$ (all sharing $L_{\alpha_i} = \mathcal Z_B$) and $B_0 = 2$ on $|R| = 1$ ($\beta_1 = |0\rangle, \beta_2 = |+\rangle$) yields $|T| = 20$ distinct states with $D_B^{\mathrm{avg}}(T) = \frac{5}{3} \ll \frac{20}{3}$. Adding pairwise distinctness of $L_{\alpha_i}$ makes the bound exact (and also specifies $\lceil m/2 \rceil = \sqrt{K}$ for odd/even pair products, $|R| \ge 10$ for $> 0.58 |T|$, and adds [[S0319]], [[S40523]], [[S40727]] to `uses`).

## Evidence

- `attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md`, Section 1.3 (Theorem 1.3).
- `attacks/round62-dicke-beyond-32-25/17-referee-15.md`, Section 2.3.

## History

- 2026-11-25 created in round 62 by referee 17 as corrected replacement for [[S40962]].
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
