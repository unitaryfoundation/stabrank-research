---
id: S38050
aliases: [S38050]
kind: lemma
title: kill anatomy of pair maps - plain kills are pair-local, every other kill needs X(Q) in the support directions, kills = increment minus image excess
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S37661, S0001, S0004]
assumes: []
concludes: []
related: [S37911, S37664, S37743, S38051, S38052, S38053]
proofs: [attacks/round57-layer-three/12-sharing-abs.md]
referees: [attacks/round57-layer-three/15-referee-12.md]
superseded_by:
tags: [Dicke, third-layer, sharing, pair-map, structure]
lean:
statement_sha: c17960179ad02f08
---

## Statement

Let $A,R$ be disjoint registers, $\phi$ a vector on $A\cup R$ vanishing on $\{x:|x_A|\ge2\}$, $t$ a stabilizer state with support $A_t=a_t+V_t$, $F_t=\pi_A(A_t)$, and $p=\{k,l\}\subseteq A$.

(a) $\langle00|_pt=0$ iff $\{(x_k,x_l):x\in F_t\}\not\ni00$. Then every unit vector $e_m\in F_t$ has $m\in p$, and if $e_k,e_l\in F_t$ then $x_k+x_l=1$ on $F_t$.

(b) Let $M=\langle00|_p\frac12(I-\lambda Q)$, with $\lambda=\pm1$ and $Q$ a Hermitian Pauli with $v=X(Q)\ni k,l$.
- If $v\notin V_t$: $Mt=0$ iff $\{(x_k,x_l):x\in F_t\}\subseteq\{01,10\}$.
- If $v\in V_t$: $Qt=\gamma(-1)^{\ell}t$ with $\gamma\in\{\pm1,\pm i\}$ and $\ell$ affine on $A_t$, and $Mt=0$ iff $\{x\in A_t:\lambda\gamma(-1)^{\ell(x)}\ne1\}$ contains no $x$ with $x_k=x_l=0$. In particular, $Mt=0$ whenever $\lambda Q\in\mathrm{stab}(t)$.

(c) If $e_m\in F_t$ for some $m\notin p$ and a pair map at $p$ kills $t$, then the map is of the form in (b) with $X(Q)\in V_t$. If $e_k,e_l\in F_t$, then some $Q\in\mathrm{stab}(t)$ has $X(Q)_A=e_k+e_l$.

(d) If $\phi=W_a\otimes\Phi$ ($\Phi\ne0$ on $R$, $|A|=a\ge2$), $T$ is a decomposition of $\phi$ into $\chi(\phi)$ stabilizer states and $M$ is a pair map at $p$, then
$$|\{t\in T:Mt=0\}|=\chi(W_a\otimes\Phi)-\chi(W_{a-2}\otimes\Phi)-e,$$
where $e=|\{t\in T:Mt\ne0\}|-\chi(W_{a-2}\otimes\Phi)\ge0$.

## Description

Exact description of what one pair map can kill, for the sharing laws [[S37911]] and S37665.
- **Plain kills.** The plain map kills only "pair-local" terms, which serve unit slices inside $p$ only.
- **Pauli kills.** A Pauli pair map kills a term that serves any slice outside $p$ only if the term's support is invariant under $X(Q)$, i.e. only by sharing a support direction. In the main case the killed terms share the stabilizer element $\lambda Q$; its $R$-part is the Pauli twist between two slice rows of the term (the *twist class* at $p$).
- **Restatement.** (d) is a bookkeeping identity: kills equal the increment minus the excess of the projected decomposition. So S37911 says that some optimal decomposition has a pair-map image within (increment $-\,c_0b^{1+\epsilon}$) of optimal.

*Proof idea.*
- (a) Restriction to $x_p=00$.
- (b), first case: $t-\lambda Qt$ is supported on the disjoint union $A_t\cup(A_t+v)$, and $v_p=11$.
- (b), second case: the ratio $t(x+v)/t(x)$ of a stabilizer state is a constant times an affine sign on its support. So $t-\lambda Qt=t(1-\lambda\gamma(-1)^\ell)$ lives on a half of $A_t$. If $\gamma=\pm i$ the half is all of $A_t$, and $v$-invariance reduces this case to the first.
- (c) A unit outside $p$ puts a point of $A_t$ at $x_p=00$. The $X$-parts of $\mathrm{stab}(t)$ are exactly $V_t$.
- (d) $|T|=$ kills $+$ survivors, and the survivors' images span $c\,W_{a-2}\otimes\Phi$ ([[S37661]](a)).

## Evidence

`attacks/round57-layer-three/12-sharing-abs.md`, Section 1.1 (Lemma K).

## History

- 2026-11-23 created in round 57 (wave 2) by line 12.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/15-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
