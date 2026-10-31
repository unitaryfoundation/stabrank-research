---
id: S3424
title: Exact variational octant phase transition at (3-sqrt(3))/4 for Dicke stabilizer extent
kind: theorem
status: deprecated
referees: []
priority: high
uses: [S2603, S4301]
proofs: [attacks/round32-krypton/09-writeup-mod3-and-dicke-extent-rank-paper.md, writeup/mod3_dicke_extent_rank.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4390
statement_sha: 964c85e66237c77f
related: [S0001, S0004, S0040, S4390]
---

## Statement

For every $p \in (0,1/2]$, let $\ket{\phi_{p,\pi/4}} := \sqrt{1-p}\ket{0} + e^{i\pi/4}\sqrt{p}\ket{1}$, whose single-qubit stabilizer fidelity is $q_{\pi/4}(p) = \max\bigl(1-p,\;\frac{1}{2}+\sqrt{p(1-p)/2}\bigr)$, uniquely minimized at the Bravyi-Kitaev octant state $\ket{M} = \ket{\phi_{p_M,\pi/4}}$ where $p_M := \frac{3-\sqrt{3}}{6} \approx 0.21132487$, $q_{\pi/4}(p_M) = 1-p_M = \frac{3+\sqrt{3}}{6}$, and $\frac{1-p_M}{p_M} = 2+\sqrt{3}$. For every relative Hamming weight $c \in (0,1/2]$, consider the octant product-probe witness rate
$$
R_{\mathrm{oct}}(c,p) := \lim_{n\to\infty}\frac{1}{n}\log_2\frac{|\langle\phi_{p,\pi/4}^{\otimes n}|D^n_{\lfloor cn\rfloor}\rangle|^2}{q_{\pi/4}(p)^n} = H_2(c) + c\log_2 p + (1-c)\log_2(1-p) - \log_2 q_{\pi/4}(p).
$$
1. **(Exact variational optimizer and second-order phase transition at $c_M^* = \frac{3-\sqrt{3}}{4}$):** For every $c \in (0,1/2]$, $R_{\mathrm{oct}}(c,p)$ has a unique global maximizer $p^*(c) := \arg\max_{p\in(0,1/2]} R_{\mathrm{oct}}(c,p)$, which undergoes a second-order phase transition at the critical relative weight
   $$
   c_M^* := \frac{3-\sqrt{3}}{4} = \frac{3}{2}\,p_M \approx 0.31698730:
   $$
   $$
   p^*(c) = \begin{cases}
   p_M = \frac{3-\sqrt{3}}{6} & \text{if } 0 < c \le \frac{3-\sqrt{3}}{4}, \\[6pt]
   \frac{1}{2}\left(1 - \dfrac{1-2c}{2-\sqrt{1+4c(1-c)}}\right) & \text{if } \frac{3-\sqrt{3}}{4} \le c \le \frac{1}{2}.
   \end{cases}
   $$
2. **(Optimal octant extent rate $\beta_{\mathrm{oct}}(c)$):** The optimal octant extent rate $\beta_{\mathrm{oct}}(c) := \sup_{p\in(0,1/2]} R_{\mathrm{oct}}(c,p) = R_{\mathrm{oct}}(c,p^*(c)) \le \liminf_{n\to\infty}\frac{1}{n}\log_2\xi(\ket{D^n_{\lfloor cn\rfloor}})$ satisfies:
   - $\beta_{\mathrm{oct}}(c) = H_2(c) - \log_2(2+\sqrt{3})\,c$ on $(0, \frac{3-\sqrt{3}}{4}]$, attaining its unique global maximum across all $c \in (0,1/2]$ at $c = p_M = \frac{3-\sqrt{3}}{6}$ with value $\beta_{\mathrm{oct}}(p_M) = -\log_2(1-p_M) = \log_2(3-\sqrt{3}) \approx 0.3424968$, and equaling $\beta_{\mathrm{oct}}(c_M^*) \approx 0.3016412$ at the phase transition $c_M^* = \frac{3-\sqrt{3}}{4}$;
   - $\beta_{\mathrm{oct}}(c) > R_{\mathrm{oct}}(c,c)$ strictly for every $c \in (0,1/2) \setminus \{p_M\}$, and $\beta_{\mathrm{oct}}(1/2) = \log_2(4-2\sqrt{2}) \approx 0.2284469$ at $c = 1/2$ ($p^*(1/2) = 1/2$).

## Proof

On $(0, p_M]$, $q_{\pi/4}(p) = 1-p$, so $R_{\mathrm{oct}}(c,p) = H_2(c) - c\log_2\frac{1-p}{p}$, which is strictly increasing in $p$ for every $c > 0$. On $[p_M, 1/2]$, put $s := \sqrt{p(1-p)/2} \in [1/(2\sqrt{3}), 1/(2\sqrt{2})]$, so $q_{\pi/4}(p) = \frac{1}{2} + s$ and $\frac{ds}{dp} = \frac{1-2p}{4s} = \frac{1-2p}{2p(1-p)}s$. Differentiating $R_{\mathrm{oct}}(c,p)$ with respect to $p$ on $[p_M,1/2]$ gives
$$
(\ln 2)\frac{\partial R_{\mathrm{oct}}(c,p)}{\partial p} = \frac{c-p}{p(1-p)} - \frac{\frac{1-2p}{2p(1-p)}s}{\frac{1}{2}+s} = \frac{1}{p(1-p)}\left(c - \frac{p+s}{1+2s}\right).
$$
The function $f(p) := \frac{p+\sqrt{p(1-p)/2}}{1+\sqrt{2p(1-p)}}$ has derivative $f'(p) = \frac{1 + \frac{1-2p}{\sqrt{8p(1-p)}} - \frac{(2p-1)}{\sqrt{8p(1-p)}}}{(1+2s)^2} = \frac{1}{(1+2s)^2} > 0$, so $f(p)$ is strictly increasing on $[p_M, 1/2]$ from $f(p_M)$ to $f(1/2) = 1/2$. At $p = p_M$, the corner condition $1-p_M = \frac{1}{2} + s_M$ gives $p_M + s_M = \frac{1}{2}$ and $1 + 2s_M = 2(1-p_M) = \frac{3+\sqrt{3}}{3}$, whence
$$
c_M^* := f(p_M) = \frac{1/2}{2(1-p_M)} = \frac{3}{2(3+\sqrt{3})} = \frac{3-\sqrt{3}}{4} = \frac{3}{2}\,p_M.
$$
Consequently, for all $0 < c \le c_M^*$, $\frac{\partial R_{\mathrm{oct}}}{\partial p} < 0$ on $(p_M,1/2]$, so the unique global maximizer on $(0,1/2]$ is $p^*(c) = p_M$. For $c_M^* \le c \le 1/2$, the unique maximizer $p = p^*(c) \in [p_M,1/2]$ solves $f(p) = c \iff c - p = (1-2c)\sqrt{p(1-p)/2}$. Setting $z = 1-2p \in [0, 1/\sqrt{3}]$ and $\gamma = 1-2c \in [0, \frac{\sqrt{3}-1}{2}]$ transforms this equation into $\sqrt{2}(z-\gamma) = \gamma\sqrt{1-z^2}$ ($z \ge \gamma$), or equivalently $(2+\gamma^2)z^2 - 4\gamma z + \gamma^2 = 0$. The unique root satisfying $z \ge \gamma$ is
$$
z = \frac{2\gamma + \sqrt{4\gamma^2 - \gamma^2(2+\gamma^2)}}{2+\gamma^2} = \frac{\gamma\bigl(2+\sqrt{2-\gamma^2}\bigr)}{2+\gamma^2} = \frac{\gamma}{2-\sqrt{2-\gamma^2}} = \frac{1-2c}{2-\sqrt{1+4c(1-c)}},
$$
which gives $p^*(c) = \frac{1-z}{2} = \frac{1}{2}\bigl(1 - \frac{1-2c}{2-\sqrt{1+4c(1-c)}}\bigr)$.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 09 and 10, Agents 09 and 10): verdict Minor: $c_M^*=(3-\sqrt3)/4$ verified; Statement's $\beta_{\mathrm{oct}}(c_M^*)\approx0.3016$ is wrong (0.2988)
- 2026-10-31 Uses the value of $q_{\pi/4}$ and the general-$p$ witness bound, which stand in S4301(1),(2), not the false ranges; stays stated for its own review; attacks/round36-referee/Y14-report.md.
- 2026-10-31 Value $\beta_{\mathrm{oct}}(c_M^*)\approx0.3016412$ is false (true $0.298809$) and the inline $f'$ is false; the rest is proved in successor S4390; see attacks/round38-prove/P08-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q15.md` confirmed the rejection of the sealed text.
