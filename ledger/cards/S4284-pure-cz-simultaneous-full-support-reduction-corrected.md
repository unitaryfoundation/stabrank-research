---
id: S4284
aliases: [S4284]
kind: theorem
title: Pure-CZ simultaneous full-support reduction with isotropic dichotomy, Dicke clause under a span hypothesis
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S2320, S2322, S3500, S3502]
assumes: []
concludes: []
related: [S3501, S2321, S2323, S2545, S0001, S0004]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md, attacks/round36-referee/referee-N97.md]
referees: [attacks/round36-referee/referee-N119.md]
superseded_by:
tags: [Dicke, Clifford, stabilizer-rank, walsh-hadamard, full-support, successor]
lean:
statement_sha: be20a1fb274869c4
---

## Statement

Let $|s\rangle\in(\mathbb C^2)^{\otimes n}$ be any $n$-qubit stabilizer state with phase-free stabilizer group $S_0\le\overline{\mathcal P}_n$, initial support codimension $t_0$ ($|S_0\cap\mathcal Z_n|=2^{t_0}$), and $X$-projection $U=\pi_X(S_0)$ of dimension $d=n-t_0$. Let $Q_0$ be any symmetric matrix with $b\in Q_0a+U^\perp$ for all $[a,b]\in S_0$. Define $N_{\mathrm{iso}}(S_0):=|\{[a,b]\in S_0\setminus\mathcal Z_n:a\cdot b=0\}|$. Then under $B\sim\mathrm{Unif}(\mathrm{Alt}_n(\mathbb F_2))$:

1. The expected post-Hadamard support factor is
   $$\mathbb E_{B\sim\mathrm{Unif}(\mathrm{Alt}_n(\mathbb F_2))}\big[2^{t(H^{\otimes n}D_B|s\rangle)}\big]=1+2^{1-n}N_{\mathrm{iso}}(S_0).$$
2. On $S_0$, the map $[a,b]\mapsto a\cdot b\pmod2$ descends to an $\mathbb F_2$-linear functional $f(a)=a\cdot(Q_0a)=\mathrm{diag}(Q_0)\cdot a\pmod2$ on $U$. Either:
   - (Case A, isotropic) $f\equiv0$, $N_{\mathrm{iso}}(S_0)=2^n-2^{t_0}$, and $\mathbb E_{B\in\mathrm{Alt}_n}[2^t]=3-2^{1+t_0-n}<3$; or
   - (Case B, non-isotropic) $f\not\equiv0$, $N_{\mathrm{iso}}(S_0)=2^{n-1}-2^{t_0}$, and $\mathbb E_{B\in\mathrm{Alt}_n}[2^t]=2-2^{1+t_0-n}<2$.
3. For any $M$ stabilizer states $|s_1\rangle,\dots,|s_M\rangle$, of which $M_{\mathrm{real}}$ are in Case A, there exists $B\in\mathrm{Alt}_n(\mathbb F_2)$ with $\sum_{l=1}^M2^{t(H^{\otimes n}D_B|s_l\rangle)}\le2M+M_{\mathrm{real}}-1\le3M-1$, and for that $B$ the states $H^{\otimes n}D_B|s_l\rangle$ lie in the span of at most $3M-1$ full-support stabilizer states on $\mathbb F_2^n$. If moreover $|D^n_k\rangle\in\mathrm{span}\{|s_l\rangle\}$ for some $0\le k\le n$, then $H^{\otimes n}D_B|D^n_k\rangle$ lies in that span, and its unnormalized amplitudes satisfy $F_{B,k}(z)\in\mathbb Z$ ([[S3502]]).

## Description

Corrected form of [[S3501]] (referee N97: Overclaimed). Sealed claim 3 said that any $M$ stabilizer states embed $H^{\otimes n}D_B|D^n_k\rangle$ in the span. Nothing tied the Dicke state to the $s_l$, and $k$ was unbound. Read for every $k$ it fails: $n=5$, $k=1$, $M=1$, $|s_1\rangle=|0^5\rangle$ would give $\chi(W_5)\le2$, against $\chi(W_5)=3$ (S0030). No intended reading has that form, so S3501 is deprecated, not refuted. The added hypothesis is the one-line fix; the clause is then immediate from $H^{\otimes n}D_B|D^n_k\rangle=\sum_lc_lH^{\otimes n}D_B|s_l\rangle$.

Also made explicit: $Q_0$, as N97 reads it (one exists since $(a,a')\mapsto a\cdot b(a')$ is symmetric on $U$, by commutation), and $M_{\mathrm{real}}$. Claims 1, 2 and the inequality of claim 3 are unchanged.

Proof. $D_BX^aD_B^\dagger\propto X^aZ^{Ba}$, so $2^t=\#\{[a,b]\in S_0:Ba=b\}$, and only $[0,0]$ survives with $a=0$ (S2322's Description). [[S3500]] gives claim 1. For $a\in U$, $b\in Q_0a+U^\perp$ and $a\cdot U^\perp=0$ give $a\cdot b=a\cdot Q_0a$, linear on $U$, with $2^{t_0}$ lifts per $a$; this gives both cases. Linearity of expectation and integrality give the $B$ of claim 3, and expanding each state in the characters of its support gives the span. $B\in\mathrm{Alt}_n$ makes $i^{q_B(x)}=\pm1$, so $F_{B,k}$ is integer-valued. At $n=1$, outside S3500, $\mathrm{Alt}_1=0$ and the formula holds by inspection.

`uses`: S2321 is never invoked; [[S3502]] is added for $F_{B,k}$.

## Evidence

- `attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md`, Section 1 (Theorem 1.2).
- `attacks/round36-referee/referee-N97.md`, notes on S3501.
- [[S3747]] for scripted checks of claim 2.

## History

- 2026-10-31 created in round 36 by agent Y12 as the corrected form of S3501 (`attacks/round36-referee/Y12-report.md`).
- 2026-10-31 Round 36: corrected form of S3501; see attacks/round36-referee/Y12-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N119.md`): Correct. $2^t=\#\{[a,b]\in S_0:Ba=b\}$, S3500, linearity of $f$, integrality; the added Dicke hypothesis makes the last sentence immediate. $n=1$ checked by hand. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
