---
id: S43820
aliases: [S43820]
kind: proposition
title: closed stabilizer lists - case (b) of SPLIT is a balanced partition of the list, and a spread near-null Gram vector forces loss 2 lambda_2 ||z_I||^2 ||z_I^c||^2 / lambda_1 on every partition
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S43460-split-structure
uses: [S0001]
related: [S43460, S43461, S43821, S43822, S40887, S2300]
proofs: [attacks/auto-S43460-split-structure/README.md#01-closure-and-partitions]
referees: [attacks/auto-S43460-split-structure/referees.md#05-referee-s43820]
superseded_by:
tags: [conditioning, superspace, rank-extent, barrier]
lean:
statement_sha: 8b1e0995d985d817
---

## Statement

Let $\phi_1,\dots,\phi_k$ ($k\ge2$) be unit stabilizer states on $n$ qubits, with span $V$ and Gram matrix $G$. For $I\subseteq[k]$ let $V_I=\mathrm{span}\{\phi_i:i\in I\}$ and $I^c=[k]\setminus I$. Call the list *closed* if every stabilizer state lying in $V$ is a scalar multiple of some $\phi_i$. Let $c(A,B)$ be the Friedrichs cosine of [[S43460]].

1. If $V\subseteq A+B$ for subspaces $A,B$ each spanned by at most $\lceil k/2\rceil$ vectors, then $\dim(A\cap B)+\dim(A+B)-\dim V\le2\lceil k/2\rceil-\dim V$.
2. If $k$ is even and the list is linearly independent and closed, then the pairs $(A,B)$ allowed in case (b) of [[S43460]] (each spanned by at most $k/2$ stabilizer states, with $V\subseteq A+B$) are exactly the pairs $(V_I,V_{I^c})$ with $|I|=k/2$.
3. Let $\lambda_1\le\lambda_2$ be the two least eigenvalues of $G$ and $z$ a unit eigenvector for $\lambda_1$. For every $I$ with $\emptyset\ne I\ne[k]$, $V_I\cap V_{I^c}=0$ and $\|z_I\|\,\|z_{I^c}\|>0$,
$$1-c(V_I,V_{I^c})\ \le\ \frac{\lambda_1}{2\lambda_2\,\|z_I\|^2\,\|z_{I^c}\|^2}.$$

## Description

**Proof** (`attacks/auto-S43460-split-structure/README.md#01-closure-and-partitions`).
- (1): $\dim A+\dim B=\dim(A+B)+\dim(A\cap B)$.
- (2): by (1), $A\cap B=0$ and $A+B=V$. So $A$ and $B$ are $k/2$-dimensional subspaces of $V$, each spanned by $k/2$ independent stabilizer states lying in $V$. Closedness makes these states list elements, and they are $k$ distinct ones.
- (3): for $A\cap B=0$, $1-c=\min\|a+b\|^2/(\|a\|^2+\|b\|^2)$. Take $a=\sum_{I}z_i\phi_i$ and $b=\sum_{I^c}z_i\phi_i$, and bound $\|a\|^2\ge\lambda_2\|z_I\|^2\|z_{I^c}\|^2$ through the spectral decomposition of $G$.

**What it says.**
- The Description of [[S43460]] notes that partition splits fail on lists with a crossing near-dependency, so that $A$ and $B$ "must be chosen freely". For independent closed lists of even length there is no freedom: (b) is a partition.
- If every half $I$ carries $z$-mass in $[\theta,1-\theta]$, every partition has loss $1/(1-c)\ge2\lambda_2\theta(1-\theta)/\lambda_1$.
- On such a list with $\lambda_1\le2^{-k^{1/2}}$ and $\lambda_2\theta(1-\theta)\ge k^{-O(1)}$, for all large $k$, [[S43460]] reduces to its case (a), $\tau_{\rm stab}(V)\le2^{Ck^\gamma}$, which must then use a superspace $W\supsetneq V$.
- No such list is known. On closed lists the conditioning question is [[S43822]], and the pairs that can occur in a closed list are classified by [[S43821]].

## Evidence

Proof file above. The heuristic search of `attacks/auto-S43460-split-structure/README.md#03-closed-search` agrees with (3) on closed lists at $n\le4$, $k\le8$: the best partition loss is within a factor 2.2 of $1/\lambda_1$.

## History

- 2026-12-02 proved by agent C (claim S43460, PR 123); awaiting a referee.
- 2026-12-02 fresh-context referee `05-referee-S43820.md`: Correct.
  - Checked: (1); (2), with the example $|0\rangle,|+\rangle$ showing that closedness is needed; and (3), including Lemma 2 and the eigenvalue step, numerically on $|0\rangle,|+\rangle$.
  - Degenerate case noted: under the hypotheses of (3), $\lambda_2=0$ forces $\lambda_1=0$, which happens only for dependent lists (for example $|0\rangle,|0\rangle,|1\rangle,|1\rangle$). The right side is then $0/0$ and is read as $+\infty$, so (3) is vacuous there. Every use of (3) is on independent lists, where $\lambda_2\ge\lambda_1>0$.
  - The other remarks are optional wording points, applied in the Description and the proof file.
  - Status set to refereed.
- 2026-12-02 S43460 moved from `uses` to `related`. The card takes only the definitions of case (b) and of $c(A,B)$ from that open question, and none of its content.
