---
id: S41651
aliases: [S41651]
kind: proposition
title: stabilizer truncation near a stabilizer state - chi at error Pr[Bin(N, 1-f) > K]^(1/2) of Psi^N is at most sum_(k<=K) binom(N,k) r_1^k, which bounds the pair (B, rho) of TR_chi for every witness
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040, S41640]
related: [S41583, S41647, S41648, S41658, S41671, S2305]
proofs: [attacks/round64-spectral-point/12-tiny-radius-spectral.md]
referees: [attacks/auto-S41569-referee-liu-zhou-chain/09-referee-S41651.md]
superseded_by:
tags: [approximate-rank, upper-bound, truncation, robust-regularisation, barrier, round64]
lean:
statement_sha: d5a45b2301f88995
---

## Statement

Let $\Psi$ be a unit vector on $q$ qubits, $s$ a stabilizer state (unit vector) with $f=|\langle s,\Psi\rangle|^2\in(0,1)$, and $r_1=\chi(\Psi-\langle s,\Psi\rangle s)\le2^q$. For all $N\ge1$ and $0\le K\le N$:
$$\chi_{\epsilon_K}(\Psi^{\otimes N})\ \le\ \sum_{k\le K}\binom Nk\,r_1^k,\qquad\epsilon_K^2=\Pr[\mathrm{Bin}(N,1-f)>K].$$
Consequently, if $\mathrm{TR}_\chi(\Psi)$ ([[S41640]]) holds with constants $(B,\rho)$, then
$$\log_2\rho\ \le\ h(\kappa)+\kappa\log_2r_1\qquad\text{for every }\kappa\in(1-f,\tfrac12]\text{ with }D(\kappa\,\|\,1-f)>2B,$$
where $h$ is the binary entropy and $D(\kappa\|\lambda)=\kappa\log_2\frac\kappa\lambda+(1-\kappa)\log_2\frac{1-\kappa}{1-\lambda}$.

## Description

What it says. Expanding $\Psi^{\otimes N}$ around a stabilizer state and keeping the terms with at most $K$ non-stabilizer factors is a stabilizer approximant whose error has a fixed exponential rate. So exponential approximate rank at error $2^{-BN}$ (the target $\mathrm{TR}_\chi$, which for $\Psi=T$ is the conjecture [[S41583]]) can hold only with a rate $\rho$ that this truncation does not beat: the stabilizer analogue of the skew-spectrum effect of the two-party model [[S41648]].

Proof. Write $\Psi=\alpha s+\Psi_1$ with $\Psi_1\perp s$, $|\alpha|^2=f$, $\|\Psi_1\|^2=1-f$. Then $\Psi^{\otimes N}=\sum_{S\subseteq[N]}\alpha^{N-|S|}\Psi_1^{\otimes S}\otimes s^{\otimes S^c}$; the terms are pairwise orthogonal, the term $S$ has squared norm $f^{N-|S|}(1-f)^{|S|}$ and stabilizer rank at most $r_1^{|S|}$. Keep the terms with $|S|\le K$. For the consequence take $K=\lfloor\kappa N\rfloor$: by the Chernoff bound the error is at most $2^{-ND(\kappa\|1-f)/2}\le2^{-BN}$, and the rank is at most $2^{Nh(\kappa)}r_1^{\kappa N}$, which $\mathrm{TR}_\chi$ forces to be at least $\rho^N$.

Consequences.

- For fixed $B$ and witnesses approaching a stabilizer state ($f\to1$) the admissible $\rho$ tends to 1: the condition holds for $\kappa\approx2B/\log_2\frac1{1-f}\to0$. So in $\mathrm{TR}_\chi$ the rate $B$ must grow with the witness, at least like $\frac12\kappa\log_2\frac1{1-f}$ for the $\kappa$ that the wanted $\rho$ requires. This is a statement about $B$, not about $\tilde\chi^\flat$: by [[S41658]] the existence of some $B$ does not depend on the witness.
- For $T$ with $s=|+\rangle$: $f=\cos^2(\pi/8)$, $r_1=1$, so TE with constants $(B,c')$ needs $c'\le h(\kappa)$ whenever $D(\kappa\|\sin^2(\pi/8))>2B$ (remark of the ledger editor, immediate from the Statement).
- For $B\ge\frac12\log_2\frac1{1-f}$ the proposition says nothing.

The same truncation with a spectral point $\phi$ in place of $\chi$ and a decomposition $\Psi=\Psi_0+\Psi_1$, $\phi(\Psi_0)<b$, bounds the rate of $d_N(\Psi,b)$ from below; it is the binomial transfer of [[S41643]] with $N_1=1$.

Limits. An upper bound on approximate rank only; it does not refute $\mathrm{TR}_\chi$ for any witness, since $B$ may be taken large. At constant error the better general construction is sparsification ([[S41671]]).

## Evidence

`attacks/round64-spectral-point/12-tiny-radius-spectral.md`, Section 3.5 (Proposition 3.8).

## History

- 2026-11-26 created from `attacks/round64-spectral-point/12-tiny-radius-spectral.md` (round 64, wave 2, proposed id kept). Not refereed: the referee report `attacks/round64-spectral-point/31-referee-lines-12-13.md` covers claims B1 to B6 and Proposition 3.8 is not among them, so the status is `proved`. The overlap is written $f$ here ($F$ in the pointer) to avoid a clash with the stabilizer fidelity of [[S0040]]. The ledger editor re-derived the two displayed bounds while carding; that is not a referee report.
- 2026-12-02 referee (`attacks/auto-S41569-referee-liu-zhou-chain/09-referee-S41651.md`, fresh-context subagent, agent B's pull request 28): Correct; the truncation error is exactly $\Pr[\mathrm{Bin}(N,1-f)>K]^{1/2}$. Minor: the Chernoff step uses $\Pr[\mathrm{Bin}>\lfloor\kappa N\rfloor]\le\Pr[\mathrm{Bin}\ge\kappa N]$ without saying so. Status set to refereed.
