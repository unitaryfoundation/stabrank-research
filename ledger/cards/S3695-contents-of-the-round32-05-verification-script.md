---
id: S3695
aliases: [S3695]
kind: computation
title: Exact contents of the round 32 route 05 verification script
status: proved
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: []
assumes: []
concludes: []
related: [S3359, S3680, S3681, S3682, S3683, S3691, S3692]
proofs: [scripts/round32_05_symplectic_ov4_ov5_verify.py, attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md#comp-73]
referees: []
superseded_by:
tags: [computational-verification, quadric-atoms, gaussian-integers, round35]
lean:
statement_sha: 7d283b4f8316def4
---

## Statement

Notation: $\varpi = 1 + i$, $v$ the $\varpi$-adic valuation on $\mathbb{Z}[i]$, and $\omega = i^{\ell}(-1)^{\beta}$ for $\omega \in \mu_4$, with $\ell_{1j}, \beta_{1j}$ the bits of $\omega_{1j}$ and $\ell_{34}$ the $\ell$-bit of $\overline{\omega_{13}}\omega_{14}$. The script `scripts/round32_05_symplectic_ov4_ov5_verify.py` asserts exactly the following four groups of finite checks.

1. For $\delta_{13} \in \{1, 2, 3, 4\}$, $\delta_{34} \in \{1, 2, 3\}$ and all $(\omega_{12}, \omega_{13}, \omega_{14}) \in \mu_4^3$ with $v(1 + \omega_{12} + \varpi^{\delta_{13}}\omega_{13} + \varpi^{\delta_{13}+\delta_{34}}\omega_{14}) \ge 3$ (at least one such tuple): if $\delta_{13} = 1$ then $\ell_{12} = 1$ and $\beta_{12} \oplus \ell_{13} = \mathbf{1}_{\delta_{34}=1}$; if $\delta_{13} = 2$ then $\omega_{12} = 1$; if $\delta_{13} \ge 3$ then $\omega_{12} = -1$. For $\delta \in \{1, 2, 3, 4\}$ and all such tuples with $v(1 + \omega_{12} + \varpi^{\delta}(\omega_{13} + \omega_{14})) \ge 3$: if $\delta = 1$ then $\ell_{12} = 0$ and $\beta_{12} \oplus \ell_{34} = 1$; if $\delta \ge 2$ then $\omega_{12} = -1$.

2. For the $16$ profiles $(d_3, \dots, d_m)$ equal to $(1), (2), (3), (1,2), (1,3), (2,3), (3,4), (1,1), (2,2), (3,3), (1,2,2), (1,2,3), (1,1,2), (2,2,3), (2,3,4), (1,1,3)$, with $m_1, m_2$ the numbers of entries equal to $1, 2$, and all $(\omega_{12}, \dots, \omega_{1m}) \in \mu_4^{m-1}$ with $v(1 + \omega_{12} + \sum_{j \ge 3} \varpi^{d_j}\omega_{1j}) \ge 3$: $\ell_{12} = m_1 \bmod 2$ and $\beta_{12} \oplus \bigoplus_{d_j = 1} \ell_{1j} = (1 + m_1 + m_2) \bmod 2$.

3. On $\mathbb{F}_2^6$ with $\beta = \sum_{j < r} x_{2j} x_{2j+1}$, for $r \in \{1, 2, 3\}$, each $0 \le c < r$, and $50$ seeded random affine subflats of codimension $c$ with a random affine shift $\ell'$ (300 tests in all): both level sets of $\beta \oplus \ell'$ on the subflat have size at least $\frac{1}{2}(1 - 2^{-(r - c)})$ times its size, and at least $\frac{1}{4}$ of it.

4. (a) For $\tau_1 \in \mu_4$, $s = \pm 1$, $\tau_2 = \tau_1$, $\tau_3 = i^{(3-s)/2}\tau_1$, $\tau_4 = s i \tau_3$: $\tau_1 + \tau_2 + \varpi(\tau_3 + \tau_4) = 0$. (b) For $\delta_{13}, \delta_{34} \in \{1, 2\}$ some $\tau \in \mu_4^4$ has $\tau_1 + \tau_2 + \varpi^{\delta_{13}}\tau_3 + \varpi^{\delta_{13}+\delta_{34}}\tau_4 = 0$; and every $(\tau_1, \tau_2, \tau_3) \in \mu_4^3$ with $v(\tau_1 + \tau_2 + \varpi^{\delta_{13}}\tau_3) \ge \delta_{13} + 3$ has that sum $0$. (c) For $\delta_{13}, \delta_{34}, \delta_{45} \in \{1, 2\}$ some $(\tau_2, \dots, \tau_5) \in \mu_4^4$ has $1 + \tau_2 + \varpi^{\delta_{13}}\tau_3 + \varpi^{\delta_{13}+\delta_{34}}\tau_4 + \varpi^{\delta_{13}+\delta_{34}+\delta_{45}}\tau_5 = 0$.

## Description

Successor of refuted S3359, for what the script tests and nothing else. The sealed S3359 claims a sweep of $(\mathbb{Z}[i]/\varpi^5)^\times$ with $64$ classes per variable, $64^4$ joint states, ranks up to $10$ for $k \in \{3, 5, 7\}$, leapfrog extinction counts, sibling pinning, and "exact collapse forced by mod-$\varpi^3$". None of these is in the script. Coefficient units never appear, all rank tests have dimension $6$, and no decomposition or $k$ is modelled.

Read the checks at their strength. Groups 1 and 2 are the local content of [[S3680]], [[S3681]], [[S3682]]. Group 3 is the level-set bound of S2860(3) on samples, used by [[S3683]]. Group 4 is weak: (a) tests only tuples built to satisfy the identity, and (b), (c) only existence; none shows that a cell forces the identity. The forcing is [[S3691]], [[S3692]]; the sealed S3348 fails it (S3691, Description).

Route section 7.3 says 15 profiles; the list in the script has 16.

## Evidence

Route section 7.3 records exit code 0 and peak RSS `0.00 GiB` for `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/round32_05_symplectic_ov4_ov5_verify.py`. No log is in the repository. Agent succ-05b read the script and did not run it (round rules); a re-run by the coordinator takes seconds. Group 3 tests subflat rank over $\mathbb{R}$ before use and then asserts the subflat size, so it stops rather than passes silently on a bad draw.

## History

- 2026-10-30 created in round 35 by agent succ-05b, as successor of S3359.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
