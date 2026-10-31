---
id: S3814
aliases: [S3814]
kind: theorem
title: master flat and ell affine forms of a stabilizer code, after re-extending the quadratic phase off the reference flat
status: refereed
priority: high
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S3813]
assumes: []
concludes: []
related: [S2520, S2521, S1421]
proofs: [attacks/round35-repair/W2-B-note.md#n2]
referees: [attacks/round36-referee/referee-N80.md]
superseded_by:
tags: [stabilizer-codes, quadratic-forms, feature-clustering, round35]
lean:
statement_sha: 1487213130012a86
---

## Statement

In the setting of [[S3813]], write $A_0=x_0+V_0$, $W_X:=\mathrm{span}_{\mathbb F_2}(a_1,\dots,a_\ell)$, $\ell_X:=\dim(W_X/(W_X\cap V_0))$ and $A_{\mathcal C}:=A_0+W_X$. Then every $A_0+a(y)$ lies in the affine flat $A_{\mathcal C}$, of codimension $\mathrm{codim}(A_0)-\ell_X$, and there are affine forms $\lambda_1,\dots,\lambda_\ell:\mathbb F_2^n\to\mathbb F_2$ and a polynomial $q_0'$ with $\deg_{\mathbb F_2}q_0'\le2$ and $q_0'|_{A_0}=q_0|_{A_0}$ such that every $v\in\mathcal C$ has the form
$$v(x)=\mathbf 1_{A_{\mathcal C}}(x)\,i^{\ell_0(x)}(-1)^{q_0'(x)}\,\Psi_v\big(\lambda_1(x),\dots,\lambda_\ell(x)\big)$$
for a function $\Psi_v:\{0,1\}^\ell\to\mathbb C$.

## Description

Corrected clause 2 of the refuted [[S2520]]. The root keeps the given extension $\tau_0=i^{\ell_0}(-1)^{q_0}$ off $A_0$, and for that fixed $\tau_0$ the claim fails. Take $n=2$, $\mathcal C$ the $+1$ space of $-Y\otimes Y$, $|u_0\rangle=(|00\rangle+|11\rangle)/\sqrt2$, $q_0=\ell_0=0$: then $\ell=1$, $A_{\mathcal C}=\mathbb F_2^2$, and $(|01\rangle-|10\rangle)/\sqrt2\in\mathcal C$ takes three values, while $\Psi_v(\lambda_1)$ takes at most two. The route's proof spans only $\{\ell_y:y\in K_X\}$ and asserts every $\ell_y$ follows; it does not for $y\notin K_X$.

The repair changes the extension of the phase off $A_0$: on the coset of $A_0$ labelled by $c\in\mathbb F_2^{\ell_X}$ the phase is twisted by the linear form $\bigoplus_mc_mL_m$, which is the degree-2 term $\bigoplus_m\lambda_mL_m$ of $q_0'$. In the example $q_0'=(x_1\oplus x_2)x_1$, $\lambda_1=x_1\oplus x_2$. If $\tau_0$ must stay fixed, $\ell+\ell_X$ forms suffice instead (the $\lambda_m$ and the $L_m$), but [[S2521]] needs only $\deg q_0'\le2$ and the count $\ell$, so this card is the form in use. Proof in the note.

## Evidence

- `attacks/round35-repair/W2-B-note.md`, N2.
- Counterexample and the repair: `attacks/round35-repair/referee-R04.md`, S2520.

## History

- 2026-10-30 created in round 35 by agent W2-B as the primary successor of S2520.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N80.md`): Correct. N2 checked line by line: $K_X$, coset forms, twist $\bigoplus_m\lambda_mL_m$, $\ell_y=\ell_k\oplus\bigoplus_mc_mL_m$; $\ell$ forms in total, uniform in $v$. Example of the Description verified by hand. |
