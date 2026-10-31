# Y5 note (round 36, second step)

Date 2026-10-31. Agent Y5. Only what is not already in a repository file.

## N1: S0382(3) at $f(1)<0$

Sealed S0382(3): for nondecreasing $f$, (E$^\ast_f$) of S0155 holds iff $A(M)\le f(M)$ for all $M$.

Counterexample to "only if". Take $f(1)=-1$, $f(m)=m\log_2m$ for $m\ge2$. This is the $f$ of `attacks/round36-referee/referee-N61.md` (note on S0155).

- (E$^\ast_f$) holds. If $|W|=1$ then $t^\ast=b_1s_1$ with $v(b_1)<0$. As $s_1$ has an entry in $\mu_4$, $t^\ast$ is not integral, so no such web exists. If $|W|=m\ge2$, Cramer and Hadamard give depth at most $m\log_2m$ (N61).
- $A(1)=0$. If $V=\mathbb Q(i)s$ with $s$ a stabilizer state, then $s$ has a unit entry, so $L_V=Rs=L_S(V)$ and $a_{\max}(V)=0$.
- So $A(1)=0>-1=f(1)$.

Where the proof stops. Route 02 Cor 1.5(3), converse: "its deep web $W$ ... so $a\le f(|W|)\le f(M)$". At $a=0$ the deep web is empty and no value of $f$ is reached. With $f\ge0$ the case $a=0$ is immediate, which is the repair in S4215. The general form is $A(M)\le\max(0,f(M))$.

Attack on the counterexample: the only reading that saves S0382(3) is to extend $f$ to $0$ and count the empty web, as N61 discusses; that forces $f\ge0$ by monotonicity, so it is the same repair.

S0382 has no user in `uses`, and every $f$ of interest is nonnegative. The failure is degenerate. Clauses (1), (2), (4) are untouched.

## N2: which part of S0174 is lost

S0174 needs two things that no card supplies as sealed.

- The relation $\epsilon<5\epsilon'$ and $n$ large for its first clause, now explicit in S4214. Its sealed text leaves $\epsilon,\epsilon'$ unrelated.
- Rank-attainment and the non-stabilizer property of the classes of a minimal-depth off-$U$ solution. S4212(2) and S0169 give these for the sub-sums of the actual decomposition. The two agree only when the actual $\varpi^{e_H}b_H$ is a minimal-depth solution, which can fail when $\ker E\ne0$ (round 28 route 05, recorded in the Evidence of S0174).

The first and last clauses of S0174 hold under the relation, by S4213(1), S4213(2) and S4214, reading the hypothesis of the last clause on the classes of the off-$U$ solution. The content used downstream is in S0480, on the full cube. S0174 has no user in `uses`.
