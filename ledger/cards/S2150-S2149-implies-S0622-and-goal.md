---
id: S2150
aliases: [S2150]
kind: theorem
title: "S2149 implies S0622 and super-quadratic Dicke stabilizer rank S0023"
status: stated
priority: high
date: 2026-04-14
round: attacks/round30-structure
uses: [S0623, S2243, S2240, S4064, S4104]
assumes: [S2149]
concludes: [S0622, S0023]
related: [S1926, S1927, S2146, S2144, S2145, S2147, S2148, S2260, S2263, S4063, S4093]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#thm-52]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md, attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [Dicke, reduction, layer-multiplicity, super-quadratic, cell-pruning]
lean:
statement_sha: f16fdcb0a40686d5
---

## Statement

Assume `S2149` holds for some integers $\mu_0 \ge 1$ and $k > 2\mu_0$. Then for every $0 < \epsilon < \frac{k}{2\mu_0} - 1$,
$$\chi(D^n_k) \ge \Omega_{k, \mu_0, \delta}\!\left(\left(\frac{n}{\log n}\right)^{k/\mu_0}\right) - O(n^2) = \omega(n^{2 + \epsilon}).$$
In particular, `S0622` and `S0023` hold.

## Description

Proves that the weakened high-deep layer multiplicity conjecture `S2149` at $k > 2\mu_0$ suffices to resolve the super-quadratic Dicke stabilizer rank goal (`S0622` and `S0023`). Applying the master layer cell-pruning theorem (`S2144`) to the modified decomposition from `S2149` with $T_0 = 3\mu_0 + k + \lceil k \log_2 n \rceil$ gives
$$\delta \binom{n}{k} - |E_{\mathrm{sh}}| \le \left(M_{\mathrm{lo}} + |\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu_0, T_0)|\right) D_k(T_0) \le \left(M_{\mathrm{lo}} + \binom{|W_{> T_0}| + \mu_0}{\mu_0}\right) D_k(T_0).$$
Since $M_{\mathrm{lo}} + |W_{> T_0}| = |W| \le M + O(n^2)$, $|E_{\mathrm{sh}}| = O(n^{-k})$, and $D_k(T_0) = O_k((\log n)^k)$, we obtain $(M + O(n^2) + 1)^{\mu_0} \ge \Omega_{k, \mu_0, \delta}((n / \log n)^k)$, hence $M \ge \Omega((n / \log n)^{k/\mu_0}) - O(n^2) = \omega(n^{2 + \epsilon})$ whenever $k > 2\mu_0$.

## Evidence

Proved in `attacks/round30-structure/24-layer-cell-pruning.md` (Section 5.3, Theorem 5.2).

**Referee Note (`29-referee-24-layer-protrusion.md`):** Unconditionally proved via `S2243` and `S2244` (replacing `S2148`) with $E_{\mathrm{low}} = U_{\le T_*}$.

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
- 2026-10-14 refereed by round 30 route 29 (attacks/round30-structure/29-referee-24-layer-protrusion.md Section 1.3): reduction from S2149 to S0622 and S0023 proved unconditionally via S2243 and S2244. Status set to refereed.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: missing step: sealed S2149 bounds multiplicity on layer points, while closure needs a Hilbert bound on the overlap in $\mathbb F_2^n$. The refereed proof assumed the Hilbert form.
- 2026-10-30 Stays stated: the slicing display is S4104(3), and the step from sealed S2149 to the Hilbert bound stays missing. See attacks/round36-referee/Z3-report.md.
- 2026-10-30 The slicing display is S4104(3); the card never invokes S0052; attacks/round36-referee/Y1-report.md.
- 2026-10-31 Still open: with S4104(3) only $h_{Y^+}(k)$ for the overlap above the layer is missing; S2149 says nothing there; see attacks/round38-prove/P11-report.md.
