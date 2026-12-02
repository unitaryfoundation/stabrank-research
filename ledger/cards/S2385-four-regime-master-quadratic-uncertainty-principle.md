---
id: S2385
aliases: [S2385]
kind: theorem
title: Four-regime master quadratic uncertainty principle and full-support rank of point indicators
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S4271]
assumes: []
concludes: []
related: [S1482, S1485, S1700, S1702]
proofs: [attacks/round31-argon/05-qup2-warning-sigma-clustering.md, attacks/round36-referee/referee-N79.md, attacks/auto-S2385-referee-qup2-master/README.md#01-qup2-extract]
referees: [attacks/auto-S2385-referee-qup2-master/referees.md#02-referee-s2385-a, attacks/auto-S2385-referee-qup2-master/referees.md#03-referee-s2385-b]
superseded_by:
tags: [qup2, quadratic-uncertainty, sigma-bias, chevalley-warning, and-lower-bound, round31]
statement_sha: b93add5695bf12f7
---

## Statement

Let $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ be a nonzero linear combination of $s \ge 1$ quadratic phases on $\mathbb{F}_2^n$, with relation parameters $(d, \ell', \ell, \Sigma)$ as in `writeup/qup2.tex` Eq. (2) and pairwise overlap bias $\Sigma_{\mathrm{pair}} := \max_{1 \le j \le s} \sum_{k \ne j} |\langle \phi_j, \phi_k \rangle|$. Then for every $x_0 \in \mathbb{F}_2^n$, $|g(x_0)|^2 \le L^*(g) \mathbb{E}_x |g(x)|^2$ and $\Pr_x[g(x) \ne 0] \ge 1/L^*(g)$, where
$$L^*(g) := \min\!\left( \begin{cases} \frac{s}{1 - \min(\Sigma, \Sigma_{\mathrm{pair}})} & \text{if } \min(\Sigma, \Sigma_{\mathrm{pair}}) < 1 \\ \infty & \text{otherwise} \end{cases},\ 2^{2d + \ell'},\ \min_{2 \le r \le s} (2s)^{4r} \frac{4^{\lfloor s/r \rfloor + 1} - 1}{3},\ \frac{4^s - 1}{3} \right).$$
Consequently, the full-support stabilizer rank $\operatorname{fs}(|0^n\rangle)$ and real full-support rank $\operatorname{fs}^{\mathrm{real}}(|0^n\rangle) = R_2(\mathrm{AND}_n)$ satisfy for all $n \ge 1$:
$$\max\!\left( \frac{n}{3} + 1,\ \frac{n^2}{144\log_2(2n)} \right) \le \operatorname{fs}(|0^n\rangle) \le 2^{\lceil n/2 \rceil}, \qquad \max\!\left( \frac{n}{2} + 1,\ \frac{n^2}{144\log_2(2n)} \right) \le \operatorname{fs}^{\mathrm{real}}(|0^n\rangle) \le 2^{\lceil n/2 \rceil}.$$

## Description

Unifies `writeup/qup2.tex` (Theorem 2.1 and Corollary 3.1) with the $n$-qubit full-support clustering bound [[S2382]] and [[S2384]]:
- In the dispersed regime ($\Sigma \le 1/2$ or $\Sigma_{\mathrm{pair}} \le 1/2$), $L^*(g) \le 2s$ gives linear leverage.
- In the low-complexity regime (small $s$ or small $2d + \ell'$), the Chevalley-Warning fibre bound $2^{2d + \ell'} \le 2^{3(s-1)}$ (resp. $2^{2(s-1)}$ for real phases) dominates. (An earlier version said it beats the clustering entry for all $s\le830$; that is false, the comparison fails from $s=131$, per `attacks/round36-referee/referee-N79.md`; it is not part of the Statement.)
- In the large-$s$ asymptotic regime, the clustering bound $\min_r (2s)^{4r}(4^{\lfloor s/r \rfloor+1}-1)/3 \le 2^{12\sqrt{s\log_2(2s)}}$ dominates and upgrades the lower bound on $\operatorname{fs}(|0^n\rangle)$ and $R_2(\mathrm{AND}_n)$ from linear in $n$ to $\Omega(n^2/\log n)$.

## Evidence

Proved in `attacks/round31-argon/05-qup2-warning-sigma-clustering.md` Section 3.2 (Theorem 3.2) and `writeup/qup2.tex` Theorem 2.1 (the note is no longer in the repository; its definitions, Eq. (2), and the cited lemmas are transcribed in `attacks/auto-S2385-referee-qup2-master/README.md#01-qup2-extract`). The constant 144 for all $n$ needs the "Repair" in the Notes of `attacks/round36-referee/referee-N79.md`: Warning's $n/3+1$ for $n\le474$, and the clustering entry with $r=\lceil\sqrt{s/(2\log_2(2s))}\rceil$ for $n\ge475$; the route's own step ("$s\ge n$ trivially") fails from $n\approx1688$. The clustering and trivial entries of $L^*$ are the "In particular" display of [[S4271]].

## History

- 2026-10-22 created in round 31 by agent 05.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N79.md`): Gap. Route's "$s\ge n$ trivially" is false for large $n$ ($n=2000$); $12\sqrt{\cdot}$ reaches only the 288 constant of S2303. Sealed 144 needs the sharper estimate repaired in Notes. All $L^*$ clauses correct. |
- 2026-10-31 Per attacks/round36-referee/referee-N79.md, S2384 is never invoked by the sealed text, since the route's item 3 is not in the sealed $L^*$.
- 2026-10-31 Uses clauses kept in S4271; the constant 144 needs the repair in attacks/round36-referee/referee-N79.md, and the sealed text holds with it. attacks/round36-referee/Y11-report.md.
- 2026-12-02 agent B (pull request 53): two independent fresh-context referees (`attacks/auto-S2385-referee-qup2-master/referees.md#02-referee-s2385-a`, `attacks/auto-S2385-referee-qup2-master/referees.md#03-referee-s2385-b`), given the Statement, the transcribed note, the route, the N79 repair and S4271: both Correct. Each entry of $L^*$ re-derived (the $\Sigma$ clause from $\nu\ge(1-\Sigma)\nu_0$ on the coset and the $s$-character bound; the $\Sigma_{\mathrm{pair}}$ clause by Gram-Gershgorin; the fibre lemma via Warning's second theorem; clustering and trivial entries from [[S4271]] with $t_0=0$); the 144 bound holds for all $n$ only through the N79 repair (checked numerically at $n=479$, $2000$, $10^4$, $10^6$, $10^8$; the $n^2$ bound first exceeds $n/3+1$ at $n=479$). Status set to refereed.
