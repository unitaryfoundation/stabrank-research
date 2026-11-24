---
id: S39720
aliases: [S39720]
kind: theorem
title: twist-free tower-step slice transfer - if every term meeting the slice Gamma_u has C-marginal codimension at most tau_0, a decomposition of W_m (x) Psi has at least E'(m-2, tau_0 + floor(log2 |T|) + 1) terms, with no condition on the twists
status: refereed
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S2306, S2321, S39220, S39561]
assumes: []
concludes: []
related: [S39567, S39443, S39442, S39562, S38251, S38330, S39564]
proofs: [attacks/round60-skeleton-uncertainty/10-referee-05.md]
referees: [attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md]
superseded_by:
tags: [W-tower, slice, twist, AND, transfer, frame-averaging, round60]
lean:
statement_sha: 6b27bbdbc4ae472f
---

## Statement

Let $C$ be a block of $m\ge4$ qubits, $O_C\subseteq\mathbb F_2^C$ the odd-weight strings, $R$ a disjoint set of qubits, $\Psi\ne0$ a vector on $R$, and $W_m\otimes\Psi=\sum_{t\in T}c_t\,t$ with stabilizer states $t$ whose $C$-support $P_t$ lies in $O_C$. Fix $u\in C$, put $\Gamma_u=\{x\in O_C:x_u=1\}$ (an affine flat of dimension $m-2$ meeting the support of $W_m$ only in $e_u$), $T_u=\{t\in T:P_t\cap\Gamma_u\ne\emptyset\}$, and let $\hat c_{t,u}$ be the codimension of $P_t\cap\Gamma_u$ in $\Gamma_u$. If $\tau_0\ge\max_{t\in T_u}\hat c_{t,u}$ and $\tau_1:=\tau_0+\lfloor\log_2|T_u|\rfloor+1<m-2$, then
$$|T|\ \ge\ |T_u|\ \ge\ E'(m-2,\tau_1)\ \ge\ E_\infty\big(m-3-\tau_0-\lfloor\log_2|T|\rfloor\big),$$
with $E'$ as in [[S39561]] and $E_\infty(d)=\lim_wE'(w,w-d)$. Moreover $\hat c_{t,u}\le m-n_t$ with $n_t=|\{i:e_i\in P_t\}|$. No hypothesis is made on the entanglement (twist rank) of the terms across $C|R$.

## Description

The twist-free form of [[S39567]]. S39567 pairs with one stabilizer bra $b$ on $R$ and must pay the twist rank $r_t$ in the slice codimension. Averaging over the frames $H_RD_B$ (line 02, Claim 3(a), S39442) removes that cost at a loss of $\lfloor\log_2|T|\rfloor+1$ dimensions, which is $O(\log m)$ in the window.

**Proof.**
1. Restrict to $\Gamma_u\times\mathbb F_2^R$. Each $t\in T_u$ becomes a nonzero stabilizer function $t_u$ whose $C$-marginal is $P_t\cap\Gamma_u$; terms outside $T_u$ vanish. The target becomes $\delta_{e_u}\otimes\Psi$. Coordinatize $\Gamma_u\cong\mathbb F_2^{m-2}$ affinely with $e_u\mapsto0$.
2. Fix a stabilizer state $s$ on these $n'=m-2+|R|$ qubits, and let $Z_s=\{w:\pm Z^w\in G_s\}$, so $c=\dim Z_s$ is the codimension of the support ([[S2306]](1)). Let $e=\dim(Z_s\cap\mathbb F_2^{\Gamma})$, the codimension of the $\Gamma$-marginal; for $t_u$ this is $\hat c_{t,u}$.
3. Let $B$ be a uniform symmetric $n'\times n'$ matrix and $D_B$ the diagonal Clifford with $D_BX^aZ^wD_B^\dagger\propto X^aZ^{w+Ba}$. An element $X^aZ^w$ of $G_s$ becomes $Z$-type under $H_RD_B$ iff $a\subseteq R$ and $(w+Ba)_R=0$.
   - For $a=0$ this is $w\cap R=\emptyset$, which gives $2^e$ elements, always.
   - For $0\ne a\in X_s\cap\mathbb F_2^R$, where $X_s=Z_s^\perp$ and $\dim(X_s\cap\mathbb F_2^R)=|R|-c+e$: here $Ba$ is uniform ([[S2321]]), each of the $2^c$ elements with $X$-part $a$ qualifies with probability $2^{-|R|}$.
   - Hence $\mathbb E_B2^{c(H_RD_Bs)}=2^{e+1}-2^{c-|R|}$, and $c(H_RD_Bs)\ge e$.
4. By Markov, $\Pr[c(H_RD_Bt_u)\ge\hat c_{t,u}+k]\le2^{1-k}$. With $k=\lfloor\log_2|T_u|\rfloor+2$ and a union bound over $T_u$, some $B$ gives $c(H_RD_Bt_u)\le\tau_1$ for all $t\in T_u$.
5. $H_RD_B(\delta_0\otimes\Psi)=\delta_0\otimes\Psi'$ with $\Psi'=H_RD'\Psi\ne0$, where $D'$ is a diagonal Clifford on $R$. Pick $y_0$ with $\Psi'(y_0)\ne0$ and restrict to $y=y_0$. Each slice is $0$ or a stabilizer function on $\mathbb F_2^{m-2}$ whose support codimension is at most that of its parent (a slice of an affine $A$ has dimension $\ge\dim A-|R|$).
6. So $|0^{m-2}\rangle$ lies in the span of at most $|T_u|$ states of codimension $\le\tau_1$. The last inequality of the Statement follows from monotonicity of $E'$ in $\tau$ and of $E_\infty$, together with $E'(w,\tau)\ge E_\infty(w-\tau)$ ([[S39561]] Description).
7. Finally, $\hat c_{t,u}\le\mathrm{codim}_{O_C}P_t\le m-n_t$ by [[S39220]](a), since $P_t\cap\Gamma_u$ is $P_t$ or a hyperplane section of it. $\square$

**Consequences.**
- (a) NORM-BASED, via round 51's $E_\infty(d)=\Omega(d^2/\log d)$ (S9006, `attacks/round51-restriction/21-fs-zero-state.md` Prop. 7.3). If every $t\in T_u$ has $m-n_t\le\eta m$ ($\eta<1$ fixed), then $|T|\ge c(1-\eta)^2m^2/\log m$ for large $m$; use $|T|\le m^3$, or the bound is trivial. This is S39567(a) without any twist bound.
- (b) If $E_\infty(d)\ge cd^{2+\epsilon}$, the same terms give $|T|\ge c'm^{2+\epsilon-o(1)}$.
- (d) If $E_\infty(d)\ge2^{cd}$, then for every $u$ some $t\in T_u$ has $\dim(P_t\cap\Gamma_u)\le1+(1+\frac1c)\log_2|T|$. At tower heights $O(\log m)$ this is $O(\log^2m)$: the forced terms are *thin*, not "thin or twisted".

Compare [[S39443]], the price form $\sum_t\sigma_t\ge\frac12Q(m-2)$, which is twist-free but cannot give (a).

## Evidence

`attacks/round60-skeleton-uncertainty/10-referee-05.md`, §1 (S39567 verdict). The frame computation is line 02's Claim 3(a) (`02-full-support-reduction.md`), re-derived here.

## History

- 2026-11-23 created in round 60 by referee 10 (refereeing line 05).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md (fixes listed there).
