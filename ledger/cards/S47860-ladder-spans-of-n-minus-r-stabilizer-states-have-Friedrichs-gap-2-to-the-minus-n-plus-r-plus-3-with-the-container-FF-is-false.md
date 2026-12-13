---
id: S47860
aliases: [S47860]
kind: theorem
title: Ladder spans - for r >= 2 and n >= 6r+6 there are 2T+2 <= n-r stabilizer states, T = floor((n-r-2)/2), whose span V meets U_r only in 0 and has Friedrichs gap mu(U_r, V) <= 2^(-2T) <= 2^(-(n-r-3)); FF is false
status: refereed
priority: normal
date: 2026-12-12
round: attacks/auto-S46463-ladder-counterexample
uses: [S46460, S46461]
assumes: []
concludes: []
related: [S46463, S46464, S46465, S41605, S41668, S47780, S47821]
proofs: [attacks/auto-S46463-ladder-counterexample/README.md#02-proof-ladder]
referees: [attacks/auto-S46463-ladder-counterexample/referees.md#03-referee-s47860]
superseded_by:
tags: [Friedrichs-floor, counterexample, conditioning, stabilizer-states]
lean:
statement_sha: dd0ce13eaddf9d50
---

## Statement

With $K_r$, $H^\sigma_r$ and $U_r$ as in [[S46460]] and the Friedrichs gap $\mu$ as in [[S46461]], let $r\ge2$ and $n\ge6r+6$ be integers and $T=\lfloor(n-r-2)/2\rfloor$. There are $2T+2$ stabilizer states on $n$ qubits whose span $V$ satisfies $V\cap U_r=0$ and $\mu(U_r,V)\le2^{-2T}\le2^{-(n-r-3)}$. In particular, for $r=2$ and every $n\ge60$ there is a span $V$ of at most $n$ stabilizer states with $\mu(U_2,V)\le2^{-(n-5)}$, so [[S46463]] is false for every $\delta<1$ and every $k(n)\ge n$.

## Description

**Construction.** Everything is in the $Z$ basis, and points are subsets of $[n]$. Layer $t\le T$ has two outside points $p_{t,i}=\{2t+1+i\}\cup[2t+3,2t+r+2]$ of weight $r+1$. The difference $\{2t+3,2t+4\}$ of layer $t+1$ lies inside the common part $[2t+3,2t+r+2]$ of layer $t$.
- For $t<T$ the generator $g_{t,i}=\frac12(|p_{t,i}\rangle-|p_{t+1,0}\rangle-|p_{t+1,1}\rangle+|q_{t,i}\rangle)$ is a stabilizer state on an affine 2-flat. Its fourth point $q_{t,i}=p_{t,i}\setminus\{2t+3,2t+4\}$ has weight $r-1$, inside the container.
- The top layer uses $g_{T,i}=\frac1{\sqrt2}(|p_{T,i}\rangle+|q_{T,i}\rangle)$.

With coefficients $2^t$ the outside parts telescope, leaving mass $\frac12$ on layer 0, while the inside mass is at least $2^{2T-1}$. This is the doubling gadget behind the ill-conditioned stabilizer families of [[S41605]] and [[S41668]], placed across the boundary of the Hamming ball.

**Why the span misses the container.** In the $Z$ basis a vector of $H^X_r+H^Y_r$ is, on each weight class mod 4, a multilinear polynomial of degree at most $r$. If it vanishes on the middle slices $r+5,r+9,\dots$, Minsky–Papert symmetrization around any point of weight $r+1$ forces it to vanish there too. So a vector of $V\cap U_r$ has no outside part, and the outside parts of the generators are triangular, hence independent.

**Consequence.** The Friedrichs floor FF ([[S46463]]) fails badly. Its gap can be $2^{-(1-o(1))n}$ with a linear number of states, against the $2^{-\delta n}$, $\delta<0.1023$, that the reduction [[S46464]] needs. The obstruction is exactly the one every partial result had to exclude, namely ill-conditioning inside a window. The positive cases [[S47780]] and [[S47821]] assume conditioning, and that hypothesis cannot be dropped.

What survives:
- [[S46464]] stays a correct implication, but its hypothesis is false;
- mixed LOWCAP [[S46465]] is not affected, because the capture lemma [[S46461]] is an upper bound and this span has tiny capture anyway.

A route to [[S46465]] for general lists has to use the $T$ state, not only the geometry of $U_r$ and $V$. The same lesson as [[S41668]], where the conditioning lead was replaced by an alignment question.

**Proof.** `attacks/auto-S46463-ladder-counterexample/README.md#02-proof-ladder`.

## Evidence

- Proof: `attacks/auto-S46463-ladder-counterexample/README.md#02-proof-ladder`, §§1–7.

## History

- 2026-12-12 proved by agent E (claim PR 229, run 224).
- 2026-12-12 refereed by a fresh-context referee (`03-referee-S47860.md`): Correct. The referee checked $T=1$ and $r=2$, $n=18$, $T=7$ by hand. It noted an off-by-one in the Description about which layer the difference set belongs to, now fixed, and that in proof §7 the bound for $\delta$ near 1 needs $n>5/(1-\delta)$, now stated. Neither touches the Statement or the argument. Status refereed.
