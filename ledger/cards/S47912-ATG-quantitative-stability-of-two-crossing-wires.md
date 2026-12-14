---
id: S47912
aliases: [S47912]
kind: theorem
title: "ATG Theorem 8.1 for two crossing identity wires - deficit at most W_x h_2(alpha)/(1-alpha) at relative Frobenius error alpha (answers S47901)"
status: proved
priority: normal
date: 2026-12-14
round: attacks/auto-S41800-projector-chain
uses: [S47900]
assumes: []
concludes: []
related: [S47901, S47823, S47902, S47906, S47908, S47911, S47913, S47914, S43101, S42165, S41562]
proofs: [attacks/auto-S41800-projector-chain/README.md, "literature: OpenAI, Arithmetic tensor geometry, preprint (dated 9 December 2026), Theorems 5.8 and 8.1, https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026"]
referees: []
superseded_by:
tags: [approximate-rank, asymptotic-spectrum, T-state, planar-stability, literature, unchecked-import]
statement_sha: c5de419ca1ba557e
---

## Statement

For $0<x<1$ put $y_x=\sqrt{1-x^2}$, $A=(x,y_x)$, $B=(-x,y_x)$, $A'=-A$, $B'=-B$ and $W_x=2(x+y_x)$. For integers $n_A,n_B\ge0$ with $n_A+n_B\ge1$ let $I_{n_A,n_B}$ be the identity matrix of size $2^{n_A+n_B}$, read as a tensor with four legs: row registers of $n_A$ and $n_B$ qubits at $A$ and $B$, column registers of $n_A$ and $n_B$ qubits at $A'$ and $B'$. Put $w=2(n_A+n_B)$ and let $h_2$ be the binary entropy function. Then for all such $x,n_A,n_B$ and every complex tensor $X$ of the format of $I_{n_A,n_B}$ with
$$\alpha=\log_2\Bigl(1+\frac{3\,\|I_{n_A,n_B}-X\|_F}{\|I_{n_A,n_B}\|_F}\Bigr)<1,$$
$$(1-\alpha)\Bigl(w-\sup_HH(X)\Bigr)\le W_x\,h_2(\alpha),$$
where the supremum is over all compatible planar systems $H$ ([[S47900]]) and $H(X)$ is the value of $X$ with its legs at $A,B,A',B'$.

## Description

The positive answer to the question [[S47901]], word for word, carded as a theorem from the literature. It is the one external input of the approximate-rank bounds [[S47913]] and [[S47914]], and by [[S47902]] it also answers [[S47823]].

Source. The final clause of Theorem 8.1 of the OpenAI preprint *Arithmetic tensor geometry*, applied with $k=2$, $Y=I_{n_A,n_B}$, $Z=X$, $L=Y-X$, $G=0$. The geometric term $K_L$ vanishes because all four corners are at distance $1$ from the origin, and the entropy of $(1-\alpha,\alpha,0)$ is $h_2(\alpha)$. Theorem 8.1 assumes a modular spectral flat of dimension two, which is the preprint's Theorem 5.8. The supremum there is over the ordinary complex systems on the whole plane; these are compatible planar systems, so the supremum here is at least as large. The derivation is Section 2 of the round notes.

**How far to trust it.** Declared `proved` by the convention used for [[S41562]] and [[S43101]]: the source states it and gives an argument. Nobody on this project has checked that argument.

- What was checked is the statement. The standing assumption, the final clause for arbitrary $Z,L$ with $G=0$, the definition of $\alpha$, the entropy convention and the definition of the supremum were compared with the preprint's LaTeX twice, both times through a fetch agent (13 and 14 December 2026); the second time the agent read the relevant part of the file verbatim. The file itself was not opened by the carding session.
- No proof in the preprint was read. The proof of Theorem 5.8 is an induction on the dimension that cites lemmas of the earlier preprint *Euclidean geometry in the asymptotic spectrum of tensors*; that earlier input was refereed here in thirteen units ([[S42165]]), and nothing of the kind has been done for this one.
- The owner decided on 2026-12-14 to treat the preprint as settled input, as was done for [[S43101]] on 2026-12-02.

Until it is refereed, every card that uses this one has effective status at most `proved`.

## Evidence

`attacks/auto-S41800-projector-chain/README.md`, Section 2 (statement-level audit and derivation) and Section 8 (the second statement check and the closing of the goal).

## History

- 2026-12-14 created at the owner's request to close [[S41800]]. Declared proved on the source; not refereed, and the proof behind it is unchecked. To settle: referee Theorem 5.8 at dimension two and Theorem 8.1 of the preprint.
