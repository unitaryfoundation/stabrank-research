---
id: S40726
aliases: [S40726]
kind: theorem
title: geometric-bucketed thin-frame local closure - upgrades S40600 to m g^(1/4) for every nonzero Phi, raising bounded-junk-excess ceilings to 5/4 (layer 2) and 13/10 or 21/16 (layer 3) and extending unconditional pinning (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S2303, S35820, S35821, S36660, S36780, S37300, S37385, S37571, S37700, S37744, S37880, S40600, S40720]
assumes: []
concludes: []
related: [S37820, S40410, S40601, S40728]
proofs: [attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md]
referees: [attacks/round62-dicke-beyond-32-25/12-referee-09.md]
superseded_by:
tags: [W-state, product, local-uncertainty, junk-excess, second-layer, third-layer, NORM-BASED]
lean:
statement_sha: fc5c4ce67356b382
---

## Statement

Let $\phi = W_a \otimes \Phi$ ($a \ge 4$, $\Phi \ne 0$, $g = \chi(\Phi) \ge 1$) on disjoint blocks $A, R$ ($|A| = a$), and $(T, c)$ a zero-sum-free decomposition of $\phi$ with $K = |T|$ terms. Using the notation of [[S40600]] ($I_w = \{i \in A : e_i \in \pi_A(A_w)\}$, $s_w = |I_w|$, $\Delta_w = \pi_w^A - \max(s_w - 1, 0) \ge 0$, $p_0 = \frac{a g}{2 K} - 1$, $N_{\mathrm{junk}} = |\{w \in T : \Delta_w > \max(p_0/8, 0)\}|$):
(a) *(Geometric degree-bucketed thin-frame closure)* If $p_0 \ge 1$, there exist an integer $q_* \ge 0$ (putting $D = 9^{q_*} g \ge g$), a coordinate subset $B' \subseteq A$ of size $p \ge \frac{a\sqrt{g D}}{2 K} - 1 \ge p_0$, and a term $u \in T$ with $\pi_{B'}(V_u) = \mathbb F_2^{B'}$ such that at every $x \in T$ with $\delta(u, x) \le p/2$, with $N_{\mathrm{loc}} = N_{\mathrm{junk}} + \lfloor 36 D \rfloor$, $\rho_K = \lceil \sqrt{2\log_2(16 K)} \rceil + 1$, $s_{\mathrm{loc}} = 4(N_{\mathrm{loc}} + 1) 2^{\rho_K - 1}$, and $H_{\mathrm{loc}} = \lfloor 8 + 2\log_2 K + 12\sqrt{s_{\mathrm{loc}}\log_2(2 s_{\mathrm{loc}})} \rfloor + 1$:
(1) every integer $\rho \ge 0$ with $\rho + H_{\mathrm{loc}} \le \frac{p}{4} - \log_2(4 K^2)$ admits $v \in T$ with $\rho < \delta(x, v) \le \rho + H_{\mathrm{loc}}$;
(2) for any integer $k \ge 1$ with $k H_{\mathrm{loc}}(2 + h_k) + H_{\mathrm{loc}} + \log_2(4 K^2) + 2 \le p/4$, some Hermitian Pauli operator whose $X$-part has at least two ones in $A$ fixes at least $\lceil (k + 1)/2 \rceil$ elements of $T$ (and with $+6$ in place of $+2$, fixes $u$ and at least $\frac{25}{57} k$ further elements of $T$).
(b) *(General $m g^{1/4}$ bootstrap and unconditional contrapositive pinning)* There exist absolute constants $C_0, C, C_1 > 0$ such that for every integer $m \ge 1$ and every nonzero vector $\Phi$ on a disjoint register ($g = \chi(\Phi) \ge 1$, $K = \chi(W_m \otimes \Phi)$):
(1) if $K \le m\,g^{1/4}\, 2^{-C_0\sqrt{\log_2(2 m g)}}$, then at some $a \in [\lceil m/2 \rceil, m]$ every optimal decomposition $T$ of $W_a \otimes \Phi$ has at least $\frac{m^4 g^2}{K^4}\, 2^{-C\sqrt{\log_2(2 m g)}}$ (and at least $1$) terms with $\Delta_w > \frac{a g}{16 |T|} - \frac{1}{8}$;
(2) if $\delta \in (0, 1]$ and every $a \in [\lceil m/2 \rceil, m]$ has an optimal decomposition $T_a$ of $W_a \otimes \Phi$ with $N_{\mathrm{junk}}(T_a) \le |T_a|^{1-\delta}$, then
$$\chi(W_m \otimes \Phi) \ \ge \ \min\!\left\{\, m\,g^{1/4},\ (m^2 g)^{\frac{2}{5 - \delta}} \,\right\}\, 2^{-C_1\sqrt{\log_2(2 m g)}}.$$
(c) *(Extended layer-2 and layer-3 pinning)* In particular, there exist absolute constants $C'_0, C' > 0$ such that:
(1) if $\gamma(m, m) \le m^{5/4} 2^{-C_0\sqrt{\log_2(2 m)}}$, then at some $a \in [\lceil m/2 \rceil, m]$ every optimal decomposition $T$ of $W_a \otimes W_m$ has at least $\frac{m^6}{\gamma(m, m)^4} 2^{-C\sqrt{\log_2(2 m)}} \ge 1$ terms with $\Delta_w > \frac{a\lceil m/2 \rceil}{16|T|} - \frac{1}{8}$ (hence for every $\epsilon \in [0, \frac{1}{20})$ and $m \ge m_1(\epsilon)$, $\gamma(m, m) \le m^{6/5 + \epsilon}$ forces $\ge m^{6/5 - 4\epsilon - o(1)}$ such terms);
(2) if $\chi(W_m^{\otimes 3}) \le m^{13/10} 2^{-C'_0\sqrt{\log_2(2 m)}}$, then at some $a \in [\lceil m/2 \rceil, m]$ every optimal decomposition $T$ of $W_a \otimes W_m \otimes W_m$ has at least $\frac{m^4 \gamma(m, m)^2}{\chi(W_m^{\otimes 3})^4} 2^{-C'\sqrt{\log_2(2 m)}} \ge 1$ terms with $\Delta_w > \frac{a\gamma(m, m)}{16|T|} - \frac{1}{8}$ (extending [[S40600]](c.3) from $\epsilon < \frac{4}{325}$ to $\epsilon < \frac{1}{50}$).

## Description

Strictly upgrades [[S40600]] by replacing the global light-half bound $d_{\max}^{\mathrm{light}} < 2 S / a$ (which forced balancing Move 1 against Move 2 and capped the bootstrap at $(m^2 g^{2/3})^{6/13}$) with geometric degree bucketing $B^{(q)} = \{i \in A : 9^q g \le d_i < 9^{q+1} g\}$. Because $\sum_{q \ge 0} \frac{1}{2 \cdot 3^q} = \frac{3}{4} < 1$, some bucket $A_* = B^{(q_*)}$ of scale $D = 9^{q_*} g \ge g$ has $|A_*| \ge \frac{a}{2}\sqrt{g/D}$, giving budget $p \ge \frac{a\sqrt{g D}}{2 K} - 1 \ge p_0$ (preserving the exact threshold $p_0/8$ of [[S40410]]!) while bounding $|T_{\mathrm{ov}}(x)| < 36 D$. When $36 D > M_0 + 1$, the $\sqrt{D}$ factors in $p$ and $H_{\mathrm{loc}}$ cancel identically, leaving $\frac{p}{H_{\mathrm{loc}}} \gtrsim \frac{m\sqrt{g}}{K}$ and giving $K \ge m g^{1/4 - o(1)}$ via Move 2 alone — with no lower bound on $g$ (using $K \ge \max(m/2, g)$ directly). Raises the bounded-junk-excess cap from $16/13$ to $5/4$ at layer 2 and from $84/65$ (resp. $220/169$) to $13/10$ (resp. $21/16$) at layer 3 ([[S40728]]). NORM-BASED via [[S2303]](2) and [[S37744]].

## Evidence

`attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md`, Section 1.6 (Theorem 1.7).

## History

- 2026-11-25 created in round 62 (wave 2) by line 09.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
