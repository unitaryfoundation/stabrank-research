---
id: S0373
aliases: [S0373]
kind: lemma
title: slice lemma: the two slices of a stabilizer state, their Pauli relation, the lifts, and the restriction of optimal decompositions
status: refereed
priority: normal
date: 2026-10-05
round: attacks/dicke-program
uses: [S0001]
related: [S0314, S0316, S0328, S0372]
proofs: [writeup/dicke-proxy/paper/main.tex, lean/Dicke/Slice/Optimal.lean]
referees: [lean/Dicke/Slice/Audit.lean]
superseded_by:
tags: [Dicke, structure, slice-and-lift, machine-checked]
lean: proved: Dicke.Slice.Basic.slice_item1, Dicke.Slice.Basic.slice_decomp, Dicke.Slice.Basic.stabRankP_slices_le, Dicke.Slice.Pauli.IsStabP.sliceP_one_eq_pauli, Dicke.Slice.Pauli.IsStabP.sliceP_zero_eq_pauli, Dicke.Slice.Controlled.isStabP_glueP_zero, Dicke.Slice.Controlled.isStabP_glueP_pauli, Dicke.Slice.Optimal.slice_item4, Dicke.Slice.Optimal.slice_item4_exchanged, Dicke.Slice.Optimal.stabRankP_glueP_eq_iff, Dicke.Slice.Optimal.stabRankP_glueP_eq_iff'
statement_sha: b8cf0ff582f8d3ba
---

## Statement

Let $t = |0\rangle \otimes a + |1\rangle \otimes b$ be an $n$-qubit vector with slices $a$, $b$, and let $s = |0\rangle \otimes u + |1\rangle \otimes v$ be an $n$-qubit stabilizer state with slices $u$, $v$. (1) Each of $u$ and $v$ is zero or a stabilizer state. (2) If $u \neq 0$ then $v = 0$ or $v = \mu X^{\alpha} Z^{z} u$ for a Pauli operator $X^{\alpha} Z^{z}$ on $n-1$ qubits and a fourth root of unity $\mu$. (3) For every stabilizer state $u$ on $n-1$ qubits, every Pauli operator $P$, and every fourth root of unity $\mu$, the vectors $|0\rangle \otimes u$ and $|0\rangle \otimes u + |1\rangle \otimes \mu P u$ are stabilizer states. (4) If $\chi(a) = r$ and $t = \sum_{j=1}^{r} c_j s_j$ with stabilizer states $s_j = |0\rangle \otimes u_j + |1\rangle \otimes v_j$, then every $u_j$ is nonzero, $\{u_1, \dots, u_r\}$ is an optimal decomposition of $a$ with $a = \sum_j c_j u_j$, each $v_j$ is $0$ or $\mu_j P_j u_j$ as in (2), and $b = \sum_j c_j v_j$; consequently $\chi(t) = r$ if and only if some optimal decomposition $a = \sum_j c_j u_j$ admits $\mu_j \in \{0, 1, i, -1, -i\}$ and Pauli operators $P_j$ with $\sum_j c_j \mu_j P_j u_j = b$. The same statements hold with the roles of the two slices exchanged.

## Description

Lemma `lem:slice` of the Dicke paper (`writeup/dicke-proxy/paper/main.tex`, Appendix "Slices and lifts"). It turns the question whether $\chi(t) = \chi(a)$ into a finite matching problem over the assignments of a phase and a Pauli class to each term of each optimal decomposition of the slice $a$, which is how the exact enumerations run: the $(7,2)$ exclusion [[S0328]] slices a hypothetical four-term decomposition of $\delta_{7,2}$ onto $\delta_{4,2}$ and lifts back, the complete optimal-decomposition lists at $(3,4)$ and $(4,4)$ [[S0325]], [[S0372]] are built by lifting through item 4, and the uniqueness claims of [[S0371]] use item 4 with the slices exchanged. Item 1 is the projection lemma; item 2 comes from a Lagrangian element with $X$-part meeting the sliced qubit; item 3 is the controlled Pauli applied to $(|0\rangle + \mu |1\rangle) \otimes u$; item 4 is counting: a zero, repeated, or zero-coefficient term would put $a$ in the span of $r - 1$ stabilizer states. The restriction inequality $\chi(a) \le \chi(t)$ at Dicke states is the Pascal bound [[S0314]].

Machine-checked in full generality (2026-10-05): `lean/Dicke/Slice/` against the library's `IsStabP 2` and `stabRankP 2`, with the sliced qubit the last wire (`sliceP 2 t 0`, `sliceP 2 t 1`; `glueP a b` is $|0\rangle \otimes a + |1\rangle \otimes b$). Item 1 is `Basic.slice_item1`, the restriction of decompositions `Basic.slice_decomp` and `Basic.stabRankP_slices_le`; item 2 is `Pauli.IsStabP.sliceP_one_eq_pauli` ($\mu^4 = 1$, Pauli `pauliVec α z`), exchanged `Pauli.IsStabP.sliceP_zero_eq_pauli`; item 3 is `Controlled.isStabP_glueP_zero` and `Controlled.isStabP_glueP_pauli`; item 4 is `Optimal.slice_item4` (all $u_j$ nonzero stabilizer states, pairwise distinct, all $c_j \neq 0$, $a = \sum_j c_j u_j$, $b = \sum_j c_j v_j$ with the form of item 2, $\chi(t) = r$) and the equivalence `Optimal.stabRankP_glueP_eq_iff`; with the slices exchanged `Optimal.slice_item4_exchanged` and `Optimal.stabRankP_glueP_eq_iff'`. Every theorem of `lean/Dicke/Slice/Audit.lean` depends only on propext, Classical.choice, and Quot.sound; no `sorry`. The referee is the kernel, not a person.

## Evidence

`writeup/dicke-proxy/paper/main.tex`, Lemma `lem:slice` and its proof (Appendix "Slices and lifts"); Lean `lean/Dicke/Slice/{Basic,Pauli,Controlled,Optimal,Audit}.lean`, built on Perlmutter against the public library at the commit named in `lean/README.md`.

## History

- 2026-10-05 card created from Lemma `lem:slice` of the paper, with the Lean formalization of all four items and the exchanged forms; status `refereed` on the strength of the kernel check (`lean/Dicke/Slice/Audit.lean`).
