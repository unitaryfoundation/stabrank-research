---
id: S4313
aliases: [S4313]
kind: theorem
title: Multi-subflat block-Walsh puncture theorem with orthogonality where needed, and transverse odd-coset zero-loss law
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round37-referee
uses: [S0100, S2100, S4192]
assumes: []
concludes: []
related: [S2482, S1908, S2108, S2480, S2481, S2483, S4312]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md, attacks/round37-referee/referee-R10.md, attacks/round37-referee/Y15-note.md]
referees: [attacks/round37-referee/referee-R36.md]
superseded_by:
tags: [cells, punctured-flat, character-gram-matrix, walsh-hadamard, S2108, successor, round37]
lean:
statement_sha: 907bdd7cc2a966c5
---

## Statement

Let $T$ be realised in a family as in [[S2100]], and let $F\subseteq A_T$, $|F|=2^k$, be an affine subflat on which the $\tau_j|_F$ ($j\in T$) are affine $\{\pm1\}$-characters. Let $S:=F\setminus\Omega_T\subsetneq F$. Condition (O) is: $\sum_{x\in F}\tau_{j_1}(x)\tau_{j_2}(x)=2^k\delta_{j_1,j_2}$, that is, the linear parts are pairwise distinct. For $X\subseteq F$ put $M_X=(\tau_j(x))_{x\in X,\,j\in T}$ and $G_S=M_SM_S^\top$. For $c'\in\mathbb Q(i)^T$ with $M_{F\setminus S}c'\in R^{F\setminus S}$ put $\widehat y_0=M_{F\setminus S}^\top M_{F\setminus S}c'\in R^T$.

1. **(Block-Walsh.)** Let $S=\bigsqcup_{p=1}^q(x_p+U_0)$ with $U_0\le\mathrm{dir}(F)$ of codimension $c\ge1$ and $1\le q<2^c$. For $\psi\in\widehat{U_0}$ put $T_\psi=\{j:\tau_j(x_1)\tau_j(x_1+u)=\psi(u)\ \forall u\in U_0\}$, $m(\psi)=|T_\psi|$, $A_\psi=(\tau_j(x_p))_{p\le q,\,j\in T_\psi}$, $G_\psi=A_\psi A_\psi^\top$, $C_\psi=2^cI_{m(\psi)}-A_\psi^\top A_\psi$, and let $V_\psi$ have columns $v_{p,\psi}$, supported on $x_p+U_0$ with $(v_{p,\psi})_{x_p+u}=\psi(u)$. Then $V_\psi^\top V_{\psi'}=2^{k-c}\delta_{\psi,\psi'}I_q$ and $G_SV_\psi=V_\psi(2^{k-c}G_\psi)$. If (O) holds and $\det(2^cI_q-G_\psi)\ne0$ whenever $T_\psi\ne\emptyset$, then for every such $\psi$
$$2^{k-c}C_\psi c'_{T_\psi}=(\widehat y_0)_{T_\psi},\qquad2^kc'_{T_\psi}=(\widehat y_0)_{T_\psi}+A_\psi^\top(2^cI_q-G_\psi)^{-1}A_\psi(\widehat y_0)_{T_\psi},$$
and, with maxima over $T_\psi\ne\emptyset$,
$$\epsilon_T(V)\le\epsilon_T\le2(k-c)+\max_\psi v_\varpi\big(d_{m(\psi)}(C_\psi)\big),\qquad\epsilon_T\le2k+\max_\psi v_\varpi\big(d_q(2^cI_q-G_\psi)\big).$$
2. **(Separating $U_0$.)** In the setting of 1, if $m(\psi)\le1$ for all $\psi$, then (O) holds, $2^{k-c}(2^c-q)c'_j=(\widehat y_0)_j\in R$ for all $j\in T$, and $\epsilon_T(V)\le\epsilon_T\le2(k-c)+2v_2(2^c-q)\le2k+2v_2(2^c-q)$. If $q$ is odd, then $\epsilon_T(V)\le\epsilon_T\le2(k-c)<2k$.
3. **($q=2$.)** In the setting of 1 with $q=2$, $2^cI_2-G_\psi$ has eigenvalues $2(2^{c-1}-m_\pm(\psi))$, where $m_\pm(\psi)=\#\{j\in T_\psi:\tau_j(x_1)\tau_j(x_2)=\pm1\}$. If (O) holds then $m_\pm(\psi)\le2^{c-1}$, and if moreover $m_\pm(\psi)<2^{c-1}$ for all $\psi$, then $\epsilon_T(V)\le\epsilon_T\le2k+2\max v_2(2^{c-1}-m_\sigma(\psi))$, the maximum over $(\psi,\sigma)$ with $m_\sigma(\psi)\ge1$.
4. **(Transverse.)** If $S=\bigcup_{i=1}^mS_i$ with affine subflats $S_i\subset F$ of codimensions $c_i\ge1$, $\bigcap_iS_i\ne\emptyset$, $\mathrm{codim}_F\bigcap_iS_i=\sum_ic_i=:c\le k$, and $U_0:=\bigcap_i\mathrm{dir}(S_i)$ has $m(\psi)\le1$ for all $\psi$, then $S$ is a union of $q=2^c-\prod_i(2^{c_i}-1)$ cosets of $U_0$, $2^c-q$ is odd, and $\epsilon_T(V)\le\epsilon_T\le2(k-\sum_ic_i)\le2k$.

## Description

Successor of [[S2482]], refuted by referee R10 (`attacks/round37-referee/referee-R10.md`).

What was wrong. S2482 dropped the route's orthogonality parenthetical, and "pairwise distinct characters" admits $\tau,-\tau$. At $n=3$, $s_1=\mathbf 1$, $s_2=i^{x_2+3x_3}(-1)^{x_1}$, $s_3=-i^{3x_2+x_3}(-1)^{x_1}$, plus five point states, $F=\{100,000\}$, $k=q=c=1$, $T=\{1,2,3\}$: the identity fails and the sealed bound $2$ is below the true $\epsilon_T=3$. Separately, the end bound with $d_{\min(q,m(\psi))}$ has no proof at $1<m(\psi)<q$: a rank bound says nothing about denominators.

What changed. (O) is a hypothesis exactly where the proof uses it. The block-diagonalization, the eigenvalues in 3, and clauses 2 and 4 need no added hypothesis, as separation forces distinct linear parts. The end bound is replaced by two proved forms: the $C_\psi$ form holds at every $m(\psi)$, and the $d_q$ form is the sealed bound whenever $m(\psi)\ge q$ on all nonempty $T_\psi$; maxima run over nonempty $T_\psi$. The bound in 3 improves the sealed one by $2$, and $m_\pm\le2^{c-1}$ is now proved. General position includes $\bigcap_iS_i\ne\emptyset$, which "codim" presupposes. S0423 and S2220 are not invoked and leave `uses`. No card has S2482 in `uses`.

Proof. See `attacks/round37-referee/Y15-note.md`, N2. The route gives the block-diagonalization and clauses 2, 4; the $C_\psi$ form is referee R10 note 5 and the bound in 3 is note 7.

## Evidence

- `attacks/round31-argon/10-punctured-cell-l2-kraft.md`, Theorem 2.1.
- `attacks/round37-referee/referee-R10.md`, notes 1 to 8 on S2482.
- `attacks/round37-referee/Y15-note.md`, N2.

## History

- 2026-10-31 created in round 37 by agent Y15 as the successor of S2482.
- 2026-10-31 Created as successor of S2482: orthogonality where needed, $C_\psi$ and $d_q$ end bounds, clauses 2 and 4 kept; attacks/round37-referee/Y15-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R36.md`): Correct. Block identities need no (O). (E1), (E2), Sylvester and both bounds re-derived. Clause 3's inverse $2^{-c}(I+J/(2^{c-1}-m_\sigma))$ and clause 4's bijection $F/U_0\to\prod_iF/\mathrm{dir}(S_i)$ rechecked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
