---
id: S39024
aliases: [S39024]
kind: conjecture
title: Conj CG-theta (polynomial cutoff) - for some theta below 1 the rank of the W-tower step relaxed to agree with W_m tensor Psi only on weights at most m^theta of the new block still grows by 1 + delta in the capped window
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38646, S38647, S38190, S39020, S39021, S39022, S39023, S39025, S39026, S38850]
proofs: []
referees: []
superseded_by:
tags: [W-tower, conjecture, relaxed-rank, vanishing, weight]
lean:
statement_sha: ae3a53fe8d809bf3
---

## Statement

For a vector $\Psi$ on qubits $R$, a block $C$ of $m$ qubits and an integer $r\ge1$, let $\rho_r(m;\Psi)$ be the least size of a set $T$ of stabilizer states on $C\cup R$ whose span contains a vector $\Theta$ with $(\langle x|_C\otimes I_R)\Theta=\langle x|W_m\rangle\,\Psi$ for every $x\in\mathbb F_2^C$ with $|x|\le r$. There are $\theta\in(0,1)$, $\delta>0$, $\epsilon\in(0,1]$ and an integer $m_0$ such that for all $m\ge m_0$ and all integers $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$,
$$\rho_{\lceil m^\theta\rceil}(m;W_m^{\otimes j})\ \ge\ \min\{(1+\delta)\,\chi(W_m^{\otimes j}),\ m^{2+\epsilon}\}.$$

## Description

The weight-local form of TG$'$ (S38190) with a polynomial cutoff: only the W identities on the new block up to weight $m^\theta$ are kept, as linear relations. Implies TG$'$ (S39025). Implied by CG (S38646) for every $\theta$ (S39026) and by capped growth under a block $W_{\lceil m^\theta\rceil}$ (referee 08 R1, $\rho_r(m;\Psi)\ge\chi(W_r\otimes\Psi)$), hence by capped TG$_3$.

Restatement checks. (1) Not TG$'$ in disguise: it drops every identity at weights above $m^\theta$; at least as strong as TG$'$, no converse known; it is a rank bound for a relaxed rank, not a witness target, so the wave-1 tautology (S38721) does not apply. (2) Weaker than CG: it does not ask that boundedly many weights suffice. (3) Imitation: $\iota_{\lceil m^\theta\rceil}(m)\ge\lceil m^\theta/2\rceil\to\infty$, so no bounded-rank state agrees with $W_m$ on the kept weights. (4) $f_4$ calibration: $f_4$ is not an $m^\theta$-imitator once $m^\theta\ge5$; a weight-$\le4$ argument proves CG$_4\Rightarrow$CG$_\theta$ and must also prove growth under $f_4$, which is open and implied by $\lambda(3)>\frac12$; allowed. (5) $T$ calibration: the analogue for a magic block contains the circular $T$-analogue of TG$'$ and is false for small blocks ($\chi(T\otimes T)=\chi(T)$). (6) Known part: S39023 (NORM-BASED) gives the inequality at every step with $\chi(W_m^{\otimes j})\le m^{\frac43\theta-\eta}$, including $j=1$ when $\theta>\frac34$; the window $[m^{4/3},m^{2+\epsilon})$ is open for every $\theta<1$. (7) Uniformity: a version for all $\Psi$ without the cap gives exponential bounds for $T$ (S38190 check (5)); the tower and cap are kept. (8) The S38253 barrier families violate the weight-3 vanishing (S38851) and are not relaxed families. What a proof must use (S39020-S39022): termwise data are weight-3 data, kill counts through weight-5 legal maps stay at the $2^{-r}$ scale, so the identities at weights $5..m^\theta$ must act as linear relations (merges, dependences, or the coefficient vector).

## Evidence

`attacks/round59-bk-star/11-weight-five.md` §2.

## History

- 2026-11-23 created in round 59 by line 11.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
