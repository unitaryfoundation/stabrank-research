---
id: S3537
slug: unit-pivot-2-3-shift-descent-lifted-walsh-slices-exclusion-unpinned-modes
kind: theorem
status: deprecated
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["unit-pivot-shift", "walsh-slices", "lossless-lifts", "2-3-shift", "S1322"]
uses: [S2640, S3085, S3086, S3520]
title: Unit-pivot 2-3 shift descent on lifted Walsh slices b_z and exclusion of unpinned deep lift modes
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
superseded_by: S4401
statement_sha: e07ba5af6a4ca148
related: [S1322, S4401]
---

# S3537: Unit-pivot 2-3 shift descent on lifted Walsh slices b_z and exclusion of unpinned deep lift modes

## Statement
Let $\tilde{t}(x, y) = \sum_{l=1}^M \gamma_l \tilde{s}_l(x, y) \in \{0,1\}^{2^{n+k}}$ be a $k$-ancilla lift whose active Walsh slices $b_z(x) = \sum_{l=1}^M \gamma_l s'_l(x, z)$ ($z \in U$) satisfy $\mathrm{supp}(s'_l(\cdot, z)) = A_l$ (`S3533`, `S3536`) and $b_z(x) \in 2^{d_0} \mathbb{Z}[i]$ for all $x \in \mathbb{F}_2^n$.
Divide $b_z(x)$ by $2^{d_0} = \varpi^{2d_0} i^{-d_0}$ so that the normalized slice $\bar{b}_z(x) := 2^{-d_0} b_z(x) = \sum_{l=1}^M \gamma_{l, z} s_{l, z}(x)$ takes values in $\mathbb{Z}[i] \subset R$ with $s_{l, z}(x) = (-1)^{h_l(z) \cdot x} s_l(x)$ normalized stabilizer states on $A_l$ and $v_\varpi(\gamma_{l, z}) = v_\varpi(\gamma_l) = -e_l$.
Then for every active frequency $z \in U$, the Universal Shell Subtraction (`S2640`), Unit-Pivot 2–3 Shift (`S3085`–`S3086`), and Minimal-Depth Unit-Pivot Obstruction Theorem (`S3520`) apply to $\bar{b}_z(x)$: no top-shell 2–3 component of $\bar{b}_z$ at depth $E_{\max} \ge 3$ can exist without being pinned by a downward $(2+1)$ 3-cell step of size $\delta \in \{1, 2\}$ or an active $\ge 4$-cell boundary.

## Proof Summary
The proof of `S3520` (and `S2504`–`S2506`, `S3085`–`S3086`) relies only on the fact that the target vector takes values in $R = \mathbb{Z}_{(1+i)}[i]$ (so $\sum_{l \in T} \gamma_{l, z} s_{l, z}(x) \equiv 0 \pmod{R}$ on every cell $\Omega_T$ at shells $e \ge 1$) and that $\{s_{l, z}\}_{l=1}^M$ are $K$-linearly independent normalized stabilizer states. Since multiplying $s_l(x)$ by $(-1)^{h_l(z)\cdot x}$ on a fixed slice $z$ preserves stabilizer states and their support flats $A_l$, every step bound $\delta \in \{1, 2\}$ and unit-pivot obstruction of `S3520` holds on $\bar{b}_z$.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 2.6(2).

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): verdict Gap: linear independence of twisted pieces asserted, and it is the whole mechanism
- 2026-10-30 attacks/round35-repair/succ-14-report.md: S3533 to S3729 (hypothesis only); missing: linear independence of the twisted pieces.
- 2026-10-31 Support preservation is a hypothesis of the Statement, so S3729 is not invoked. attacks/round36-referee/Y13-report.md.
- 2026-10-31 Twisted pieces can be dependent: Example P, 8 pieces, depth 4, full support preservation, S3520 fails at $z=1$. Core S4401. attacks/round38-prove/P09-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q18.md` confirmed Example P for the sealed words; Example P has $\chi(\tilde t)<8$, which route 14's lift excludes, so this is a deprecation.
