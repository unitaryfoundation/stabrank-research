# SA_T for three-dimensional stabilizer spans (working file)

Goal: for every $n\ge1$ and every $W=\mathrm{span}(s_1,s_2,s_3)$ of three linearly independent $n$-qubit stabilizer states, $\mathrm{cap}_W(T^{\otimes n})\le3F^n$. With [[S41819]] this settles [[S41673]] for all $n\le8$ ($4F^8>1$).

Notation. $f(s)=|\langle s|T^{\otimes n}\rangle|^2$. For a signed abelian Pauli group $G$ without $-I$, $C(G)$ is its code space, of dimension $2^{n-\mathrm{rank}\,G}$. "Stabilizer state of $C$" means a stabilizer state lying in $C$, equivalently one whose group contains $G$.

## Lemma A (code bound)

Let $C$ be a stabilizer code of dimension $N=2^D$ and $W\subseteq C$. Then $\mathrm{cap}_W(T^{\otimes n})\le\mathrm{cap}_C(T^{\otimes n})\le\frac{N+1}2\max_{s\in C}f(s)\le\frac{N+1}2F^n$.

Proof. Let $\eta=P_CT^{\otimes n}$; then $\mathrm{cap}_C=\|\eta\|^2$ and $\langle s|T^{\otimes n}\rangle=\langle s|\eta\rangle$ for every stabilizer state $s$ of $C$. A Clifford unitary maps $C$ onto $(\mathbb C^2)^{\otimes D}\otimes|0^{n-D}\rangle$ and the stabilizer states of $C$ onto the $D$-qubit stabilizer states (tensored with $|0^{n-D}\rangle$). These form a projective 2-design of $\mathbb C^N$, so with $\mathbb E$ the uniform average over the $M$ stabilizer states of $C$,
$$\mathbb E|\langle s|\eta\rangle|^4=\frac{2\|\eta\|^4}{N(N+1)},\qquad\mathbb E|\langle s|\eta\rangle|^2=\frac{\|\eta\|^2}{N}.$$
Since $|\langle s|\eta\rangle|^4\le m\,|\langle s|\eta\rangle|^2$ with $m=\max_{s\in C}f(s)$, we get $2\|\eta\|^4/(N(N+1))\le m\|\eta\|^2/N$, i.e. $\|\eta\|^2\le\frac{N+1}2m$. The last step is [[S41819]] ($f\le F^n$). $\square$

## Lemma C (code capture; sharp)

Let $C$ be a stabilizer code of dimension $2^D$ on $n$ qubits, $G$ its signed group, of rank $r=n-D$. Then
$$\mathrm{cap}_C(T^{\otimes n})\le F^{\,n-D}=\xi^DF^n,\qquad\xi=1/F,$$
with equality for $C=(\mathbb C^2)^{\otimes D}\otimes|+\rangle^{\otimes(n-D)}$. For $D=0$ this is part 1 of [[S41819]].

Proof. $P_C=2^{-r}\sum_{g\in G}g$ and $|T\rangle\langle T|=\frac12(I+\rho X+\rho Y)$, $\rho=2^{-1/2}$, so $\langle T^{\otimes n}|\epsilon P|T^{\otimes n}\rangle=\epsilon\rho^{|P|}$ if $P\in\{I,X,Y\}^{\otimes n}$ and $0$ otherwise. Hence $\mathrm{cap}_C=2^{-r}\Phi(G)$ with
$$\Phi(G)=\sum_{\epsilon P\in G,\ P\in\{I,X,Y\}^{\otimes n}}\epsilon\,\rho^{|P|},$$
and the claim is $\Phi(G)\le(1+\rho)^r$, since $2^{-r}(1+\rho)^r=F^r$. Note $\Phi(G)\ge0$ for every such $G$, as $2^{-r}\Phi(G)$ is a capture. Induction on $r$; $r=0$ gives $\Phi=1$. Let $S\subseteq G$ be the elements with no $Z$ factor. Call qubit $j$ mixed if $S$ has an element with $X$ and one with $Y$ at $j$.

*No mixed qubit.* Pick $P_j\in\{X_j,Y_j\}$ with every element of $S$ in $\{I,P_j\}$ at $j$. Then $S$ is closed under products, so its unsigned part is a subgroup of $\langle P_1,\dots,P_n\rangle\cong\mathbb F_2^n$, of dimension $m\le r$. With $m$ pivot coordinates on which the projection is bijective, $\Phi(G)\le\sum_{x\in\bar S}\rho^{|x|}\le(1+\rho)^m\le(1+\rho)^r$.

*Qubit 1 mixed.* The map $\pi_1:G\to\{I,X,Y,Z\}$ (unsigned Pauli on qubit 1) is onto, and $G=G_I\sqcup G_X\sqcup G_Y\sqcup G_Z$ in cosets of $G_I$ (rank $r-2$). $\pm X_1\notin G$ (it anticommutes with $G_Y\ne\emptyset$), likewise $\pm Y_1$. Deleting qubit 1 maps $G_I\cup G_X$ injectively onto a signed abelian group $H_X$ on $n-1$ qubits of rank $r-1$ without $-I$; flipping the sign of the image of $G_X$ gives another such group $H_X'$; similarly $H_Y,H_Y'$ from $G_I\cup G_Y$. With $a,b,c$ the sums of $\epsilon\rho^{|Q|}$ over the reduced elements ($Q$ without $Z$) of $G_I,G_X,G_Y$:
$$\Phi(H_X)=a+b,\ \Phi(H_X')=a-b,\ \Phi(H_Y)=a+c,\ \Phi(H_Y')=a-c,\qquad\Phi(G)=a+\rho(b+c),$$
because $G_Z$ contributes $0$ and $G_X,G_Y$ carry one extra factor $\rho$. By induction the four values lie in $[0,M]$, $M=(1+\rho)^{r-1}$. So $b,c\le\min(a,M-a)$ and $\Phi(G)\le a+2\rho\min(a,M-a)\le(\tfrac12+\rho)M<(1+\rho)^r$ (the maximum over $a$ is at $a=M/2$, since $1+2\rho>0>1-2\rho$). $\square$

(The mixed case is the argument of Theorem 1.1 in `attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md`, applied to groups of any rank.)

**Corollary C1.** If $W$ is spanned by stabilizer states and $2^{D(W)}$ is the dimension of the smallest stabilizer code containing $W$ (the code of the signed intersection of the groups of a spanning set), then $\mathrm{cap}_W(T^{\otimes n})\le\xi^{D(W)}F^n$. So SA_T holds for $W$ whenever $\dim W\ge\xi^{D(W)}$, i.e. $D(W)\le\log_\xi\dim W\approx4.38\log_2\dim W$.

For $\dim W=3$: $\xi^6=2.5859<3<\xi^7=3.0296$, so every 3-dimensional span with $D(W)\le6$ satisfies SA_T. (Lemma A, $\frac{N+1}2$, is weaker for $D\ge3$ and is kept only as a remark.)

## Lemma B (projection onto a code)

Let $C$ be a stabilizer code and $s$ a stabilizer state. Then $P_Cs=\mu s'$ with $s'$ a stabilizer state of $C$ and $\mu=\langle s'|s\rangle$ (possibly $\mu=0$, then $s'$ is any stabilizer state of $C$).

Proof. $P_C=\prod_i\frac{I+g_i}2$ over generators $g_i$ of the group of $C$. For a stabilizer state $t$ and a Pauli $g$ (with sign, $g^2=I$): if $\pm g\in G(t)$ then $\frac{I+g}2t\in\{t,0\}$; otherwise $g$ anticommutes with some element of $G(t)$, and $\frac{I+g}2t=\frac1{\sqrt2}t_g$ where $t_g$ is the stabilizer state with group generated by $g$ and the elements of $G(t)$ that commute with $g$ (standard: $\|\frac{I+g}2t\|^2=\frac12(1+\langle t|g|t\rangle)=\frac12$ and $\frac{I+g}2t$ is fixed by that group). Applying the factors one at a time gives $P_Cs=c\,s'$ with $s'$ a stabilizer state fixed by every $g_i$, so $s'\in C$, and $c=\langle s'|P_Cs\rangle=\langle s'|s\rangle$. $\square$

## Case I: $W$ contains a two-dimensional stabilizer code

Equivalently, $W$ contains two stabilizer states $a,b$ with $|\langle a|b\rangle|^2=\frac12$, i.e. at distance $d=1$ (then $C=\mathrm{span}(a,b)$ is the code of $G(a)\cap G(b)$, of dimension 2).

Claim. Then $\mathrm{cap}_W(T^{\otimes n})<3F^n$.

Proof. $W$ is spanned by stabilizer states and $\dim W=3>\dim C$, so some stabilizer state $s\in W$ is not in $C$, and $W=C+\mathrm{span}(s)$. By Lemma B, $P_Cs=\mu s'$ with $s'$ a stabilizer state of $C$. As $C$ is a one-qubit code, it contains a stabilizer state $s''\perp s'$. Then $\langle s''|s\rangle=\langle s''|P_Cs\rangle=\mu\langle s''|s'\rangle=0$, so
$$W=\mathrm{span}(s'')\ \oplus\ \mathrm{span}(s',s)\qquad\text{(orthogonal sum)},$$
and $s',s$ are independent ($s\notin C$). Capture is additive over orthogonal sums, so by [[S41819]] ($f\le F^n$; and every two-dimensional stabilizer span captures strictly less than $2F^n$, Theorem 1.2 of its proof `attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md`; the card's Statement only says $\le$),
$$\mathrm{cap}_W=f(s'')+\mathrm{cap}_{\mathrm{span}(s',s)}<F^n+2F^n.\qquad\square$$

## Case II: $D(W)\le6$

Corollary C1: $\mathrm{cap}_W\le\xi^6F^n<2.59\,F^n$.

## Summary (Theorem 3D-partial)

Every 3-dimensional stabilizer span $W$ that contains two stabilizer states with $|\langle a|b\rangle|^2=\frac12$, or whose spanning states have a signed common stabilizer group of rank at least $n-6$, satisfies $\mathrm{cap}_W(T^{\otimes n})<3F^n$.

Consequences. (i) A counterexample to SA_T with $(n,\dim W)=(7,3)$ consists of three stabilizer states with no common stabilizer (only $I$ in the signed intersection of their groups) and pairwise overlaps of modulus $0$ or at most $\frac12$. (ii) Since $\mathrm{rank}(G_{12}\cap G_{13})\ge n-d_{12}-d_{13}$ inside $G(s_1)$, where $G_{ij}=G(s_i)\cap G(s_j)$ has rank $n-d_{ij}$ (and $|\langle s_i|s_j\rangle|^2=2^{-d_{ij}}$ when the states are not orthogonal), the open configurations satisfy $d_{ij}+d_{ik}\ge7$ at every vertex: at most one pair is within distance 3.

## Case III (open): $D(W)\ge7$ and no pair at distance 1

What fails. The perturbative bound $\mathrm{cap}_W\le c_{12}+(\sqrt{f_3}+\nu\sqrt{c_{12}})^2/(1-\nu^2)$ around the closest pair, with $\nu=\|P_{12}s_3\|$, starts from $c_{12}+f_3$ and the proved two-dimensional bounds of [[S41819]] ($c_{12}<2F^n$, and $<1.966F^n$ without top states) leave no room for the cross terms of order $2^{-d/2}$; the search of `sa_search.py` finds no 3-dimensional span without top states above $1.3F^n$ at $7\le n\le10$ (heuristic), which suggests the obstacle is the sharpness of the two-dimensional bounds, not the configurations. Gram conditioning alone cannot work either: at $D=3$, triples with no pair at distance 1 and no common stabilizer reach smallest Gram eigenvalue $0.124$ (`triples.py 3`).
