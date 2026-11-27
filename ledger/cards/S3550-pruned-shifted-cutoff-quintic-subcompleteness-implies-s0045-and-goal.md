---
id: S3550
kind: theorem
title: "Pruned shifted-cutoff quintic Dicke deep-shadow sub-completeness implies S0045, S0622, and S0023"
status: refuted
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S0623, S2346, S3188, S3206, S3220, S3540, S3541, S3548]
assumes: [S3549]
concludes: [S0045, S0622, S0023]
related: [S0023, S0045, S0351, S0622, S2149, S3549, S0001, S0004]
proofs: [attacks/round32-krypton/15-referee-wave3-and-round32-audit.md]
referees: []
tags: [reduction, Dicke, quintic-dicke, super-quadratic, s3549, s0045, s0622, s0023]
superseded_by: S3743
statement_sha: 8668340530023bcd
---

## Statement

If Conjecture [[S3549]] holds, then for all sufficiently large $n$:
$$\chi(D^n_5) \ge \min\!\left\{n^2,\; \frac{\delta \binom{n}{5}}{D_5(T_*)} - O(n^2)\right\} = \Omega_\delta\!\left(\frac{n^5}{(\log n)^5}\right) = \omega(n^2),$$
establishing Conjecture [[S0045]], Conjecture [[S0622]], and Conjecture [[S0023]].

## Proof

Suppose $M = \chi(D^n_5) \le n^2$. By [[S3548]](1) (using `S2346`, `S3188`, `S3206`, `S3220`, `S3540`, and `S3541`), modifying the decomposition by at most $C n^2$ shallow flats produces $M_{\mathrm{mod}} \le (C + 1)n^2$ flats such that
$$\binom{n}{5} \le M_{\mathrm{mod}} \cdot D_5(T_*) + \left|\Lambda_5 \cap \big(\operatorname{Ov}_3(H_{\mathrm{deep}}^{\mathrm{pruned}}) \setminus U_{\le T_*}\big)\right|.$$
Applying Conjecture [[S3549]] yields $M_{\mathrm{mod}} \cdot D_5(T_*) \ge \delta \binom{n}{5}$, where $D_5(T_*) = \Theta((\log n)^5)$ (`S3220`). Hence $M_{\mathrm{mod}} = \Omega_\delta(n^5 / (\log n)^5)$, contradicting $M_{\mathrm{mod}} \le (C + 1)n^2$ for large $n$. Thus $\chi(D^n_5) > n^2$ (and if [[S3549]] holds at general $M$, $\chi(D^n_5) = \Omega_\delta(n^5/(\log n)^5)$), establishing [[S0045]], [[S0622]], and (by [[S0623]]) [[S0023]]. $\blacksquare$

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 15, Agent 15): "$\min\{n^2,\dots\}=\Omega(n^5/\log^5n)$" impossible; proof gives only $\chi>n^2$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-13-15-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: $\min\{n^2,\dots\}=\Omega(n^5/\log^5n)$ is false; S3743 is the correct min, Hilbert measure, tied cutoff.
