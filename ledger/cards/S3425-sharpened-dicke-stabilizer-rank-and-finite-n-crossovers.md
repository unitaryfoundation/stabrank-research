---
id: S3425
title: Sharpened Dicke stabilizer rank lower bounds and finite-n crossover thresholds
kind: theorem
status: deprecated
referees: []
priority: high
uses: [S0030, S2442, S2603, S3420, S3424, S4301]
proofs: [attacks/round32-krypton/09-writeup-mod3-and-dicke-extent-rank-paper.md, writeup/mod3_dicke_extent_rank.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4392
statement_sha: 85a698d4079d0c40
related: [S0001, S0004, S0040, S4392]
---

## Statement

Let $n \ge 2$ and $1 \le k \le n-1$, and put $k_* = \min(k,n-k)$ and $c = k_*/n \in (0,1/2]$.
1. **(Finite-$n$ and asymptotic stabilizer rank lower bounds):** The exact stabilizer rank $r = \chi(\ket{D^n_k})$ satisfies $r \ge \lceil(n-k_*+1)/2\rceil$ together with
   $$
   4\sqrt{r\log_2(2r)} \ge \log_2\mathcal{S}_*(r) \ge \log_2\mathcal{S}_{\mathrm{DP}}(r) \ge \log_2\xi(\ket{D^n_k}) \ge \max_{p\in(0,1/2]}\log_2\frac{\binom{n}{k}p^{k_*}(1-p)^{n-k_*}}{q_{\pi/4}(p)^n}.
   $$
   In particular, for every fixed $c \in (0,1/2]$ and $k_* = \lfloor cn\rfloor$,
   $$
   \chi(\ket{D^n_{\lfloor cn\rfloor}}) \ge \frac{\beta_{\mathrm{oct}}(c)^2}{32+o(1)}\,\frac{n^2}{\log_2 n} = \Omega\left(\frac{n^2}{\log n}\right),
   $$
   where $\beta_{\mathrm{oct}}(c) = R_{\mathrm{oct}}(c,p^*(c)) \in [0.228447, 0.342497]$ for $c \in [\sin^2(\pi/8), 1/2]$, improving all asymptotic rank constants of `S2442` by a factor of $9$ from `S3420` and a further factor of $(\beta_{\mathrm{oct}}(c)/R_{\mathrm{oct}}(c,c))^2$ from `S3424`.
2. **(Explicit finite-$n$ crossover thresholds):** Using $\mathcal{S}_{\mathrm{DP}}(r)$ and the exact octant extent bound:
   - At $k = \lfloor n/5\rfloor$ ($c = 1/5 \approx p_M$, $\beta_{\mathrm{oct}}(1/5) \approx 0.341963$), the extent-rank bound strictly exceeds the linear lower bound $\lceil(n-k+1)/2\rceil = 27$ starting at **$n = 66$** ($\chi \ge 28$) and strictly exceeds $n$ starting at **$n = 426$** ($\chi \ge 427$).
   - At $k = \lfloor n/3\rfloor$ ($c = 1/3$, $\beta_{\mathrm{oct}}(1/3) \approx 0.291009$), the extent-rank bound strictly exceeds $\lceil(n-k+1)/2\rceil = 27$ starting at **$n = 79$** ($\chi \ge 28$) and strictly exceeds $n$ starting at **$n = 695$** ($\chi \ge 696$).
   - At $k = \lfloor n/7\rfloor$ ($c = 1/7 \approx \sin^2(\pi/8)$, $\beta_{\mathrm{oct}}(1/7) \approx 0.320832$), the extent-rank bound strictly exceeds $\lceil(n-k+1)/2\rceil = 40$ starting at **$n = 91$** ($\chi \ge 41$) and strictly exceeds $n$ starting at **$n = 504$** ($\chi \ge 505$).
   - At the balanced middle layer $k = n/2$ ($c = 1/2$, even $n$, $\beta_{\mathrm{oct}}(1/2) \approx 0.228447$), the extent-rank bound strictly exceeds $\lceil(n/2+1)/2\rceil = 24$ starting at **$n = 94$** ($\chi \ge 25$) and strictly exceeds $n$ starting at **$n = 1{,}246$** ($\chi \ge 1{,}247$).

## Proof

Combining the sharpened rank-extent bound $\xi(\ket{D^n_k}) \le \mathcal{S}_{\mathrm{DP}}(r) \le \mathcal{S}_*(r) \le 2^{4\sqrt{r\log_2(2r)}}$ (`S3420`) with the optimal octant magic-state witness lower bound (`S2441`, `S2603`, `S3424`) gives $16r\log_2(2r) \ge (\beta_{\mathrm{oct}}(c)n - O(\log n))^2$. Since $\log_2(2r) \le (2+o(1))\log_2 n$ for $r \le n^2$, we obtain $r \ge \frac{\beta_{\mathrm{oct}}(c)^2}{32+o(1)}\frac{n^2}{\log_2 n}$. The explicit finite-$n$ crossover thresholds in Part (2) are obtained by comparing the smallest $r$ with $\mathcal{S}_{\mathrm{DP}}(r) \ge \max_{p\in\{p_M, p^*(k_*/n)\}}\binom{n}{k}p^{k_*}(1-p)^{n-k_*}/q_{\pi/4}(p)^n$ against $\lceil(n-k_*+1)/2\rceil$ and $n$ (`scripts/round32_agent09_checks.py`).

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 09 and 10, Agents 09 and 10): verdict Minor: part 1 correct; stated $\beta_{\mathrm{oct}}(1/3)$, $\beta(1/7)$ wrong (0.2865, 0.3202)
- 2026-10-31 Invokes only the general-$p$ witness bound, now S4301(2); neither statement nor proof invokes S2440 or S2443; stays stated for its own review; attacks/round36-referee/Y14-report.md.
- 2026-10-31 Part 2 rates are false ($\beta(1/3)=0.2865$, not $0.2910$); Part 1 is true; successor S4392 has constant 16 and four hand-checked bounds; see attacks/round38-prove/P08-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q16.md` confirmed the rejection of the sealed text.
