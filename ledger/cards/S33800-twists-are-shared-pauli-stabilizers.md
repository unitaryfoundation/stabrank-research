---
id: S33800
aliases: [S33800]
kind: lemma
title: twists are shared Pauli stabilizers - v = mu P u iff sigma_mu (x) P stabilizes s; co-twisted terms share a stabilizer; anchored twists are column classes
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0373, S33561]
assumes: []
concludes: []
related: [S33560, S33562, S33563, S33801]
proofs: [attacks/round52-first-rungs/39-twist-rigidity.md]
referees: [attacks/round52-first-rungs/44-referee-39.md]
superseded_by:
tags: [Dicke, slice-and-lift, third-layer, structure]
lean:
statement_sha: ba78c88af094f180
---

## Statement

Let $s=|0\rangle\otimes u+|1\rangle\otimes v$ be a stabilizer state on $n=m+1$ qubits with $u,v\ne0$, and let $V_s$ be the direction space of its support. (a) For $\mu\in\{\pm1,\pm i\}$ and a Hermitian Pauli operator $P$ on $m$ qubits, $v=\mu Pu$ if and only if $\sigma_\mu\otimes P$ stabilizes $s$, where $\sigma_{\pm1}=\pm X$ and $\sigma_{\pm i}=\pm Y$. (b) The $X$-supports of the Pauli stabilizers of $s$ with $X$ or $Y$ on the first qubit are exactly the $w\in V_s$ with $w_0=1$; in particular the least $X$-weight of such a stabilizer is $d_0(V_s)=\min\{|w|:w\in V_s,w_0=1\}$, it equals $2$ iff $e_0+e_i\in V_s$ for some $i$, and it is $\ge4$ if $V_s$ consists of even vectors and has minimum distance $\ge3$. (c) If the support of $s$ contains weight-$3$ points $x,x'$ with $x_0=0$, $x'_0=1$, then $s$ has such a stabilizer of $X$-weight $\le6$.

## Description

In the twisted lifting identity [[S33561]] each term $u_j$ of a decomposition of $\delta_{m,3}$ receives a twist $\mu_jP_j$. Part (a) says that the twist data of a lifted term is a coset of its stabilizer group (the elements with $X$ or $Y$ on the new qubit, $2^{n-1}$ of them), so a family of terms is co-twisted (one $(\mu,P)$ for all) iff the lifted terms share one signed Pauli stabilizer. Proof: $s=C_P\big((|0\rangle+\mu|1\rangle)\otimes u\big)$ with the controlled Pauli $C_P$, and $C_P(\sigma_\mu\otimes I)C_P^\dagger=\sigma_\mu\otimes P$. Part (b): the $X$-parts of stabilizer elements form $V_s$; weight-$2$ elements $e_0+e_i$ are the column classes of line 31 (Lemma 1.2(i) there), i.e. the anchored twists of the round-52 wave-4 brief; singleton-class terms ([[S33563]]) in the odd sector have $d_0\ge4$, odd Hamming terms exactly $4$. Part (c): the difference of the two points. Consequently a straddler all of whose twists have $X$-weight $\ge8$ meets the weight-$3$ layer on one side of the sliced coordinate only. The bound on how many terms can share a stabilizer is [[S33801]].

## Evidence

`attacks/round52-first-rungs/39-twist-rigidity.md`, Section 1.1 (Lemma 1.1).

## History

- 2026-11-22 created in round 52 by line 39.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/44-referee-39.md (fixes listed there).
