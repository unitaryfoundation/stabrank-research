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

- run 224: construction found and checked by hand. Proof in `README.md#02-proof-ladder`, card S47860 (proved). Draft PR 229. A fresh referee was started on S47860 with the statement, the proof and the cards S46460, S46461 and S46463 only.
- run 224: the referee returned Correct (`referees.md#03-referee-s47860`), with two wording points: the off-by-one in the card Description, and the range of $n$ in §7. Both are fixed. S47860 is refereed and S46463 refuted. S46464 has a History line saying the reduction is now vacuous in general.
- Outcome: the Friedrichs route to mixed LOWCAP is closed for general lists. A route to S46465 has to use the $T$ state, not only the geometry of $U_r$ and $V$.

# 02-proof-ladder

## Proof of S47860: ladder spans with exponentially small Friedrichs gap

Notation as in [[S46460]] and [[S46461]]. $|x\rangle$ is the computational ($Z$) basis state, and a set $x\subseteq[n]$ is identified with its indicator string, so $|x|$ is the Hamming weight. $K_r=\{x:|x|\le r\text{ or }|x|\ge n-r\}$, $H^\sigma_r=\mathrm{span}\{|x\rangle_\sigma:x\in K_r\}$, $U_r=H^X_r+H^Y_r+H^Z_r$. $P$ is the orthogonal projection onto $\mathrm{span}\{|x\rangle:x\notin K_r\}=(H^Z_r)^\perp$. For integers $a\le b$, $[a,b]=\{a,\dots,b\}$ (empty if $a>b$).

**Theorem.** Let $r\ge2$, $n\ge6r+6$ and $T=\lfloor(n-r-2)/2\rfloor\ge1$. There are $2T+2$ stabilizer states on $n$ qubits whose span $V$ satisfies $V\cap U_r=0$ and $\mu(U_r,V)\le2^{-2T}\le2^{-(n-r-3)}$.

### 1. The points

For $0\le t\le T$ and $i\in\{0,1\}$ put
$$p_{t,i}=\{2t+1+i\}\cup[2t+3,\,2t+r+2],\qquad q_{t,i}=\{2t+1+i\}\cup[2t+5,\,2t+r+2].$$
- All coordinates are at most $2T+r+2\le n$.
- $|p_{t,i}|=r+1$, and $|q_{t,i}|=r-1$ because $r\ge2$ gives $\{2t+3,2t+4\}\subseteq[2t+3,2t+r+2]$.
- Since $r+1<n-r$, each $p_{t,i}\notin K_r$ and each $q_{t,i}\in K_r$.
- The $p$'s are pairwise distinct: the least element $2t+1+i$ determines $(t,i)$, because every other element is at least $2t+3$. The same holds for the $q$'s. A $p$ never equals a $q$, since their weights differ.

**Flat identity.** $p_{t+1,0}\oplus p_{t+1,1}=\{2t+3,2t+4\}$, because both contain $[2t+5,2t+r+4]$. Hence, for $t<T$,
$$p_{t,i}\oplus p_{t+1,0}\oplus p_{t+1,1}=p_{t,i}\setminus\{2t+3,2t+4\}=q_{t,i}.$$

### 2. The generators

For $t<T$, let $a=p_{t,i}$, $u=a\oplus p_{t+1,0}$ and $w=a\oplus p_{t+1,1}$. By the flat identity, $a\oplus u\oplus w=q_{t,i}$. The four points $a,a\oplus u,a\oplus w,a\oplus u\oplus w$ are distinct, so they form an affine 2-flat. Put
$$g_{t,i}=\tfrac12\big(|p_{t,i}\rangle-|p_{t+1,0}\rangle-|p_{t+1,1}\rangle+|q_{t,i}\rangle\big).$$
This is the uniform superposition on the flat with phase $(-1)^{s_1+s_2}$, where $(s_1,s_2)$ are the coordinates of the point with respect to $u,w$. So it is a stabilizer state. For $t=T$ put $g_{T,i}=\frac1{\sqrt2}(|p_{T,i}\rangle+|q_{T,i}\rangle)$, a stabilizer state on the 1-flat $\{p_{T,i},q_{T,i}\}$. Let $V=\mathrm{span}\{g_{t,i}\}$. It is spanned by $2T+2$ stabilizer states.

### 3. Injectivity of $P$ on $V$

Let $u=\sum c_{t,i}g_{t,i}$. The outside points involved are the $p$'s, and the coefficients of $Pu$ are:
- at $p_{0,i}$: $\frac12c_{0,i}$;
- at $p_{t,j}$ with $1\le t\le T-1$: $\frac12c_{t,j}-\frac12(c_{t-1,0}+c_{t-1,1})$;
- at $p_{T,j}$: $\frac1{\sqrt2}c_{T,j}-\frac12(c_{T-1,0}+c_{T-1,1})$.

If $Pu=0$, these vanish layer by layer from $t=0$, so every $c_{t,i}=0$ and $u=0$. Hence $V\cap H^Z_r=0$. (Claim A)

### 4. The near-container vector

Take $c_{t,i}=2^t$ for $t<T$ and $c_{T,i}=\sqrt2\,2^{T-1}$, and let $v=\sum c_{t,i}g_{t,i}$. By the list in §3, the coefficient of $Pv$ vanishes at every $p_{t,j}$ with $t\ge1$, and equals $\frac12$ at $p_{0,0}$ and $p_{0,1}$. So $\|Pv\|^2=\frac12$. The inside part $(1-P)v$ has coefficient $c_{T,i}/\sqrt2$ at the distinct point $q_{T,i}$. Hence
$$\|v\|^2\ge\|(1-P)v\|^2\ge2\cdot\tfrac12c_{T,0}^2=2^{2T-1}.$$

### 5. $V\cap U_r=0$

**Container vectors in the $Z$ basis.** For $x,z\in\{0,1\}^n$:
- $\langle z|x\rangle_X=2^{-n/2}(-1)^{x\cdot z}$;
- $\langle z|x\rangle_Y=2^{-n/2}i^{|z|}(-1)^{x\cdot z}$, since $|x\rangle_Y=\bigotimes_j(|0\rangle+i(-1)^{x_j}|1\rangle)/\sqrt2$.

For $|x|\le r$, $(-1)^{x\cdot z}=\prod_{j\in x}(1-2z_j)$ is a multilinear polynomial of degree at most $r$. For $|x|\ge n-r$, $(-1)^{x\cdot z}=(-1)^{|z|}(-1)^{\bar x\cdot z}$ with $|\bar x|\le r$. So every $h\in H^X_r+H^Y_r$ has
$$\langle z|h\rangle=A(z)+(-1)^{|z|}B(z)+i^{|z|}C(z)+(-i)^{|z|}D(z),$$
with $A,B,C,D$ multilinear of degree at most $r$. On the class $|z|\equiv a\pmod 4$ this equals $G_a(z)=A+(-1)^aB+i^aC+(-i)^aD$, which is again multilinear of degree at most $r$.

**Argument.** Let $u\in V\cap U_r$ and write $u=h+h_Z$ with $h\in H^X_r+H^Y_r$, $h_Z\in H^Z_r$.
- $u$ is supported on the $p$'s (weight $r+1$) and the $q$'s (weight $r-1$).
- $h_Z$ vanishes off $K_r$.
- So $\langle z|h\rangle=0$ whenever $r+2\le|z|\le n-r-1$.

Fix $z_0$ with $|z_0|=r+1$ and let $a\equiv r+1\pmod 4$. Let $N=n-r-1$ be the number of zero coordinates of $z_0$, and for $y\in\{0,1\}^N$ let $z_0+y$ add ones on those coordinates. Then $Q(y)=G_a(z_0+y)$ is multilinear of degree at most $r$ in $y$.

By Minsky–Papert symmetrization, there is a univariate polynomial $g$ of degree at most $r$ with $g(j)=\binom Nj^{-1}\sum_{|y|=j}Q(y)$ for $0\le j\le N$. (A monomial $\prod_{l\in S}y_l$ averages to $\binom{j}{|S|}/\binom N{|S|}$, a polynomial of degree $|S|$ in $j$.)

For $j=4m$ with $1\le m\le M=\lfloor(n-2r-2)/4\rfloor$, every $z=z_0+y$ with $|y|=j$ has $|z|\equiv a\pmod4$ and $r+5\le|z|\le n-r-1$. So $Q(y)=\langle z|h\rangle=0$, and $g(4m)=0$. Since $n\ge6r+6$, $M\ge r+1>\deg g$, so $g\equiv0$, and $\langle z_0|h\rangle=Q(0)=g(0)=0$.

Also $\langle z_0|h_Z\rangle=0$ because $z_0\notin K_r$. So $u$ vanishes at every point of weight $r+1$, in particular at every $p$. Hence $Pu=0$, and Claim A gives $u=0$.

### 6. Conclusion

- Since $V\cap U_r=0$, $V'=V$ in the definition of $\mu$.
- Since $H^Z_r\subseteq U_r$, we have $U_r^\perp\subseteq(H^Z_r)^\perp$, so $\|P_{U_r^\perp}b\|\le\|Pb\|$.

With $b=v/\|v\|$:
$$\mu(U_r,V)\le\frac{\|Pv\|^2}{\|v\|^2}\le\frac{1/2}{2^{2T-1}}=2^{-2T},$$
and $2T\ge n-r-3$. $\square$

### 7. Consequence for FF

[[S46463]] asserts $\delta<0.1023$ and $k(n)\ge n^{1+c}$ such that, for large $n$, every $r\le n/30$ and every span of at most $k(n)$ stabilizer states has $\mu\ge2^{-\delta n}$.

Take $r=2$ and $n\ge60$, so that $r\le n/30$ and $n\ge6r+6$. The theorem gives a span of $2T+2\le n-r<k(n)$ stabilizer states with $\mu\le2^{-(n-5)}$. This is below $2^{-\delta n}$ as soon as $n>5/(1-\delta)$, so for all large $n$ whatever $\delta<1$ is. Hence FF is false, for every $\delta<1$.

The same holds at $r=\lfloor n/30\rfloor$, with $\mu\le2^{-(n-r-3)}$.
