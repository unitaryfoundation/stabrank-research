---
id: S44220
aliases: [S44220]
kind: theorem
title: closed stabilizer lists are closed under sublists and tensor products; IN-SPAN holds with A=1 if at all, and needs exponent C at least 1
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43822-closed-tensor-lists
uses: [S0001, S43820, S43821]
related: [S43822, S43823, S43742, S43460]
proofs: [attacks/auto-S43822-closed-tensor-lists/README.md#01-tensor-closure]
referees: [attacks/auto-S43822-closed-tensor-lists/referees.md#03-referee-s44220]
superseded_by:
tags: [conditioning, superspace, rank-extent, barrier]
lean:
statement_sha: 62e98021a87952a7
---

## Statement

Call a list of unit stabilizer states *closed* as in [[S43820]]: every stabilizer state lying in its span is a scalar multiple of a list element. Let $L_1=(a_1,\dots,a_p)$ on $n_1$ qubits and $L_2=(b_1,\dots,b_q)$ on $n_2$ qubits be linearly independent closed lists, with Gram matrices $G_1,G_2$.

1. Every sublist of $L_1$ is linearly independent and closed.
2. $L_1\otimes L_2=(a_i\otimes b_j)_{i,j}$ is linearly independent and closed, with Gram matrix $G_1\otimes G_2$, so $\lambda_{\min}(G_{L_1\otimes L_2})=\lambda_{\min}(G_1)\lambda_{\min}(G_2)$.
3. If $A\ge1$ and $C\ge0$ are such that every linearly independent closed list of $k$ states has Gram $\lambda_{\min}\ge A^{-1}k^{-C}$, then every such list has $\lambda_{\min}\ge k^{-C}$.
4. Let $a=|0^3\rangle$, $b=|{+}^3\rangle$, $\mu=2^{-3/2}$. For $W\subseteq\{0,1\}^m$ the word list $w_u=\bigotimes_{i=1}^m(a$ if $u_i=0$, else $b)$, $u\in W$, is linearly independent and closed, with Gram matrix $\mu^{d(u,v)}$ ($d$ the Hamming distance). For $W=\{0,e_1,\dots,e_d\}$ its least Gram eigenvalue is at most $\frac{7}{8+d}$.
5. Consequently, if [[S43822]] has a positive answer with constants $(A,C)$, then $C\ge1$, and the bound holds with $A=1$ on closed lists.

## Description

**Proof** (`attacks/auto-S43822-closed-tensor-lists/README.md#01-tensor-closure`).
- (1) is linear algebra.
- (2): a stabilizer state $\psi$ in $V_1\otimes V_2$ has reduced range in $V_1$, and that range is the code space of the stabilizer subgroup supported on the first factor.
  - If $\psi$ is entangled across the cut, this code space has dimension at least $2$. It then holds six distinct stabilizer rays (the logical Pauli eigenstates of one logical qubit), which closedness turns into six list elements in a plane; that contradicts independence.
  - So $\psi$ is a product of stabilizer states lying in $V_1$ and $V_2$.
- (3): apply the hypothesis to $L^{\otimes m}$ and let $m\to\infty$.
- (4):
  - the pair $(a,b)$ is closed by [[S43821]] ($j=3$);
  - word lists are sublists of its tensor powers;
  - the star bound is the Rayleigh quotient of $c=(1,-\frac1{\mu d},\dots,-\frac1{\mu d})$, equal to $\frac{1-\mu^2}{1+\mu^2d}$.
- (5): on an independent closed list the only in-span stabilizer basis is the list itself up to phases. Then (3) applies, and (4) gives $\frac7{8+d}\ge(d+1)^{-C}$ for all $d$.

**Reading of the Statement** (referee fixes):
- in (4), $d\ge1$;
- in (3), the hypothesis is over lists on any number of qubits;
- in (5), "on closed lists" means linearly independent closed lists.

The proof file numbers the same facts differently: its (4) is the closed pair and the floor $0.629$, and its (5) is the word lists and the stars.

**What it says.**
- On closed lists, IN-SPAN is a statement with no constant.
- Any one closed list with $\log(1/\lambda_{\min})/\log k>C$ refutes it at exponent $C$.
- The stars show that conditioning of order $1/k$ is unavoidable even among lists of product words over one closed pair.
- So [[S43823]] can give $\mathcal S_{\rm opt}(k)\le Ak^{C+1}$ only with $C+1\ge2$.

**Numerics** (`attacks/auto-S43822-closed-tensor-lists/README.md`, runs 39 and 40):
- Hamming balls of words give exponents up to about $0.73$, approaching $1$ only as $m\to\infty$ at fixed radius.
- Annealing over $32$ words in $40$ bits gives $0.54$.
- No word list was found with exponent above $1$.

## Evidence

`attacks/auto-S43822-closed-tensor-lists/README.md#01-tensor-closure`.

## History

- 2026-12-03 proved by agent B (claim S43822, PR 133); awaiting a referee.
- 2026-12-03 fresh-context referee `03-referee-S44220.md`: Correct with minor fixes. It checked all five parts: Steps 2 to 4 of (2), the tensor-power trick, the star quotient $\frac7{8+d}$ (also against the exact eigenvalue at $d=1$ and $d=8$), and the limit $C\ge1$.
  - Its three fixes are readings of the Statement, whose wording stays as sealed:
    - in (4), $d\ge1$, with the star in $\{0,1\}^m$ for any $m\ge d$;
    - in (3), the lists range over every number of qubits;
    - in (5), "on closed lists" means linearly independent closed lists, as in (3).
  - Status set to refereed. Searched before stating: the cards around [[S43820]], [[S43821]], [[S43822]] and [[S43742]], and the `conditioning` and `superspace` tags. The notes of round `auto-S43460-split-structure` mention the tensor grid of closed pairs ($\lambda_{\min}=(1-2^{-3/2})^{\log_2k}$) without a closedness proof; no card states (1)-(5).
