---
id: S32861
aliases: [S32861]
kind: lemma
title: averaging lemma - |T| >= rho + expected drop over any measure on stabilizer maps with chi(Phi psi) >= rho
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001]
related: [S0031, S0363, S0364]
proofs: [attacks/round52-first-rungs/03-d2-slope.md]
referees: [attacks/round52-first-rungs/07-referee-03.md]
superseded_by:
tags: [lower-bound, technique, averaging]
lean:
statement_sha: 4d22eb671e7618d6
---

## Statement

Call $\Phi$ a stabilizer map if it is a composition of Hermitian Pauli projections $\frac12(1+\epsilon P)$, coordinate restrictions, Clifford unitaries and removals of a tensor factor $|\beta\rangle$. Let $T$ be a finite set of stabilizer states with $\psi\in\operatorname{span}T$, and let $\mu$ be a probability measure on a finite set of stabilizer maps with $\chi(\Phi\psi)\ge\rho$ for every $\Phi$ in its support. Then
$$|T|\ \ge\ \rho+\mathbb E_{\Phi\sim\mu}\big(|T|-\dim\operatorname{span}\Phi T\big)\ \ge\ \rho+\sum_{s\in T}\mu\{\Phi:\Phi s=0\}.$$

## Description

Stabilizer maps send stabilizer states to stabilizer states or $0$, so a basis of $\operatorname{span}\Phi T$ can be taken inside $\Phi T$ and $\rho\le\chi(\Phi\psi)\le\dim\operatorname{span}\Phi T$; average over $\mu$. The point mass version is the drop cap of [[S0363]]; the content is in the choice of $\mu$. If some family with $\rho\ge\frac n2-C$ kills every term of every short decomposition of $\delta_{n,2}$ with probability $\ge\beta$, the slope is $\ge\frac1{2(1-\beta)}$. For $\delta_{n,2}$ the natural families are [[S32862]]; what they kill is [[S32863]].

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.2 (Lemma B).

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
