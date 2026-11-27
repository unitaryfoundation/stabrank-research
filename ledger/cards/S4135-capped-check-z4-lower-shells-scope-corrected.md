---
id: S4135
aliases: [S4135]
kind: computation
title: Capped check of Z4 lower-shell reconstruction and degree-2 lower-shell counts, scope corrected
status: proved
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S2740, S4130]
assumes: []
concludes: []
related: [S2746, S2741]
proofs: [attacks/round31-argon/23-lower-weight-shells-pinning.md, scripts/r31_23_lower_shells_check.py, attacks/round36-referee/referee-N08.md]
referees: []
superseded_by:
tags: [round36, Dicke, computation, z4-quadratic-phase, lower-shell-pinning, degree-2-incidence]
lean:
statement_sha: c0506d615aa27e84
---

## Statement

The script `scripts/r31_23_lower_shells_check.py`, in the run logged in section 6 of `attacks/round31-argon/23-lower-weight-shells-pinning.md` under `scripts/run_capped.py --gib 4 --floor 6`, exit code $0$, records:

1. Across all $2048$ $\mathbb{Z}_4$-quadratic forms on $\mathbb{F}_2^3$, $5000$ random $\mathbb{Z}_4$-quadratic forms on $\mathbb{F}_2^5$, and all $8$ $\Lambda_1 \cup \Lambda_2$-constant $\mathbb{Z}_4$-quadratic forms on $\mathbb{F}_2^5$ (including the $4$ forms with $q(0) = q_0 + 2$), the reconstruction identities and origin-free constant propagation of [[S2740]] hold with $0$ failures.
2. On $2000$ Case-2 triples on $\mathbb{F}_2^3$ and $2000$ on $\mathbb{F}_2^5$, each built so that $g$ vanishes on the whole cube at $k = 3$ and at the weights $1, 2, 5$ at $k = 5$, the script's vanishing assertions pass. This is a consistency check of the construction and tests no implication.
3. Across $500$ random degree-$\le 2$ polynomials $P : \mathbb{F}_2^8 \to \mathbb{F}_2$, with $w_j(P) := |\mathrm{supp}(P) \cap \Lambda_j|$, for every $S \in \binom{[8]}{5}$ the identity $P(\mathbf{1}_S) \equiv \sum_{i \in S} P(e_i) + \sum_{\{i, j\} \subseteq S} P(e_i + e_j) \pmod 2$ holds, and $\#\{S \in \binom{[8]}{5} : P(\mathbf{1}_S) = 1\} \le 35\, w_1(P) + 20\, w_2(P)$, with $0$ violations. On those trials with $P(0) = 0$, the same identity holds for every $S \in \binom{[8]}{3}$, and $\#\{S \in \binom{[8]}{3} : P(\mathbf{1}_S) = 1\} \le 21\, w_1(P) + 6\, w_2(P)$, with $0$ violations.

## Description

Corrected form of S2746, which N08 rates Overclaimed. No failure was found; the claims about what was tested are reduced to what the script does.

- Clause 2 of S2746 said the run confirms S2741. The triples vanish by construction, so nothing is tested, and Case 1 is not run. S2741 moves to `related`.
- Clause 3 of S2746 said all 500 polynomials were tested at $k = 3$. That block runs only under `if c0 == 0`, and the bound does fail for $P(0) = 1$: the polynomial $1 + \sum x_r + \sum_{r < s} x_r x_s$ on 8 variables has $w_1 = w_2 = 0$ and 56 triples.
- The $\mathbb{F}_2$ identities attributed to S2742 are route 23, Theorem 3.1(2), which is on neither S2742 nor S4130. They are written out here. The incidence counts are the polynomial model of S4130(2).

Clause 1 is unchanged. The peak RSS line of S2746 is dropped. N08 read the script and the log and did not run them.

## Evidence

- `scripts/r31_23_lower_shells_check.py`: `verify_z4_reconstructions`, `verify_3term_vanishing_pinning`, `verify_degree2_incidence_bounds`.
- `attacks/round31-argon/23-lower-weight-shells-pinning.md`, section 6.
- `attacks/round36-referee/referee-N08.md`, sections 2 and 4 (S2746).

## History

- 2026-10-30 created in round 36 by agent Z6, corrected form of S2746.
- 2026-10-30 Corrected form of S2746 stating what the script tests; attacks/round36-referee/Z6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
