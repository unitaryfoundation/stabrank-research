---
id: S0328
aliases: [S0328]
kind: computation
title: delta_{7,2} has no four-term decomposition: chi(D^7_2) >= 5, hence chi(D^8_2), chi(D^8_3), chi(D^9_4) >= 5
status: proved
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0314]
related: [S0327, S0329, S0347]
proofs: [writeup/series/05b_d72_exclusion.tex, attacks/dicke-program/pipelines/NOTES.md, attacks/dicke-program/pipelines/H2_SOUNDNESS.md, attacks/dicke-program/pipelines/results/D72]
referees: []
superseded_by:
tags: [Dicke, lower-bound, exact-values, computation]
statement_sha: 6031a220691f5428
---

## Statement

$\delta_{7,2}$ has no decomposition with four stabilizer terms. Hence $\chi(D^7_2)\ge5$, and $\chi(D^8_2)$, $\chi(D^8_3)$, and $\chi(D^9_4)$ are at least $5$ by slice monotonicity.

## Description

Note 5b. Structure (Lemmas 3 to 6, prose): a four-term decomposition restricts along three qubits to the slices $D^4_2$, $W_4$, $|0000\rangle$, $0$, no term is supported on a hyperplane, and the symmetry group of order $384$ reduces the cases. The exclusion itself is an exact computation over the complete four-qubit dictionary (36,720 states): 655,139 items, 0 hits, 0 undecided, 0 refused, attested by 429 batch records with three re-run batches (`pipelines/results/D72/`, `NOTES.md` Section 8.11). Every decision is an integer equality or an exact linear solve over $\mathbb Q(i)$; hashing only groups candidates. One gap in the written completeness argument (two hidden terms cancelling at their common first point) was found on 2026-09-30 and closed by a separate birth-order-free search over every Pauli-orbit hidden pair, 0 hits (`H2_SOUNDNESS.md`, `results/D72_h2_recheck/`); Note 5b carries the amendment. The lower bound $\chi(D^7_2)\ge4$ is a smaller computation of Note 5. A rank-$5$ exclusion at $(7,2)$ is designed and costed (`RANK5_DESIGN.md`, 2,700 to 4,600 pod CPU-hours) and not started.

## Evidence

`writeup/series/05b_d72_exclusion.tex`; pipeline records `attacks/dicke-program/pipelines/NOTES.md` (Sections 5 to 8), `attacks/dicke-program/pipelines/H2_SOUNDNESS.md`, `attacks/dicke-program/pipelines/results/D72/` (429 batches), `attacks/dicke-program/pipelines/results/D72_h2_recheck/`, `attacks/dicke-program/pipelines/RANK5_DESIGN.md`.

## History

- 2026-10-02 card created from Note 5b of the Dicke series.
- 2026-10-04 referee report `attacks/dicke-program/referees/referee-S0328.md`: verdict Not established; no error found and the case split is exhaustive, but completeness evidence is short in three places. F7: the candidate-memo defect fixed in 9b74b78 for H2 is also live at H3 (5,220 old-key collisions measured on 25 H3 items, none changing a candidate list); the 3,319 hidden-matcher H3 items need a re-run with the fixed matcher. F2: eight $(a,a,b)$ H3 items rest on the two-pass matcher alone. F1: the pod partition, the 4-cover census files and the certificate logs are not in this repository. Text fixes F3 to F6 in the report ($\chi(D^7_2)\ge4$ is used but has no card). Status left at `proved`; not to move to `refereed` until F1, F2, F7 are closed.
