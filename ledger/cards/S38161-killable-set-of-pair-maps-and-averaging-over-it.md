---
id: S38161
aliases: [S38161]
kind: proposition
title: the set of terms killable by some pair map at p is exactly those whose A-flat misses 00 at p or varies in both coordinates of p, and averaging over it
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37661, S38050, S38053]
assumes: []
concludes: []
related: [S37911, S38054, S38051, S38160]
proofs: [attacks/round57-layer-three/15-referee-12.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, sharing, pair-map, averaging, barrier]
lean:
statement_sha: 2e5b5d3f3511573e
---

## Statement

Let $A,R$ be disjoint registers, $t$ a stabilizer state on $A\cup R$ with support $A_t=a_t+V_t$, $F_t=\pi_A(A_t)$, $U_t=\{m\in A:e_m\in F_t\}$, $S_t=\{m\in A:x_m\text{ is not constant on }F_t\}$, and $p=\{k,l\}\subseteq A$. A pair map at $p$ is $\langle00|_p$ or $\langle00|_p\frac12(I-\lambda Q)$ with $\lambda=\pm1$ and $Q$ a Hermitian Pauli operator whose $X$-part contains $k,l$.

(a) Some pair map at $p$ annihilates $t$ iff $00\notin\{(x_k,x_l):x\in F_t\}$ or $p\subseteq S_t$. If $p\subseteq S_t$, there is $Q\in\mathrm{stab}(t)$ whose $X$-part contains $k,l$, and $\langle00|_p\frac12(I-Q)$ annihilates $t$ for every such $Q$.

(b) Let $\Phi\ne0$ be a vector on $R$, $\kappa=\chi(\Phi)$, $|A|=a\ge2$, $T$ a decomposition of $W_a\otimes\Phi$ into $K\le a\kappa$ stabilizer states, and $C(p)$ the set of $t\in T$ satisfying the condition in (a). Then every pair map at $p$ annihilates only elements of $C(p)$, $C(p)\supseteq\{t\in T:p\subseteq U_t\}$, and
$$\max_p|C(p)|\ \ge\ \binom a2^{-1}\sum_{t\in T}\binom{|S_t|}2\ \ge\ \kappa\,\frac{a\kappa/K-1}{a-1}.$$

## Description

Sharpens the object of [[S38050]] and [[S38053]] (line 12 of round 57). The pair count $w(p)=\#\{t:p\subseteq U_t\}$ used there is not the set of terms a pair map at $p$ can kill: $(|e_m\rangle+|e_m+e_k+e_l\rangle)\otimes s$ has $U_t=\{m\}$ and is killed by $\langle00|_p\frac12(I-X_kX_l)$; a term with $x_k\equiv1$ on $F_t$ is killed by the plain map at every pair $\{k,l\}$. $C(p)$ is the exact killable set, read off the $A$-flats alone; actual kills by one map are a subset (one Pauli $\lambda Q$ per map, plus half-kills).

**The averaging ceiling of S38053 survives the larger object.** In the design model of S38053 take $F_t=\mathrm{aff}\{e_k:k\in U_t\}$ with $|U_t|=u\ge3$. Then $S_t=U_t$ and every $F_t$ meets $\{x_p=00\}$ (it contains $e_m$ for some $m\in U_t\setminus p$), so $C(p)=\{t:p\subseteq U_t\}$ and $\max_p|C(p)|=\kappa(u-1)/(a-1)<\kappa^2/K$. So no averaging over pairs, with candidates read off $A$-flats and slice counts, forces more than about $\kappa^2/K$ candidates; this is a ceiling on that class of arguments, not on decompositions.

*Proof.* (a) If $00\notin\pi_p(F_t)$ the plain map kills $t$ (S38050(a)). If $p\subseteq S_t$, the image of $\mathrm{dir}F_t=\pi_A(V_t)$ in $\mathbb F_2^{\{k,l\}}$ is a subspace on which both coordinate functionals are nonzero, so it is $\langle11\rangle$ or $\mathbb F_2^2$ and contains $11$; lift to $v\in V_t$ with $v_k=v_l=1$; the $X$-parts of $\mathrm{stab}(t)$ are exactly $V_t$, so some $Q\in\mathrm{stab}(t)$ (Hermitian) has $X(Q)=v$; and $\frac12(I-Q)t=0$ for every $Q\in\mathrm{stab}(t)$. Conversely, a plain kill gives $00\notin\pi_p(F_t)$; a Pauli kill with $v=X(Q)\notin V_t$ gives $\pi_p(F_t)\subseteq\{01,10\}$ (S38050(b)); with $v\in V_t$, $v_A\in\mathrm{dir}F_t$ has $v_k=v_l=1$, so $x_k$ and $x_l$ both vary on $F_t$.
(b) The first claim is (a). $p\subseteq U_t$ gives $e_k,e_l\in F_t$, so $p\subseteq S_t$. Summing $|C(p)|\ge\#\{t:p\subseteq S_t\}$ over the $\binom a2$ pairs gives the first inequality. For the second, $U_t\subseteq S_t$ when $u_t\ge2$, and $\binom{u_t}2=0$ when $u_t\le1$, so $\sum_t\binom{|S_t|}2\ge\sum_t\binom{u_t}2$; then S38053(a). $\square$

## Evidence

`attacks/round57-layer-three/15-referee-12.md`, Sections 1.3, 1.6 and 1.8.

## History

- 2026-11-23 created in round 57 (wave 2) by the referee of line 12 (file 15).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
