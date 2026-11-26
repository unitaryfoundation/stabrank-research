---
id: S4303
aliases: [S4303]
kind: proposition
title: weight-shifted subcube projection boost without magic-state multiplicativity, and the black-box extent cap at fixed k
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0004, S0314, S2305, S4300, S4301]
assumes: []
concludes: []
related: [S2443, S1120, S1121, S0045, S0622, S0023, S2301]
proofs: [attacks/round31-argon/08-dicke-extent-subcube-projections.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)", attacks/round36-referee/referee-N122.md]
referees: [attacks/round36-referee/referee-N123.md]
superseded_by:
tags: [Dicke, subcube-projection, barrier, extent, round36, successor]
lean:
statement_sha: ce9e4dc65f0e5921
---

## Statement

(1) For every $n\ge4$ and $1\le k\le n-1$ with $k_*=\min(k,n-k)>\sin^2(\pi/8)\,n$, put $m=\bigl\lfloor k_*-\tan^2(\pi/8)(n-k_*)\bigr\rfloor$, $n'=n-m$ and $k'=k_*-m$. Projecting $m$ qubits onto $|1\rangle$ (if $k\le n/2$) or $|0\rangle$ (if $k>n/2$) sends $|D^n_k\rangle$ by Pauli postselection to $|D^{n'}_{k'}\rangle$, up to $X^{\otimes n'}$ when $k>n/2$, with $n'=\Theta(n-k_*)$ and relative weight $k'/n'=\sin^2(\pi/8)+O(1/(n-k_*))$. Then [[S4300]] gives $F_S(|D^{n'}_{k'}\rangle)\le 2^{-(4-2\sqrt2)\log_2(4-2\sqrt2)(n-k_*)+O(\log n)}\approx 2^{-0.2676(n-k_*)}$, and hence $\chi(|D^n_k\rangle)\ge\chi(|D^{n'}_{k'}\rangle)=\Omega((n-k_*)^2/\log(n-k_*))$ from [[S4300]], slice monotonicity [[S0314]] and the rank-fidelity bound [[S2305]](2), without invoking single-qubit fidelity multiplicativity.
(2) Conversely, because $\xi(|D^n_k\rangle)\le\binom nk\le(en/k_*)^{k_*}$, any lower bound on $\chi(|D^n_k\rangle)$ derived solely from an ambient-dimension-free rank-extent inequality $\xi(|v\rangle)\le F(\chi(|v\rangle))\||v\rangle\|^2$ with $F$ increasing, and the value of $\xi(|D^n_k\rangle)$, cannot exceed $F^{-1}(\binom nk)$; at fixed $k$ under $F(r)=2^{\Theta(\sqrt{r\log r})}$ this caps at $O(k^2\log^2 n/\log\log n)$.

## Description

Corrected form of S2443 (referee N122: Overclaimed). Three small changes.

- Provenance in (1). The sealed text said "purely from" the flat bound and slice monotonicity. The step from $F_S$ to $\chi$ is Sinha-Lovitz Corollary 6.2, which is [[S2305]](2) at $\delta=0$. So S2305 is added. "Without multiplicativity" stays true, since that clause does not use multiplicativity.
- Output state in (1). The route's $k'=k_*-m$ and "up to bit-flip" were lost in sealing. For $k>n/2$ the literal output is $D^{n'}_{n'-k'}$, of relative weight about $\cos^2(\pi/8)$.
- End of (2). The sealed closing clause said that proving S0045 or S0622 "requires" combining Sinha-Lovitz clustering with target-specific flat geometry. It has no proof: route Section 4.2 item 3 is heuristic, and the cap excludes only extent-only arguments. N122 could neither prove nor refute it. It is dropped, so the status of that claim is open and heuristic. $F$ increasing is stated, which the cap needs.

The root's Description is also wrong, and is corrected here. Set $c'=k'/n'$. The quantity $\gamma(c')/(1-c')$ peaks at $c'=\tan^2(\pi/8)=3-2\sqrt2$, with value $-\log_2(2\sqrt2-2)\approx0.2716$, not at $\sin^2(\pi/8)$ with $0.26764$. So the sealed $m$ is valid but not optimal. It is kept so that this card is a drop-in; a better $m$ changes only the constant in the exponent.

Proof of (1), checked by N122. $k'=\lceil\tan^2(\pi/8)(n-k_*)\rceil\ge1$; $m\ge0$ because $k_*>\sin^2(\pi/8)n$; $n'-k'=n-k_*$; $n'=(4-2\sqrt2)(n-k_*)+O(1)$. S0314 iterates $m$ times inside its range. With $\gamma(\sin^2(\pi/8))=\log_2(4-2\sqrt2)$, the fidelity bound is the $\gamma$ display of S4300(2) at $c'$, which holds in both cases of the split, and $c'<c^*$ for all but boundedly many $n-k_*$. Then $12\sqrt{r\log_2(2r)}\ge-\log_2F_S$ for $r=\chi(|D^{n'}_{k'}\rangle)$ gives the rank bound.

(2): the upper bound on $\xi$ is S4301(3). Inverting $F$ gives the cap. It is a remark about one proof method, not a lower bound on what other methods can reach.

`uses`: S2442 is dropped, invoked by no sealed clause. S1120 moves to `related`, as it was named only as an example. S2305 is added. S2440, S2441 become S4300, S4301.

## Evidence

- `attacks/round31-argon/08-dicke-extent-subcube-projections.md`, Proposition 4.1 and Section 4.2 items 1 and 2.
- arXiv:2610.06819, Corollary 6.2.
- `attacks/round36-referee/referee-N122.md`: table row, "Clauses that stand", the note on S2443 and the flag on its Description.

## History

- 2026-10-31 created in round 36 by agent Y14 as the corrected form of S2443 (`attacks/round36-referee/Y14-report.md`).
- 2026-10-31 Corrected form of S2443; attacks/round36-referee/Y14-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N123.md`): Correct. $m,k',n'$ and the S0314 iteration check in both cases; S4300's $\gamma$ display, a Lipschitz step and S2305(2) give (1); Corollary 6.2 never uses Proposition 6.3. (2) is a correct remark on one method. |
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
