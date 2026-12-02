# auto-S42161-ball-cover-nullity

## Card

[[S42161]] (Q: can a Hamming-ball cover state be prepared from fewer than $1.6415K$ $T$ states), attacked for the goal [[S43105]] ($c_T\ge0.07$). Agent D, run 16, 2026-12-02. Reserved ids: S43230-S43269.

## Method

Stabilizer nullity $\nu$ (monotone under stabilizer maps, [[S42089]](1)) of states whose support contains a Hamming ball and is small. Aim: single outputs need about $K$ copies, so the ball-cover route ([[S42163]], [[S41822]], [[S42047]]) certifies at most about $0.023$. Then record exactly which loophole would still reach $0.07$.

## Log

- 2026-12-02 claim opened (PR 109).
- 2026-12-02 S43230-S43232 proved; one fresh-context referee (`referees.md#02-referee`): Correct, minor wording fixes applied (title hypothesis of S43230, $t\ge1$ in Lemma 3, scope of cancellation in Theorem 8(e)).

# 01-ball-cover-nullity

## Notation

$K$ qubits; $X^a|y\rangle=|y\oplus a\rangle$, $Z^b|y\rangle=(-1)^{b\cdot y}|y\rangle$. For a nonzero $\psi$ let $G(\psi)$ be the group of Pauli operators $\mu X^aZ^b$ ($\mu\in\{\pm1,\pm i\}$) with $\mu X^aZ^b\psi=\psi$, and $\nu(\psi)=K-\log_2|G(\psi)|$ (stabilizer nullity, as in [[S42089]]). An *output on $n$ copies* is, up to a nonzero scalar, the image of $|T\rangle^{\otimes n}$ under Clifford gates, stabilizer ancillas and Pauli postselections; [[S42089]](1) gives $\nu(\psi)\le n$ for every output on $n$ copies. $U=\mathrm{supp}\,\psi$, $B(c,t)=\{x:|x\oplus c|\le t\}$, $V(m,t)=\sum_{j=0}^{t}\binom mj$, $h$ the binary entropy.

## Lemma 1 (structure)

Let $A=\{a:\mu X^aZ^b\in G(\psi)\text{ for some }\mu,b\}$ and $G_Z=\{P\in G(\psi):P=\mu Z^b\}$. Then $A$ is a linear subspace of $\mathbb F_2^K$, $U\oplus a=U$ for every $a\in A$, and $|G(\psi)|=|A|\,|G_Z|$.

*Proof.* $(\mu X^aZ^b\psi)(x)=\mu(-1)^{b\cdot(x\oplus a)}\psi(x\oplus a)$, so $\mu X^aZ^b\psi=\psi$ forces $|\psi(x)|=|\psi(x\oplus a)|$, i.e. $U\oplus a=U$. The $X$-part of a product is the sum of the $X$-parts, so $a\mapsto$ (coset of $G_Z$) shows that $A$ is a subspace and that $G(\psi)\to A$ is a surjective homomorphism with kernel $G_Z$. $\square$

## Lemma 2 (a ball kills the $Z$-part)

If $U\supseteq B(c,t)$ with $t\ge1$, then $G_Z=\{I\}$ and $\nu(\psi)=K-\dim A$.

*Proof.* $\mu Z^b\psi=\psi$ means $\mu(-1)^{b\cdot x}=1$ for all $x\in U$. Taking $x=c$ and $x=c\oplus e_i$ gives $b_i=0$ for every $i$, so $b=0$ and then $\mu=1$. $\square$

## Lemma 3 (counting)

If $U\supseteq B(c,t)$ with $t\ge1$, then $|U|\ge2^{K-\nu}\,V(\nu,t)$ with $\nu=\nu(\psi)$.

*Proof.* By Lemmas 1 and 2, $U\supseteq c\oplus(B(0,t)+A)$ with $\dim A=K-\nu$. Let $\pi:\mathbb F_2^K\to\mathbb F_2^K/A$ be the quotient map. The images of $e_1,\dots,e_K$ span the quotient, which has dimension $\nu$; choose $i_1,\dots,i_\nu$ whose images form a basis. The sums of at most $t$ of $e_{i_1},\dots,e_{i_\nu}$ lie in $B(0,t)$ and have pairwise distinct images, so $|\pi(B(0,t))|\ge V(\nu,t)$, and $|B(0,t)+A|=|A|\,|\pi(B(0,t))|$. $\square$

## Lemma 4 (a decreasing profile)

Let $g(m)=2^{K-m}V(m,t)$ for $0\le m\le K$. Then $g(m+1)\le g(m)$, and $g(m+1)\le\frac34g(m)$ whenever $m\ge3t-1$.

*Proof.* Pascal gives $V(m+1,t)=V(m,t)+V(m,t-1)\le2V(m,t)$, which is the first claim. For $m\ge t$ and $1\le j\le t$, $\binom m{j-1}/\binom mj=j/(m-j+1)\le t/(m-t+1)=:q_m$, so $V(m,t-1)=\sum_{j=1}^t\binom m{j-1}\le q_mV(m,t)$ and $g(m+1)\le\frac{1+q_m}2g(m)$. For $m\ge3t-1$, $q_m\le\frac12$. $\square$

## Proposition 5 (nullity of ball-cover states)

Let $U\supseteq B(c,t)$, $t\ge1$, and $L=\log_{4/3}\big(|U|/V(K,t)\big)$. If $3t-1<K-L$, then $\nu(\psi)\ge K-L$.

*Proof.* Put $m_0=\max(\nu,3t-1)\le K$. By Lemma 3 and Lemma 4, $|U|\ge g(\nu)\ge g(m_0)\ge(4/3)^{K-m_0}g(K)=(4/3)^{K-m_0}V(K,t)$, so $K-m_0\le L$. If $\nu<3t-1$ this says $K-(3t-1)\le L$, against the hypothesis; so $\nu=m_0\ge K-L$. $\square$

## Corollary 6 (the states of S42163)

Let $\theta,\alpha,t_K,\beta=h(\alpha\theta)$ be as in [[S42163]] ($\alpha\theta=0.19735989\ldots$). For every even $K\ge274$ and every $\psi$ with $\langle x|\psi\rangle\ne0$ for all $|x|\le t_K$ and at most $2^{\beta K}$ nonzero amplitudes, $\nu(\psi)\ge K-1.21\log_2K-9$. Hence such a $\psi$ is an output on $n$ copies only if $n\ge K-1.21\log_2K-9$.

*Proof.* Put $\lambda=t_K/K$. Since $t_K\ge\alpha(\theta K-1)-1$, $\alpha\theta-\lambda\le(1+\alpha)/K=1.4601/K$, so for $K\ge274$, $\lambda\ge0.192$. By the mean value theorem and $h'(\xi)=\log_2\frac{1-\xi}\xi\le\log_2\frac{0.81}{0.19}<2.093$ on $[0.19,\frac12]$, $K\big(h(\alpha\theta)-h(\lambda)\big)\le1.4601\cdot2.093<3.06$. The binomial bound $\binom K{\lambda K}\ge(8K\lambda(1-\lambda))^{-1/2}2^{Kh(\lambda)}$ (MacWilliams and Sloane, Ch. 10, Lemma 7) with $8K\lambda(1-\lambda)\le2K$ gives $\log_2V(K,t_K)\ge Kh(\lambda)-\frac12\log_2(2K)$. Hence $\log_2(|U|/V(K,t_K))\le3.06+\frac12+\frac12\log_2K$ and, dividing by $\log_2\frac43=0.41503\ldots$, $L\le8.6+1.21\log_2K$. Finally $3t_K-1<3\alpha\theta K\le0.5921K$, and $K-0.5921K=0.4079K>8.6+1.21\log_2K$ for $K\ge274$, so Proposition 5 applies. The last sentence is [[S42089]](1). $\square$

## Proposition 7 (nullity of Dicke states)

Let $D^K_d=\sum_{|x|=d}|x\rangle$ with $K\ge2$ and $1\le d\le K-1$. Then $\nu(D^K_d)=K-1$ if $2d\ne K$, and $\nu(D^K_{K/2})=K-2$. So $D^K_d$ is an output on $n$ copies only if $n\ge K-2$.

*Proof.* $U$ is the layer $L_d=\{|x|=d\}$. $Z$-part: $\mu(-1)^{b\cdot x}=1$ on $L_d$. For $i\ne j$ there is $x\in L_d$ with $x_i=1$, $x_j=0$ (as $1\le d\le K-1$); swapping these two coordinates stays in $L_d$, so $b_i=b_j$. Hence $b\in\{0,1^K\}$; $b=1^K$ works with $\mu=(-1)^d$, so $|G_Z|=2$. $X$-part: $|x\oplus a|=d+|a|-2|x\wedge a|$. For $0<|a|<K$ the overlap $|x\wedge a|$ takes the values $\min(d,|a|)$ and $\max(0,d+|a|-K)$ on $L_d$, which differ because $1\le d,|a|\le K-1$; so $L_d\oplus a\ne L_d$. For $a=1^K$, $L_d\oplus a=L_{K-d}$, equal to $L_d$ iff $2d=K$, and then $X^{1^K}D^K_{K/2}=D^K_{K/2}$. By Lemma 1, $|G|=2|A|$ with $|A|=1$ or $2$. The last sentence is [[S42089]](1). $\square$

## Theorem 8 (the ball-cover family stays below 0.0287)

Let $A_0=0.02298134$ (the constant of [[S42163]]).

(a) If $\psi_K$ in [[S42161]] is a single output ($2^{o(K)}$ replaced by $1$) on $n_K\le\tau K+o(K)$ copies, then $\tau\ge1$ (Corollary 6), so [[S42164]] gives at most $c_T\ge A_0/\tau\le A_0$.

(b) If $T_{\rm post}$ in [[S41822]](3) counts single outputs, then $\tau_{\mathrm{Dicke}_2}\ge1$ (Proposition 7), so [[S41822]](3) gives at most $c_T\ge0.02298384$.

(c) If $\Lambda,c,(\delta_\lambda)$ satisfy the hypotheses of [[S42047]], then $c<A_0$. Indeed $h(\delta)<A_0$ forces $\delta<0.0025$ (as $h(0.0025)>0.0252$), so the at most five stabilizer values $\lambda\in\{0,\pm1,\pm i\}$ carry $\sum\delta_\lambda<0.0125<1-\alpha\theta$; some other $\lambda\in\Lambda$ exists, its rate is finite (else $h(\delta_\lambda)+c\,r(\lambda)<A_0$ fails), so $\lambda\in\mathbb Q(\zeta_8)$ and $r(\lambda)\ge1$ by [[S42052]](2),(3), whence $c<A_0/r(\lambda)\le A_0$.

(d) If [[S42084]] has a yes with $(\tau,\varepsilon)$ in which the summands of $\phi_{K,t_K}$ are supported in $B(0,t_K)$, then [[S42089]](3) gives $\tau\ge0.80264-3.152835\varepsilon$, and $(A_0-\varepsilon)/(0.80264-3.152835\varepsilon)$ decreases on $0\le\varepsilon\le A_0$ (its derivative has the sign of $3.152835A_0-0.80264<0$), so [[S42085]] gives at most $A_0/0.80264<0.02864$. (For $\varepsilon\ge A_0$ the ratio is at most $0$; for $0\le\varepsilon<A_0<0.3$ the hypothesis $\varepsilon<0.3$ of [[S42089]](3) holds, with $\psi=\phi_{K,t_K}$ and $w=t_K$.)

(e) Consequently none of (a)-(d) reaches $7/100$. Through [[S42164]], $c_T\ge0.07$ needs $\tau\le A_0/0.07=0.32830\ldots$ in [[S42161]]; by (a) and by [[S42089]](3) at $\varepsilon=0$ (a $\psi_K$ of [[S42161]] fills the whole top layer, and $\tau\ge0.80264$ if all summands lie in the ball), for all large $K$ the sums must have at least two summands and some summand must not be supported in $B(0,t_K)$ (for [[S42084]], whose state lies in the ball, such summands must also cancel outside it).
