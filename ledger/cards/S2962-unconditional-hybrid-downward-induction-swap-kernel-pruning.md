---
id: S2962
aliases: [S2962]
kind: theorem
title: "Unconditional arbitrary-mu0 hybrid downward-induction swap and kernel pruning sharpening S2763"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2142, S2240, S2303, S2560, S2620, S2621, S2760, S2761, S2781, S2782, S2960, S3854, S3855]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2963, S2964, S2965, S4031, S4133, S4134, S4140]
proofs: [attacks/round31-argon/34-singleton-pinning-downward-cascade.md]
referees: [attacks/round35-repair/referee-R10.md]
tags: [Dicke, downward-induction, swap-heavy-branch, arbitrary-mu0, sinha-lovitz, reed-muller, column-classes]
statement_sha: e7f0ed0e280eca23
---

## Statement

In the setting of `S2961`, fix any integer $\mu_0 \ge 1$ and define recursively from $m = \mu_0 + 1$ down to $m = 1$:
$$d_{\mathrm{cut}}^{\mathrm{SL-RM}}(\mu_0 + 1) := T_*, \qquad d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m) := d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m + 1) + \lceil b^*(m) \rceil + \lceil \log_2 M \rceil + 1 \quad (1 \le m \le \mu_0),$$
so that explicitly
$$d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m) = T_* + \sum_{j=m}^{\mu_0} \lceil b^*(j) \rceil + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 1\big),$$
where $\lceil b^*(1) \rceil = 0$, $\lceil b^*(2) \rceil = 2$, and $\lceil b^*(j) \rceil = \min(3(j-1), \lceil 12\sqrt{j\log_2(2j)} \rceil)$ for $j \ge 3$ (so $\sum_{j=1}^{\mu_0} \lceil b^*(j) \rceil = 0, 2, 8, 17, 29, 83$ for $\mu_0 = 1, 2, 3, 4, 5, 8$ vs. $3, 9, 18, 30, 45, 108$ in `S2763`, and $O(\mu_0^{3/2}\sqrt{\log \mu_0})$ asymptotically). Let $T \subseteq H$ ($1 \le |T| \le \mu_0$) be a flat-closed active subset with $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, and suppose every proper flat-closed superset $T' \supsetneq T$ meeting $E_{\ker}^{(0)}(x_0) \setminus U_{\le T_*}$ satisfies $\dim(E_{\ker}^{(0)}(x_0) \cap A_{T'}) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T| + 1)$ (which holds unconditionally whenever $\dim A_{T'} \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T| + 1)$ under `S2783(2)` / `S2622(2)`, or by direct downward induction inside $E_{\ker}^{(0)}(x_0)$ via `S2961(2)` whenever $E_{\ker}^{(0)}(x_0) \setminus U_{\le T_*}$ avoids $\mathrm{Ov}_{\mu_0+1}(H)$ and all active $T' \supsetneq T$ on $E_{\ker}^{(0)}(x_0) \setminus U_{\le T_*}$ satisfy $g_{T'}^H|_{E_{T'}} \not\equiv 0$ or $P_{T', E_{T'}}^{\mathrm{bad}} \not\equiv 0$). Then:

1. **(Pointwise Zero-Support Kernel and Swap-Dimension Cap Without Binomial Threshold):** At every active in-layer point $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, the upward zero-support kernel subflat $E_{\ker}^{(0)}(x_0) \subseteq A_T$ and zero-support even-swap subflat $E_{\mathrm{pair}}^{(0)}(x_0) \subseteq A_T$ satisfy
   $$\dim E_{\mathrm{pair}}^{(0)}(x_0) \le \dim E_{\ker}^{(0)}(x_0) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T| + 1) + \lceil b^*(T, E_0) \rceil + \lceil \log_2 M \rceil \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) - 1 < d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|),$$
   requiring zero $2^{d - b^*(|T|) - 1} > D_k(d)$ threshold on $E_{\ker}^{(0)}(x_0)$.

2. **(Unconditional Cap on $s_0(A_T)$, $d_{\mathrm{pair}}(A_T)$, $s_{\max}(A_T)$, and Minimum Non-Zero Column-Class Count $|\mathcal{V}_{\mathrm{nz}}(A_T)|$):** Whenever $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, the intersection flat $A_T$ satisfies
   $$d_{\ker}(A_T) = s_0(A_T) + d_{\mathrm{pair}}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1, \qquad d_{\mathrm{pair}}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1, \qquad s_{\max}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k,$$
   and the number of distinct non-zero column equivalence classes of $A_T$ satisfies
   $$|\mathcal{V}_{\mathrm{nz}}(A_T)| = n - d_{\ker}(A_T) \ge n - d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) - k + 1.$$

## Description

Upgrades `S2763` by replacing `S2142`/`S2422`'s $3m$ degree bound with the valuation-free relative-phase / Sinha-Lovitz hybrid exponent $b^*(m)$ (`S2620`, `S2782`, `S2783`) and the deeper-subflat zero-$\Lambda_k$-overhead law (`S2961`). This completely removes the $\mu_0 \le 6$ restriction from `S2763`, saves $7, 10, 13, 16, 25$ dimensions in the cutoff $d_{\mathrm{cut}}^{\mathrm{SL-RM}}(1)$ at $\mu_0 = 2, 3, 4, 5, 8$, and establishes a universal lower bound $|\mathcal{V}_{\mathrm{nz}}(A_T)| \ge n - d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) - k + 1$ on the number of distinct non-zero column classes of every active cell flat $A_T$.

## Evidence

Proved in `attacks/round31-argon/34-singleton-pinning-downward-cascade.md` (Section 3, Theorem 3.1) and verified in `scripts/r31_34_singleton_pinning_cascade_check.py`.

## History

- 2026-10-22: Created and proved in Round 31 Wave 3 by Agent 34.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R10.md`): Minor. Main bound needs only S2961(1), which holds. Branch (ii) of the parenthetical cites false S2961(2); repaired by summing over $H\setminus T'$. Needs re-pointing or it is tainted. |
- 2026-10-30 attacks/round35-repair/W2-D-report.md: S2961 re-pointed; main bound needs clause 1, branch (ii) needs corrected clause 2; R10's slip 2 ($x_0$ bound twice) stays as a reading note.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: S2622(2) appears only in parenthetical branch (i), which is monotonicity of dimension; no proof step invokes it.
- 2026-10-30 attacks/round36-referee/Z2-report.md: route 34 has $|E_0\cap\Lambda_k|=1$, so no layer bound; S2422 is compared with only (attacks/round37-referee/referee-R10.md); the three edges are dropped.
- 2026-10-30 Route 34 cites S2545 only inside the S2961 proof; the support bound here comes through S3854. See attacks/round36-referee/Z3-report.md.
- 2026-10-30 Route 34 Theorem 3.1 is proved from S2961(1) and S2761(1); S2762, S2763 are never invoked, S2763 is a comparison only; attacks/round36-referee/Z6-report.md.
- 2026-10-30 attacks/round36-referee/Z7-report.md: the Statement defines its cutoff itself; S2783(2) appears only in parenthetical branch (i), which is monotonicity of dimension, and no proof step invokes it.
- 2026-10-31 Route 34 never cites S2341; the support bound comes through S3854, S2781, S2782; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
