---
id: S33564
aliases: [S33564]
kind: lemma
title: Jamison junk lemma - a point covered by a single term s in a window where the target is a point mass forces dim(A_s cap F) other terms to meet that window
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001]
assumes: []
concludes: []
related: [S33563, S33286, S0031]
proofs: [attacks/round52-first-rungs/31-quadratic-third-layer.md]
referees: [attacks/round52-first-rungs/36-referee-31.md]
superseded_by:
tags: [lower-bound, technique, junk, Dicke, third-layer]
lean:
statement_sha: 162141d7dfcc5bee
---

## Statement

Let $\psi=\sum_{s\in T}c_ss$ with $T$ a finite set of stabilizer states and all $c_s\ne0$. Let $F\subseteq\mathbb F_2^n$ be an affine subspace and $x_0\in F$ with $\psi(x)=0$ for all $x\in F\setminus\{x_0\}$ and $\psi(x_0)\ne0$. If exactly one $s_0\in T$ has $x_0$ in its support $A_{s_0}$, then at least $\dim(A_{s_0}\cap F)$ elements of $T\setminus\{s_0\}$ have support meeting $A_{s_0}\cap F$.

## Description

On $S=A_{s_0}\cap F$ the other terms must reproduce $-c_{s_0}s_0$ off $x_0$, so their supports cover $S\setminus\{x_0\}$ while avoiding $x_0$; each lies in an affine hyperplane of $S$ missing $x_0$, and covering $\mathbb F_2^D\setminus\{0\}$ by affine hyperplanes missing $0$ needs $D$ of them (Jamison 1977, Brouwer–Schrijver 1978; proof: the product of the $1+\ell_l$ is $\delta_0$, of degree $D$). For $\psi=\sum_{|x|=3}|x\rangle$ the windows are $\{x_Q=1\}$ (and $\{x_Q=1,x_R=0\}$), so a weight-3 point covered by one term $s$ forces at least $d_s-3$ cleaners and $|T|\ge d_s-2$; for an odd Hamming term ([[S33563]], $m\ge4$) the bound is $|T|\ge n-\log_2(n+1)-3$. It is a junk-cancellation inequality valid for arbitrary terms, but its size is a dimension, so it cannot amplify past linear. It fails for points covered twice (two full-support terms on two qubits combine to a point mass).

## Evidence

`attacks/round52-first-rungs/31-quadratic-third-layer.md`, Section 1.4 (Lemma J, Corollary J1).

## History

- 2026-11-22 created in round 52 by line 31.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/36-referee-31.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
