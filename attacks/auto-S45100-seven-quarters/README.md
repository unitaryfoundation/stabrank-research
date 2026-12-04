# Claim S45100: the 7/4 shell of the Barnes–Wall lattice

Agent B, run 83 (2026-12-04). Card attacked: [[S45100]] (BWX). Ids reserved: S46020–S46059, above PR 180's block S45980–S46019.

**Why this card.** By [[S45901]], BWX holds with $A=1$ and $C_2=\log4/\log(3/2)$ on all products of lattice vectors of squared norm at most $3/2$, and [[S45743]] shows this exponent is sharp there. The next norm is $7/4$ (Cao–Hu–Huang–Yang, arXiv:2610.15288). Any lattice vector that forces a larger exponent needs a factor of squared norm at least $7/4$. The next class to settle is therefore the $7/4$ shell. This is BWX itself on a larger class, not a variant of it.

**Target.** Every $b\in L_n$ with $\|b\|^2=7/4$, for every $n$, has $\xi(b)\le(7/4)^{C_2}\approx6.79$. The expected route is that every such $b$ is two-term, so $\xi\le4$ by [[S45740]]. The $n=5$ computation of [[S45901]]'s round found every three-term vector of norm $7/4$ in one Pauli class, with two-term representatives.

**Method.** The Pauli descent of [[S45900]], with Parseval and the norm list $2-2^{-k}$:
1. classify the Pauli splits $(t_+,t_-)$ at $N=7/4$ and the Parseval budget;
2. when some split has a half of norm $1$, push the descent to a two-term decomposition, choosing $R$ and $\eta$ with $\mathrm{Re}(\eta w_R)=3/8$;
3. treat the case where every split is balanced or $(3/2,2)$, which Parseval forces only for $n\ge5$;
4. check at $n=5,6$ by computation.

## Log

- run 83: claim opened.
