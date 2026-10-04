---
id: S0042
aliases: [S0042]
kind: theorem
title: robust transfer: chi_delta(D^n_k) = Omega(n^beta) implies chi(T^m) = Omega~(m^beta)
status: proved
date: 2026-09-13
round: writeup/dicke
uses: [S0001, S0004, S0040]
assumes: [S0046]
concludes: [S0023]
proofs: [writeup/dicke/main.tex]
tags: [Dicke, transfer, T-state]
statement_sha: e6de865366c1731b
---

## Statement

$D^n_k$ has $T$-count $\tilde O(kn)$. Hence if $\chi_\delta(D^n_k)=\Omega(n^\beta)$ at $\delta=n^{-O(1)}$, then $\chi(T^{\otimes m})=\tilde\Omega(m^\beta)$ with $m=\tilde\Theta(kn)$.

## Description

The transfer section of the Dicke draft (tier-1 result of the 2026-09-14 branch review). Robust approximate bounds on a Dicke layer become exact bounds on $T^{\otimes m}$; $\beta>2$ beats Mehraban–Tahmasbi. The exact-rank version [[S0043]] removes the robustness requirement.

## Evidence

`writeup/dicke/main.tex` (§transfer); `attacks/round23-capture/README.md` (Target).

## History

- 2026-10-02 card created (backfill).
- 2026-10-03 reduction fields added: at $k=5$, $\beta=2+\epsilon$ the Statement is [[S0046]] implies $\chi(T^{\otimes m})=\tilde\Omega(m^{2+\epsilon})$, the exact form of [[S0023]].
