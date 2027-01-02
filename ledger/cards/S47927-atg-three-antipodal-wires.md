---
id: S47927
aliases: [S47927]
kind: lemma
title: "ATG comparison on three antipodal identity wires in the plane"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S47900]
assumes: []
concludes: []
related: [S47912, S47901]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py, "literature: OpenAI, Arithmetic tensor geometry, Theorems 5.8 and 8.1, https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026"]
referees: []
superseded_by:
tags: [planar-stability, asymptotic-spectrum, literature, unchecked-import]
statement_sha: ef0e848ed13fb1d3
---

## Statement

Place three identity wires of respective qubit widths $n_1,n_2,n_3\ge1$ at three fixed antipodal pairs on the unit circle. Suppose $X$ is an arbitrary complex tensor of this format and $\|I-X\|_F/\|I\|_F=o(1)$ along a sequence of such widths. Then $\sup_H H(X)\ge 2(n_1+n_2+n_3)-o(1)$ over the compatible planar systems of [[S47900]].

## Description

This is the three-wire specialization of Theorems 5.8 and 8.1 of OpenAI, *Arithmetic tensor geometry*. It uses the same two external inputs as [[S47912]]. In Theorem 8.1 the geometric term vanishes since the origin lies on all three wires. The imported result has not been independently checked here.

## Evidence

Section 9.4 gives the substitution in the arbitrary-complex clause of Theorem 8.1 (zero modular error). The finite verifier checks the particular placements used in the application only.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
