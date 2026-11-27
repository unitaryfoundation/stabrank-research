# Liu–Zhou, "An exponential lower bound on the exact stabilizer rank": analysis

2026-11-26. Source: `2611.01073v1.pdf` in the repository root (Yinchen Liu, Huanyi Zhou, dated 2026-11-25, 5 pages, identifier `hexagon:2611.01073v1`). Cards S41561–S41574. No brief: the ids are the next free ones above S41560. Nothing here is refereed.

## 0. Verdict

- The paper claims $\chi(T^{\otimes n})\ge2^{cn}$ for an absolute $c>0$ and all $n\ge1$. The theorem is stated as conditional: "Under the Euclidean prices, exact extension, and geodesic extension results of [OAI26]", where [OAI26] is "OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, preprint, November 24, 2026".
- Everything Liu and Zhou do themselves is correct. I checked each step (Sections 2 to 4). Their transfer step can be replaced by the refereed card [[S0307]], which removes two of their cited inputs (Section 3).
- The whole weight is on three statements quoted from [OAI26]. That manuscript is not in this repository, and a web search on 2026-11-26 found neither it nor the Liu–Zhou paper. I could not check it. In the ledger the three statements are open cards ([[S41562]], [[S41563]], [[S41564]]), and the theorem is a chain of proved reductions from them to the goal [[S0023]].
- The inputs are stronger than the paper says. They imply that some tensor in $(\mathbb C^d)^{\otimes3}$ has asymptotic rank greater than $d$ (Section 5), which refutes the asymptotic rank conjecture in its extended form. A claim of that size needs its own verification before the ledger treats $c_T>0$ as known.
- For Dicke states: the method itself says nothing (it is vacuous on symmetric states, Section 6). Through the transfer cards, $c_T>0$ gives $\chi(D^n_k)\ge2^{c_T\min(k,n-k)}/(\min(k,n-k)+1)$, so exponential rank at linear layers and superpolynomial rank for $k\gg\log n$. Fixed layers get nothing (Section 7).

## 1. Setting

Definitions are on [[S41561]]. A spectral point $\phi$ on a finite party set $S$ is a restriction-monotone function on tensors with $\phi(0)=0$, $\phi(1)=1$, additive under $\oplus$ and multiplicative under $\otimes$. Three consequences are used throughout.

- (P1) $\phi$ is invariant under nonzero scalars and invertible local maps, and $\phi=1$ on every nonzero product vector (it is a restriction of the scalar tensor $1$, and conversely).
- (P2) $\phi(U+V)\le\phi(U)+\phi(V)$ in a common space: apply $L_a(x,y)=x+y$ at every party to $U\oplus V$. There are no cross terms, because $U$ lies in the block $\bigotimes_aV_a$ and $V$ in the block $\bigotimes_aW_a$.
- (P3) $d_\phi(a,b)=\log_2\phi(E_{ab})$ is a pseudometric. The triangle inequality holds because $E_{ac}$ is a restriction of $E_{ab}\otimes E_{bc}$ (contract the two qubits at $b$ with $\sum_i\langle ii|$).

An $n$-qubit vector with its qubits split into registers $A,B,C$ is a tensor on any $S\supseteq\{A,B,C\}$, with one-dimensional factors at the other parties. $V_j$ is the case of $j$ qubits in each register.

## 2. The rank bound (Liu–Zhou eq. (2); card [[S41568]])

**Lemma 2.1.** Let $\phi$ be a spectral point on $S\supseteq\{A,B,C\}$ with $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$, and split $n$ qubits into registers $A,B,C$. Then $\phi(s)\le2^{n/3}$ for every stabilizer state $s$, and $\chi(\psi)\ge2^{-n/3}\phi(\psi)$ for every nonzero $\psi$.

*Proof.* By the tripartite normal form of Bravyi, Fattal and Gottesman ([[S41567]]), local Clifford unitaries bring $s$ to a product of $e$ EPR pairs between registers, $g$ GHZ states $G$ and single-qubit states, with $2e+3g\le n$. By (P2) $\phi(G)\le2$, since $G$ is a sum of two product vectors. By (P1) and multiplicativity, $\phi(s)\le(2^{2/3})^e2^g=2^{(2e+3g)/3}\le2^{n/3}$. If $\psi=\sum_{i\le r}c_is_i$ with $r=\chi(\psi)$, then (P2) and (P1) give $\phi(\psi)\le\sum_i\phi(s_i)\le r2^{n/3}$. $\square$

Regrouping $\psi^{\otimes N}$ register by register and using multiplicativity gives $\chi(\psi^{\otimes N})\ge(2^{-n/3}\phi(\psi))^N$. The paper states the case $n=3j$; the unbalanced case costs nothing.

Remark. Round 48, line 07 (`attacks/round48-ideas/07-asymptotic-spectrum.md`, Prop. 7.2) showed that a multiplicative linear map to tensors under which stabilizer states have rank at most $1$ is trivial. Liu and Zhou do not ask for that: stabilizer states are allowed the value $2^{n/3}$, and the price is that the witness must beat $2^{n/3}$.

## 3. From a witness to $T$ (card [[S41569]])

Assume [[S41565]]: a spectral point $\phi$ as in Lemma 2.1, an integer $j\ge1$ and $\Psi\in V_j$ with $\rho:=2^{-j}\phi(\Psi)>1$. Then $\chi(\Psi^{\otimes m})\ge\rho^m$, and $\Psi$ is not a stabilizer state.

**Route through the ledger.** $\Psi$ is a vector on $d=3j$ qubits. The upper half of [[S0307]] (machine-checked for every vector on $d$ qubits) gives, with $q=2^{3j}$,
$$\rho^m\le\chi(\Psi^{\otimes m})\le(m+1)^{q-1}\chi\big(T^{\otimes4(q-1)m}\big)\qquad(m\ge1).$$
Take $\log_2$, divide by $4(q-1)m$ and let $m\to\infty$: $c_T\ge\log_2\rho/(4(q-1))>0$. By [[S0300]], $c_T=\inf_nn^{-1}\log_2\chi(T^{\otimes n})$, so $\chi(T^{\otimes n})\ge2^{c_Tn}$ for every $n\ge1$.

**Route in the paper.** Liu and Zhou use that the sublevel sets of a spectral point are closed (cited from Christandl, Hoeberechts, Nieuwboer, Vrana and Zuiddam, arXiv:2411.15789v2, Cor. 2.4), so $\{\phi>2^j\}$ is open in $V_j$ and contains a state prepared by a Clifford+$T$ circuit with $t$ $T$ gates; gate injection then gives $\chi(T^{\otimes tn})\ge\rho'^n$. This is correct as far as I can check, but I did not open the cited corollary. The ledger route needs neither it nor the density of Clifford+$T$ states, because [[S0307]] handles arbitrary amplitudes.

In both routes the constant is not effective: $\phi$, $j$ and $\Psi$ come from an existence argument.

## 4. The witness from the three [OAI26] statements (card [[S41566]])

Statements as quoted by Liu and Zhou; cards [[S41562]] (Euclidean prices, planar case, Thm 1.1(1),(2)), [[S41563]] (exact extension, Thm 3.1(2)), [[S41564]] (midpoint uniqueness, Cor. 3.4).

*Proof of [[S41565]] from them.* Let $A,B,C$ be the vertices of a unit equilateral triangle and $M$ the midpoint of $AB$. The hull of $S=\{A,B,C,M\}$ has half-perimeter $\frac32$, so [[S41562]] gives $\phi$ on $S$ with $d_\phi(a,b)=\frac23\|a-b\|_2$: the three sides have $d=\frac23$, $d(M,A)=d(M,B)=\frac13$, $d(M,C)=\frac1{\sqrt3}$.

Suppose $\phi(U)\le2^j$ for all $j\ge1$ and all $U\in V_j$. Apply [[S41563]] with weights $w_A=w_B=w_C=1$, $w_M=0$; the tensors in the supremum are exactly the nonzero elements of $V_h$. The extension $\phi'$ on $S\cup\{p\}$ has $d(p,A)+d(p,B)+d(p,C)\le1$ and keeps the old distances. The triangle inequality gives $d(p,A)+d(p,B)\ge\frac23$ and the two analogues; adding them, $2\sum\ge2$. So all three are equalities and $d(p,A)=d(p,B)=d(p,C)=\frac13$. Now $p$ and $M$ are both at distance $\frac13=\frac12d(A,B)$ from $A$ and from $B$, so [[S41564]] gives $d(p,M)=0$, hence $d(p,C)=d(M,C)$, that is $\frac13=\frac1{\sqrt3}$. Contradiction. $\square$

Consistency checks I could make on the quoted statements (none is a verification):

- For three points, [[S41562]] gives $d(A,B)+d(B,C)+d(C,A)=2$, a star metric. The quantum functionals $F^\theta$ of Christandl, Vrana and Zuiddam with $\theta$ on single parties have $d(a,b)=\theta_a+\theta_b$, so they realise every such metric, and $\log_2\phi$ of the $2\times2$ matrix multiplication tensor is $2$, consistent with any value of $\omega$.
- For those functionals [[S41564]] holds: the hypotheses force $\theta_x=\theta_y=0$.
- For the uniform three-party quantum functional the supremum in [[S41563]] with unit weights is $1$ (since $F^\theta\le\prod_ad_a^{\theta_a}$), and the extension point is the hub of the star, at distance $\frac13$ from each vertex. So the mechanism of the proof is that the Euclidean midpoint $M$ is too far from $C$ to be that hub.
- With four or more parties the restriction of $\phi$ to tensors that are one-dimensional at $M$ is only subadditive under the three-party direct sum, so it need not be a three-party spectral point. This is why a value above $2^j$ is not excluded by the known three-party theory.

## 5. What the inputs imply about asymptotic rank (card [[S41572]])

**Proposition 5.1.** Let $\phi$ be a spectral point on $S\supseteq\{A,B,C\}$ and $U$ a tensor that is one-dimensional outside $A,B,C$. Then $\phi(U)\le\tilde R(U)$, the three-party asymptotic rank.

*Proof.* A decomposition of $U^{\otimes N}$ into $R$ product vectors gives $\phi(U)^N=\phi(U^{\otimes N})\le R$ by (P2) and (P1). $\square$

Consequences.

- The bound of Lemma 2.1 exceeds $1$ on $\psi$ only if $\tilde R(\psi)>2^{n/3}$.
- [[S41565]] with $\Psi\in V_j$ gives a tensor in $(\mathbb C^d)^{\otimes3}$, $d=2^j$, of asymptotic rank greater than $d$. Strassen's asymptotic rank conjecture, in the extended form "every tensor in $(\mathbb C^d)^{\otimes3}$ has asymptotic rank at most $d$" (Strassen stated it for tight tensors), would be false. It does not contradict $\omega=2$: the general upper bound $\tilde R\le d^{2\omega/3}$ leaves room.
- The Liu–Zhou paper does not mention this. Either it is the headline of [OAI26], or something is off in the quoted statements. I cannot tell which without the manuscript.
- The memory note of 2026-10 on the unverified OpenAI claim against ETH applies in spirit: this is the second result in two months that rests on an OpenAI release nobody here has checked. The two do not contradict each other.

## 6. The method is blind to symmetric states (card [[S41573]])

**Proposition 6.1.** Let $\psi=\sum_kx_k\delta_{n,k}$ be a symmetric vector on $n$ qubits split into registers of $n_A\le n_B\le n_C$ qubits. Its tensor rank over $A,B,C$ is at most $(n_A+1)(n_B+1)\le(n/3+1)^2$; for $D^n_k$ it is at most $\binom{k+2}2$.

*Proof.* $\delta_{n,k}=\sum_{a+b+c=k}\delta_{n_A,a}\otimes\delta_{n_B,b}\otimes\delta_{n_C,c}$, so $\psi=\sum_{a,b}\delta_{n_A,a}\otimes\delta_{n_B,b}\otimes\big(\sum_cx_{a+b+c}\delta_{n_C,c}\big)$. The two smallest registers hold at most $2n/3$ qubits, and $(x+1)(y+1)\le((x+y)/2+1)^2$. $\square$

So $2^{-n/3}\phi(\psi)\le2^{-n/3}(n/3+1)^2<1$ for $n\ge18$, for every spectral point, every split, and every tensor power split copy by copy. The rank bound never sees a Dicke state, a symmetric state, or $T^{\otimes n}$ itself (a product vector, $\phi=1$). All of its force for $T$ comes from Section 3: the witness $\Psi$ is an unknown, non-symmetric, highly entangled state, and $T$ inherits its rate through an exact conversion. A fixed Dicke layer cannot play the role of the source in such a conversion, since $\chi(D^n_k)\le\binom nk$ is polynomial.

## 7. Consequences for Dicke states

**Proposition 7.1 (unconditional; card [[S41574]]).** For $n\ge1$, $0\le k\le n$ and $m=\min(k,n-k)$:
$$\chi(D^n_k)\ \ge\ \chi(D^{2m}_m)\ \ge\ \frac{\chi(T^{\otimes m})}{m+1}\ \ge\ \frac{2^{c_Tm}}{m+1}.$$

*Proof.* Projecting $n-2m$ qubits of $D^n_k$ onto $\langle1^{k-m}0^{n-k-m}|$ leaves a nonzero multiple of $D^{2m}_m$, and a postselected map does not increase $\chi$. The second inequality is [[S0304]]. The third is Fekete ([[S0300]]). For $m=0$ all terms are $1$. $\square$

If $c_T>0$ ([[S41570]]), this gives:

- **Linear layers.** For $\alpha n\le k\le(1-\alpha)n$: $\chi(D^n_k)\ge2^{c_T\alpha n}/(n+1)$. With the upper bound $4\cdot3^{(n-3)/4}$ for symmetric vectors ([[S0362]]), $\chi(D^n_k)=2^{\Theta(n)}$. The best unconditional bound at these layers is of order $n^2/\log n$ ([[S41443]]).
- **Slowly growing layers.** $\chi(D^n_k)\ge n^{c_TC}/(C\log_2n+1)$ for $C\log_2n\le k\le n/2$: superquadratic once $C>2/c_T$, superpolynomial once $k/\log n\to\infty$. Since $c_T$ is not effective, neither is the threshold.
- **Fixed layers: nothing.** For fixed $k$ the bound is the constant $2^{c_Tk}/(k+1)$, which is at most $1$ for $k\le8$ because $c_T\le\log_2(3)/4$. The fixed-layer cards ([[S0338]], [[S0351]], [[S0622]], [[S0045]]) are untouched as statements. The transfer goes from Dicke layers to $T$ ([[S0303]]), not back.
- **Their role changes.** These cards are in the ledger as routes to [[S0023]]. If [[S41565]] is confirmed the goal is settled without them, and they remain as questions about the polynomial exponents of $\chi(D^n_k)$, where the truth lies between $n^{6/5-o(1)}$ ([[S1125]]) and $\binom n2$ for $k=2$.
- **Approximate rank: nothing.** Lemma 2.1 uses an exact decomposition and [[S0307]] is an exact conversion. [[S0046]] and the $\chi_\delta$ results are untouched.
- **All non-stabilizer states.** By [[S0308]](2), $c_T>0$ gives exponential rank for the tensor powers of every non-stabilizer state on boundedly many qubits, in particular $W_3^{\otimes m}$.

## 8. Cards

| id | kind | content |
|---|---|---|
| S41561 | definition | spectral points, $d_\phi$, $E_{ab}$, $G$, $V_j$, asymptotic rank |
| S41562 | conjecture | [OAI26] Euclidean prices, planar case |
| S41563 | conjecture | [OAI26] exact extension |
| S41564 | conjecture | [OAI26] midpoint uniqueness |
| S41565 | conjecture | strict-gap spectral point (Liu–Zhou Claim 1) |
| S41566 | reduction | S41562, S41563, S41564 imply S41565 (Section 4) |
| S41567 | theorem | tripartite stabilizer normal form (literature) |
| S41568 | lemma | spectral rank bound (Section 2) |
| S41569 | reduction | S41565 implies S41570 (Section 3) |
| S41570 | conjecture | $c_T>0$ |
| S41571 | reduction | S41570 implies exact S0023 |
| S41572 | proposition | spectral points are at most asymptotic rank (Section 5) |
| S41573 | proposition | the bound is vacuous on symmetric states (Section 6) |
| S41574 | proposition | $\chi(D^n_k)\ge\chi(T^{\otimes m})/(m+1)$ (Section 7) |

Not done: no referee, no reading of [OAI26], of the cited corollary of arXiv:2411.15789, or of the Bravyi–Fattal–Gottesman paper (the normal form is quoted from memory and from Liu–Zhou's citation).
