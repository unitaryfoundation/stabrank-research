---
id: S47910
aliases: [S47910]
kind: theorem
title: "Rank-preserving error reduction by random multipliers in an algebraic-geometry code - chi at error a_delta 255^(-t/2) on CCZ^r is at most chi_delta(T^(108P))"
status: refereed
priority: normal
date: 2026-12-13
round: attacks/auto-S41800-projector-chain
uses: [S0001, S0040, S47907]
assumes: []
concludes: []
related: [S47826, S47909, S47911, S41581]
proofs: [attacks/auto-S41800-projector-chain/projector-paper.tex]
referees: [attacks/auto-S41800-projector-chain/referees.md#05-referee-s47910, attacks/auto-S41800-projector-chain/referees.md#06-referee-s47910]
superseded_by:
tags: [approximate-rank, error-reduction, T-state, CCZ, algebraic-geometry-code, stabilizer-map]
statement_sha: 3f00e72db1dc6685
---

## Statement

Let $K=\mathbb F_{256}$ and let $u\ge1$ be an integer for which there is an algebraic function field of one variable over $K$, with full constant field $K$, of genus at most $16u$ and with at least $240u+1$ places of degree one. Let $r,t\ge1$ be integers and put $s=\lceil r/4\rceil$, $d=32u+s+t-1$ and $P=3d+1$. If $s+P\le240u$, then for every $0\le\delta<1$, with $a_\delta=\delta/\sqrt{1-\delta^2}$ and $c_r=(CCZ|{+}{+}{+}\rangle)^{\otimes r}$,
$$\chi_{a_\delta\,255^{-t/2}}(c_r)\ \le\ \chi_\delta\bigl(T^{\otimes108P}\bigr).$$

## Description

An approximation of many $T$ states at a fixed error $\delta<1$ is turned, without increasing the number of stabilizer terms, into an approximation of fewer CCZ states at error exponentially small in $t$. It is a variant of the error reduction of Yuchen Liu's December 2026 preprint ([[S47826]]): the same idea of multiplying evaluations in three blocks of an algebraic-geometry code, with the destructive tests of a separate sample replaced by random field multipliers at each evaluation point. The proof needs no tensor comparison theorem and no spectral input. The existence of the function field is a hypothesis of the Statement; [[S47909]] supplies it at $u=16^{i-1}$.

Proof outline (manuscript, Section 4). By [[S47907]] start from $27P$ CCZ states. Normalise the projection of the target on the approximating span: squared overlap at least $1-\delta^2$. Twirling each triple by $CX^bC$ makes the state a distribution on $Z$-fault words with zero-word weight $p_0\ge1-\delta^2$. On $E=\mathcal L(dQ)$ with reserved places $S$ ($s$ of them) and transmitted places $B$ ($P$ of them): evaluation at $S$ and any $t$ places of $B$ is onto because $d-s-t=32u-1\ge2g-1$, and there are weights $\sigma_j$ with $\sum_{j\in B}\sigma_jf(j)g(j)h(j)=\sum_{j\in S}f(j)g(j)h(j)$ on $E^3$ because $P>3d$. Four elements $e_1,\dots,e_4$ of $K$ with $\lambda(e_ie_je_k)=[i=j=k]$, $\lambda$ the constant coefficient, pack four logical bits per reserved place, and $\lambda(xyz)$ is a sum of $27$ products of binary linear forms, so one transmitted place costs $27$ CCZ states. The circuit adds to each logical function a uniform element of the kernel $U$ of evaluation at $S$, applies the phase $\lambda((a_jf(j))(b_jg(j))(\gamma_jh(j)))$ with independent uniform $a_j,b_j\in K^\times$ and $\gamma_j=\sigma_j/(a_jb_j)$, and projects the three $U$ registers back on their uniform superpositions. Without faults the output is $c_r$. A fault word adds, on some register, a phase $\operatorname{Tr}(\beta_ja_jf(j))$ with $\beta_j$ fixed by the word; the projection kills the output unless $\sum_j\beta_ja_jw(j)=0$ for all $w\in U$, which is impossible if at most $t$ of the $\beta_j$ are nonzero and has probability at most $255^{-t}$ otherwise. Averaging, the mass along $c_r$ is at least $p_0$ and the orthogonal mass at most $(1-p_0)255^{-t}$, so one pure branch has ratio at most $a_\delta^2255^{-t}$; every branch is a composition of stabilizer operations.

## Evidence

`attacks/auto-S41800-projector-chain/projector-paper.tex`, Theorem "transfer", the paragraphs "Evaluation", "Four binary coordinates per reserved point", "Cost per transmitted point", and the subsection "Random multipliers and branch selection". The two facts about $\mathbb F_{256}=\mathbb F_2[X]/(X^8+X^4+X^3+X+1)$, namely $\lambda(e_ie_je_k)=[i=j=k]$ for $(e_1,\dots,e_4)=(1,12,120,122)$ and the $27$-term decomposition of $\lambda(xyz)$ through the tower $\mathbb F_2<\mathbb F_4<\mathbb F_{16}<\mathbb F_{256}$, are checked exactly in `attacks/auto-S41800-projector-chain/verify_projector.py` (log: `attacks/auto-S41800-projector-chain/verify_projector.log`).

## History

- 2026-12-13 carded from the projector version.
- 2026-12-13 refereed twice by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#05-referee-s47910`, `attacks/auto-S41800-projector-chain/referees.md#06-referee-s47910`). Each verified the two facts about $\mathbb F_{256}$ with a script of their own. The second built exact Reed-Solomon models over $\mathbb F_8$ and $\mathbb F_{16}$ and an $\mathbb F_8$ model of the whole circuit: no fault pattern on at most $t$ points is accepted, larger ones are accepted with probability at most $(q-1)^{-t}$, attained at $t+1$ points. Remarks for the manuscript, not gaps: the averaging step should display the two expectation identities (linearity for fixed multipliers, vanishing cross terms under the twirl, then one fixed branch with positive parallel mass); an accepted faulty word may reproduce $c_r$, which only adds parallel mass; the theorem in the manuscript omits "full constant field" and "places of degree one", which the Statement here has.
