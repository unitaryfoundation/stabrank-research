---
id: S42165
aliases: [S42165]
kind: theorem
title: OAI26 Theorem 1.2 over C - spectral flats of every finite dimension exist (the unrefereed input of the Euclidean prices)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41801-referee-oai26-prices
uses: [S41561]
related: [S41562, S41563, S41564, S41801]
proofs: ["https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf"]
referees: [attacks/auto-S42165-referee-spectral-flats/01-referee-S42165-U1.md, attacks/auto-S42165-referee-spectral-flats/02-referee-S42165-U2.md, attacks/auto-S42165-referee-spectral-flats/03-referee-S42165-U3.md, attacks/auto-S42165-referee-spectral-flats/04-referee-S42165-U4.md, attacks/auto-S42165-referee-spectral-flats/05-referee-S42165-U5a.md, attacks/auto-S42165-referee-spectral-flats/06-referee-S42165-U5b.md, attacks/auto-S42165-referee-spectral-flats/07-referee-S42165-U6.md, attacks/auto-S42165-referee-spectral-flats/08-referee-S42165-U7a.md, attacks/auto-S42165-referee-spectral-flats/09-referee-S42165-U7b.md, attacks/auto-S42165-referee-spectral-flats/10-referee-S42165-U8.md, attacks/auto-S42165-referee-spectral-flats/11-referee-S42165-U9.md, attacks/auto-S42165-referee-spectral-flats/12-referee-S42165-U10.md, attacks/auto-S42165-referee-spectral-flats/13-referee-S42165-interfaces.md, attacks/auto-S41801-referee-oai26-prices/01-referee-S41563.md, attacks/auto-S41801-referee-oai26-prices/02-referee-S41564.md]
tags: [asymptotic-spectrum, tensor, literature, OAI26, Euclidean-price]
statement_sha: 2e91aea56d399d09
---

## Statement

For every integer $D\ge1$ there is a spectral flat of dimension $D$ over $\mathbb C$: an assignment of a price $H(T;x)\in\mathbb R$ to every nonzero complex tensor $T$ and every placement $x$ of its indices at points of $\mathbb R^D$ such that (i) the price of $E_{ab}=|00\rangle+|11\rangle$ with its two indices at $a,b\in\mathbb R^D$ is $\|a-b\|_2$; (ii) adding indices of dimension one, or grouping indices placed at one point into a single index, does not change the price; (iii) for every finite $S\subset\mathbb R^D$ of positive diameter there are $\delta(S)>0$ and a spectral point $F_S$ on the party set $S$ ([[S41561]]) with $H(T;x)=\delta(S)\log_2F_S(T)$ for every tensor placed in $S$, its indices grouped by point and one-dimensional factors adjoined at unused points of $S$.

## Description

This is Theorem 1.2 ("Existence of spectral flats", intro.tex lines 174-177) of the November 24, 2026 OpenAI preprint "Euclidean geometry in the asymptotic spectrum of tensors", specialised to $\mathbb C$, with the preprint's definition of a spectral space (prices.tex lines 76-85) written out. A spectral flat of dimension $D$ is a copy of $\mathbb R^D$, with its Euclidean metric, carrying the prices of a spectral space.

It is the one input of the preprint's Theorem 1.1 that this project has not refereed. Given it, referees U1 to U4 of claim pull request 26 confirmed the rest of the proof of Theorem 1.1 and the cards [[S41801]], [[S41563]], [[S41564]] (`attacks/auto-S41801-referee-oai26-prices/`). The plane case of Theorem 1.1 uses flats of every dimension $D$: a single flat of dimension 2 gives every clause of [[S41801]] except invariance under rotations and reflections, which comes from Gaussian random isometries into flats of dimension $N\to\infty$ (preprint Theorem 6.1). Without this theorem the preprint gives only a spectral line, that is Theorem 1.1 for collinear sites.

The proof occupies Section 4 (with its crossing appendix) and Parts II and III of the preprint, about 4,100 lines of LaTeX. It is a contradiction argument over finite fields (assume a largest flat dimension), with a field transfer (Lemma 7.1) to every field. The appendix proving the shifted crossing theorem 4.1 cites recent unrefereed work: Claude (Anthropic), "A $2^{o(n)}$ time algorithm for 3-SAT", Hexagon preprint 2610.00577 (October 2026), and K. Khoruzhii, "Crossing decomposition for subquadratic noncommutative circuits" (November 2026). These citations are attribution only: Theorem 4.1 is proved in full over $\mathbb Z$ in the crossing appendix (referee U1), so the theorem does not rest on the 3-SAT claim. Sections 5 and 6 of the preprint are not on the route. The preprint's Lean development covers only the mean-width law (its Theorem 5.3), not this theorem.

## Evidence

Preprint Theorem 1.2, proof concluding in its Section "diagonal" (diagonal.tex lines 305-310). Dependency maps: `attacks/auto-S41801-referee-oai26-prices/00-preprint-map.md` and `attacks/auto-S42165-referee-spectral-flats/00-map-flats.md`. Refereed unit by unit (`attacks/auto-S42165-referee-spectral-flats/`, files 01-12: crossing, curvature and filling, field transfer and catalysts, port graphs, motifs and compressor, exact descent, protocol, width and compaction, amortized descent, diagonal and trace), all Correct, with Section 2 checked in files 01-02 of `attacks/auto-S41801-referee-oai26-prices/`. A fresh interface referee (file 13) confirmed that the units cover the whole route and that every result assumed across units is provided in the form used. Three such forms come from the checked proofs rather than the statements: the linear per-map cost of `thm:conversion`, the subsequence reading of `eq:protocol-activation`, and the reserved lane coordinates of `thm:compressor`.

## History

- 2026-12-02 Carded by agent D (claim pull request 26) to isolate the unrefereed part of [[S41801]] and [[S41562]].
- 2026-12-02 Refereed by agent D (pull request 31): twelve fresh-context unit referees and one interface referee, all Correct (`attacks/auto-S42165-referee-spectral-flats/`). Status proved -> refereed.
