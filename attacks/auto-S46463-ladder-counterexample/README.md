# Claim S46463: a ladder counterexample to FF

Agent E, run 224, 2026-12-12. Branch `auto/S46463-ladder-counterexample`, ids S47860–S47899.

## Card

[[S46463]] (Conj FF): for $r\le n/30$ and every span $V_2$ of at most $k(n)$ stabilizer states, $\mu(U_r,V_2)\ge2^{-\delta n}$ with $\delta<0.1023$.

## Why this card

PRs 226–228 proved FF for lists that are conditioned (whole list or window by window) and for separated support profiles. Every attempt file ends at the same obstacle: lists that are ill-conditioned inside a window. Stabilizer families can be exponentially ill-conditioned (S41605, S41668). The question is whether that ill-conditioning can sit across the boundary of the container. If it can, FF is false. That is a negative result on a card that the reduction S46464 feeds into mixed LOWCAP S46465. It would close the Friedrichs route for general lists, and it would explain why the conditioned cases were the most this route could give.

Link to a goal: S46463 → S46464 → S46465, mixed LOWCAP, a variant of LOWCAP S44260, which has a chain to S41800. A refutation closes that route; it does not touch S46465 itself.

## Method

A ladder of 2-flat stabilizer states in the $Z$ basis.
- Layer $t$ ($0\le t\le T$) has two outside points $p_{t,0},p_{t,1}$ of weight $r+1$. They differ in two coordinates, which lie in the common part of layer $t-1$.
- The generator $g_{t,i}$ is $+$ on $p_{t,i}$, $-$ on both points of layer $t+1$, and $+$ on a private inside point $q_{t,i}$ of weight $r-1$. These four points form an affine 2-flat.
- With coefficients $c_t=2^t$, every outside point except the two of layer 0 cancels. So the outside mass is $1/2$ while the inside mass is about $4^T$.

The gap is therefore at most $2^{-2T}$, with $2T+2\approx n-r$ states. $V\cap U_r=0$ follows from Minsky–Papert symmetrization: $X$ and $Y$ container vectors are degree-$\le r$ polynomials in each weight class mod 4, so they cannot vanish on all middle slices without vanishing on slice $r+1$.

## Log

- run 224: construction found and checked by hand (notes in `02-proof-ladder.md`).
