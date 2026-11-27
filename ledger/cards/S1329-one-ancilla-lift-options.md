---
id: S1329
aliases: [S1329]
kind: lemma
title: the one-ancilla lifts of a stabilizer state under a contraction (1, phi1) - one slice, hyperplane split, doubled or phase-paired, or a doubled flat with cancellation
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0373, S1320]
assumes: []
concludes: []
related: [S1321, S1327, S1325, S1326]
proofs: [attacks/round29-depth/36-unit-tower-growth.md]
referees: [attacks/round29-depth/46-referee-36.md]
superseded_by:
tags: [slice-and-lift, contraction, lift, round29]
lean:
statement_sha: c97c10a76b6061ab
---

## Statement

Let $s$ be an unnormalised stabilizer state on $n$ qubits with support the flat $A$, $\varphi_1\in\mu_4$ and $\Phi(|0\rangle u+|1\rangle v)=u+\varphi_1v$. Up to a nonzero scalar, the stabilizer states $\tilde s=|0\rangle u+|1\rangle v$ on $n+1$ qubits with $\Phi\tilde s=\sigma s$ for some $\sigma\ne0$ are exactly: (1) $u=s,v=0$ or $u=0,v=s/\varphi_1$ ($\sigma=1$); (2) $u=s\mathbf 1_H$, $v=s\mathbf 1_{A\setminus H}/\varphi_1$ for an affine hyperplane $H$ of $A$ ($\sigma=1$); (3) $u=s$, $v=s/\varphi_1$ ($\sigma=2$), or $u=s\,i^f$, $v=s\,i^{1-f}/\varphi_1$ with $f:A\to\{0,1\}$ affine ($\sigma=1+i$); (4) for a flat $A'=A\sqcup(A+w)$: $u$ any stabilizer state with support $A'$ and $u|_A=s$, and $v=(-1)^{\mathbf 1_{A+w}}u/\varphi_1$ ($\sigma=2$).

## Description

The finite menu for one-ancilla lift searches ([[S1321]]): for a span with $M$ pieces a lift is a choice from this menu for every piece. By [[S0373]](1),(2) the two slices are $0$ or stabilizer states with equal or parallel disjoint supports and, if both are nonzero, $v=\mu X^\alpha Z^zu$, so the ratio $\varphi_1v/u$ on a common support is $\omega(-1)^{\lambda}$ with $\lambda$ affine. Disjoint supports give (1) or (2); a common support $A'$ gives $u+\varphi_1v=u(1+\omega(-1)^\lambda)$, which vanishes exactly where $\omega(-1)^\lambda=-1$; support exactly $A$ leaves $A'=A$ with ratio $\equiv1$ or with values in $\{\pm i\}$ (case (3); $u=s\,i^f$ is a stabilizer state iff $f$ is affine) or $\omega=\pm1$ and $A$ a hyperplane of $A'$ (case (4)). For full-support $s$ case (4) is void; this special case was used for the exhaustive $V_4$ search ([[S1325]]).

## Evidence

- `attacks/round29-depth/36-unit-tower-growth.md` Lemma 3.0 and Lemma 7.1.
- Referee check (route 46), brute force over all stabilizer rays: `uv run --with numpy python scripts/r29_46_checks.py menu3` ($3+1$ qubits, every $\varphi_1\in\mu_4$): $s$ on a $2$-flat gives $33=2+6+(1+8)+16$ lifts with $v(\sigma)$ histogram $\{0:8,1:8,2:17\}$; a full-support $s$ gives $33=2+14+(1+16)$, $\{0:16,1:16,2:1\}$; `scripts/r29_46_v4lift.py` ($4+1$ qubits, the four full-support pieces of $V_4$): $65$ each, $\{0:32,1:32,2:1\}$. All as the menu predicts.

## History

- 2026-10-10 created in round 29 by route 36.
- 2026-10-10 refereed Correct by round 29 route 46 (`attacks/round29-depth/46-referee-36.md` Section 5): completeness re-derived from [[S0373]](1)-(3) (disjoint slices are complementary hyperplane cosets; equal supports give a ratio $\omega(-1)^\lambda$, whose $-1$ set is empty or a hyperplane coset of $A'$), and the menu counts confirmed by exhaustive enumeration on $3+1$ and $4+1$ qubits. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
