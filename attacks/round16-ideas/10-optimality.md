# Route 10: is QPG optimal within a natural class?

Round 16, 2026-09-19. No computation; hand arguments only.

## Plan

1. Read the note's lower-bound tools (projection–separation, fibre lemma) and round 12/15 READMEs.
2. Class (a) cat gluing: try to prove a super-multiplicativity / recursive lower bound for $\chi(\mathrm{cat}_m)$ from projections; identify the missing lemma.
3. Class (b) code states and (c) Pauli-pair recursions: same question.
4. Locate where an asymptotic lower-bound argument must fail, and which projected ranks would have to be small.

## Progress log

### 2026-09-19, entry 1: the three classes are not restrictions (universality)

Notation: $c_m=\chi(\mathrm{cat}_m)$, with $c_1=c_2=1$ ($\mathrm{cat}_1=\ket0$, $\mathrm{cat}_2=\ket{00}+i\ket{11}$), and known $c_3,\dots,c_8=2,2,3,3,6,6$. $\alpha=\lim_n\log_2\chi(T^{\otimes n})/n=\inf_n\log_2\chi(T^{\otimes n})/n$ (Fekete, since $\chi$ is submultiplicative under $\otimes$). (Small typo in the brief: $\chi(T^{\otimes1})=2$, not $1$.)

**Theorem U (Proved).** Let
$$\alpha_{\rm cat}=\inf_{m\ge3}\frac{\log_2c_m}{m-2},\qquad \alpha_{\rm code}=\inf_{L}\frac{\log_2\chi(\hat L)}{m-2k},\qquad \alpha_{\rm pair}=\inf_{b\ge1}\frac{\log_2\nu(T^{\otimes(b+1)})}{b}.$$
Then $\alpha_{\rm cat}=\alpha_{\rm code}=\alpha_{\rm pair}=\alpha$. Moreover $\log_2c_m/(m-2)\to\alpha$.

*Proof.* Each of the three quantities bounds $\alpha$ from above (QPG gluing plus $\chi(T^{\otimes m})\le2c_m$; QPG Thm 4; note Prop. 6.2), so all three are $\ge\alpha$. Conversely: $\mathrm{cat}_m=\Pi_{+Z^{\otimes m}}T^{\otimes m}$ and a Pauli projection sends stabilizer states to stabilizer states or $0$, so $c_m\le\chi(T^{\otimes m})$ and $\alpha_{\rm cat}\le\liminf_m\log_2\chi(T^{\otimes m})/(m-2)=\alpha$. $\alpha_{\rm code}\le\alpha_{\rm cat}$ because $k=1$ is cat. $\nu(T^{\otimes(b+1)})\le\chi(T^{\otimes b})$ (pure lifts) gives $\alpha_{\rm pair}\le\alpha$. Finally $g(n)=\log_2c_{n+2}$ is subadditive by gluing ($c_{n_1+n_2+2}\le c_{n_1+2}c_{n_2+2}$), so $g(n)/n\to\inf=\alpha_{\rm cat}$. $\square$

**Consequence.** "QPG is optimal in class (a)" (or (b), or (c)) is *equivalent* to $\alpha=\log_23/4$, i.e. to $\chi(T^{\otimes n})\ge3^{n/4}$ for every $n$, i.e. to $c_m\ge3^{(m-2)/4}$ for every $m$. That is an exponential lower bound on $\chi(T^{\otimes n})$ with the sharp constant, against a world record that is polynomial (about $n^2$, round 7). Every technique family catalogued in round 7 is capped far below that. So **no optimality theorem for these three classes is possible without solving the main lower-bound problem**. A meaningful "restricted class" has to restrict either (i) the node size (finite windows, which are finite statements) or (ii) the *shape of the decompositions* (symmetry, alignment). The rest of this report does both, and identifies the single structural statement (Conjecture G below) that the data point to.

### 2026-09-19, entry 2: code states collapse onto cat states and tensor powers

Write $C=L^\perp\subseteq\mathbb F_2^m$, $k=\dim L$, *gain* $g=m-2k$, $\ket{\hat C}=\sum_{x\in C}\omega^{\lvert x\rvert}\ket x$ (same as $\ket{\hat L}$). $k=0$ is $T^{\otimes m}$ (gain $m$), $L=\langle1^m\rangle$ is $\mathrm{cat}_m$ (gain $m-2$).

**Lemma C1 (pair contraction, Proved).** For coordinates $i\ne j$ let $H=\{x:x_i=x_j\}$ and contract qubits $i,j$ with the stabilizer bra $\bra{00}-i\bra{11}$. Then
$$(\bra{00}-i\bra{11})_{ij}\ket{\hat C}\ \propto\ \ket{\hat C'},\qquad C'=\pi_{ij}(C\cap H)\subseteq\mathbb F_2^{m-2},$$
with $\pi_{ij}$ deleting coordinates $i,j$. In particular $\chi(\hat C')\le\chi(\hat C)$.

*Proof.* The $x_i=x_j=0$ part contributes $\omega^{\lvert x'\rvert}$, the $x_i=x_j=1$ part $-i\,\omega^{\lvert x'\rvert+2}=\omega^{\lvert x'\rvert}$. So the output is $\sum_{x\in C\cap H}\omega^{\lvert\pi x\rvert}\ket{\pi x}$, and $\pi$ restricted to the subspace $C\cap H$ has fibres of constant size ($1$ or $2$). A stabilizer bra on some of the qubits maps stabilizer states to stabilizer states or $0$. $\square$

Bookkeeping, with $v=e_i+e_j$ (note that $C\subseteq H$ iff $v\in L$, and $\pi$ fails to be injective on $C\cap H$ iff $v\in C$):

| case | $\dim C'$ | $k'$ | gain $g'$ |
|---|---|---|---|
| $v\notin L$, $v\notin C$ | $m-k-1$ | $k-1$ | $g$ |
| $v\in L$, $v\notin C$ | $m-k$ | $k-2$ | $g+2$ |
| $v\in L\cap C$ | $m-k-1$ | $k-1$ | $g$ |
| $v\in C$, $v\notin L$ | $m-k-2$ | $k$ | $g-2$ |

Only the last case (the one that takes $\mathrm{cat}_m$ to $\mathrm{cat}_{m-2}$) loses gain.

**Theorem C2 (code collapse, Proved).** For every code with gain $g\ge1$,
$$\chi(\hat L)\ \ge\ \min\big(c_{g+2},\ \chi(T^{\otimes g})\big),$$
and both values are attained by codes of gain $g$ ($\mathrm{cat}_{g+2}$, and $(\ket{00}+i\ket{11})\otimes T^{\otimes g}$ with $L=\langle e_1+e_2\rangle$). Hence for every gain $g$ the best code-state rate is exactly $\min\big(\log_2c_{g+2},\log_2\chi(T^{\otimes g})\big)/g$: **code states are never better than the cat state or the plain tensor power with the same gain.**

*Proof.* If $k\ge2$, some $v=e_i+e_j$ is not in $C$: otherwise $C$ contains every weight-2 vector, so $C\supseteq E_m$ (the even-weight code) and $L\subseteq\langle1^m\rangle$, $k\le1$. Contract that pair (C1). By the table, $k$ drops by $1$ or $2$ and the gain does not decrease, while $\chi$ does not increase. Iterate until $k\le1$. If $k=0$ the state is $T^{\otimes m''}$ with $m''=$ current gain $\ge g$. If $k=1$, $L=\langle v\rangle$ and the state is $\mathrm{cat}_{\lvert v\rvert}\otimes T^{\otimes(m'-\lvert v\rvert)}$. If $\lvert v\rvert=m'$ this is $\mathrm{cat}_{m'}$ with gain $m'-2\ge g$. Otherwise take $i\in\mathrm{supp}\,v$, $j\notin\mathrm{supp}\,v$: then $e_i+e_j\notin C$ (it has inner product $1$ with $v$) and $e_i+e_j\notin L$, so one more contraction gives $T^{\otimes(m'-2)}$ at the same gain. Finish with monotonicity: $c_m$ is nondecreasing (note, Cor. 7.4) and so is $\chi(T^{\otimes n})$. $\square$

**Corollaries (Proved, resting on the computer-assisted exact values $\chi(T^{\otimes5})=6$ and $c_7=c_8=6$ of the note).**
1. With the known values, $\min(c_{g+2},\chi(T^{\otimes g}))=2,2,3,3,6,6$ for $g=1,\dots,6$, against the thresholds $3^{g/4}=1.32,1.73,2.28,3,3.95,5.20$. **No code state (any $k$, any $m$) with gain $g\le6$ beats QPG.** Gain $4$ ties only at rank $3$ ($\mathrm{cat}_6$).
2. This settles the round-12 question outright: every $k=2$, $m=10$ code has $\chi\ge6$. In particular the two products the search could not exclude need no search. By gluing, $\chi(\mathrm{cat}_a\otimes\mathrm{cat}_b)\ge c_{a+b-2}$ (contract one qubit of each factor with $\bra{\mathrm{cat}_2}$), so $\chi(\mathrm{cat}_6\otimes\mathrm{cat}_4)\ge c_8=6$ and $\chi(\mathrm{cat}_5\otimes\mathrm{cat}_5)\ge c_8=6$.
3. QPG's open question for codes ("is there $L$ with rate $<\log_23/4$?") is *equivalent* to: is there $m$ with $c_m<3^{(m-2)/4}$, or $n$ with $\chi(T^{\otimes n})<3^{n/4}$? The next undecided gains are $g=7$ (needs $c_9\ge7$ and $\chi(T^{\otimes7})\ge7$) and $g=8$ (needs $c_{10}\ge9$ and $\chi(T^{\otimes8})\ge9$).
4. Remark (Heuristic): in all known data $c_{g+2}\le\chi(T^{\otimes g})$ (the values are $2\le2,\ 2\le2,\ 3\le3,\ 3\le4,\ 6\le6,\ 6\le6$). If that holds in general, the code class *equals* the cat class gain by gain. I have no proof.

Sanity checks against round 12 (all consistent): $(3,3,1)$ has $m=7$, $g=3$, bound $3\le6$. $(a,1,1)\cong T^{\otimes a}$ has gain $a-2$ and bound $\min(c_a,\chi(T^{\otimes(a-2)}))\le\chi(T^{\otimes a})$. The SA table values $(6,2,0):3$ ($g=4$, bound $3$, tight) and $(8,2,0),(6,4,0),(6,2,2):6$ ($g=6$, bound $6$, tight).

### 2026-09-19, entry 3: hierarchy and finite windows

**Proposition H (Proved).** At every gain $b\ge1$,
$$\nu(T^{\otimes(b+1)})\ \le\ \min\big(c_{b+2},\ \chi(T^{\otimes b})\big)\ =\ \min_{L:\ \text{gain }b}\chi(\hat L).$$
So the Pauli-pair class dominates the code class, which by C2 is the cat class plus tensor powers. *Proof.* $(\bra T\otimes I)\mathrm{cat}_{b+2}\propto T^{\otimes(b+1)}$ (since $\bra TZ\ket T=0$), and pure lifts. $\square$

Known pair values: $\nu(T)=1$. $\nu(T^{\otimes2})=2$, because a unit is a stabilizer ray or two orthogonal Pauli-related rays (same unsigned Lagrangian); the unique rank-2 plane of $T^{\otimes2}$ contains only the rays $\ket{00}+i\ket{11}$ (Lagrangian $\{ZZ,XY,YX\}$) and $\ket{01}+\ket{10}$ (Lagrangian $\{ZZ,XX,YY\}$). $\nu(T^{\otimes3})=2$ from $\lceil\chi/2\rceil\le\nu\le\chi(T^{\otimes2})$. Also $\nu(T^{\otimes4})=\nu(T^{\otimes5})=3$, $\nu(T^{\otimes6})\in\{5,6\}$, $\nu(T^{\otimes7})=6$ (note and round 13).

**Finite-window theorem (Proved, conditional on the repo's computer-assisted exact values).** No node from any of the three classes with gain $\le6$ beats $\log_23/4$, and neither does any construction composed of such nodes (gluing trees, tensor products, iterated recursions), since the rate of a composite is a weighted average of node rates.

| gain $b$ | threshold $3^{b/4}$ | $\nu(T^{\otimes(b+1)})$ | $c_{b+2}$ | $\chi(T^{\otimes b})$ | best rate in the class |
|---|---|---|---|---|---|
| 1 | 1.32 | 2 | 2 | 2 | 1 |
| 2 | 1.73 | 2 | 2 | 2 | 0.5 |
| 3 | 2.28 | 3 | 3 | 3 | 0.528 |
| 4 | 3 | 3 | 3 | 4 | **0.396** |
| 5 | 3.95 | $\{5,6\}$ | 6 | 6 | $\ge0.464$ |
| 6 | 5.20 | 6 | 6 | 6 | 0.431 |
| 7 | 6.84 | $[6,9]$ | $[6,9]$ | $[6,9]$ | open |
| 8 | 9 | $[6,9]$ | $[6,9]$ | $[6,12]$ | open |

**Reduction of the next windows (Proved).** "QPG is optimal among nodes of gain $\le8$ in all three classes" holds if and only if $\nu(T^{\otimes8})\ge7$ and $\nu(T^{\otimes9})\ge9$. By H these two pair statements imply the cat and code statements ($c_9\ge7$, $\chi(T^{\otimes7})\ge7$, $c_{10}\ge9$, $\chi(T^{\otimes8})\ge9$). Since $\nu(T^{\otimes8})\ge\nu(T^{\otimes7})=6$, the $b=7$ question is exactly: is $\nu(T^{\otimes8})=6$?

Remark on the multi-input generalisation (Sketch): contracting $k$ check coordinates of $\hat L$ with $\bra T$ gives $T^{\otimes(m-k)}$, so code states sit inside the $k$-input lift class $\nu_k(\psi)=\min\{\chi(B):(\bra T^{\otimes k}\otimes I)B\propto\psi\}$, with recursion $\chi(T^{\otimes(n+b)})\le\nu_k(T^{\otimes(b+k)})\,\chi(T^{\otimes n})$. That class is universal too, by the same proof as U.

### 2026-09-19, entry 4: the projection method on $\mathrm{cat}_m$, what it gives and what it can never give

Every decomposition of $\mathrm{cat}_m$ can be projected by $\Pi_{+Z^{\otimes m}}$ without increasing the number of terms, so only Paulis commuting with $Z^{\otimes m}$, taken modulo $Z^{\otimes m}$, matter: $Q\propto X^aZ^b$ with $\lvert a\rvert=2j$ even, $A=\mathrm{supp}\,a$.

**Lemma P1 (Proved).** (i) If $Q$ anticommutes with $Z^{\otimes m}$ then $\chi(\Pi_{\epsilon Q}\mathrm{cat}_m)\ge c_m$, since $\Pi_{+Z^{\otimes m}}\Pi_{\epsilon Q}\mathrm{cat}_m=\tfrac12\mathrm{cat}_m$. Such Paulis are never cheap.
(ii) For even $\lvert a\rvert$,
$$\Pi_{\epsilon Q}\mathrm{cat}_m=\tfrac12\big(I+\epsilon\theta\,Z^b(S^\dagger)^{\otimes A}\big)\mathrm{cat}_m,$$
with $\theta$ a unit scalar. This holds because $X^a\,\mathrm{cat}_m=i^{j}(S^\dagger)^{\otimes A}\mathrm{cat}_m$, which follows from $\lvert x+a\rvert/2=\lvert x\rvert/2+j-\lvert x_A\rvert$ on even $x$. So a Pauli projection of $\mathrm{cat}_m$ is $\mathrm{cat}_m$ times a mask $h(x)=\tfrac12\big(1+\epsilon\theta(-1)^{b\cdot x}(-i)^{\lvert x_A\rvert}\big)$. The mask vanishes on a quarter of the support, equals $1$ on a quarter, and has modulus $2^{-1/2}$ on the other half, according to $\lvert x_A\rvert\bmod4$ and $b\cdot x$.
(iii) Special cases:
- $Z$-type, $\lvert b\rvert=s$: $\Pi_{\pm Z^b}\mathrm{cat}_m\cong\mathrm{cat}_s\otimes\mathrm{cat}_{m-s}$ (odd cats are Clifford images of cats: $X_1$ then $S_1$). Its rank $p_s$ satisfies $c_{m-2}\le p_s\le c_sc_{m-s}$, where the lower bound comes from gluing the two factors.
- $\Pi_{\pm Z_iZ_j}\mathrm{cat}_m$ and $\Pi_{-X_iX_j}\mathrm{cat}_m$ are (stabilizer on the pair) $\otimes\,\mathrm{cat}_{m-2}$, for example $\mathrm{cat}_m=(\ket{00}+i\ket{11})\otimes\mathrm{cat}^e_{m-2}+\omega(\ket{01}+\ket{10})\otimes\mathrm{cat}^o_{m-2}$. Rank exactly $c_{m-2}$.
- $\lvert A\rvert=4$, $b=0$: $\Pi_{-X^A}\mathrm{cat}_m=(\ket{0000}-\ket{1111})\otimes\mathrm{cat}^e_{m-4}+2^{-1/2}h\otimes\mathrm{cat}^o_{m-4}$, with $h=\sum_{\lvert y\rvert\ \mathrm{odd}}(-1)^{\lfloor\lvert y\rvert/2\rfloor}\ket y$ one of the 18 symmetric stabilizer states. Rank between $c_{m-4}$ and $2c_{m-4}$. (Hand-checked: the mask is $1,\tfrac{1-i}2,0,\tfrac{1+i}2,1$ at $\lvert x_A\rvert=0,\dots,4$.)
- In general, when $b\subseteq A$: $\Pi_Q\mathrm{cat}_m=u_e\otimes\mathrm{cat}^e_{m-2j}+u_o\otimes\mathrm{cat}^o_{m-2j}=\mathrm{glue}(U_Q,\mathrm{cat}_{m-2j+1})$ for a $(2j+1)$-qubit "piece" $U_Q$.

**Consequence 1: the plain recursion is additive (Proved).** $1+\min_Q\chi(\Pi_Q\mathrm{cat}_m)\le1+c_{m-2}$, so the projection recursion alone certifies at most $c_m\ge c_{m-2}+1$, i.e. linear growth. It is already non-sharp at $m=7$: it certifies at most $1+c_5=4<6=c_7$. This is the note's "the recursion gives only $\ge4$".

**Consequence 2: the vocabulary argument cannot stay inside the cat family (Proved in the form stated).** The multiplicative part of the note's method is the vocabulary lemma: every one of the $2^{m-1}-1$ signed stabilizers of every term must be cheap. Any Lagrangian on $N=m-1$ qubits contains Paulis of weight $\ge\delta N$ for a fixed $\delta>0$, because fewer than $2^N$ Paulis have weight below $\delta N$ once $H(\delta)+\delta\log_23<1$. So an asymptotic vocabulary proof has to decide cheapness of $Q$ of linear weight. By (ii) the projected targets are then $\mathrm{cat}_m\odot h$ with a mask on a linear-size block: pieces $U_Q$ of linear size glued to shorter cats, or (for $b\not\subseteq A$) sums of two such pieces. These objects are not cats. The family closed under the recursion is $\mathcal P=\{\Pi_GT^{\otimes m}:G\text{ a stabilizer group}\}$, all stabilizer-code projections of $T^{\otimes m}$, and the method needs rank lower bounds on the whole of $\mathcal P$. That is the "missing lemma". Its asymptotic form is again an exponential lower bound (Theorem U), so it cannot be supplied by a finite computation.

Where this leaves task (2): the method *can* be run asymptotically only relative to an assumption that fixes the ranks of glued pieces. The cleanest such assumption is the gluing statement of the next entry.

### 2026-09-19, entry 5: the one missing lemma is "gluing with $\mathrm{cat}_6$ is exact" (Conjecture G), proved for aligned decompositions

**Setup (Proved).** Write $\mathrm{cat}_6=\sum_{j=1}^3d_js_j$ (QPG). Split each term on the port qubit 6: $s_j=a_j\otimes\ket0+\lambda_jP_ja_j\otimes\ket1$, with $a_j\perp P_ja_j$ Pauli-related:
- $(\ket{0^5},\ket{1^5})$ with $P=X^{\otimes5}$;
- $(E^e_5,E^o_5)$ with $P=X_1$;
- $(K^e_5,K^o_5)$ with $P=Z_1X_1$, checked: $X_1K^e(y)=(-1)^{(\lvert y\rvert+1)/2}(-1)^{y_1}$.

Let $W_j:\mathbb C^2\to\mathbb C^{32}$, $W_j\ket0=a_j$, $W_j\ket1=-i\lambda_jP_ja_j$. Up to scale this is a Clifford encoding isometry: $a_j,P_ja_j$ span the code space of the index-2 subgroup of $L_{a_j}$ commuting with $P_j$. Then for every state $\psi$ on $n\ge1$ qubits (port = qubit 1),
$$\mathrm{glue}(\mathrm{cat}_6,\psi)=\sum_{j=1}^3d_j\,(W_j\otimes I)\psi,\qquad\text{so}\quad \mathrm{cat}_{m+4}=\sum_jd_j(W_j\otimes I)\mathrm{cat}_m,\quad T^{\otimes(n+4)}\propto\sum_jd_j(W_j\otimes I)T^{\otimes n}.$$
The ranges $R_j=\mathrm{span}(a_j,P_ja_j)$ are independent. As weight functions on $w=0..5$ the even vectors $\delta_0,E^e,K^e$ restrict on $w\in\{0,2,4\}$ to $(1,0,0),(1,1,1),(1,-1,1)$, determinant $2$. The odd vectors $\delta_5,E^o,K^o$ restrict on $w\in\{1,3,5\}$ to $(0,0,1),(1,1,1),(-1,1,-1)$, determinant $2$. So $R_1\oplus R_2\oplus R_3=\mathrm{Sym}^5$ (round 15's $V_5$). Equivalently, $R_1,R_2,R_3$ are the code spaces of the pair groups $\langle Z_kZ_l\rangle$, $\langle X_kX_l\rangle$, $\langle\pm Y_kY_l\rangle$ on the 5-block. These are exactly the "cheap pair classes" of the note.

Call a decomposition of $\mathrm{glue}(\mathrm{cat}_6,\psi)$ **aligned** if every term lies in some $R_j\otimes\mathbb C^{2^{n-1}}$, i.e. is stabilized by all $Z_kZ_l$, or all $X_kX_l$, or all $\pm Y_kY_l$ on the block.

**Theorem A (aligned optimality, Proved).** $\chi_{\rm aligned}\big(\mathrm{glue}(\mathrm{cat}_6,\psi)\big)=3\,\chi(\psi)$ for every $\psi$. In particular $\chi_{\rm aligned}(\mathrm{cat}_{m+4})=3c_m$ and $\chi_{\rm aligned}(T^{\otimes(n+4)})=3\chi(T^{\otimes n})$. So within aligned decompositions, at every level of the gluing tree, QPG's construction is exactly optimal.

*Proof.* For $\le$, the glued decomposition is aligned. For $\ge$, a stabilizer term $\sigma\in R_j\otimes\mathbb C^{N}$ is $(W_j\otimes I)t$ with $t=(W_j^{+}\otimes I)\sigma$ a stabilizer state, because $W_j^+$ is a Clifford followed by the stabilizer bra $\bra{0^4}$. Because the sum $\bigoplus_jR_j\otimes\mathbb C^N$ is direct, the $j$-th component of the identity reads $d_j(W_j\otimes I)\psi=\sum_{i\in I_j}e_i(W_j\otimes I)t_i$, and injectivity of $W_j$ gives $d_j\psi=\sum_{i\in I_j}e_it_i$. So $\lvert I_j\rvert\ge\chi(\psi)$ for each of the three $j$ (all $d_j\ne0$). $\square$

**Proposition S (G at rank one, Proved).** $\chi(\mathrm{glue}(\mathrm{cat}_6,s))=3$ for every stabilizer state $s$. *Proof.* $\le3$ by gluing. Contracting the non-port qubits with a stabilizer bra $\bra t$ commutes with the gluing, and for a suitable $t$ it leaves a nonzero one-qubit stabilizer state $q$ on the port, so $\chi\ge\chi(\mathrm{glue}(\mathrm{cat}_6,q))$. For $q=\ket0$ this is $\mathrm{cat}^e_5=\mathrm{cat}_5$, and for $q=\ket1$ it is $\mathrm{cat}^o_5\cong\mathrm{cat}_5$: rank 3. For $q=\ket0+\mu\ket1$, $\mu^4=1$, one gets $\sum_x\omega^{\lvert x\rvert}(-i\omega\mu)^{p(x)}\ket x$ with $-i\omega\mu=\omega^{2c-1}$. That equals $\sum_x\omega^{\lvert x\rvert+p(x)}\ket x$ up to the diagonal Clifford $i^{(c-1)p(x)}$, which is the gadget form of $\mathrm{cat}_6$: rank 3. $\square$

**Conjecture G (Conjecture).** $\chi(\mathrm{cat}_{m+4})=3\,\chi(\mathrm{cat}_m)$ for all $m\ge1$. Equivalently, optimal decompositions of $\mathrm{cat}_{m+4}$ gain nothing from non-aligned terms. Companion forms: $\chi(T^{\otimes(n+4)})=3\chi(T^{\otimes n})$ ($n\ge1$) and $\nu(T^{\otimes(b+5)})=3\nu(T^{\otimes(b+1)})$ ($b\ge0$). The upper bounds $\le$ are all proved (gluing, note Thm 6.4, and gluing on a non-contracted qubit of $B$).

Evidence, every exact value known:

| form | instances | status |
|---|---|---|
| $c_{m+4}=3c_m$ | $c_5,c_6,c_7,c_8=3,3,6,6=3\cdot(c_1,c_2,c_3,c_4)$ | 4 of 4 hold with equality |
| $\chi(T^{\otimes(n+4)})=3\chi(T^{\otimes n})$ | $n=1,2$: $6=3\cdot2$, $6=3\cdot2$ | 2 of 2 |
| $\nu(T^{\otimes(b+5)})=3\nu(T^{\otimes(b+1)})$ | $b=0$: $3=3\cdot1$; $b=2$: $6=3\cdot2$; $b=1$: $\nu(T^{\otimes6})\in\{5,6\}$ vs $6$ | 2 of 2, 1 undecided |
| rank-one $\psi$ | Prop. S | proved |
| aligned decompositions | Thm A | proved |
| symmetric models | round 15: $\chi=9$ for $\mathrm{cat}_{10}$ in $S_5\times S_5$, $\ge8$ for $\mathrm{cat}_9$ in $S_5\times S_4$ | consistent |

Consequences of G (Proved implications): $c_{4\ell+1}=c_{4\ell+2}=3^\ell$ and $c_{4\ell+3}=c_{4\ell+4}=2\cdot3^\ell$. Hence $c_9=c_{10}=9$ and $\alpha=\log_23/4$ exactly, i.e. QPG is optimal in all three classes. Also $c_{a+b-2}\ge\tfrac12c_ac_b$ for all $a,b$ (the ratio is $\tfrac12,\tfrac23,\tfrac34$ or $1$ depending on residues mod 4). This answers task (1). Plain super-multiplicativity $c_{a+b-2}\ge c_ac_b$ is false ($c_4=2<4=c_3^2$), $\kappa\le\tfrac12$ is forced by the data, and *any* $\kappa>0$ would already be an exponential lower bound, so this is not a shortcut.

**Why G is the right missing lemma for task (2).** G is a *direct-sum* statement for three Clifford-isometric copies $(W_j\otimes I)\mathrm{cat}_m$ with independent ranges. Theorem A proves it whenever no term straddles two ranges. The whole question of beating QPG through cats is therefore whether straddling terms help. Such terms are ones whose 5-block part is not in a single $R_j$. By entry 6 these are necessarily *not* $S_5$-symmetric on the block. (An earlier draft cited $(\ket0+i\ket1)^{\otimes5}$ as straddling. That was wrong: it lies in $R_3$.) For tensor rank the analogous direct-sum statement (Strassen's additivity conjecture) is false in general (Shitov), so G is a genuine conjecture about these specific states, not a formality.

**Task (3): where a failure must occur, and which ranks would have to be small.**
- The first open instances of G are $m=5$ ($c_9=9$?) and $m=6$ ($c_{10}=9$?). A violation at $m=6$, i.e. $c_{10}\le8$, is exactly the brief's top target and beats QPG ($0.375$). A violation at $m=5$ ($c_9\in\{7,8\}$) does not beat QPG by itself, but it would be the first instance of sharing between the three copies and would locate the mechanism.
- Any decomposition of $\mathrm{cat}_{10}$ with $\le8$ terms must be non-aligned for *every* choice of 5-block and port (Theorem A) and for every rank-3 decomposition of $\mathrm{cat}_6$ used to define the blocks.
- In the vocabulary language (rank 8 for $\mathrm{cat}_{10}$, cheap means projected rank $\le7$): the pair classes $\pm ZZ$, $-XX$ (rank $c_8=6$), $Z^b$ with $\lvert b\rvert\in\{4,6\}$ (rank $\chi(\mathrm{cat}_4\otimes\mathrm{cat}_6)=6$, since it lies between $c_8$ and $c_4c_6$) and the weight-4 classes $-X^A$ (rank $\le2c_6=6$) are certainly cheap. The undecided ones are $Z_i$ (cheap iff $c_9\le7$), $Z^b$ with $\lvert b\rvert\in\{3,7\}$ ($\chi(\mathrm{cat}_3\otimes\mathrm{cat}_7)\in[6,12]$) and $\lvert b\rvert=5$ ($\chi(\mathrm{cat}_5\otimes\mathrm{cat}_5)\in[6,9]$), plus the linear-weight $X$-type classes. If $c_9\ge8$ and both of these products have rank $\ge8$, then no term of a rank-8 decomposition of $\mathrm{cat}_{10}$ has an odd-weight $Z$-type stabilizer. Weights $s$ and $10-s$ have the same parity, so that constraint is well defined modulo $Z^{\otimes10}$. This is a real restriction on the vocabulary, but not by itself decisive.
- So a constructive search for $c_{10}\le8$ should look for decompositions whose terms have *no* odd-weight $Z$-stabilizers and straddle the $ZZ/XX/YY$ pair codes on every 5-block. **Correction (entry 6):** I first suggested using terms whose block parts are symmetric stabilizer states. That is wrong: *every* symmetric stabilizer state lies in a single $R_j$ (entry 6). Straddling terms must be non-symmetric on the block.

### 2026-09-19, entry 6: $\mathrm{Sym}^5$ is the direct sum of the three repetition codes, so one symmetric 5-block forces the factor 3

**Lemma R (Proved by hand).** On 5 qubits,
$$\mathrm{Sym}^5=\mathrm{Rep}_Z\oplus\mathrm{Rep}_X\oplus\mathrm{Rep}_Y,\qquad\mathrm{Rep}_P=\mathrm{span}\big(\ket{p_+}^{\otimes5},\ket{p_-}^{\otimes5}\big),$$
and each of the 18 $S_5$-invariant stabilizer rays (round 15, Prop. 1) lies in exactly one of the three codes, six in each. $\mathrm{Rep}_Z,\mathrm{Rep}_X,\mathrm{Rep}_Y$ are the ranges $R_1,R_2,R_3$ of entry 5. Hand check of the partition, writing vectors as weight functions on $w=0,\dots,5$:
- $\mathrm{Rep}_Z$: $\delta_0$, $\delta_5$, and the four GHZ rays $(1,\lambda)$.
- $\mathrm{Rep}_X$: $E^e$, $E^o$, $(1,1,1,1,1,1)=\ket{+}^{\otimes5}$, $(-1)^w=\ket-^{\otimes5}$ (up to sign), $(1,i,1,i,1,i)$ (the $c=1,d=1$ all-weight state) and $(1,-i,1,-i,1,-i)$ ($c=3,d=1$).
- $\mathrm{Rep}_Y$: $i^w=\ket{+i}^{\otimes5}$, $(-i)^w$, $K^e=\tfrac12(i^w+(-i)^w)$, $K^o$, $(-1)^{\binom w2}=\tfrac{1-i}2i^w+\tfrac{1+i}2(-i)^w$, and $(-1)^{\binom{w+1}2}=K^e+K^o$.

The sum is direct (determinants in entry 5, or: the six product states $\ket{p_\pm}^{\otimes5}$ are independent in the 6-dimensional $\mathrm{Sym}^5$).

**Lemma B (block lemma, Proved).** Let $\psi$ be a state on (5-block) $\otimes$ (rest) that is $S_5$-invariant on the block. Write it uniquely as $\psi=\sum_{P\in\{Z,X,Y\}}(\mathrm{Enc}_P\otimes I)\varphi_P$, with $\mathrm{Enc}_P:\ket0\mapsto\ket{p_+}^{\otimes5},\ket1\mapsto\ket{p_-}^{\otimes5}$ the Clifford repetition encoder. Then the least number of stabilizer terms, *each termwise $S_5$-invariant on the block*, whose span contains $\psi$ is exactly
$$\chi_{S_5\text{-block}}(\psi)=\chi(\varphi_Z)+\chi(\varphi_X)+\chi(\varphi_Y).$$
*Proof.* For $\le$: push optimal decompositions of the $\varphi_P$ through the encoders. For $\ge$: take a stabilizer term $\sigma$ that is invariant on the block. Its slices over computational basis states of the rest are invariant stabilizer states or $0$, and nonzero slices of a stabilizer state are pairwise Pauli-related. This follows by iterating the one-qubit fibre lemma, since slices of Pauli-related states are Pauli-related. By Lemma R each slice lies in some $\mathrm{Rep}_P$, and Pauli-related slices lie in the same one: $\mathrm{Rep}_Z$ states have $Z_1Z_2$ in their Lagrangian, $\mathrm{Rep}_X$ states have $X_2X_3$, $\mathrm{Rep}_Y$ states have $Y_2Y_3$, and these pairwise anticommute, so two codes cannot share an unsigned Lagrangian. So $\sigma\in\mathrm{Rep}_P\otimes\mathbb C^N$ for a single $P$, i.e. the decomposition is aligned, and the argument of Theorem A applies. (A ray invariant up to phase under $S_5$ is invariant as a vector, because the only other character is the sign and the antisymmetric part of $(\mathbb C^2)^{\otimes5}$ is $0$.) $\square$

**Theorem Y (Proved; uses only Lemma B and the QPG decomposition).**
$$\chi_{S_5\text{-block}}(\mathrm{cat}_{m+4})=3\,\chi(\mathrm{cat}_m),\qquad \chi_{S_5\text{-block}}(T^{\otimes(n+4)})=3\,\chi(T^{\otimes n})\quad(m,n\ge1),$$
where the right-hand sides are the *unrestricted* ranks and the block is any 5 of the qubits. (The unique components are $\varphi_{P_j}=d_jV_j\psi$ with $V_j$ a one-qubit Clifford, from $\mathrm{glue}(\mathrm{cat}_6,\psi)=\sum_jd_j(W_j\otimes I)\psi$ and $W_j=\mathrm{Enc}_{P_j}V_j$.)

Consequences:
1. The QPG step $c_{m+4}\le3c_m$ and the note's $\chi(T^{\otimes(n+4)})\le3\chi(T^{\otimes n})$ are **exactly optimal among decompositions in which some five qubits are termwise $S_5$-symmetric**. Any improvement must break $S_5$ symmetry of the terms on *every* 5-subset. This is the precise sense in which "$\mathrm{cat}_6$ is the last point before the mod-4 wall" (round 15). Blocks of size $\ge6$ are impossible (round 15, Thm 4), and a block of size 5 costs exactly the factor 3.
2. It sharpens round 15: in every model containing an $S_5$ block (in particular $S_5\times S_4$, $S_5\times S_3\times S_1$, $S_5\times S_5$) one has $\chi(\mathrm{cat}_9)=3c_5=9$ and $\chi(\mathrm{cat}_{10})=3c_6=9$ exactly. Round 15 had $\ge8$ for $S_5\times S_4$ by computer; the exact value is $9$. Likewise $\chi_{S_5\text{-block}}(T^{\otimes7})=9$ and $\chi_{S_5\text{-block}}(T^{\otimes8})=12$.
3. Beating QPG at $\mathrm{cat}_{10}$ (rank $\le8$), or getting $c_9\le8$, $\chi(T^{\otimes7})\le8$, $\chi(T^{\otimes8})\le11$, requires decompositions with no termwise-symmetric 5-block. Symmetry can then only be used in blocks of size $\le4$ (or via non-Young groups).
4. Conjecture G is equivalent to: *for $\mathrm{cat}_{m+4}$, forgetting the $S_5$-block constraint does not lower the rank.*

## Summary of claims

| # | claim | status |
|---|---|---|
| U | $\alpha_{\rm cat}=\alpha_{\rm code}=\alpha_{\rm pair}=\alpha$. "QPG optimal in class (a)/(b)/(c)" $\iff\chi(T^{\otimes n})\ge3^{n/4}$ for all $n$ (an exponential lower bound) | Proved |
| C2 | $\chi(\hat L)\ge\min(c_{g+2},\chi(T^{\otimes g}))$ at gain $g$, tight. Code states never beat the cat or the tensor power of equal gain | Proved |
| C2' | No code state of gain $\le6$ beats QPG. All $k=2$, $m=10$ codes have $\chi\ge6$, including $\mathrm{cat}_6\otimes\mathrm{cat}_4$ and $\mathrm{cat}_5\otimes\mathrm{cat}_5$ (by gluing to $\mathrm{cat}_8$) | Proved, given the note's computer-assisted $c_7=c_8=6$, $\chi(T^{\otimes5})=6$ |
| H | $\nu(T^{\otimes(b+1)})\le\min(c_{b+2},\chi(T^{\otimes b}))$. Pair class $b\le6$ does not beat QPG. Windows up to gain 8 $\iff\nu(T^{\otimes8})\ge7$ and $\nu(T^{\otimes9})\ge9$ | Proved (given the repo's exact $\nu$ values) |
| P1 | Pauli projections of $\mathrm{cat}_m$ are $\mathrm{cat}_m$ times a $\lvert x_A\rvert\bmod4$ mask. The plain recursion certifies $\le c_{m-2}+1$. An asymptotic vocabulary argument must leave the cat family | Proved |
| A, Y | $\mathrm{Sym}^5=\mathrm{Rep}_Z\oplus\mathrm{Rep}_X\oplus\mathrm{Rep}_Y$, every symmetric stabilizer state lies in one code, so $\chi_{S_5\text{-block}}(\mathrm{cat}_{m+4})=3c_m$ and $\chi_{S_5\text{-block}}(T^{\otimes(n+4)})=3\chi(T^{\otimes n})$ exactly. In particular $c_9=c_{10}=9$ in every model with an $S_5$ block | Proved |
| S | $\chi(\mathrm{glue}(\mathrm{cat}_6,s))=3$ for every stabilizer $s$ | Proved |
| G | $c_{m+4}=3c_m$ for all $m\ge1$ (and the $T$, $\nu$ companions). Implies $\alpha=\log_23/4$ and $c_{4\ell+1..4\ell+4}=3^\ell(1,1,2,2)$ | Conjecture (exact on all 4+2+2 known instances) |

## Small computations that would settle the next questions (not run, per the round's rule)

1. $c_9\ge7$ (and ideally $c_9=9$, the first instance of G): the cheap-set/vocabulary computation for $\mathrm{cat}_9$ at ranks 6 to 8, one level above the $\nu(T^{\otimes7})$ run. By Theorem Y, only decompositions with no symmetric 5-block need be searched.
2. $\nu(T^{\otimes8})\ge7$: closes gain 7 in all three classes at once (Prop. H).
3. For a constructive attack on $c_{10}\le8$: restrict the vocabulary to terms that are $S_5$-asymmetric on every 5-subset. By P1 and Theorem Y, those are the only terms that can help.

## Verdict

- **Best outcome:** a precise reduction plus two restricted-class theorems, and **no improvement of the exponent**.
  1. The classes asked about (cat gluing, code states, Pauli pairs) are *universal*: their infima equal the true exponent (Theorem U). So "QPG is optimal in the class" is literally the statement $\chi(T^{\otimes n})\ge3^{n/4}$ for all $n$, an exponential lower bound, beyond every known technique. No such theorem can be proved here, or by anyone without solving the main problem.
  2. Restricted theorems that *are* true:
     - code states reduce exactly to cat states or tensor powers at equal gain (C2). This answers QPG's code question structurally and closes round 12 by hand.
     - QPG's factor-3 step is exactly optimal among decompositions having one termwise-symmetric 5-block (Theorem Y). This follows from the observation $\mathrm{Sym}^5=\mathrm{Rep}_Z\oplus\mathrm{Rep}_X\oplus\mathrm{Rep}_Y$.
  3. The single missing lemma is Conjecture G, $c_{m+4}=3c_m$: "dropping the symmetric-block constraint never helps". It holds with equality in every known case. The first places it can fail are $c_9$ and $c_{10}$, and only through terms with no symmetric 5-block.
- **Status:** U, C2, H, P1, A/Y, S are Proved. G is a Conjecture.
- **Confidence:** that U, C2, Y are correct: 90%. That G holds at $m=5,6$ ($c_9=c_{10}=9$): 60%. That G holds for all $m$: 30%. That anything here beats $0.3963$: 0%, since this route bounds and does not construct.
