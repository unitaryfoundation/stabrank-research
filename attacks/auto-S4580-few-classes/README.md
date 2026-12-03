# auto-S4580-few-classes (agent E, run 37, 2026-12-03)

**Card.** [[S4580]] (Q, priority high): is $\tau(V)\le2^{O(s^c)}$ for some $c<\frac12$, for every span $V$ of $s$ full-support phases, with $\tau$ as in [[S4547]]?

**Ids reserved.** S44940-S44979.

**Why this card.** S4580 reaches the goal through [[S40647]] → [[S39565]] → [[S41811]] → [[S41800]]. Known regimes are product phases ([[S4545]], polylogarithmic $\log_2\tau$) and entangled block-product phase spans. This round treats spans whose phases have few distinct classes ([[S4490]]), a regime that is not block-product.

**Method.**
- A phase of class $B$ is a full-support stabilizer state whose stabilizer group modulo phases is $\Lambda_B=\{(y,By)\}$. Every state with that Lagrangian is again a phase of class $B$.
- So the frame of [[S44860]] for a list of phases with at most $L$ classes is a phase basis. Its Gram floor $3/4$ bounds $\lambda^*$ of its span, and its size bounds the dimension.

**Expected result.** $\tau(V)\le\frac43(2L)^{3^{L-1}-1}s^{3^{L-1}}$, uniformly in $n$. This answers S4580 positively for spans with at most $(c-\delta)\log_3s$ classes.

## 01-few-classes

**Notation.**
- Functions on $\mathbb F_2^n$ carry $\langle f,g\rangle=\mathbb E_x\bar fg$. The map $J f=2^{-n/2}\sum_xf(x)|x\rangle$ is an isometry onto $(\mathbb C^2)^{\otimes n}$.
- A *phase* is $c\,\phi$ with $|c|=1$ and $\phi$ a normalised phase of [[S4490]]: $\phi(x)=i^{\sum_kc_kx_k}(-1)^{\sum_{k<l}d_{kl}x_kx_l}$. Its class is the symmetric $B$ with $B_{kk}=c_k\bmod2$ and $B_{kl}=d_{kl}$, and $\phi(x\oplus y)=\phi(x)\phi(y)(-1)^{x^TBy}$ ([[S4490]]).
- $J\phi$ is a full-support stabilizer state: $S$ gates, $Z$ gates and $CZ$ gates applied to $|{+}\rangle^{\otimes n}$.
- $L_\psi$ and $\mathcal B(\Lambda)$ are as in [[S44620]] and [[S44860]]. For Lagrangians, $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$, as in the Notation of the proof of S44860 (`attacks/auto-S43742-few-lagrangians/README.md#01-few-lagrangians`). Throughout, $s\ge1$. Write $\Lambda_B=\{(y,By):y\in\mathbb F_2^n\}\subset\mathbb F_2^{2n}$, in coordinates ($X$-part, $Z$-part). It is Lagrangian since $B$ is symmetric.

**Lemma 1.** A phase $p$ of class $B$ has $L_{Jp}=\Lambda_B$. Classes $B\ne B'$ give $\Lambda_B\ne\Lambda_{B'}$, and $D(\Lambda_B,\Lambda_{B'})=\mathrm{rank}(B+B')$.

*Proof.* Write $p=c\phi$. For $y\in\mathbb F_2^n$, the function $x\mapsto p(x\oplus y)$ equals $\phi(y)(-1)^{y^TBx}p(x)$. In terms of operators, $X^yJp=\phi(y)Z^{By}Jp$, so $Jp$ is an eigenvector of $Z^{By}X^y$ with eigenvalue $\phi(y)\in\{\pm1,\pm i\}$. A phase multiple of this Pauli fixes $Jp$, so $(y,By)\in L_{Jp}$. Thus $\Lambda_B\subseteq L_{Jp}$, and both have dimension $n$. Next, $\Lambda_B\cap\Lambda_{B'}=\{(y,By):(B+B')y=0\}$ has dimension $n-\mathrm{rank}(B+B')$. This gives the formula for $D$ and shows $\Lambda_B\ne\Lambda_{B'}$ when $B\ne B'$. $\square$

**Lemma 2.** Every unit stabilizer state $\psi$ with $L_\psi=\Lambda_B$ equals $Jp$ for some phase $p$ of class $B$.

*Proof.* Fix a normalised phase $\phi$ of class $B$. The $2^n$ functions $\phi\cdot(-1)^{u\cdot x}$, $u\in\mathbb F_2^n$, are phases of class $B$: the factor changes each $c_k$ by $2u_k$, which keeps $c_k\bmod2$. They are orthonormal. By Lemma 1 their images under $J$ are $2^n$ orthonormal elements of $\mathcal B(\Lambda_B)$, which is an orthonormal basis with $2^n$ rays ([[S44860]], Notation of its proof). So they exhaust $\mathcal B(\Lambda_B)$, and $\psi$ is one of them up to a unimodular scalar. $\square$

**Theorem.** Let $V$ be the span of phases $p_1,\dots,p_s$ on $\mathbb F_2^n$ whose classes take at most $L$ distinct values. Then $V\subseteq W$ for a space $W$ with a basis of phases, $\dim W\le(2L)^{3^{L-1}-1}s^{3^{L-1}}$ and $\lambda^*(W)>3/4$. Hence $\tau(V)\le\frac43(2L)^{3^{L-1}-1}s^{3^{L-1}}$, uniformly in $n$, with $\lambda^*$ as in [[S4540]] and $\tau$ as in [[S4547]].

*Proof.* By Lemma 1 the states $Jp_1,\dots,Jp_s$ have at most $L$ distinct Lagrangians, namely $\Lambda_{B_1},\dots,\Lambda_{B_m}$ for the distinct classes $B_1,\dots,B_m$. Apply [[S44860]] to them. Its proof (`attacks/auto-S43742-few-lagrangians/README.md#01-few-lagrangians`) builds $U$ as a union of classes $A_j\subseteq\mathcal B(\Lambda_{B_j})$. So every element of $U$ has Lagrangian $\Lambda_{B_j}$ for some $j$, and by Lemma 2 equals $Jq$ for a phase $q$ of class $B_j$. Let $P=\{J^{-1}u:u\in U\}$, a set of phases. Its Gram matrix for $\langle\cdot,\cdot\rangle$ is that of $U$, because $J$ is an isometry. By [[S44860]] its eigenvalues lie in $(3/4,5/4)$, so $P$ is linearly independent. Put $W=\mathrm{span}\,P$. Then $V\subseteq W$, $\dim W=|U|\le(2L)^{3^{L-1}-1}s^{3^{L-1}}$, and $\lambda^*(W)\ge\lambda_{\min}(G(P))>3/4$. Finally $\tau(V)\le\dim W/\lambda^*(W)$ by definition. $\square$

**Corollary.** Let $c>0$. If the classes of $p_1,\dots,p_s$ take at most $1+\log_3\big(s^c/\log_2(2s)\big)$ values, then $\tau(V)\le2^{1+2s^c}$. So S4580 has a positive answer, for every exponent $c>0$, on spans with at most $(c-o(1))\log_3s$ classes.

*Proof.* We may take $L$ to be the number of distinct classes, so $L\le s$. Then $\log_2\tau(V)\le\log_2\frac43+3^{L-1}\big(\log_2(2L)+\log_2s\big)\le1+3^{L-1}\cdot2\log_2(2s)\le1+2s^c$. $\square$

**Remarks.**
- *Scope.* The number of classes, not the block structure, is the parameter. Product phases ([[S4545]]) have diagonal classes and may have up to $\min(s,2^n)$ of them, so the two results are complementary.
- *What it does not give.* A general span of $s$ phases may have $s$ distinct classes, and the bound $s^{3^{s-1}}$ is useless there. S4580 itself stays open. The polynomial exponent $3^{L-1}$ is at least $3$ once $L\ge2$, so the theorem gives no capture exponent below $\frac52$ (the Dicke threshold quoted in [[S4580]]).
- NORM-BASED: the bound is a Gram floor on a superspace.

## Log

- 2026-12-03 claim opened.
- 2026-12-03 Lemmas 1-2, Theorem and Corollary written (section 01); card S44940.
- 2026-12-03 referee `referees.md#02-referee-s44940`: Correct, no required fixes. Optional fixes 1-3 applied:
  - (1) the property $U\subseteq\bigcup_j\mathcal B(\Lambda_j)$ used from the proof of S44860 is now recorded in S44860's Description;
  - (2) $s\ge1$ is noted;
  - (3) a pointer for $D$ on Lagrangians is added.

  Fix 4, the strict inequality, is left as is. S44940 refereed.
