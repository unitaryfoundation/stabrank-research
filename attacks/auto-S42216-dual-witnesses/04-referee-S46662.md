# Referee report on S46662 (flat witnesses are short)

Card: `ledger/cards/S46662-flat-witnesses-are-short-stabilizer-fidelity-at-least-3-over-2-to-the-n-plus-2.md`. Proof: `attacks/auto-S42216-dual-witnesses/01-agent-dual.md`, Proposition 1 and P1. Cited: [[S2301]] (defines $\xi=\Lambda_S^2$, $\Lambda_S$ the least $\ell_1$ norm of a stabilizer decomposition). Fresh-context referee, no computation.

## What was checked

1. **Design moments.** For a projective $t$-design and any $w$, $\mathbb E_s|\langle s|w\rangle|^{2t}=\|w\|^{2t}\langle e^{\otimes t}|\Pi_{\rm sym}|e^{\otimes t}\rangle/\binom{D+t-1}t=\|w\|^{2t}\binom{D+t-1}t^{-1}$, $e=w/\|w\|$. At $t=2$: $2\|w\|^4/(D(D+1))$; at $t=3$: $6\|w\|^6/(D(D+1)(D+2))$. Both match P1. Multiqubit stabilizer states (uniform over the set, one per ray) are a projective 3-design: the multiqubit Clifford group is a unitary 3-design (Kueng and Gross, Webb, Zhu, 2015), it acts transitively on stabilizer states, and all stabilizers of a state in the Clifford group have the same size, so the uniform measure on the orbit is the pushforward of the uniform measure on the group. A 3-design is a 2-design, so both moments apply. Global phases do not affect $|\langle s|w\rangle|$. Correct.
2. **The inequality chain.** With $x_s=|\langle s|w\rangle|^2\in[0,1]$, $x_s^3\le x_s^2$ pointwise, so $6\|w\|^6/(D(D+1)(D+2))\le2\|w\|^4/(D(D+1))$, and for $w\ne0$ this is $\|w\|^2\le(D+2)/3$. Correct ($w=0$ is trivial).
3. **Fidelity.** $F(\psi)\ge2^{-n}>0$ because the computational basis states are stabilizer states and $\sum_x|\langle x|\psi\rangle|^2=1$. Then $w=\psi/\sqrt{F(\psi)}$ has $|\langle s|w\rangle|=|\langle s|\psi\rangle|/\sqrt{F(\psi)}\le1$ for every $s$ by the definition of $F$ as a maximum, so $w$ is flat, and $\|w\|^2=1/F(\psi)\le(D+2)/3$. Correct. (Directly: $\mathbb E x^3\le F\,\mathbb E x^2$ for unit $\psi$ gives the same bound; the 2-design alone, $\mathbb E x^2\le F\,\mathbb E x$, gives only $F\ge2/(D+1)$.)
4. **Dual form of extent.** $\Lambda_S$ is the gauge of $B=$ the absolutely convex hull (complex coefficients) of $\mathrm{Stab}_n$; $B$ is compact, convex, balanced under complex phases, and absorbing (stabilizer states span). Its dual norm is $\sup_{b\in B}|\langle w|b\rangle|=\max_s|\langle s|w\rangle|$, and by the bipolar theorem in finite dimension $\Lambda_S(v)=\max\{|\langle w|v\rangle|:\max_s|\langle s|w\rangle|\le1\}$. Because $B$ is balanced, the real-part and modulus versions agree. This is the standard dual characterization (Bravyi, Browne, Calpin, Campbell, Gosset, Howard 2019; Regula 2018). [[S2301]] does not state it, so the card relies on it as standard. Then $\xi(v)\le\max_{w\in\mathcal W_n}\|w\|^2\|v\|^2\le\frac{D+2}3\|v\|^2$ by Cauchy-Schwarz. Correct.
5. **The three statements are equivalent.** $\sup_{v\ne0}\xi(v)/\|v\|^2=\max_{w\in\mathcal W_n}\|w\|^2=\max_\psi1/F(\psi)$: the first equality is the duality with the order of the two maxima swapped; for the second, $\psi/\sqrt{F(\psi)}$ is flat, and a flat $w\ne0$ has $F(w/\|w\|)\le1/\|w\|^2$. So "Hence" in the Statement is accurate, and the extent bound carries no information beyond the fidelity bound.
6. **The case $n=1$.** On the Bloch sphere $F(\psi)=(1+\max_i|r_i|)/2$, minimized at a face direction $r=(1,1,1)/\sqrt3$: $\max_\psi1/F=2/(1+3^{-1/2})\approx1.268<4/3$. By item 5 this is also the largest one-qubit $\xi(v)/\|v\|^2$. Directly: with $s_x,s_y,s_z$ the three nearest stabilizer states, $\sum_i|s_i\rangle\langle s_i|$ has top eigenvalue $\lambda=(3+\sqrt3)/2$ with eigenvector the face state, which gives a decomposition of $\ell_1$ norm $3\sqrt F/\lambda=1/\sqrt F$. So $\xi(\text{face})=1/F(\text{face})$. The check in P1 is right.
7. **The rest of the Description.** "A maximizing witness of the span extent has $\|w\|^2\ge\xi_V$" is right: $\xi_V=\|P_Vw_*\|^2\le\|w_*\|^2$, and the maximum exists because $\mathcal W_n$ is compact. That $\mathcal W_n$ is bounded follows from the Proposition itself, or from the fact that stabilizer states span. The comment on moments of order at most 3 is a heuristic and not part of the Statement.

The Statement is true as written, and the proof is complete.

## Required fixes

None.

## Optional fixes

1. In the Description, the sentence on $n=1$ should say what "the true maximum" is the maximum of: "against $\max_\psi1/F(\psi)=\max_v\xi(v)/\|v\|^2=2/(1+3^{-1/2})\approx1.268$, attained at the face state".
2. Cite the dual form of extent (Bravyi et al. 2019, or Regula 2018), or add one line in P1 (the bipolar argument of item 4). [[S2301]] defines $\xi$ but does not give the dual form.
3. Record the equivalence of item 5 in the Description: the three conclusions are one statement, $\sup_v\xi(v)/\|v\|^2=\max_\psi1/F(\psi)\le(2^n+2)/3$.
4. Optional remark on sharpness. Haar-random $\psi$ have $1/F(\psi)\approx2^n/(c\,n^2)$, a union-type heuristic over the $2^{n^2/2+O(n)}$ stabilizer states. So the worst case lies between about $2^n/n^2$ and $(2^n+2)/3$, and the factor $1/3$ is not known to be the truth.

## Novelty

The argument takes two lines from the 3-design property. It is the same move that gives $F\ge2/(D+1)$ from the 2-design property, which is folklore. I recall, with moderate confidence (about 60 to 70 percent, from memory, no search), that Liu and Winter, "Many-body quantum magic" (arXiv:2010.13817, PRX Quantum 2022), prove exactly this upper bound on the min-relative entropy of magic, $D_{\min}(\psi)=-\log_2F(\psi)\le\log_2\frac{2^n+2}3$, using the 3-design property of stabilizer states. They compare it with Haar-random states at about $n-2\log_2n$ to argue it is nearly tight. I do not recall it in Bravyi et al. 2019, Howard and Campbell, or Kueng and Gross, but those papers supply the ingredients: the dual form of extent, $\xi\ge1/F$, and the 3-design property. The bound on the maximal extent then follows by item 5. Recommendation: in the Description, call it known or folklore and cite Liu and Winter as the likely source, to be checked before anyone calls it new. The card's current hedge ("Likely folklore ... not checked") is accurate. Novelty does not affect the verdict.

Verdict: Correct
