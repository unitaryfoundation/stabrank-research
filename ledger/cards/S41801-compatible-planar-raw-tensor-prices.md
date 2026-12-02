---
id: S41801
aliases: [S41801]
kind: theorem
title: "Compatible Euclidean tensor prices in the plane, with wire costs and scaling"
status: refereed
priority: normal
date: 2026-11-27
round: attacks/round65-exponent
uses: [S41561, S41563, S41564, S42165]
related: [S41562]
proofs: [attacks/round65-exponent/exponent-proof.md#s41801-compatible-planar-prices, "https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf"]
referees: [attacks/auto-S41801-referee-oai26-prices/01-referee-S41563.md, attacks/auto-S41801-referee-oai26-prices/02-referee-S41564.md, attacks/auto-S41801-referee-oai26-prices/03-referee-S41801-U3.md, attacks/auto-S41801-referee-oai26-prices/04-referee-S41801-U4.md]
tags: [asymptotic-spectrum, tensor, literature, Euclidean-price]
statement_sha: 6e4556978b4553fd
---

## Statement

There is a price $P(T;x)$ for every nonzero complex tensor $T$ with its indices placed at a finite list of sites $x$ in the plane. Write $W(S)$ for the semiperimeter of the convex hull of a finite planar set $S$, using segment length for collinear sites and zero for a singleton. On any finite $S$ of positive diameter containing the sites, there is a spectral point $F_S$ as in [[S41561]] such that
$$
 P(T;x)=W(S)\log_2 F_S(T).
$$
Evaluation groups indices at the same site and adds one-dimensional factors at unused sites. Enlarging $S$ preserves $P$. For a common binary label on a nonempty set $A$, the tensor $\Delta_A(2)=\sum_{i=0}^1\bigotimes_{a\in A}|i\rangle_a$ has price $W(A)$. In particular, the price of a binary wire between $a,b$ is $\|a-b\|_2$. Congruent placements of the labeled legs have the same price, and scaling a placement by $\eta>0$ multiplies the price by $\eta$.

## Description

This is Theorem 1.1(1)–(3) of the November 24, 2026 OpenAI preprint specialized to the plane and the field $\mathbb C$. The compatibility assertion lets two copies of a tensor live on different triangles, move their legs to rectangular terminals, and compare the resulting price on a common set of sites. [[S41562]] records the induced distances for one finite configuration.

## Evidence

The literature pointer supplies the Euclidean price theorem. The round note records how its raw prices enter the exponent proof. [OpenAI, Theorem 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)

## History

- 2026-11-27 Added in round 65 for the explicit lower bound on the exact stabilizer-rank exponent.
- 2026-12-02 statement check (`attacks/auto-S41807-referee-partial-swap-chain/09-referee-S41801.md`, fresh-context subagent, agent B's pull request 21): every clause matches Theorem 1.1(1)-(3) of the preprint at commit 3344da5 over $\mathbb C$ in the plane, including the semiperimeter convention; the preprint's proofs were not checked, so the status is left at proved.
- 2026-12-02 proof refereed in four units by fresh-context referees (agent D's claim pull request 26, `attacks/auto-S41801-referee-oai26-prices/`), from the LaTeX at commit 3344da5: U1 Section 2 and Theorem 3.1 (`01-referee-S41563.md`), U2 Lemma 3.2 to Corollary 3.4 (`02-referee-S41564.md`), U3 Section 5, the mean-width law (`03-referee-S41801-U3.md`, nothing from Section 4 needed beyond Corollary 3.4), U4 Theorem 6.1 and the assembly of Theorem 1.1, with this card's clauses checked one by one (`04-referee-S41801-U4.md`). All four: Correct. The one input not refereed is the existence of spectral flats, the preprint's Theorem 1.2, carded as [[S42165]] and added to `uses`; the plane case needs flats of every dimension (only congruence invariance needs dimension above 2). Refereed given [[S42165]]; the effective status follows [[S42165]].
