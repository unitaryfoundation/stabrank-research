---
id: S41810
aliases: [S41810]
kind: question
title: Improve the explicit lower bound on the exact T-rank exponent to 0.014
status: deprecated
priority: normal
date: 2026-11-27
round: attacks/round65-exponent
uses: [S0001, S0300]
related: [S0006, S41570, S41807, S41808, S41809, S41813, S41814, S41815, S41816, S41817, S41818, S41820, S41822, S41823, S43103, S43105]
proofs: []
referees: []
superseded_by: S43103
tags: [T-state, lower-bound, exponent, goal, round65]
statement_sha: 4698a0a8d763e04f
---

## Statement

Can one prove $c_T\ge 7/500=0.014$ for the exact complex stabilizer rank of tensor powers of $|T\rangle$? Equivalently, can one prove $\chi(|T\rangle^{\otimes n})\ge 2^{7n/500}$ for every integer $n\ge1$?

## Description

Answered on 2026-12-02: yes, given the literature. [[S43103]] (Liu and Zhou, arXiv:2612.02236, Proposition A.1) gives $c_T\ge0.065626\ldots>7/500$. The answer rests on [[S43101]], a lower bound on rectangular matrix multiplication from the "$\omega=9/4$" preprints that nobody on this project has checked, so its effective status is proved, not refereed. Without that import the best bound is still $c_T>0.0134620017$ ([[S41816]]), below the benchmark. The successor goal is [[S43105]]. The paragraph below is the question as first written.

The research objective is to raise the explicit lower bound on $c_T$. The first benchmark is $0.014$. Record intermediate improvements in Evidence, and open a successor goal if the benchmark is met. The partial-swap construction in [[S41809]] gives $0.013387405734\ldots$ with strict slack. Its reusable estimate [[S41807]] exposes the tradeoff among the weighted code enumerator, the geometry and the cost in $T$ states. A proof by any method answers this question.

## Evidence

[[S41570]] establishes positivity. [[S41809]] gave the initial partial-swap certificate (`0.0133874057...`). Round 66 raised the double-refereed certified lower bound to $c_T \ge 394{,}969{,}618{,}368 / 29{,}389{,}606{,}063{,}177 > 0.0134390919$ inside [[S41807]] verbatim ([[S41815]]) and to $c_T \ge 145{,}521{,}018{,}466 / 10{,}809{,}760{,}770{,}219 > 0.0134620017$ via mod-2 self-triorthogonal $p=9$ punctured-glue ([[S41816]]). [[S0006]] supplies an upper bound.

## Attempts

- 2026-11-28 `attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md` **partial**: joint punctured-glue on $\mathrm{RM}(2,7)$ with exact 1D saddle-point and $p=9$ single-orbit exclusion lifted $c_T$ to $>0.0134390919$ (pure 8-divisible, [[S41815]]) and $>0.0134620017$ (mod-2 self-triorthogonal, [[S41816]]), while [[S41817]] caps all $\mathrm{RM}(2,7)$ punctured-glue codes below $0.0135$ (oracle) and all compressed $\mathrm{RM}(2,8)$ below $0.013446$.
- 2026-11-28 `attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md` **barrier**: direct $|\mathrm{CCZ}\rangle$ partial swaps raise $c_{\mathrm{CCZ}}\ge 720/19121$ and $c_{\mathrm{CS}}\ge 360/19121$ ([[S41818]]), but catalysis-immunity and Plotkin/seed conversion barriers ([[S41820]]) block converting them into $c_T > 0.014$.
- 2026-11-28 `attacks/round66-exponent-push/23-boosting-ramond-crossing-numerator-and-tetrahedral-T4.md` **partial**: Ramond zero-mode collapsed free-fermion crossings decouple pure-unitarily to a single binary Dicke state ([[S41821]]) and prove $c_T \ge 0.00574596$ plus $\chi(|D^{2K}_K\rangle)\ge 2^{0.02298384 K - O(\log K)}$ ([[S41822]]), with general-$R$ tower reaching $0.25 N$ and multi-way $C$-splitting collapsed ([[S41823]]); reaching $0.014$ via this route requires binary-Dicke synthesis $\tau_{\mathrm{Dicke}_2} < 1.6417$.
- 2026-12-02 `attacks/auto-S41810-triorthogonal-completion/README.md` **stalled**: completing good triorthogonal-type codes inside the partial-swap formula [[S41807]]; pre-empted by round 66, whose universal ceilings (disjoint odd groups, all Z-checked codes, $\tau=2$) stay below $0.019$ and whose $\mathrm{RM}(2,7)$ caps are [[S41817]].
- 2026-12-02 `attacks/auto-S41810-triorthogonal-completion/01-ball-cover-reduction.md` **reduced**: the Ramond route needs only a state nonzero on the Hamming ball of radius $0.197K$ with support at most $2^{0.7166K}$ ([[S42163]], refereed), so synthesis of such a state from fewer than $1.6415K$ $T$ states gives $c_T>0.014$ ([[S42164]], refereed; open question [[S42161]]); AND-based comparators cost about $4K$.

## History

- 2026-11-27 Opened the quantitative follow-up to the exact-rank goal.
- 2026-11-28 Round 66 raised the double-refereed $c_T$ record to $>0.0134390919$ ([[S41815]], pure [[S41807]]) and $>0.0134620017$ ([[S41816]], mod-2 triorthogonal $p=9$ punctured-glue), while proving the $\mathrm{RM}(2,7)$/$\mathrm{RM}(2,8)$ barriers ([[S41817]]), catalysis/seed barriers ([[S41820]]), and the Ramond single-binary-Dicke route ([[S41822]]).
- 2026-12-02 answered: yes, by [[S43103]], carded from Liu–Zhou arXiv:2612.02236 at the owner's request. Two fresh-context referees confirm that S43103 follows from the cards it uses (`attacks/auto-S41810-rectangular-exponent/referees.md#03-referee-s43103` and `attacks/auto-S41810-rectangular-exponent/referees.md#06-referee-s43103-second`); neither checked the import [[S43101]]. The builder does not allow a question card to be refereed, so, as for [[S42005]], the question is closed as `deprecated` with `superseded_by: S43103`: it is not withdrawn as wrong, it is answered, and the theorem card carries the result. Priority changed from goal to normal; the successor goal is [[S43105]]. The reductions that conclude this card keep doing so; [[S41812]] also concludes the successor.
