---
id: S4144
aliases: [S4144]
kind: theorem
title: Hull pivot-pinned subflat forcing with zero-support swap flat and free-cone subcube facts
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0004, S2560, S2620, S2621, S2740, S2761, S2824, S4042, S4142]
assumes: []
concludes: []
related: [S3223, S2762, S2882, S2884, S3888, S4016, S2149]
proofs: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N10.md, attacks/round36-referee/Z7-note.md#s4144]
referees: [attacks/round37-referee/referee-R33.md]
superseded_by:
tags: [round36, Dicke, outside-layer-protrusion, free-cone, pivot-pinning, successor]
lean:
statement_sha: 84d8f6942f9a99ef
---

## Statement

In the setting of [[S4142]], let $\emptyset\ne T\subseteq H$, $m=|T|$, with $(C_T^H\setminus U_{\le T_*})\cap\Lambda_k\ne\emptyset$.

1. **(Hull pivot-pinned subflat)** If $d^{(k)}(A_T)\ge k+1+3(m-1)$, then $A_T^{(k)}$ contains a codimension-$(k+1)$ pivot-pinned affine subflat $F_{I_+}(A_T^{(k)})$ of dimension $d^{(k)}(A_T)-k-1$, with $F_{I_+}(A_T^{(k)})\subseteq\Lambda_{k+2}\cup\Lambda_{k+4}\cup\cdots$, on which $P_T^{\ne0}$ is non-zero of degree at most $3(m-1)$. If moreover $d^{(k)}(A_T)>T_*+k+3m-1+\lceil\log_2M\rceil$, there is $l'\in H\setminus T$ with $\dim(A_{T\cup\{l'\}}\cap A_T^{(k)})\ge d^{(k)}(A_T)-k-3m+1-\lceil\log_2M\rceil$.
2. **(Zero-support even-swap flat)** For every non-zero column class $C_v(A_T)$ of size $s=|C_v(A_T)|$ and every $x_0\in(C_T^H\setminus U_{\le T_*})\cap\Lambda_k$, the flat $E_v^{(0)}(x_0)=x_0+\mathrm{Even}(C_v(A_T)\setminus\mathrm{supp}(x_0))\subseteq A_T$ has dimension at least $s-1-k$, and $E_v^{(0)}(x_0)\cap\Lambda_k=\{x_0\}$.
3. **(Free-cone subcube)** If $k\ge3$, $0\in A_T$ and $s_0=|C_0(A_T)|\ge k$, then with $\mathcal Q_T$ and $\mathrm{cl}_{\mathrm{fc}}(T)\supseteq T$ of [[S4042]]: $\mathcal Q_T\cong\mathbb F_2^{s_0}$ carries the target $\mathbf 1_{\Lambda_k^{s_0}}$; every $l\in\mathrm{cl}_{\mathrm{fc}}(T)$ has $\mathcal Q_T\subseteq A_l$; the shells of weight $0,1,2$ of $\mathcal Q_T$ miss $\Lambda_k$; and every $\mathbb Z_4$-quadratic phase on $\mathcal Q_T$ is determined by its values on these shells.

## Description

Successor of S3223, which is Wrong in clauses 2 and 3. Both dropped the term $|L|2^{T_*}$ from their forcing, and with all other pieces points the forced $l'$ does not exist.
- Clause 2 failed at $k=2$, $n=6$, $T_*=2$, $m=1$: $A=x_0+\mathrm{Even}(C)$ has $H=T$.
- Clause 3 failed at $k=3$, $n=4$, $T_*=3$: $H\setminus\mathrm{cl}_{\mathrm{fc}}(T)=\emptyset$ while $g\not\equiv0$.
Both examples scale to any $T_*<n$ (`attacks/round36-referee/referee-N10.md`). The $s_0$ bound of clause 3 also does not follow from a codimension bound: the parity hyperplane of $\mathcal Q_T$ has codimension 1 and $C_0=\emptyset$.

What stands is kept. Clause 1 is whole. Clause 2 keeps the facts on the flat, which are S2761(1),(2); clause 3 keeps restriction, full-support promotion and shell reconstruction. The forcing sentences are dropped, not corrected: forms that keep the low term are S2762(1) and S2882(2), S3888 for the subcube. The hypothesis $s\ge k+2+3(m-1)$ of clause 2 only served the forcing and is gone. $\psi$ is gone with the forcing.

The chain "$\Lambda_{k+2}\cup\dots\subseteq A_T^{(k)}\setminus\Lambda_k$" of the root is a slip for: the subflat lies in that union and in $A_T^{(k)}\setminus\Lambda_k$. $E_v^{(0)}$ is the symbol of S2761; the root wrote $E_{\mathrm{pair}}^{(0)}$ for this flat. S2884, refuted, is replaced by S4042.

No live card used S3223.

## Evidence

- `attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md`, Theorem 4.3.
- `attacks/round36-referee/referee-N10.md`, sections 2 and 4, S3223.
- `attacks/round36-referee/Z7-note.md`, section S4144.

## History

- 2026-10-30 created in round 36 by agent Z7, successor of S3223.
- 2026-10-30 attacks/round36-referee/Z7-report.md: successor of S3223.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R33.md`): Correct. Clause 1: $X=d-k-3m+2$, $|L|2^{T_*}\le2^{X-2}$, one piece holds $\frac342^X/M$. Clauses 2 and 3 follow from S2560, S2761, S4042 and the $\mathbb Z_4$ expansion. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
