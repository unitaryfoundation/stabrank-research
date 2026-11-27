---
id: S4312
aliases: [S4312]
kind: theorem
title: Subflat-puncture character-collision theorem for characters with distinct linear parts, with the mode identity corrected
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round37-referee
uses: [S2100, S4192]
assumes: []
concludes: []
related: [S2220, S2108, S1908, S2481, S4313]
proofs: [attacks/round37-referee/Y15-note.md, attacks/round30-structure/28-referee25-general-mu-cells.md]
referees: [attacks/round37-referee/referee-R36.md]
superseded_by:
tags: [cell-closure, thin-cells, character-gram-matrix, subflat-puncture, walsh-hadamard, successor, round37]
lean:
statement_sha: 6f93f1c34723caf8
---

## Statement

Let $B$, $T$, $A_T$, $\Omega_T$, $N_T$, $\epsilon_T$, $\epsilon_T(V)$ be as in [[S2100]], with $T$ realised and $r=|T|\ge1$. Let $F\subseteq A_T$ be an affine subflat, $|F|=2^k$, and suppose there are $\rho:F\to\mu_4$ and constants $\gamma_l\in\mu_4$ such that the functions $\chi_l=\gamma_l\rho\,\tau_l|_F$ ($l\in T$) are $\{\pm1\}$-valued affine characters of $F$ with pairwise distinct linear parts. Suppose $S:=F\setminus\Omega_T\subsetneq F$ is an affine subflat of codimension $c\ge1$ in $F$, with $s=|S|=2^{k-c}$, $x_0\in S$, $U_S=\mathrm{dir}(S)$. For $X\subseteq F$ put $M_X=(\chi_l(x))_{x\in X,\,l\in T}$, and put $G_S=M_SM_S^\top$. For $l\in T$ put $\sigma_l=\chi_l(x_0)$ and $\psi_l(u)=\chi_l(x_0)\chi_l(x_0+u)$ ($u\in U_S$). For $\psi\in\widehat{U_S}$ put $m_S(\psi)=\#\{l\in T:\psi_l=\psi\}$ and $(v_\psi)_{x_0+u}=\psi(u)$.

1. $G_Sv_\psi=2^{k-c}m_S(\psi)v_\psi$ and $(2^kI_s-G_S)v_\psi=2^{k-c}(2^c-m_S(\psi))v_\psi$ for every $\psi\in\widehat{U_S}$.
2. If $m_S(\psi)<2^c$ for all $\psi\in\widehat{U_S}$, then $2^kI_s-G_S$ is invertible, $M_{F\setminus S}$ has full column rank $r$, and for every $a\in\mathbb Q(i)^T$, with $\widehat y_0=M_{F\setminus S}^\top M_{F\setminus S}a$, every $l\in T$ satisfies
$$2^k\big(2^c-m_S(\psi_l)\big)a_l=\big(2^c-m_S(\psi_l)\big)(\widehat y_0)_l+\sigma_l\sum_{l'\in T:\ \psi_{l'}=\psi_l}\sigma_{l'}(\widehat y_0)_{l'}.$$
Consequently $\epsilon_T(V)\le\epsilon_T\le2k+2\max_{l\in T}v_2\big(2^c-m_S(\psi_l)\big)$.
3. If $m_S(\psi_l)$ is odd for every $l\in T$, in particular if $m_S(\psi)\le1$ for all $\psi$, then $\epsilon_T(V)\le\epsilon_T\le2k$.

## Description

Successor of [[S2220]], which fails as sealed in two ways; see `attacks/round37-referee/Y15-note.md`, N1.

What was wrong.

- The display of clause 2 carried $\tau_l(x_0)(v_{\psi_l}^\top M_S^\top\widehat y_0)$, which equals $2^{k-c}\sigma_l\sum_{\psi_{l'}=\psi_l}\sigma_{l'}(\widehat y_0)_{l'}$: too large by $2^{k-c}$. Its own proof ends with the right display. At $n=2$, $s_1=\mathbf 1$, $s_2=\mathbf 1_{\{x_2=0\}}$, $T=\{1\}$, $F=\mathbb F_2^2$, $S=\{x_2=0\}$, $a_1=1$ the sealed display reads $4=6$.
- "Pairwise distinct on $F$" dropped the orthogonality the Gram step needs: $\tau,-\tau$ are distinct. At $n=3$, $s_1=\mathbf 1$, $s_2=-(-1)^{x_3}$, $s_3=\delta_0$, $T=\{1,2\}$, $F=\{x_3=0\}$, $S=\{0\}$, $k=c=2$, $m_S=2<4$, the columns of $M_{F\setminus S}$ are proportional, so "full column rank" and the identity fail.

What changed. Distinctness is now of linear parts, the meaning the route's Gram step uses. The identity is the one the proof reaches. The undefined "$B_S$", "single affine-phase ray" and $H_1$ are gone: $S$ is any subflat $F\setminus\Omega_T$, so the restriction repair of round 35 is built in. The constants $\gamma_l$ and $\rho$ cover phase ratios that are $\mu_4$ constants times characters, which is what [[S2481]](3) has on $W$. Every clause [[S2481]] invokes stands: on a pairwise separating $W$ the hypotheses hold with $\rho=\overline{\tau_{j_0}}|_W$.

Proof. Let $\widehat y=M_Fa$. By orthogonality, as in the first display of [[S4192]](2), $2^ka_l=(\widehat y_0)_l+\sum_{x\in S}\chi_l(x)\widehat y(x)$. On $S$, $\widehat y(x_0+u)=\sum_\psi\psi(u)w_\psi$ with $w_\psi=\sum_{\psi_{l'}=\psi}\sigma_{l'}a_{l'}$, so $2^ka_l=(\widehat y_0)_l+2^{k-c}\sigma_lw_{\psi_l}$. Multiply by $\sigma_l$ and sum over $\psi_l=\psi$: $2^{k-c}(2^c-m_S(\psi))w_\psi=\sum_{\psi_l=\psi}\sigma_l(\widehat y_0)_l$. Substitute. Full rank: $\widehat y_0=0$ forces $a=0$. Bound: if $N_Tb\in R^{\Omega_T}$ then $a_l=\overline{\gamma_l}b_l$ has $M_{F\setminus S}a$ integral, so $\widehat y_0\in R^T$, and the identity bounds $v_\varpi(a_l)$. Clause 1 is character orthogonality on $U_S$.

## Evidence

- `attacks/round37-referee/Y15-note.md`, N1: both counterexamples and the proof.
- `attacks/round30-structure/28-referee25-general-mu-cells.md`, section 2.1, and the `## Proof` of S2220.
- `attacks/round37-referee/referee-R10.md`, flag on S2220.

## History

- 2026-10-31 created in round 37 by agent Y15 as the successor of S2220.
- 2026-10-31 Created as successor of S2220: distinct linear parts, identity corrected by $2^{k-c}$, $S=F\setminus\Omega_T$; attacks/round37-referee/Y15-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R36.md`): Correct. Mode equation, identity and bound re-derived, identity tested at $k=2$. Distinct linear parts give $m_S\le2^c$, so odd $m_S$ implies clause 2's hypothesis. The $\rho,\gamma_l$ form is proved on the card only; proof check
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
