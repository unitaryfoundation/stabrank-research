---
id: S38052
aliases: [S38052]
kind: proposition
title: slice rows see only Paulis diagonal on the W-block; R-side pair moves pay ceil(a/2) junk and need a layer-2 sharing law even on products
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0030, S35821]
assumes: []
concludes: []
related: [S37911, S37382, S37384, S38050, S38051, S38053]
proofs: [attacks/round57-layer-three/12-sharing-abs.md]
referees: [attacks/round57-layer-three/15-referee-12.md]
superseded_by:
tags: [Dicke, third-layer, sharing, slices, R5, barrier]
lean:
statement_sha: 8a8df00e3c82100d
---

## Statement

(a) Let $t$ be a stabilizer state on disjoint registers $A\cup R$ and $x\in\pi_A(\mathrm{supp}\,t)$. Then
$$\mathrm{stab}(\langle x|_At)=\{(-1)^{w\cdot x}\sigma P:\ \sigma\in\{\pm1\},\ \sigma Z^w\otimes P\in\mathrm{stab}(t)\}.$$

(b) Let $|A|=a$, $|R|=b\ge2$, $r,s\in R$, $\lambda=\pm1$, $Q$ a Hermitian Pauli on $A\cup R$ whose $X$-part contains $r,s$, and $M=\langle00|_{rs}\frac12(I-\lambda Q)$. For every decomposition $T$ of $W_a\otimes D^b_2$ into stabilizer states,
$$|T|\ \ge\ |\{t\in T:Mt=0\}|+\chi(W_a\otimes D^{b-2}_2)-\lceil a/2\rceil .$$
For $W_a\otimes W_b$ in place of $W_a\otimes D^b_2$, and for the plain map $\langle00|_{rs}$, the same holds without $-\lceil a/2\rceil$. Moreover $\chi(W_a\otimes W_b)-\chi(W_a\otimes W_{b-2})\le\lceil a/2\rceil$.

(c) Let $a$ be even, $\{s_i\}_{i\le\kappa}$ an optimal decomposition of $D^b_2$, and $T=\{(|e_{2j-1}\rangle+|e_{2j}\rangle)\otimes s_i\}$. If $Q=I_A\otimes Q_R$, then $M$ annihilates exactly $\frac a2g_2$ elements of $T$, where $g_2=|\{i:\langle00|_{rs}\frac12(I-\lambda Q_R)s_i=0\}|\le\chi(D^b_2)-\chi(D^{b-2}_2)+1$.

## Description

Caps on idea 1 of round 57's line 12: apply the second-layer toolkit inside the slice decompositions $\{\langle e_k|_At\}$ of $\Phi$ to force sharing on the $W$ block.
- **Slices are blind to twists.** By (a), a Pauli fixing slice rows lifts only to stabilizer elements that are diagonal on $A$. It is never the Pauli of an $A$-side pair map ([[S37911]], [[S38050]]). The $R$-part of an $A$-side kill is a twist between two slice rows of a term, and no single slice decomposition sees it.
- **The diagonal Paulis feed $R$-side moves.** By (b), these lose $\lceil a/2\rceil$ junk terms per stage. An $R$-side absolute law (kills $\ge\lceil a/2\rceil+c\,a\,b^\epsilon$) would give $\chi(W_a\otimes D^b_2)\gtrsim ab^{1+\epsilon}$ by descent in $b$, and its $W_b$-analogue is false.
- **But it is harder than the $A$-side law.** By (c), already on product decompositions it requires a layer-2 absolute sharing law: some optimal decomposition of $D^b_2$ with an $R$-pair map killing $1+2cb^\epsilon$ terms. That is open. The $A$-side law S37911 holds outright on products ([[S38051]]).

*Proof idea.*
- (a) The subgroup of $\mathrm{stab}(t)$ with no $X$ on $A$ maps homomorphically to $\mathrm{stab}(\langle x|_At)$. Its order is $2^{|A|+|R|-\pi}$ and its kernel $\{\sigma Z^w\otimes I\}$ has order $2^{|A|-\pi}$ ($\pi=\dim\pi_A(\mathrm{supp}\,t)$), so the map is onto.
- (b) The image of $Q(W_a\otimes D^b_2)$ under $\langle00|_{rs}$ is $(P_AW_a)\otimes|y_0\rangle$, of rank $\lceil a/2\rceil$; subadditivity does the rest, as in R5 [[S35821]]. For $W_b$ this image is zero, and the split $W_b=|00\rangle W_{b-2}+(|01\rangle+|10\rangle)|0\rangle$ gives the increment bound.
- (c) $M$ acts on the $R$-factor only; the bound on $g_2$ is (b) with $A$ removed.

## Evidence

`attacks/round57-layer-three/12-sharing-abs.md`, Section 1.3 (Proposition R).

## History

- 2026-11-23 created in round 57 (wave 2) by line 12.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/15-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
