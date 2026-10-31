---
id: S3423
title: Variational duality of real-amplitude product probes and Dicke stabilizer fidelity
kind: proposition
status: refereed
priority: normal
uses: [S2603, S4300]
proofs: [attacks/round32-krypton/09-writeup-mod3-and-dicke-extent-rank-paper.md, writeup/mod3_dicke_extent_rank.tex]
date: 2026-10-26
round: attacks/round32-krypton
referees: [attacks/round36-referee/referee-N102.md]
statement_sha: b396956183a71ef8
related: [S0001, S0004, S0040]
---

## Statement

For every $p \in (0,1/2]$, let $\ket{\phi_{p,0}} := \sqrt{1-p}\ket{0} + \sqrt{p}\ket{1}$, whose single-qubit stabilizer fidelity is $F_S(\ket{\phi_{p,0}}) = \max\bigl(1-p,\;\frac{1}{2}+\sqrt{p(1-p)}\bigr)$, minimized at $p_H := \sin^2(\pi/8) = \frac{2-\sqrt{2}}{4}$ where $F_S(\ket{H}) = \cos^2(\pi/8)$ and $\frac{1-p_H}{p_H} = 3+2\sqrt{2} = (\sqrt{2}+1)^2$. For every relative Hamming weight $c \in (0,1/2]$, the single-qubit real-probe witness rate
$$
R_0(c,p) := \lim_{n\to\infty}\frac{1}{n}\log_2\frac{|\langle\phi_{p,0}^{\otimes n}|D^n_{\lfloor cn\rfloor}\rangle|^2}{F_S(\ket{\phi_{p,0}})^n} = H_2(c) + c\log_2 p + (1-c)\log_2(1-p) - \log_2 F_S(\ket{\phi_{p,0}})
$$
has the unique global maximizer $p_0^*(c) := \arg\max_{p\in(0,1/2]} R_0(c,p)$ given by
$$
p_0^*(c) = \begin{cases}
\sin^2(\pi/8) = \frac{2-\sqrt{2}}{4} & \text{if } 0 < c \le c^* := 1 - \frac{1}{\sqrt{2}}, \\[4pt]
\dfrac{c^2}{c^2+(1-c)^2} & \text{if } 1 - \frac{1}{\sqrt{2}} \le c \le \frac{1}{2},
\end{cases}
$$
and its maximum value $\sup_{p\in(0,1/2]} R_0(c,p) = R_0(c,p_0^*(c))$ coincides across the entire interval $(0,1/2]$ with the exact stabilizer fidelity decay rate $\gamma(c) = \lim_{n\to\infty}-\frac{1}{n}\log_2 F_S(\ket{D^n_{\lfloor cn\rfloor}})$ of `S2440`:
$$
R_0(c,p_0^*(c)) = \gamma(c) = \begin{cases}
H_2(c) - 2\log_2(1+\sqrt{2})\,c & \text{if } 0 < c \le 1 - \frac{1}{\sqrt{2}}, \\[4pt]
1 - H_2(c) & \text{if } 1 - \frac{1}{\sqrt{2}} \le c \le \frac{1}{2}.
\end{cases}
$$

## Proof

On $(0, p_H]$, $F_S(\ket{\phi_{p,0}}) = 1-p$, so $R_0(c,p) = H_2(c) - c\log_2\frac{1-p}{p}$, which is strictly increasing in $p$ for all $c > 0$ and attains $H_2(c) - 2\log_2(1+\sqrt{2})c$ at $p = p_H$. On $[p_H, 1/2]$, $F_S(\ket{\phi_{p,0}}) = \frac{1}{2} + \sqrt{p(1-p)}$, and differentiating with respect to $p$ yields
$$
(\ln 2)\frac{\partial R_0(c,p)}{\partial p} = \frac{c-p}{p(1-p)} - \frac{\frac{1-2p}{2\sqrt{p(1-p)}}}{\frac{1}{2}+\sqrt{p(1-p)}} = \frac{1}{p(1-p)}\left(c - \frac{p+\sqrt{p(1-p)}}{1+2\sqrt{p(1-p)}}\right).
$$
The function $g_0(p) := \frac{p+\sqrt{p(1-p)}}{1+2\sqrt{p(1-p)}}$ is strictly increasing on $[p_H,1/2]$ from $g_0(p_H) = \frac{1/2}{2(1-p_H)} = 2p_H = 1 - 1/\sqrt{2} = c^*$ (since $1-p_H = \frac{1}{2}+\sqrt{p_H(1-p_H)}$) to $g_0(1/2) = 1/2$. Therefore:
- For $0 < c \le c^* = 1 - 1/\sqrt{2}$, $\frac{\partial R_0}{\partial p} \le 0$ on $(p_H,1/2]$, so the unique global maximizer is pinned at the corner $p_0^*(c) = p_H = \sin^2(\pi/8)$ with value $H_2(c) - 2\log_2(1+\sqrt{2})c$.
- For $c^* \le c \le 1/2$, the unique maximizer solves $g_0(p) = c \iff c - p = (1-2c)\sqrt{p(1-p)} \iff (c-p)^2 = (1-2c)^2 p(1-p) \iff (c^2+(1-c)^2)p^2 - 2c^2 p + c^2 = 0 \iff \bigl(\sqrt{c^2+(1-c)^2}\,p - \frac{c^2}{\sqrt{c^2+(1-c)^2}}\bigr)^2 = 0$, giving $p_0^*(c) = \frac{c^2}{c^2+(1-c)^2}$. At this point, $\frac{1}{2}+\sqrt{p_0^*(1-p_0^*)} = \frac{1}{2} + \frac{c(1-c)}{c^2+(1-c)^2} = \frac{1}{2(c^2+(1-c)^2)}$, so $R_0(c,p_0^*(c)) = H_2(c) + 2c\log_2 c + 2(1-c)\log_2(1-c) + 1 = 1 - H_2(c) = \gamma(c)$.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 09 and 10, Agents 09 and 10): verdict Minor: result verified; the displayed quadratic in the card has no real root Status unchanged.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N102.md`): Minor. Card's quadratic and perfect square are false: the equation is $(2p-1)(Zp-c^2)=0$, $Z=c^2+(1-c)^2$. The root $p=c^2/Z$ stands, so every sealed clause holds. |
- 2026-10-31 The rate $\gamma$ of S2440(3) stands unchanged in S4300(3); attacks/round36-referee/Y14-report.md.
