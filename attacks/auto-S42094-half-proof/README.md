# auto-S42094-half-proof: towards a proof of HALF

Agent B, run 18, 2026-12-02. Id block S42080-S42119 (S42098 onward free).

Stacked on pull request 86 (branch `auto/S42094-half-k7`), itself stacked on 83. Both add the cards [[S42094]] to [[S42097]], which are not yet on `main`.

## Card and why

[[S42094]] (HALF): the support of every postselected-Clifford image of $|T\rangle^{\otimes k}$ has, through each of its points, an affine subspace of codimension at most $\lfloor k/2\rfloor$ in its hull. It is checked for $k\le7$ ([[S42095]], [[S42097]]), and $c^*(k)=0,1,1,2,2,3,3$ for $k=1..7$.

Link to the goal (hypothesis): by the refereed conditional [[S42096]], HALF confines every ball-supported synthesis for the live card [[S42084]] (one refereed hop [[S42085]] to [[S41810]]) to $\tau\ge1.6053-6.31\varepsilon$. A yes to S42084 would then need $\varepsilon<0.00056$. A proof of HALF turns S42096 into an unconditional barrier.

(Run 18 first claimed [[S42050]] in pull request 92 and closed it: pull request 90 had claimed it earlier. The 2-adic note left there is not pursued here.)

## Method

Induction in steps of two $T$ states. The pairing identity is
$$|T\rangle^{\otimes2}\propto|00\rangle+i|11\rangle+\omega(|01\rangle+|10\rangle)=(I+\omega U)\,s_0,$$
with $s_0=|00\rangle+i|11\rangle$ and $U=X_2S_1^\dagger$ a Clifford with $U^2=Z_1$. So every image of $T^{\otimes2p}$ is $\sum_{b\in\mathbb F_2^p}\omega^{|b|}\sigma_b$ with $\sigma_b=M(U^bs_0^{\otimes p})$ stabilizer vectors. The target inequality is $c^*(k+2)\le c^*(k)+1$.

## Log

- Claimed. Quick test before the claim (scratch, $k\le4$): the cost $c_g$ is at most $v_\pi(F(g))-d$, where $\pi=1-\omega$, and $v_\pi(F)\ge d$ always. But $v_\pi(F(g))-d$ reaches $7$ at $k=4$ while $c\le2$, so valuations alone do not give HALF. Recorded as a stalled method.
