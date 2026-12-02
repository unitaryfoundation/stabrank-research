---
id: S41444
aliases: [S41444]
kind: theorem
title: Unconditional constant-delta approximate and exact uniform W-tower breakthrough shattering N^(4/3) up to Omega(N^(3/2)) = Omega(m^3) (NORM-BASED)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0040, S2305, S39060, S40683, S40923, S41200, S42215, S41441]
assumes: []
concludes: []
related: [S38297, S40447, S41207, S41321, S41443, S41447]
proofs: [attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md]
referees: [attacks/round62-dicke-beyond-32-25/30-referee-27.md]
superseded_by:
tags: [W-tower, W-state, lower-bound, approximate-rank, constant-delta, superlinear, polynomial, Shell-E-infinity, NORM-BASED, round62]
lean:
statement_sha: bd4f31e67ac11937
---

## Statement

- **(a) (General heterogeneous $W$-tower approximate rank.)** Let $\delta \in [0, 1)$, $\gamma := 1 - \delta^2 \in (0, 1]$, and let $J_1, m_1, J_2, m_2$ be positive integers with $N_1 := J_1 m_1 \le N_2 := J_2 m_2$, $N := N_1 + N_2$, $m_1 \ge \max(16 J_1, 256)$, $m_2 \ge 64$, $J_1, J_2 \ge 32\log_2(2048 N / \gamma^2)$, and $\min(N_1^2,\, N_1 J_2)\sqrt{\frac{\log_2(2 m_2)}{m_2}} \ge 2^{19}\log_2(2N)$ (automatic whenever $m_1 = m_2$). Then
  $$\chi_\delta\Big(\widehat{W_{m_1}^{\otimes J_1} \otimes W_{m_2}^{\otimes J_2}}\Big) \ \ge\ 2^{-18}\,\frac{\min\!\big(N_1^2,\ N_1 J_2 \log_2(2 m_2)\big)}{\log_2(2N)}.$$
- **(b) (Uniform $W$-tower $W_m^{\otimes H}$ shatters $N^{4/3}$ up to $\Omega(N^{3/2}) = \Omega(m^3)$.)** For every $\delta \in [0, 1)$ ($\gamma := 1 - \delta^2$), every integer $m \ge 256$, and every integer $H$ satisfying $H \ge 64\log_2(2048 Hm / \gamma^2) + 2$ and $m \ge 512\log_2(2048 Hm / \gamma^2) + 16$:
  $$\chi_\delta\Big(\widehat{W_m^{\otimes H}}\Big) \ \ge\ \begin{cases} 2^{-21}\,\dfrac{H^2 m \log_2(2m)}{\log_2(2Hm)} & \text{if } H \le m/8, \\[10pt] 2^{-27}\,\dfrac{\min\!\big(m^4,\ m^2 H \log_2(2m)\big)}{\log_2(2Hm)} & \text{if } H > m/8. \end{cases}$$
  In particular, at $H = \lfloor m/8 \rfloor$ ($N = Hm = \Theta(m^2)$), $\chi_\delta(\widehat{W_m^{\otimes H}}) = \Omega(N^{3/2}) = \Omega(m^3)$ (zero log loss, $\delta$-independent constant $2^{-21}$); at $H = \lfloor m^{1/2 + \theta} \rfloor$ ($\theta \in [0, \frac{1}{2})$), $\chi_\delta(\widehat{W_m^{\otimes H}}) = \Omega_\theta(m^{2 + 2\theta})$ (beating [[S40447]] across $m^{1/2} \le H \le m^2$ and settling [[S41321]](d.2)'s superlinear $\chi_\delta(\widehat{W_m^{\otimes J}}) \ge (Jm)^{1+\varepsilon}$ threshold with $\varepsilon = \frac{1}{2}$!).

## Description

First unconditional general-entanglement breakthrough past $N^{4/3}$ on **uniform** $W$-towers $W_m^{\otimes H}$ — holding simultaneously for **all constant $\delta \in [0, 1)$** (even $\gamma = 1 - \delta^2 = 1/\mathrm{poly}(N)$) with explicit $\delta$-independent constants!

- At $H = \lfloor m/8 \rfloor$ ($N = Hm = \Theta(m^2)$ qubits), $\chi_\delta(\widehat{W_m^{\otimes H}}) \ge 2^{-21}\frac{H^2 m \log_2(2m)}{\log_2(2Hm)} = \Omega(N^{3/2}) = \Omega(m^3)$ with **zero logarithmic loss**, strictly beating [[S40447]]'s $N^{4/3 - o(1)}$ across the entire range $m^{1/2} \le H \le m^2$ (attaining $\Omega_\theta(m^{2 + 2\theta})$ vs $m^{2 + \frac{4}{3}\theta - o(1)}$ at $H = \lfloor m^{1/2 + \theta} \rfloor$).
- **Settles [[S41321]](d.2) decisively with $\varepsilon = \frac{1}{2}$:** [[S41321]](d.1) showed that [[S39060]]'s $W$-extent bound only fed $\widetilde\Omega(Jm)$ into `MVPR_\delta(2)` (tying $N^{4/3}$ on $W_m^{\otimes 2J}$), while [[S41321]](d.2) observed that ANY unconditional $\chi_\delta(\widehat{W_m^{\otimes J}}) \ge (Jm)^{1+\varepsilon}$ ($\varepsilon > 0$) breaks the tie and makes `MVPR_\delta(2)` (`S41207`) strictly beat $N^{4/3}$ and iterate toward $N^2$. With $\varepsilon = \frac{1}{2}$ now proved unconditionally, `MVPR_\delta(2)` immediately lifts $W_m^{\otimes 2J}$ to $N^{5/3}/\mathrm{polylog}(N)$ in one step!

Proof idea: applies the Perturbed Multi-Block Shell Reduction Lemma (built from [[S40683]]/[[S40923]] block filtration, shifted shell floor $D_{\min} = \lfloor D_{\max}/2 \rfloor > 0.48 N_1$, signal-vs-error selection, random $w$-flat inside $\Gamma_{x_*}$ suppressing $\|\tilde{\mathcal E}_{\mathrm{off}}\|_2$ by $2^{-D_0/2} \ll 2^{-s}$, and [[S41441]](b)) paired with [[S41440]](a)'s multiplicative $W$-code-capture bound $\kappa(d/2, \widehat{W_{m_2}^{\otimes J_2}}) \le (\frac{d/(2J_2)+9/4}{m_2})^{J_2}$ in two stages ($g = K$ then $g = \lfloor \lambda K \rfloor$ with $\lambda = \min(1, \frac{N_2}{N_1}\sqrt{\frac{\log_2(2m_2)}{m_2}})$). Clause (b) splits $W_m^{\otimes H} = W_m^{\otimes J_1} \otimes W_m^{\otimes J_2}$ with $J_1 = \min(\lfloor H/2 \rfloor, \lfloor m/16 \rfloor)$.

**NORM-BASED** (depends on [[S2305]] and [[S41441]]).

## Evidence

- `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.5 (Theorem 1.5).

## History

- 2026-11-25 created in round 62 by line 27 (Wave 5).
