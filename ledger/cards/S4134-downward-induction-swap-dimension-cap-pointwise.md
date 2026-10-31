---
id: S4134
aliases: [S4134]
kind: theorem
title: Downward-induction zero-support kernel and max-column-class cap, with layer bound in T_* and log M
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S2560, S2562, S2761, S4133, S2781]
assumes: []
concludes: []
related: [S2763, S2422, S2421, S2567, S3899, S2962]
proofs: [attacks/round31-argon/24-swap-pair-subcube-protrusion.md, attacks/round36-referee/referee-N09.md, attacks/round35-repair/W2-F-note.md#sec-7]
referees: [attacks/round36-referee/referee-N89.md]
superseded_by:
tags: [round36, dicke, downward-induction, swap-heavy-branch, column-multiplicity, reed-muller]
lean:
statement_sha: e93148b05154f97d
---

## Statement

In the setting of [[S4133]], let $\mu_0 \ge 1$ be an integer, and define for $1 \le m \le \mu_0 + 1$:
$$d_{\mathrm{cut}}(m) := T_* + \frac{3}{2}(\mu_0 - m + 1)(\mu_0 + m) + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 1\big).$$
Call $T' \subseteq H$ flat-closed if $T' = \{l \in H : A_{T'} \subseteq A_l\}$. Let $T \subseteq H$ with $1 \le |T| \le \mu_0$ and let $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ be such that every proper flat-closed superset $T' \supsetneq T$ in $H$ meeting $(E_{\ker}^{(0)}(x_0) \setminus \{x_0\}) \setminus U_{\le T_*}$ satisfies $\dim(E_{\ker}^{(0)}(x_0) \cap A_{T'}) \le d_{\mathrm{cut}}(|T| + 1)$; this holds in particular if $\dim A_{T'} \le d_{\mathrm{cut}}(|T| + 1)$ for all such $T'$. Then:

1. **(Kernel and swap-dimension cap):**
   $$\dim E_{\mathrm{pair}}^{(0)}(x_0) \le \dim E_{\ker}^{(0)}(x_0) \le d_{\mathrm{cut}}(|T|) - 1.$$

2. **(Cap on $s_0$, $d_{\mathrm{pair}}$, $s_{\max}$):**
   $$s_0(A_T) + d_{\mathrm{pair}}(A_T) \le d_{\mathrm{cut}}(|T|) + k - 1, \qquad d_{\mathrm{pair}}(A_T) \le d_{\mathrm{cut}}(|T|) + k - 1, \qquad s_{\max}(A_T) \le d_{\mathrm{cut}}(|T|) + k.$$

3. **(Layer bound):** For every integer $D_t \ge \dim A_T$,
   $$|A_T \cap \Lambda_k| \le \binom{d_{\mathrm{cut}}(|T|) + k - 1}{k} \mathbf{1}_{0 \in A_T} + \left(1 + \left(\frac{k - 1}{2} + \frac{1}{k}\right)\big(d_{\mathrm{cut}}(|T|) + k\big)\right) D_{k-1}(D_t).$$
   If $\dim A_T \le d_{\mathrm{cut}}(|T|)$, then taking $D_t = d_{\mathrm{cut}}(|T|)$ the right side is $O_{k, \mu_0}\big((T_* + \log M + 1)^k\big)$.

## Description

Successor of S2763. Clauses 1, 2 and the displayed bound of clause 3 stand. The tail $O_{k, \mu_0}((\log n)^k)$ of clause 3 needs $T_*, \log M = O(\log n)$, which is not sealed: at $k = 3$, $\mu_0 = 1$, $T_* = 0$, N09's $\mathbf{1}_{\mathbb{F}_2^n}$ minus off-layer singletons has $|A_T \cap \Lambda_3| = \binom{n}{3}$. The tail is now stated in $T_*$ and $\log M$, which is $O_{k, \mu_0}((\log n)^k)$ exactly when $T_*, \log M = O(\log n)$.

S2763 left $x_0$ unbound in its hypothesis and asked for the cutoff on supersets meeting $A_T \setminus U_{\le T_*}$. Here $x_0$ is bound, and the hypothesis asks only for supersets meeting $(E_{\ker}^{(0)}(x_0) \setminus \{x_0\}) \setminus U_{\le T_*}$, which is all the proof uses (R13, W2-F section 7). So this card implies S2763's clauses 1, 2 and displayed bound at each active $x_0$, and S3899 is a direct citation. "Flat-closed" is automatic for $T$: a point of $C_T^H$ lies in exactly the pieces of $T$ among $H$.

With $D_t = d_{\mathrm{cut}}(|T|)$, the hypothesis $\dim A_T \le D_t$ alone gives $|A_T \cap \Lambda_k| \le D_k(D_t)$, so clause 3 adds nothing to the trivial bound there; clauses 1 and 2 hold the content (N09).

Proof. Let $E_0 := E_{\ker}^{(0)}(x_0)$. The indicator of $g_T^H \ne 0$ on $E_0$ has degree $\le 3|T|$ (S4133) and is non-zero at $x_0$, so its support has size $\ge 2^{\dim E_0 - 3|T|}$. A support point $y \ne x_0$ is off $\Lambda_k$ (S2761(2)), so $y \in U_{\le T_*}$ or $y \in A_{l'}$ for some $l' \in H \setminus T$. In the second case with $y \notin U_{\le T_*}$, the flat closure $T'$ of $T \cup \{l'\}$ has $E_0 \cap A_{l'} = E_0 \cap A_{T'}$ and meets $(E_0 \setminus \{x_0\}) \setminus U_{\le T_*}$. With $d := d_{\mathrm{cut}}(|T| + 1) \ge T_*$, the support has size $\le 1 + |L| 2^{T_*} + |H \setminus T| 2^{d} \le M 2^{d}$. Since $d_{\mathrm{cut}}(m) - d_{\mathrm{cut}}(m + 1) = 3m + \lceil \log_2 M \rceil + 1$, clause 1 follows. Clause 2: S2761(1), and $s_{\max} - 1 \le d_{\mathrm{pair}}$ from S2560. Clause 3: S2562(1) with clause 2.

Only the final paragraph of the proof of route 24, Theorem 4.1 counts; its earlier "Wait" passages are abandoned, and its stated caps differ from these. S0001, S2240, S2420, S2760 are never invoked; S2421, S2567 are named only; S2422 appears only in a parenthetical, dropped here as plain monotonicity of dimension (N09).

## Evidence

- `attacks/round31-argon/24-swap-pair-subcube-protrusion.md`, section 4, last paragraph of the proof.
- `attacks/round36-referee/referee-N09.md`, sections 2 and 4 (S2763).
- `attacks/round35-repair/W2-F-note.md`, section 7.

## History

- 2026-10-30 created in round 36 by agent Z6, successor of S2763.
- 2026-10-30 Successor of S2763, rate stated in $T_*$ and log M, hypothesis bound at $x_0$; attacks/round36-referee/Z6-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N89.md`): Correct. RM count on $E_{\ker}^{(0)}$ gives $2^{\dim E_0-3\lvert T\rvert}\le M2^{d}$; $d_{\mathrm{cut}}(m)-d_{\mathrm{cut}}(m+1)=3m+\lceil\log_2M\rceil+1$ checked; clauses 2, 3 are S2761(1), S2560, S2562(1). |
- 2026-10-31 Per attacks/round36-referee/referee-N89.md, S2781 is the sealed source of the degree bound; S2142 goes once S2781 is added, as it appears only in the Description.
