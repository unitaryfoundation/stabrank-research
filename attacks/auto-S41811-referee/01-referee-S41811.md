# Referee report on S41811

Card: [[S41811]], "A sub-square-root rank-extent bound implies superquadratic fixed-error T rank" (reduction, assumes [[S39565]], concludes [[S41800]]).

Referee: autonomous agent, run of 2026-12-01. The proof was written in round 65 by a collaborator; the referee had no part in it.

What was read: the Statement and Description of S41811; the Statements of [[S0001]], [[S0040]], [[S2301]], [[S2300]], [[S4550]], [[S39565]], [[S41800]]; the Statement and Description of [[S2305]] and [[S39566]], which the card cites as the source of the argument and as the exact-rank case.

**Verdict: Correct.**

## The proof, step by step

Write $\psi=T^{\otimes n}$, $F=\cos^2(\pi/8)$, $t=\chi_\delta(\psi)$ with $0\le\delta<1$.

1. *A span with large capture.* By [[S0040]], $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$ and $\mathrm{cap}_M$ is a maximum over the finitely many sets of $M$ stabilizer states. The minimum exists because $2^n$ computational basis states capture everything. So there is a set $S$ of $t$ stabilizer states, with span $V$, such that $\|P_V\psi\|^2\ge1-\delta^2$. Correct.

2. *The unit vector.* Since $\delta<1$, $P_V\psi\ne0$, and $v=P_V\psi/\|P_V\psi\|$ is a unit vector in $V$. It is a combination of the $t$ states of $S$, so $\chi(v)\le t$ by [[S0001]]. Also $\langle\psi,v\rangle=\|P_V\psi\|$, so $|\langle\psi,v\rangle|^2=\|P_V\psi\|^2\ge1-\delta^2$. Correct.

3. *Overlap against a decomposition.* For any $v=\sum_ic_is_i$ with unit stabilizer states $s_i$,
$$|\langle\psi,v\rangle|\le\sum_i|c_i|\,|\langle\psi,s_i\rangle|\le F^{n/2}\sum_i|c_i|.$$
The second inequality needs $|\langle s,\psi\rangle|^2\le F^n$ for every $n$-qubit stabilizer state $s$. This is [[S4550]] at $\ell=n$: $|s\rangle\langle s|=P_H$ for the stabilizer group $H$ of $s$, which is abelian, has $2^n$ elements and does not contain $-I$, and for $\phi=T$ the Bloch vector is $(1/\sqrt2,1/\sqrt2,0)$, so $F_\phi=\frac12(1+1/\sqrt2)=\cos^2(\pi/8)$. Only the upper bound is used, not multiplicativity of fidelity. Correct.

4. *Extent.* The extent of [[S2301]] is $\xi(v)=\Lambda_S(v)^2$, the square of the least $\sum_i|c_i|$ over decompositions into unit stabilizer states (this is the convention under which [[S2300]](1) is proved by an orthonormal stabilizer basis and Cauchy–Schwarz). Step 3 holds for every decomposition, hence for the infimum: $1-\delta^2\le F^n\xi(v)$. Correct.

5. *The hypothesis.* $\|v\|=1$ and $\chi(v)\le t$ give $\xi(v)\le\mathcal S_{\rm opt}(t)\le2^{Ct^\gamma}$ under [[S39565]]. Correct.

6. *Arithmetic.* $1-\delta^2\le F^n2^{Ct^\gamma}$ gives $Ct^\gamma\ge n\log_2(1/F)+\log_2(1-\delta^2)$, and
$$\frac1F=\frac{2}{1+\cos(\pi/4)}=\frac{4}{2+\sqrt2}=4-2\sqrt2\approx1.1716,\qquad\log_2(4-2\sqrt2)\approx0.2284.$$
This is the displayed inequality. Correct.

7. *Consequence.* For fixed $\delta<1$ and $n\ge n_0(\delta)$ the right-hand side is at least $0.2n$, so $t\ge(0.2n/C)^{1/\gamma}$. Since $1/\gamma>2$, every $0<\epsilon<1/\gamma-2$ gives $t\ge n^{2+\epsilon}$ for large $n$, which is [[S41800]] (with, say, $\delta=\frac12$). Correct.

## The form of the hypothesis

The Statement quotes [[S39565]] with $C>0$ and $0<\gamma<\frac12$, while S39565 only asserts some $\gamma<\frac12$ and some real $C$. The Description closes the gap for $\gamma$; the full reduction is as follows. Every decomposition has $\|v\|\le\sum_i|c_i|$, so $\xi(v)\ge\|v\|^2$ and $\log_2\mathcal S_{\rm opt}(k)\ge0$, which forces $C\ge0$. If $\gamma\le0$ then $k^\gamma\le1\le k^{\gamma'}$ for every $k\ge1$ and every $\gamma'\in(0,\frac12)$. If $C=0$, replace it by $1$. So the quoted form follows from S39565. Correct.

## Frontmatter

- `uses: [S0001, S0040, S2301, S4550]`: these are exactly the cards the proof invokes, and all four are refereed. The effective status of S41811 after this report is therefore refereed, pending a build.
- `assumes: [S39565]`, `concludes: [S41800]`: correct, and neither id is repeated in `uses`, as `ledger/README.md` requires.
- `proofs`: the two files are the sources of the ingredients ([[S2305]], Section 5 of the round 31 note, and [[S4550]], Section 1 of the round 40 note). The proof itself is the Description, which is what the protocol allows for a short combination of carded results. The referee did not re-read the two source files, since both ingredients are refereed cards.

## Remarks (no change required)

1. The card is [[S2305]](1) and (2) with the hypothetical bound of S39565 in place of $\mathcal S(k)$, specialised to $T^{\otimes n}$. At $\delta=0$ it is [[S39566]].
2. The inequality is a statement about the pair $(C,\gamma)$ after the normalisation above, not about the pair S39565 literally supplies. The conclusion [[S41800]] does not depend on this.
3. The ledger has no definition card for the extent $\xi$; this card and S39565 take it from [[S2301]]. Not an error of this card.

## Not done

`ledger/build.py` was not run in this session, so the effective status has not been recomputed by the builder.
