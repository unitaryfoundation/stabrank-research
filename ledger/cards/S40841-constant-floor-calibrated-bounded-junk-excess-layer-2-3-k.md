---
id: S40841
aliases: [S40841]
kind: theorem
title: constant-floor calibrated bounded-junk-excess bootstrap - S40726 and S40728 hold verbatim with any constant floor c_fl >= 0, resolving S40688 S0319 zero-floor conflict (NORM-BASED)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0314, S37700, S3796, S40726]
assumes: []
concludes: []
related: [S0319, S37820, S37883, S37940, S40410, S40601, S40688, S40690, S40728]
proofs: [attacks/round62-dicke-beyond-32-25/12-referee-09.md]
referees: []
superseded_by:
tags: [W-state, Dicke, second-layer, third-layer, general-k, junk-excess, calibration, NORM-BASED]
lean:
statement_sha: 7adb6afdcb5c1176
---

## Statement

Let $c_{\mathrm{fl}} \ge 0$ be any real constant. For $\phi = W_a \otimes \Phi$ ($a \ge 1$, $\Phi \ne 0$, $g = \chi(\Phi) \ge 1$) on disjoint blocks $A, R$ ($|A| = a$) and a decomposition $T$ of $\phi$, define the $c_{\mathrm{fl}}$-floored block-$A$ junk-excess count
$$N_{\mathrm{junk}}^{(c_{\mathrm{fl}})}(T) := \left|\left\{w \in T : \Delta_w^A > \max\!\left(\frac{a g}{16 |T|} - \frac{1}{8},\ c_{\mathrm{fl}}\right)\right\}\right|,$$
where $I_w^A = \{i \in A : e_i \in \pi_A(A_w)\}$ and $\Delta_w^A = \dim \pi_A(V_w) - \max(|I_w^A| - 1, 0) \ge 0$.
(a) With the absolute constants $C_0, C > 0$ of [[S40726]](b) and $C_0(c_{\mathrm{fl}}) := C_0 + \log_2(64 c_{\mathrm{fl}} + 16)$, for every integer $m \ge 1$, every nonzero vector $\Phi$ on a disjoint register ($g = \chi(\Phi) \ge 1$, $K = \chi(W_m \otimes \Phi)$), and every $\delta \in (0, 1]$:
(1) if $K \le m g^{1/4} 2^{-C_0(c_{\mathrm{fl}})\sqrt{\log_2(2 m g)}}$, then at some $a \in [\lceil m/2 \rceil, m]$ every optimal decomposition $T$ of $W_a \otimes \Phi$ satisfies $\frac{a g}{16 |T|} - \frac{1}{8} > c_{\mathrm{fl}}$ and $N_{\mathrm{junk}}^{(c_{\mathrm{fl}})}(T) \ge \frac{m^4 g^2}{K^4} 2^{-C\sqrt{\log_2(2 m g)}} \ge 1$;
(2) if every $a \in [\lceil m/2 \rceil, m]$ admits an optimal decomposition $T_a$ of $W_a \otimes \Phi$ with $N_{\mathrm{junk}}^{(c_{\mathrm{fl}})}(T_a) \le |T_a|^{1 - \delta}$, then
$$\chi(W_m \otimes \Phi) \ \ge \ \min\!\left\{\, m g^{1/4},\ (m^2 g)^{\frac{2}{5 - \delta}} \,\right\} 2^{-\max(C_0(c_{\mathrm{fl}}),\, C/4)\sqrt{\log_2(2 m g)}}.$$
(b) Consequently, for any fixed $c_{\mathrm{fl}} \ge 0$:
(1) if there exist $\delta \in (0, 1]$ and $m_0$ such that for all $m \ge m_0$ and $a \in [\lceil m/2 \rceil, m]$ some optimal decomposition $T$ of $W_a \otimes W_m$ satisfies $N_{\mathrm{junk}}^{(c_{\mathrm{fl}})}(T) \le |T|^{1 - \delta}$, then with $\alpha(\delta) = \min(\frac{5}{4}, \frac{6}{5 - \delta})$ and $\beta(\delta) = \frac{2}{5}(2 + \alpha(\delta))$,
$$\chi(W_m \otimes W_m) \ge m^{\alpha(\delta)} 2^{-O_{c_{\mathrm{fl}}, m_0}(\sqrt{\log m})} \ (m \ge 1), \qquad \chi(D^n_2) \ge n^{\alpha(\delta)} 2^{-O_{c_{\mathrm{fl}}, m_0}(\sqrt{\log n})} \ (n \ge 2),$$
$$\chi(W_m^{\otimes 3}) \ge m^{\beta(\delta)} 2^{-O_{c_{\mathrm{fl}}, m_0}(\sqrt{\log m})} \ (m \ge 1), \qquad \chi(D^n_3) \ge n^{\beta(\delta)} 2^{-O_{c_{\mathrm{fl}}, m_0}(\sqrt{\log n})} \ (n \ge 3);$$
(2) more generally, for any fixed integer $k \ge 2$, if for every $j \in \{2, \dots, k\}$ there exists $m_0^{(j)}$ such that for all $m \ge m_0^{(j)}$ and $a \in [\lceil m/2 \rceil, m]$ some optimal decomposition $T$ of $W_a \otimes W_m^{\otimes(j - 1)}$ satisfies $N_{\mathrm{junk}}^{(c_{\mathrm{fl}})}(T) \le |T|^{1 - \delta_j}$ with $\delta_j \ge \frac{3}{4^j - 1}$, then with $\alpha_k = \frac{4}{3} - \frac{1}{3} 4^{-(k - 1)}$,
$$\chi(W_m^{\otimes k}) \ge m^{\alpha_k} 2^{-O_{k, c_{\mathrm{fl}}, \mathbf m_0}(\sqrt{\log m})} \ (m \ge 1), \qquad \chi(D^n_k) \ge n^{\alpha_k} 2^{-O_{k, c_{\mathrm{fl}}, \mathbf m_0}(\sqrt{\log n})} \ (n \ge k).$$

## Description

Calibrated companion to [[S40726]] and [[S40728]] addressing the zero-floor conflict discovered by Line 08 ([[S40688]](b.1)): in the sharpest known layer-2 family [[S0319]], $\frac{1}{9} K_j - \frac{1}{3}$ terms have $\Delta_w^A = 2 > 0$, violating [[S40410]] (`BJ(\delta)`) whenever [[S0319]] is optimal and threatening [[S40728]](a) with vacuity. Because [[S40726]](b.1) only invokes $N_{\mathrm{junk}}$ in the sub-ceiling regime $K \le m g^{1/4} 2^{-C_0(c_{\mathrm{fl}})\sqrt{\log_2(2 m g)}}$ where $\frac{a g}{16 |T|} - \frac{1}{8} \ge \frac{m g}{32 K} - \frac{1}{8} > c_{\mathrm{fl}}$ automatically, replacing the zero floor by any fixed constant floor $c_{\mathrm{fl}} \ge 0$ leaves all conclusions of [[S40726]](b) and [[S40728]] completely unchanged (and also explicitly notes the dependence of the implicit constants in (b)(2) on $\mathbf m_0 = (m_0^{(2)}, \dots, m_0^{(k)})$). At $c_{\mathrm{fl}} = 4$, $N_{\mathrm{junk}}^{(4)}(T) = 0$ holds simultaneously on [[S0319]] ($\Delta_w^A \le 2$), Line 08's $W_4$-variant ($\Delta_w^A \le 3$), padded $O_a$ states ($\Delta_w^A = 0$, where [[S40690]] `SC(\eta)` fails), spread ([[S37940]]), and box ([[S37883]]) decompositions. NORM-BASED via [[S40726]] and [[S37700]].

## Evidence

`attacks/round62-dicke-beyond-32-25/12-referee-09.md`, Section 3.2 (Audit of S40726 and S40728) and Section 4.

## History

- 2026-11-25 created in round 62 by referee 12 as constant-floor calibrated companion to S40726 and S40728 (resolving S40688 S0319 zero-floor conflict).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
