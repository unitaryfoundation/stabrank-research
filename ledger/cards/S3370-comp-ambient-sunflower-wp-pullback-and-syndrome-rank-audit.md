---
id: S3370
aliases: [S3370]
kind: computation
title: "Capped verification of ambient sunflower-to-Wp pullback, general syndrome-rank decomposition, and multi-cell immunity"
status: stated
priority: normal
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
agent: 6
uses: [S3126, S3360, S3363, S3364, S3365, S3368, S3703, S3704, S3951, S3952]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S3366, S3367, S3369]
proofs: [attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#sec-7, scripts/r32_06_sunflower_ov4_w_pullback_check.py]
referees: []
tags: [Dicke, computation, sunflower-pullback, syndrome-rank, multi-cell-immunity, round32]
statement_sha: 7a6868f93ef47127
---

## Statement

The capped verification suite `scripts/r32_06_sunflower_ov4_w_pullback_check.py` (executed via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 python -u scripts/r32_06_sunflower_ov4_w_pullback_check.py`, peak RSS `0.04 GiB`, exit code `0`) computationally verifies:
1. **(Ambient Sunflower-to-$W_p$ Pullback `S3360`):** Across $k \in \{3, 5, 7\}$, all core sizes $r \in \{0, \dots, k-1\}$, and $p \in \{3, 4, 5, 6\}$ ($45$ configurations) and $450$ random $\mathbb{Z}_4$-quadratic forms on $\mathbb{F}_2^n$, $|\tilde{\iota}(c)| = r + |c|(k - r)$ on all $2^p$ points of $\mathbb{F}_2^p$, $\tilde{\iota}^{-1}(\widetilde{F}_p \cap \Lambda_k) = \Lambda_1(\mathbb{F}_2^p) = \{e_1, \dots, e_p\}$, and $(q_l \circ \tilde{\iota})(c) \pmod 4$ matches the explicit carry-free $\mathbb{Z}_4$-quadratic formula identically.
2. **(Sub-Sunflower Full-Support Law, Direct-Product Decomposition, Codimension-1 Classification, and Weight-3 Shell Law `S3362`–`S3364`):** Across $13,200$ syndrome configurations for $p \in \{3, 4, 5, 6\}$ and all petal hit counts $s_l \in \{0, 1, \dots, p\}$, $F_{I_l} = \iota(\mathrm{Odd}(\mathbb{F}_2^{I_l})) \subseteq W_l$, $s_l \le \dim W_l + 1$, $|W_l| = 2^{p - 1 - \rho_l}$ for $s_l \ge 1$, $\mathrm{codim}_{F_p}(W_l) = 1 \iff (1 \le s_l \le p - 1,\ \rho_l = 1,\ W_l = H_{I_l}^{\mathrm{odd}})$, zero Type $(2, 1)$ weight-3 triples occur, and $|W_l \cap \Lambda_3(\mathbb{F}_2^p)| = \binom{s_l}{3} + s_l \sum_{v \ne 0} \binom{a_v}{2} + \sum_{v_1+v_2+v_3=0} a_{v_1} a_{v_2} a_{v_3}$.
3. **(Subflat $\Lambda_{\le 1}$-Confinement and Codimension-$\le 2$ Outside Restriction `S3365`):** Across $600$ random subflats $W' \subseteq \mathrm{Odd}(\mathbb{F}_2^p)$ ($p \in \{5, 6, 7\}$, $s' \in \{0, 1, 2, 3, 4\}$), $\phi_{W'}^{-1}(W' \cap \Lambda_1(\mathbb{F}_2^p)) \subseteq \Lambda_{\le 1}(\mathbb{F}_2^{d'})$ and pinning $\delta(s') = \min(s', 2) \in \{0, 1, 2\}$ coordinates outside a maximal-degree monomial produces a $(d' - \delta(s'))$-dimensional subflat $W'' \subseteq W' \setminus \Lambda_1(\mathbb{F}_2^p)$ with zero $\Lambda_1$ points and $\ge 2^{d' - \delta(s') - r}$ support points.
4. **(Multi-Cell Same-Cell Disjoint-Pair Codimension-1 Immunity `S3368`):** Across all $510$ affine hyperplanes $B \subseteq \mathbb{F}_2^9$ with $\alpha(x_1) = \alpha(x_2)$ for a disjoint pair $x_1, x_2 \in \Lambda_3(\mathbb{F}_2^9)$, $u_{12} = x_1 + x_2 \in \mathrm{dir}(B)$ and $\alpha(u_{12} + x_3) = \alpha(x_3)$ for all $84$ points $x_3 \in \Lambda_3(\mathbb{F}_2^9)$.

## Description

Records the capped computational verification of all structural identities and bounds proved in `S3360`–`S3368`.

## Evidence

Verified by `scripts/r32_06_sunflower_ov4_w_pullback_check.py` (Section 7 of `attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md`).

## History

- 2026-10-26: Created in Round 32 (branch `krypton`) by Agent 06.
- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 06, Agent 06): verdict Wrong (counts): script sound, but Statement says 45/450/13,200 where the loops give 60/600/12,480
- 2026-10-30 attacks/round35-repair/succ-07-report.md: tests clause (1) and the end bound $s_l\le\dim W_l+1$, both true; stays `stated`, counts wrong in the review.
- 2026-10-30 attacks/round35-repair/W2-I-report.md: computation listing; S3120 is dropped and S3121 goes to S3951, S3952.
