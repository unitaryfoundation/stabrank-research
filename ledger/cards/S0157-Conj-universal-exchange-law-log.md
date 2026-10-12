---
id: S0157
aliases: [S0157]
kind: conjecture
title: universal exchange law, log form: e_min(t) <= C(1 + log_2 chi(t)) for every integral t
status: refuted
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0105, S0106, S0150, S0152, S0155]
related: [S0056, S0154, S0156]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, open]
statement_sha: 89e2a185ac7ab388
---

## Statement

There is a constant $C$ such that every integral vector $t\in\mathbb Z[i]^{2^n}$, for every $n$, satisfies $e^{\min}(t)\le C(1+\log_2\chi(t))$.

## Description

Conjecture 4.4 (log form) of route 03. By [[S0155]] it implies $\chi(D^n_5)=\Omega((n/\log n)^5)$ and $\chi(T^{\otimes m})=\Omega((m/\log m)^5)$. It would be sharp if the rigid tower ([[S0105]]) is exchange-stable ([[S0154]]), and it is consistent with the user's demo D (stabrank_research/paper/demos-note.tex, Aug 2026, unrefereed), where full-support decompositions of $T^{\otimes n}$ have forced depth $n/4$ against rank $2^{\Theta(n)}$, i.e. depth logarithmic in rank. Every adversary of the round-25 brief has exchange depth $\le2$ (route 01 §4), and no example with $e^{\min}(t)>\log_2\chi(t)$ is known.

## Evidence

`attacks/round25-exchange/03-compression.md` §3.2 (Remark 3.8) and §4.

Counterexample (2026-10-10): integral $t$ with $\chi(t)=4L+2$ and $e^{\min}(t)=2L+2$ for every $L\ge1$ ([[S0665]], from the two-strand chains [[S0663]] through [[S0381]]).

## History

- 2026-10-02 created in round 25 by agent 03.
- 2026-10-03 the implication to [[S0045]] is carded as [[S0359]].
- 2026-10-10 **refuted** in round 29 route 03 (referee route 12): [[S0665]]. The reductions [[S0359]], [[S0633]] stand with a false hypothesis; the $0/1$ log form ($A_{01}(M)\le C\log M$) is untouched.
