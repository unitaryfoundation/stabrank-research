---
id: S3443
title: Unconditional constant 4 for state extent and Regime II QUP, and tree-attachment constants
kind: theorem
status: deprecated
referees: []
priority: high
tags: [quadratic-uncertainty-principle, stabilizer-extent, full-support-stabilizer-rank, tree-radius, block-elimination]
uses: [S2300, S2301, S2360, S2383, S2384, S2523, S4270]
proofs: [attacks/round32-krypton/10-writeup-diagonal-clifford-and-intrinsic-qup.md, writeup/diagonal_clifford_intrinsic_qup.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4394
statement_sha: 97ee19366a474125
related: [S0001, S4394, S4391]
---

## Statement

1. (**Unconditional constant $4$ for standard state extent**) For every $n$-qubit state $|v\rangle \in (\mathbb{C}^2)^{\otimes n}$ of stabilizer rank $\chi(|v\rangle) = k \ge 1$ (`S0001`), the stabilizer extent $\xi(|v\rangle)$ satisfies
$$
\xi(|v\rangle) \;\le\; 2^{4\sqrt{k\log_2(2k)}}\,\||v\rangle\|_2^2 \qquad \forall\, k \ge 1,
$$
improving the constant $6$ of Sinha--Lovitz (`S2300`, `S2301`) to $4$ unconditionally for all $k \ge 1$.
2. (**Unconditional constant $4$ for Regime I/II QUP**) If $|v_g\rangle = \sum_{x \in \mathbb{F}_2^n} g(x)|x\rangle$ admits a decomposition into $s \ge 1$ full-support stabilizer states whose cluster-elimination trajectory encounters only support-preserving transitions (Regimes I and II of `S2380`, where $t_* = 0$), then
$$
\|g\|_\infty^2 \;\le\; \Lambda_{\mathrm{fs}}(|v_g\rangle)^2 \;\le\; 2^{4\sqrt{s\log_2(2s)}}\,\|g\|_2^2 \qquad \forall\, s \ge 1.
$$
3. (**Tree-attachment $\sqrt{2}$ improvement**) Whenever the terminal connected cluster of radius $r$ in the anti-commutation graph admits a single-element tree-attachment base bound $D_{\mathrm{tree}}(r) = (2s)^{2(r-1)}$ (`S2523`) in place of the pairwise hyperbolic base bound $D_{\mathrm{pair}}(r) = (2s)^{4r-6}$, the QUP exponent constants decrease by a further factor of $\sqrt{2}$:
   - Unconditional Regime III constant (from $4\sqrt{2}$): $C_{\mathrm{QUP}}^{\mathrm{tree,III}} = 4$.
   - Flag-majorized Regime II constant (from $4\sqrt{2\log_2(\sqrt{2}+1)}$): $C_{\mathrm{QUP}}^{\mathrm{tree,flag}} = 4\sqrt{\log_2(\sqrt{2}+1)} \approx 4.510527$.
   - Single-step Regime I/II constant (from $4$): $C_{\mathrm{QUP}}^{\mathrm{tree,II}} = 2\sqrt{2} \approx 2.828427$.

## Proof

For (1) and (2), whenever no support-collapsing $2 \times 2$ healing overhead is incurred (either because $\xi(|v\rangle)$ allows arbitrary stabilizer states as in `S2383`, or because all transitions lie in Regimes I and II of `S2380` with $t_* = 0$), single-step orthogonal projection `S2360` with $m=1$ gives $\Lambda(P_g^-|v\rangle)^2 \le b(r,k-1)\|P_g^-|v\rangle\|_2^2$ with branching factor $1+1 = 2$ per inter-cluster step and $1/2$ per intra-cluster step (`S2384`). Thus $b(r,k) \le 2^{k-1}b_{\mathrm{term}}(r)$ with $b_{\mathrm{term}}(r) = 2k\bigl(1 - 2^{-(r-1)}\bigr) < 2k \le \frac{1}{2}(2k)^{4r-6} = \frac{1}{2}D(r)$ for all $k \ge 2$ and $r \ge 2$. Setting $r = \max\bigl(2, \lceil\sqrt{k/(4\log_2(2k))}\rceil\bigr) \ge 2$, the negative term $-6\log_2(2k)$ in $(4r-6)\log_2(2k)$ absorbs the $+4\log_2(2k)$ ceiling overhead: for $x = \sqrt{k/(4\log_2(2k))}$, $r \le x+1$ implies $(4r-6)\log_2(2k) \le (4x-2)\log_2(2k) = 2\sqrt{k\log_2(2k)} - 2\log_2(2k)$, and $k - 1 + (4r-6)\log_2(2k) \le 4\sqrt{k\log_2(2k)} - 1 - 2\log_2(2k) < 4\sqrt{k\log_2(2k)} - 1$ (and for $2 \le k \le 16$ where $r=2$, $k - 1 + 2\log_2(2k) < 4\sqrt{k\log_2(2k)} - 1$ directly). Hence $D(r) + b(r,k) < 2^{4\sqrt{k\log_2(2k)}}$.

For (3), replacing $D_{\mathrm{pair}}(r) = (2s)^{4r-6}$ by $D_{\mathrm{tree}}(r) = (2s)^{2(r-1)}$ (`S2523`) halves the coefficient of $r\log_2(2s)$ from $4$ to $2$. Balancing $2(r-1)\log_2(2s) \approx \alpha s$ (with $\alpha = 2$ in Regime III, $\alpha = 2\log_2(\sqrt{2}+1)$ under flag majorization, and $\alpha = 1$ in Regime I/II) replaces the exponent coefficient $2\sqrt{2\alpha}$ by $2\sqrt{\alpha}$, dividing each constant by $\sqrt{2}$.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 09 and 10, Agents 09 and 10): verdict Gap: (1) duplicates S3420; (2) fine; (3) rounding slack absent, S2523 misused
- 2026-10-31 Uses only that Regimes I, II preserve full support, kept in S4270. attacks/round36-referee/Y11-report.md.
- 2026-10-31 Hypothesis of (3) is undefined and S2523 is misused; (1) is S3420; (2) and all three constants hold without it by S4394; see attacks/round38-prove/P08-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q16.md` confirmed the rejection of the sealed text.
