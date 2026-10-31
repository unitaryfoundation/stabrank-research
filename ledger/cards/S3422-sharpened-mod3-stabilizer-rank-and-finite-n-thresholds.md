---
id: S3422
title: Sharpened MOD_3 stabilizer rank lower bounds and explicit finite-n thresholds
kind: theorem
status: refereed
priority: high
uses: [S1701, S1702, S2304, S2305, S3420]
proofs: [attacks/round32-krypton/09-writeup-mod3-and-dicke-extent-rank-paper.md, writeup/mod3_dicke_extent_rank.tex]
date: 2026-10-26
round: attacks/round32-krypton
referees: [attacks/round36-referee/referee-N102.md]
statement_sha: f55d46400c1a66db
related: [S0001, S0040]
---

## Statement

Let $n \ge 2$ and $j \in \{0,1,2\}$, and let $t^{(n)}_{3,j} = \mathbf{1}_{|x|\equiv j\pmod 3}$, $\hat{t}^{(n)}_{3,j} = \|t^{(n)}_{3,j}\|_2^{-1}t^{(n)}_{3,j}$, $\tilde{t}^{(n)}_{3,j} = H^{\otimes n}\hat{t}^{(n)}_{3,j}$, and $\delta_j = \|t^{(n)}_{3,j}\|_2^2 2^{-n} \ge \frac{1-2^{1-n}}{3}$.
1. **(Exact stabilizer rank):** The exact stabilizer rank $k = \chi(t^{(n)}_{3,j}) = \chi(\hat{t}^{(n)}_{3,j}) = \chi(\tilde{t}^{(n)}_{3,j})$ satisfies
   $$
   4\sqrt{k\log_2(2k)} \ge \log_2\mathcal{S}_*(k) \ge \log_2\mathcal{S}_{\mathrm{DP}}(k) \ge n\log_2(8-4\sqrt{3}) - \log_2\frac{3}{1-2^{1-n}},
   $$
   where $\log_2(8-4\sqrt{3}) \approx 0.10003137$. Consequently,
   $$
   \chi(t^{(n)}_{3,j}) = \chi(H^{\otimes n}\hat{t}^{(n)}_{3,j}) \ge \frac{\bigl(\log_2(8-4\sqrt{3})\bigr)^2}{32+o(1)}\,\frac{n^2}{\log_2 n} \approx 3.127\times 10^{-4}\,\frac{n^2}{\log_2 n} = \Omega\left(\frac{n^2}{\log n}\right),
   $$
   improving the leading asymptotic constant of `S2304` by a factor of $9$.
2. **(Approximate stabilizer rank below the $\sqrt{1-\delta_j}$ threshold):** For every $0 \le \delta < \sqrt{1-\delta_j}$, $k = \chi_\delta(\hat{t}^{(n)}_{3,j}) = \chi_\delta(\tilde{t}^{(n)}_{3,j})$ satisfies
   $$
   4\sqrt{(k+1)\log_2(2k+2)} \ge \log_2\mathcal{S}_*(k+1) \ge \log_2\mathcal{S}_{\mathrm{DP}}(k+1) \ge n\log_2(8-4\sqrt{3}) + \log_2\frac{9\delta_j(1-\delta_j-\delta^2)}{4}.
   $$
3. **(Explicit non-asymptotic thresholds):** For all $j \in \{0,1,2\}$, $\chi(t^{(n)}_{3,j}) \ge 2$ for all $n \ge 16$, $\ge 3$ for $n \ge 32$, $\ge 4$ for $n \ge 44$, $\ge 5$ for $n \ge 55$, $\ge 6$ for $n \ge 66$, $\ge 11$ for $n \ge 116$, $\ge 21$ for $n \ge 182$, $\ge 51$ for $n \ge 332$, and $\chi(t^{(n)}_{3,j}) > n$ for all $n \ge 9{,}283$.

## Proof

By `S1702` and `S2304`, $\xi(\hat{t}^{(n)}_{3,j}) = \xi(\tilde{t}^{(n)}_{3,j}) \ge \delta_j(8-4\sqrt{3})^n$ with $\delta_j \ge (1-2^{1-n})/3$. Combining this lower bound with the sharpened rank-extent hierarchy $\xi(\hat{t}^{(n)}_{3,j}) \le \mathcal{S}_{\mathrm{DP}}(k) \le \mathcal{S}_*(k) \le 2^{4\sqrt{k\log_2(2k)}}$ of `S3420` yields (1). For (2), applying the span-capture bound $\norm{P_{V'}\ket{\phi}}_2^2 \le \mathcal{S}_{\mathrm{DP}}(k+1)F_S(\ket{\hat{\phi}})$ (`S2305` and `S3420`) to the augmented subspace $V' = V + \mathrm{span}\{\ket{+}^{\otimes n}\}$ and the residual $\ket{u_j} = \frac{1}{3\sqrt{\delta_j}}(\bar{\zeta}^j\ket{\hat{\psi}_3}^{\otimes n} + \zeta^j\ket{\bar{\hat{\psi}}_3}^{\otimes n})$ of `S2304` gives $\mathcal{S}_{\mathrm{DP}}(k+1) \ge \frac{9\delta_j(1-\delta_j-\delta^2)}{4}(8-4\sqrt{3})^n$. Part (3) follows by evaluating $\mathcal{S}_{\mathrm{DP}}(k)$ against $\frac{1-2^{1-n}}{3}(8-4\sqrt{3})^n$ (`scripts/round32_agent09_checks.py`).

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 09 and 10, Agents 09 and 10): verdict Correct: S2304's proof with S3420 in place of S2301; thresholds to $n=66$ recomputed, larger ones script-only Status unchanged.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N102.md`): Correct. Parts 1, 2 re-derived; thresholds up to $\ge51$ checked by hand with exact $\mathcal S_{\mathrm{DP}}$. $n\ge9283$ rests on the script, logic inspected, not re-run; hand estimate agrees. |
- 2026-10-31 `scripts/round32_agent09_checks.py` was rerun by the coordinator and confirms the threshold $n=9283$, which `attacks/round36-referee/referee-N102.md` could not run.
