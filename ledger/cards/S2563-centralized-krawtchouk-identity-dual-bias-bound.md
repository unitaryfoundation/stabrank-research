---
id: S2563
kind: lemma
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N04.md]
priority: normal
tags: [krawtchouk, fourier-analysis, dual-bias, generating-function, dicke]
uses: []
related: [S1643, S1644, S2564, S2569]
created: 2026-10-22
updated: 2026-10-22
author: round31-argon-14
title: "Exact centralized Krawtchouk identity and elementary dual-bias upper bound"
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
statement_sha: 36f594bbebaaf957
---

## Statement

For integers $n \ge 1$ and $0 \le k, w \le n$, let $K_k(w; n) := \sum_{j=0}^k (-1)^j \binom{w}{j} \binom{n-w}{k-j} = [t^k](1-t)^w(1+t)^{n-w}$ be the binary Krawtchouk polynomial, and let $b(w) := |n - 2w| \in [0, n]$ be the central bias of weight $w$, so that $\min(w, n-w) = \frac{n - b(w)}{2}$.

1. **(Exact Centralized Krawtchouk Expansion):**
   $$K_k(w; n) = \mathrm{sgn}(n - 2w)^k \sum_{p=0}^{\lfloor k/2 \rfloor} (-1)^p \binom{\frac{n - b(w)}{2}}{p} \binom{b(w)}{k - 2p}$$
   (with the convention $0^0 = 1$ when $n = 2w$ and $k = 0$, and $K_k(n/2; n) = (-1)^{k/2}\binom{n/2}{k/2}\mathbf{1}_{2 \mid k}$).

2. **(Monotone Dual-Bias Upper Bound):** Define the centralized Krawtchouk envelope
   $$B_k(b; n) := \sum_{p=0}^{\lfloor k/2 \rfloor} \binom{\lfloor (n - b)/2 \rfloor}{p} \binom{b}{k - 2p} \qquad (0 \le b \le n,\, b \equiv n \pmod 2).$$
   Then for every $0 \le w \le n$:
   - $|K_k(w; n)| \le B_k(|n - 2w|; n)$;
   - for even $k$, $B_k(0; n) = \binom{\lfloor n/2 \rfloor}{k/2}$; for odd $k$, $B_k(0; n) = 0$ and $B_k(1; n) = \binom{\lfloor (n-1)/2 \rfloor}{(k-1)/2}$;
   - for $k \le n/2$, if $|n - 2w| \le \sqrt{\theta n}$ with $\theta \ge 1$, then
     $$B_k(|n - 2w|; n) \le \sum_{p=0}^{\lfloor k/2 \rfloor} \binom{\lfloor n/2 \rfloor}{p} \binom{\lfloor \sqrt{\theta n} \rfloor}{k - 2p}.$$

## Proof

**Part 1:** Let $m = \min(w, n - w) = \frac{n - b(w)}{2}$.
- If $w \le n/2$, then $n - 2w = b(w) \ge 0$ and $n - w = w + b(w)$, so the generating function of $K_k(w; n)$ factors as
  $$(1 - t)^w (1 + t)^{n - w} = (1 - t)^m (1 + t)^{m + b(w)} = (1 - t^2)^m (1 + t)^{b(w)}.$$
  Extracting the coefficient of $t^k$ gives $K_k(w; n) = \sum_{p=0}^{\lfloor k/2 \rfloor} (-1)^p \binom{m}{p} \binom{b(w)}{k - 2p}$.
- If $w > n/2$, then $n - 2w = -b(w) < 0$ and $w = (n - w) + b(w) = m + b(w)$, so
  $$(1 - t)^w (1 + t)^{n - w} = (1 - t^2)^m (1 - t)^{b(w)}.$$
  Extracting $[t^k]$ gives $K_k(w; n) = \sum_{p=0}^{\lfloor k/2 \rfloor} (-1)^p \binom{m}{p} (-1)^{k-2p} \binom{b(w)}{k - 2p} = (-1)^k \sum_{p=0}^{\lfloor k/2 \rfloor} (-1)^p \binom{m}{p} \binom{b(w)}{k - 2p}$.

Combining the two cases gives the exact identity.

**Part 2:** Applying the triangle inequality to the alternating sum in Part 1 yields $|K_k(w; n)| \le \sum_{p=0}^{\lfloor k/2 \rfloor} \binom{(n - b(w))/2}{p} \binom{b(w)}{k - 2p} = B_k(b(w); n)$. Specializing to $b = 0$ leaves only the $2p = k$ term, and specializing to $b = 1$ for odd $k$ leaves only the $2p = k - 1$ term. Finally, since $\frac{n - b(w)}{2} \le \lfloor n/2 \rfloor$ and $b(w) \le \lfloor \sqrt{\theta n} \rfloor$, each term is bounded by $\binom{\lfloor n/2 \rfloor}{p} \binom{\lfloor \sqrt{\theta n} \rfloor}{k - 2p}$. $\blacksquare$

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N04.md`): Minor. Identity and envelope hold. $\mathrm{sgn}$ is undefined in the sealed text; the route's $\mathrm{sgn}(0)=1$ makes display and parenthetical agree. With $\mathrm{sgn}(0)=0$ the display fails at $n=2w$. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: the proof needs no card (attacks/round36-referee/referee-N04.md).
