---
id: S3751
aliases: [S3751]
kind: lemma
title: Hull (k'-1)-subset swap-class uniqueness and variable-support degree-drop bound
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2820, S2821]
assumes: []
concludes: []
related: [S3482, S3140, S3141, S3142, S3752]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
referees: [attacks/round36-referee/referee-N30.md]
superseded_by:
tags: [dicke-state, layer-hull-compression, swap-class, steiner-bound, successor]
lean:
statement_sha: 676c5c0c125830ed
---

## Statement

Let $A\subseteq\mathbb F_2^n$ be an affine flat with $A\cap\Lambda_k\ne\emptyset$ ($k\ge2$), and in the notation of `S2820`, `S2821` let $A^{(k)}=\mathrm{aff}(A\cap\Lambda_k)$, $r_1=|F_1(A^{(k)})|<k$, $k':=k-r_1$, $V:=V_{\mathrm{var}}(A^{(k)})$, $\widetilde A:=A^{(k)}|_V$ and $s:=s_{\max}^{(k)}(A)$. For $S\in\binom V{k'-1}$ put
$$\mathrm{Ext}(S):=\{i\in V\setminus S:\mathbf 1_{S\sqcup\{i\}}\in\widetilde A\}.$$
If $\mathrm{Ext}(S)\ne\emptyset$, there is a unique hull swap class $C$ of $A^{(k)}$ with $\mathrm{Ext}(S)=C\setminus S$; in particular $|\mathrm{Ext}(S)|\le s$. Consequently
$$k'\,|A\cap\Lambda_k|=\sum_{S\in\binom V{k'-1}}|\mathrm{Ext}(S)|\le s\binom{|V|}{k'-1}.$$

## Description

Clauses 1 and 2 of S3140 and the first sentence of S3482(1), restated on a card of their own because S3140 is refuted by R17 on its unrelated clause 3, and S3142, S3141 use S3140 for these clauses only.

What was wrong. S3482(1) added a "Moreover" clause (two subsets with a common completion share everything), which the review refutes with an explicit 2-flat. It is dropped, and so is the claim that $k-1$ subsets of $[n]$ are the right index set: the law lives on $V$ with reduced weight $k'$. S3140(3) is not carried over. Its second bullet is false in two ways: "even" (R17), and the singleton split itself at $s_0=2$ (`attacks/round35-repair/succ-10-12-note.md`, E4). No card uses it.

Proof. Fix $i_0\in\mathrm{Ext}(S)$, $C$ its class. For $i\in\mathrm{Ext}(S)$, $e_i+e_{i_0}$ is a difference of two points of $\widetilde A$, so $i\in C$. Conversely for $j\in C\setminus S$, $e_j+e_{i_0}\in\mathrm{Even}(C)\subseteq\mathrm{dir}(\widetilde A)$, so $\mathbf 1_{S\sqcup\{j\}}\in\widetilde A$. The display is the double count of pairs $(S,z)$, $z\in\widetilde A\cap\Lambda_{k'}$, $S\subset\mathrm{supp}(z)$, with $A\cap\Lambda_k\cong\widetilde A\cap\Lambda_{k'}$ from S2820(3).

With $|V|\le\min(n-r_1,k'(d+1))$ from S2820(3) and $\frac1{k'}\binom{n-r_1}{k'-1}\le\frac1k\binom n{k-1}$ this gives the chain of S3140(2). The route's product for that last step drops a factor; the correct ratio is $\prod_{t<r_1}\frac{k-t}{n-t}\le1$ (R17).

Use. Re-point target for S3141, S3142, S3144, S3145, S3146, S3542 in place of S3140, wherever they invoke clauses 1 or 2 only. This is the ingredient of S3752.

## Evidence

- Proof: `attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md`, Lemma 1.1(1)-(2).
- Checked by `attacks/round35-repair/referee-R17.md`, notes on S3140: "(1), (2) proved".

## History

- 2026-10-30 created in round 35 by agent succ-10-12 as successor of S3482 (clause 1) and carrier of the true clauses of S3140.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N30.md`): Correct. Swap-class argument and double count recheck, including uniqueness of $C$, the case $k'=1$, and $A\cap\Lambda_k\cong\widetilde A\cap\Lambda_{k'}$ from S2820(3). |
