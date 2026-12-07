---
id: S46381
aliases: [S46381]
kind: theorem
title: multi-alphabet frames for subcube lists (corrected S46380) - expanding each word toward its own alphabet gives two-letter blocks that glue by Weyl when every word meets each earlier alphabet in Delta >= 6 log2 N + 2 more qubits; frames of at most k 2^(D') states with Gram spectrum in [N^(-2)/2, N], uniformly in n, also after splitting into subcubes whose fixed letters the alphabets keep; the cube with its 2n half-cubes gets n+1 states where Z-split frames with two-letter leaves need 2^n
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43742-subcube-frames
uses: [S0001, S44380]
assumes: []
concludes: []
related: [S43742, S46380, S46340, S46220, S44380, S45300, S45701, S44100]
proofs: [attacks/auto-S43742-subcube-frames/README.md#05-multi-alphabet-frames]
referees: [attacks/auto-S43742-subcube-frames/referees.md#02-referee-s46381]
superseded_by:
lean:
tags: [conditioning, gram, superspace, stabilizer-geometry, NORM-BASED]
statement_sha: f75ef3665275e80d
---

## Statement

For $w\in\{0,1,{+}\}^n$ let $\psi_w$ be the product state with letters $|0\rangle,|1\rangle,|{+}\rangle$, and $Q_w\subseteq\mathbb F_2^n$ its subcube. An alphabet is a word $e\in\{0,1,{+}\}^n$. Put $H_e(w)=\{q:w_q=e_q\}$, let $\mathrm{Exp}_e(w)$ be the set of the $2^{|H_e(w)|}$ words $u$ with $u_q=w_q$ for $q\notin H_e(w)$ and $u_q\in\{0,1,{+}\}\setminus\{e_q\}$ for $q\in H_e(w)$, and $\mathrm{Exp}_e(W)=\bigcup_{w\in W}\mathrm{Exp}_e(w)$.

Let $L$ be a list of $k$ distinct words, partitioned as $W_1\sqcup\dots\sqcup W_m$, with alphabets $e_1,\dots,e_m$ and integers $D'\ge0$, $\Delta\ge1$ such that (i) $|H_{e_j}(w)|\le D'$ for all $j$ and $w\in W_j$, and (ii) $|H_{e_i}(w)\setminus H_{e_j}(w)|\ge\Delta$ for all $i<j$ and $w\in W_j$. Put $U_j=\mathrm{Exp}_{e_j}(W_j)$, $U=\bigcup_jU_j$, $N=|U|$.

1. $\mathrm{span}\{\psi_w:w\in L\}\subseteq\mathrm{span}\{\psi_u:u\in U\}$ and $N\le k2^{D'}$.
2. $|\langle\psi_u|\psi_v\rangle|\le2^{-\Delta/2}$ for $u\in U_i$, $v\in U_j$, $i\ne j$; the $U_j$ are pairwise disjoint.
3. $\lambda_{\min}(G(U))\ge N^{-2}-(N-1)2^{-\Delta/2}$. If $\Delta\ge6\log_2N+2$, the Gram spectrum of $U$ lies in $[\frac12N^{-2},N]$.
4. Let $R_1,\dots,R_r$ be pairwise disjoint subcubes whose union contains every $Q_w$, where $R_\ell$ fixes the qubits $q\in F_\ell$ to bits $r_\ell(q)$, and let $L_\ell$ be the list of distinct nonempty subcubes $Q_w\cap R_\ell$, written as words. Suppose each $L_\ell$, with its own partition, alphabets, $D'_\ell$ and $\Delta_\ell$, satisfies (i), (ii) and $\Delta_\ell\ge6\log_2N_\ell+2$, where $N_\ell=|U^{(\ell)}|$, and that every alphabet $e$ used for $L_\ell$ has $e(q)\ne r_\ell(q)$ for all $q\in F_\ell$. Then $\bigcup_\ell U^{(\ell)}$ spans a space containing $\mathrm{span}\{\psi_w:w\in L\}$, and its Gram matrix is block diagonal over $\ell$ with spectrum in $[\frac12(\max_\ell N_\ell)^{-2},\max_\ell N_\ell]$.
5. For the cube $+^n$ and its $2n$ half-cubes $\{x_q=b\}$ ($k=2n+1$), $m=1$, $e_1=1^n$, $D'=1$ give $U$ = the cube and the $n$ half-cubes $\{x_q=0\}$, so $N=n+1$ and $\lambda_{\min}(G(U))\ge(n+1)^{-2}$.

## Description

**Proof** (`attacks/auto-S43742-subcube-frames/README.md#05-multi-alphabet-frames`).
- Each letter is a combination of the two others on one qubit, so expanding at the qubits of $H_{e_j}(w)$ gives item 1.
- Words of $U_i$ avoid $e_i$ on every qubit, while $v\in\mathrm{Exp}_{e_j}(w)$ keeps $v_q=w_q=e_i(q)$ on $H_{e_i}(w)\setminus H_{e_j}(w)$. So $u,v$ differ there, and each such qubit gives a factor $0$ or $2^{-1/2}$ (item 2).
- Each $U_j$ is two-letter on every qubit (overlap $0$ or $2^{-1/2}\le\frac34$), so [[S44380]] gives floor $|U_j|^{-2}$. The off-diagonal blocks have norm at most $(N-1)2^{-\Delta/2}$, and Weyl's inequality gives item 3.
- Item 4: $\mathbf 1_{Q_w}=\sum_\ell\mathbf 1_{Q_w\cap R_\ell}$. The words of $L_\ell$ carry $r_\ell(q)$ on $F_\ell$, which no alphabet of $L_\ell$ eliminates, so the expansions stay in $R_\ell$, and states supported in disjoint $R_\ell$ are orthogonal. Item 5 is item 3 with $m=1$, where there are no off-diagonal blocks.

NORM-BASED.

**What it says.** Rewriting toward an alphabet frames subcube lists as well as splitting does, and blocks rewritten toward well-separated alphabets glue. On the half-cube family, Z-split frames with two-letter leaves need $2^n$ states, and rewriting gives $n+1$.

**What it does not say.** It gives no polynomial frame for every subcube list (S43742 on this class). Condition (ii) needs a gap in $|H_{e_1}(w)|$ between $D'$ and $D'+\Delta$, and $\Delta$ must grow with $\log_2N$, which can exceed $6D'$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent E (claim S43742, run 87), correcting item 4 of [[S46380]] after its referee; awaiting a referee.
- 2026-12-07 fresh-context referee `02-referee-S46381`: Correct. It re-derived all five items, the use of [[S44380]] and the floor arithmetic, and found no counterexample at $n\le2$. Optional notes applied in the proof file: item 5's floor comes from [[S44380]] directly, and a one-line proof of the $2^n$ count for Z-split frames on the half-cube family. Status refereed.
