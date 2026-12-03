# S42205 (DD'): the fat-point frame as a bosonic moment operator

Claim of agent E, ids S43540-S43579 (PR 114 holds S43500-S43539). Card attacked: [[S42205]] (Conjecture DD').

Plan. Each projector $\Pi_{s^{d+1}\cdot\mathrm{Sym}^{k-d-1}}$ is the spectral projector $\mathbf 1[n_s\ge d+1]$ of the occupation number of the mode $s$ on $\mathrm{Sym}^k$. Replace it by the normal-ordered moment $\binom{n_s}{d+1}$, which costs a factor $\binom k{d+1}=2^{O(d\log n)}$ at the DD' parameters, and write the sum over $s$ as a compression of the stabilizer moment operator $Q_t=\sum_s|s\rangle\langle s|^{\otimes t}$. For $t$ large compared with $n$ the vectors $s^{\otimes t}$ are nearly orthonormal, so DD' becomes a statement about one subspace of $\mathrm{Sym}^t$ and symmetrization.

Sections: 01-bosonic-sandwich (S43540), 02-riesz (S43541), 03-symmetrization-constant (S43542), 04-numerics, Log.

## Notation

$N=2^n$; $S_n$ is the set of $n$-qubit stabilizer states, one per ray; $\mathrm{Sym}^k\subseteq(\mathbb C^N)^{\otimes k}$ with orthogonal projector $P_k=\frac1{k!}\sum_{\pi\in S_k}\pi$. For $t\le k$ the symmetric product of $a\in\mathrm{Sym}^t$ and $b\in\mathrm{Sym}^{k-t}$ is $a\cdot b=P_k(a\otimes b)$, and $s^t=s^{\otimes t}$. Throughout $t=d+1$ and $k>d\ge1$, so $2\le t\le k$. As in [[S42205]], $\Sigma_{k,d}=\sum_{s\in S_n}\Pi_s$ with $\Pi_s$ the orthogonal projector onto $s^t\cdot\mathrm{Sym}^{k-t}$, $J_{k,d}=\sum_s s^t\cdot\mathrm{Sym}^{k-t}$ ([[S42200]]), and $\lambda_{k,d}$ is the least nonzero eigenvalue of $\Sigma_{k,d}$ on $\mathrm{Sym}^k$. For a positive semidefinite $A$, $\lambda^+(A)$ is its least nonzero eigenvalue.

$Q_t=\sum_{s\in S_n}|s^t\rangle\langle s^t|$ on $\mathrm{Sym}^t$ (the stabilizer moment operator, unnormalised), $V_t=\mathrm{span}\{s^t\}$, $P_{V_t}$ its orthogonal projector.

## 01-bosonic-sandwich

**Lemma 1.1.** Let $e$ be a unit vector of $\mathbb C^N$, $e_1=e,e_2,\dots,e_N$ an orthonormal basis, and for a multi-index $\alpha$ with $|\alpha|=k$ let $|\alpha\rangle$ be the unit vector proportional to $P_k(e_1^{\otimes\alpha_1}\otimes\cdots\otimes e_N^{\otimes\alpha_N})$. The $|\alpha\rangle$ form an orthonormal basis of $\mathrm{Sym}^k$, and $e^t\cdot\mathrm{Sym}^{k-t}=\mathrm{span}\{|\alpha\rangle:\alpha_1\ge t\}$.

*Proof.* The first claim is standard (distinct $\alpha$ give symmetrizations of disjoint sets of product basis vectors). For $|\beta|=k-t$, $e^t\cdot|\beta\rangle$ is a nonzero multiple of $|\beta+t\epsilon_1\rangle$, with $\epsilon_1$ the first unit multi-index, since $P_k(e_1^{\otimes t}\otimes P_{k-t}w)=P_k(e_1^{\otimes t}\otimes w)$ for every $w$. As $\beta$ runs over all multi-indices of degree $k-t$, $\beta+t\epsilon_1$ runs over all $\alpha$ with $\alpha_1\ge t$. $\square$

Let $n_e=\sum_{i=1}^k(|e\rangle\langle e|)_i$, acting on slot $i$, restricted to $\mathrm{Sym}^k$. Then $n_e|\alpha\rangle=\alpha_1|\alpha\rangle$, so Lemma 1.1 says $\Pi_s=\mathbf 1[n_s\ge t]$ (spectral projector).

**Lemma 1.2.** On $\mathrm{Sym}^k$, $\binom{n_e}t=\binom kt\,P_k\big((|e\rangle\langle e|)^{\otimes t}\otimes I^{\otimes(k-t)}\big)P_k$.

*Proof.* Let $X=\sum_{A\subseteq[k],|A|=t}(|e\rangle\langle e|)^{\otimes A}\otimes I^{\otimes([k]\setminus A)}$. On a product basis vector $e_{i_1}\otimes\cdots\otimes e_{i_k}$ with $m$ slots equal to $e_1$, $X$ acts as the scalar $\binom mt$. Every product vector in the expansion of $|\alpha\rangle$ has $m=\alpha_1$, so $X|\alpha\rangle=\binom{\alpha_1}t|\alpha\rangle$: $X=\binom{n_e}t$ on $\mathrm{Sym}^k$, and $X=P_kXP_k$ there because $X$ commutes with every permutation of the slots and so preserves $\mathrm{Sym}^k$. For each $A$, a permutation $\pi$ with $\pi(A)=\{1,\dots,t\}$ conjugates the $A$-term to the $\{1,\dots,t\}$-term, and $P_k\pi=\pi P_k=P_k$; so all $\binom kt$ terms of $P_kXP_k$ are equal. $\square$

**Proposition 1 (S43540).** Let $M_{k,t}=\sum_{s\in S_n}\binom{n_s}t=\binom kt\,P_k(Q_t\otimes I^{\otimes(k-t)})P_k$ on $\mathrm{Sym}^k$. Then
$$\Sigma_{k,d}\ \le\ M_{k,t}\ \le\ \tbinom kt\,\Sigma_{k,d},$$
both operators have kernel $J_{k,d}^\perp\cap\mathrm{Sym}^k$, and with $\mu_{k,t}=\lambda^+\big(P_k(Q_t\otimes I)P_k|_{\mathrm{Sym}^k}\big)$,
$$\mu_{k,t}\ \le\ \lambda_{k,d}\ \le\ \tbinom kt\,\mu_{k,t}.$$

*Proof.* The equality is Lemma 1.2 summed over $s$. For integers $0\le m\le k$, $\mathbf 1[m\ge t]\le\binom mt\le\binom kt\mathbf 1[m\ge t]$ ($\binom mt=0$ for $m<t$, $\ge1$ for $m\ge t$, and increasing in $m$). The spectrum of $n_s$ lies in $\{0,\dots,k\}$, so functional calculus gives $\Pi_s\le\binom{n_s}t\le\binom kt\Pi_s$ for each $s$; sum over $s$. If $0\le A\le B\le cA$ then $\ker A=\ker B$, and on the orthogonal complement $\lambda_{\min}(A)\le\lambda_{\min}(B)\le c\lambda_{\min}(A)$. The range of $\Sigma_{k,d}$, a sum of positive semidefinite operators, is the sum of their ranges, $J_{k,d}$. So $\lambda_{k,d}\le\lambda^+(M_{k,t})\le\binom kt\lambda_{k,d}$, and $\lambda^+(M_{k,t})=\binom kt\mu_{k,t}$; dividing the second inequality by $\binom kt$ gives $\mu_{k,t}\le\lambda_{k,d}$, and the first is $\lambda_{k,d}\le\binom kt\mu_{k,t}$. $\square$ (The card defines $Q_t$ on $(\mathbb C^N)^{\otimes t}$; it is supported on $\mathrm{Sym}^t$ since $(|s\rangle\langle s|)^{\otimes t}=|s^t\rangle\langle s^t|$, so the two readings give the same operator.)

In second quantisation $\binom{n_s}t=\frac1{t!}(a_s^\dagger)^ta_s^t$, so $\langle u|M_{k,t}|u\rangle=\frac1{t!}\sum_s\|a_s^tu\|^2$: the frame is, up to $\binom kt$, the sum of squared $t$-th directional derivatives along the stabilizer directions, and its kernel is the directional-degree space.

## 02-riesz

**Lemma 2.1.** Fix $s\in S_n$ and $1\le j\le n$. The number $N_j(n)$ of $s'\in S_n$ with $|\langle s|s'\rangle|^2=2^{-j}$ is at most $\binom nj_2\,2^{j(j+3)/2}$, where $\binom nj_2$ is the Gaussian binomial coefficient (number of $j$-dimensional subspaces of $\mathbb F_2^n$). Every other $s'\ne s$ has $\langle s|s'\rangle=0$.

*Proof.* A Clifford unitary $U$ with $U|0^n\rangle=s$ permutes $S_n$ and preserves overlaps, so take $s=|0^n\rangle$. By the normal form of stabilizer states (Dehaene and De Moor 2003; Van den Nest 2010), every $s'\in S_n$ is, up to a global phase, $2^{-j/2}\sum_{x\in A}i^{\ell(x)}(-1)^{q(x)}|x\rangle$ with $A$ an affine subspace of dimension $j$ and, in affine coordinates $y\in\mathbb F_2^j$ on $A$, $\ell$ a linear form and $q$ a quadratic polynomial over $\mathbb F_2$, both read as integers $0,1$. If $\langle0|s'\rangle\ne0$ then $0\in A$, so $A$ is a linear subspace, $|\langle0|s'\rangle|^2=2^{-j}$, and, fixing the global phase by a positive amplitude at $0$, $q(0)=0$. There are $\binom nj_2$ choices of $A$; with coordinates fixed on $A$ there are $2^j$ choices of $\ell$ and $2^{j(j+1)/2}$ of $q$ with $q(0)=0$. $j=0$ is $s'=s$. $\square$

The bound is an equality for every $n$ (referee report `referees.md#02-referee-s43541`, check 2: distinct $(\ell,q)$ give distinct rays, and every such phase is made by $S$ and $CZ$ gates on $H^{\otimes j}|0\rangle$); the computation of Section 04 finds $N_1,N_2,N_3=28,224,512$ at $n=3$, which is $7\cdot4$, $7\cdot32$, $1\cdot512$. Below, $R_t$ is defined with the bound $\binom nj_22^{j(j+3)/2}$ in place of $N_j$, as in the card; the two coincide.

**Proposition 2 (S43541).** Let $n\ge1$ and $t>2n$, and let $G^{(t)}$ be the Gram matrix of $\{s^{\otimes t}:s\in S_n\}$, $G^{(t)}_{ss'}=\langle s|s'\rangle^t$. Then
$$\|G^{(t)}-I\|\ \le\ R_t:=\sum_{j=1}^n\tbinom nj_2\,2^{j(j+3)/2}\,2^{-jt/2}\ \le\ \frac{6.93}{2^{t/2-n}-1}.$$
For $t\ge2n+10$, $R_t<0.224$; then the vectors $s^{\otimes t}$ are linearly independent, $\dim V_t=|S_n|$, and $(1-R_t)P_{V_t}\le Q_t\le(1+R_t)P_{V_t}$.

*Proof.* $G^{(t)}$ is Hermitian with unit diagonal. By Gershgorin every eigenvalue lies within $\max_s\sum_{s'\ne s}|\langle s|s'\rangle|^t=R_t$ of $1$ (Lemma 2.1; the row sum does not depend on $s$). The product formula $\binom nj_2=\prod_{i=0}^{j-1}\frac{2^{n-i}-1}{2^{j-i}-1}\le2^{j(n-j)}\prod_{m=1}^{j}(1-2^{-m})^{-1}$ and $\prod_{m\ge1}(1-2^{-m})^{-1}<3.463$ give $N_j\le3.463\cdot2^{jn-j(j-3)/2}\le6.926\cdot2^{jn}$, since $j(j-3)/2\ge-1$ for integers $j\ge1$. Summing the geometric series, $R_t\le6.926\sum_{j\ge1}2^{-j(t/2-n)}=6.926/(2^{t/2-n}-1)$; at $t/2-n\ge5$ this is at most $6.926/31<0.224$. With $B:\mathbb C^{S_n}\to\mathrm{Sym}^t$, $Be_s=s^{\otimes t}$, we have $G=B^\dagger B$ and $Q_t=BB^\dagger$; $G$ invertible makes $B$ injective, and $BB^\dagger$ has the same nonzero spectrum as $B^\dagger B$, inside $[1-R_t,1+R_t]$, with range $V_t$. $\square$

So in the DD' regime ($t=d+1$ polynomially larger than $n$) the stabilizer moment operator is, up to a factor $1\pm R_t$, the projector onto a subspace with the orthonormal-like basis $\{s^{\otimes t}\}$. The threshold $2n+10$ is not sharp: at $n=3$ the Gram matrix is invertible from $t=7$ and $R_t<\frac14$ from $t=14$ (Section 04).

## 03-symmetrization-constant

Let $\kappa_{k,t}=\lambda^+\big(P_k(P_{V_t}\otimes I^{\otimes(k-t)})P_k|_{\mathrm{Sym}^k}\big)$.

**Proposition 3 (S43542).** Let $n\ge1$, $k>d\ge1$, $t=d+1\ge2n+10$, and $R_t<0.224$ as in Proposition 2.

1. $P_k(P_{V_t}\otimes I)P_k$ has kernel $J_{k,d}^\perp\cap\mathrm{Sym}^k$ on $\mathrm{Sym}^k$, and $(1-R_t)\,\kappa_{k,t}\le\lambda_{k,d}\le(1+R_t)\binom kt\,\kappa_{k,t}$.
2. $\kappa_{k,t}=\min\{\|(P_{V_t}\otimes I)u\|^2:\ u\in J_{k,d},\ \|u\|=1\}$, and $\kappa_{k,t}^{-1}=\max_{u\in J_{k,d},\|u\|=1}\ \min\{\|v\|^2:\ v\in V_t\otimes\mathrm{Sym}^{k-t},\ P_kv=u\}$.
3. For every unit vector $\phi$ with $\chi(\phi)\le\lfloor(k-1)/d\rfloor$: $\kappa_{k,t}\le\|P_{V_t}\phi^{\otimes t}\|^2\le(1-R_t)^{-1}\sum_{s\in S_n}|\langle s|\phi\rangle|^{2t}$.

*Proof.* (1) By Proposition 2, $(1-R_t)P_{V_t}\le Q_t\le(1+R_t)P_{V_t}$; this holds on all of $(\mathbb C^N)^{\otimes t}$, since both sides vanish on $V_t^\perp$. Tensoring with $I$ and compressing by $P_k$ preserves these inequalities, so $(1-R_t)K\le P_k(Q_t\otimes I)P_k\le(1+R_t)K$ with $K=P_k(P_{V_t}\otimes I)P_k$. As in the proof of Proposition 1 the two operators have the same kernel, which is $\ker M_{k,t}=J_{k,d}^\perp\cap\mathrm{Sym}^k$, and $(1-R_t)\kappa_{k,t}\le\mu_{k,t}\le(1+R_t)\kappa_{k,t}$. Combine with $\mu_{k,t}\le\lambda_{k,d}\le\binom kt\mu_{k,t}$.

(2) Since $P_k\pi=\pi P_k=P_k$ for every permutation $\pi$ of the last $k-t$ slots, $P_k(I\otimes P_{k-t})=(I\otimes P_{k-t})P_k=P_k$, so $K=P_k\Pi'P_k$ with $\Pi'=P_{V_t}\otimes P_{k-t}$ the projector onto $V_t\otimes\mathrm{Sym}^{k-t}$. Let $A=P_k|_{V_t\otimes\mathrm{Sym}^{k-t}}$, a map into $\mathrm{Sym}^k$; then $K=AA^\dagger$, with $A^\dagger u=\Pi'u=(P_{V_t}\otimes I)u$ for $u\in\mathrm{Sym}^k$. The range of $A$ is spanned by the $P_k(s^{\otimes t}\otimes y)=s^t\cdot y$, so it is $J_{k,d}$. Hence $\kappa_{k,t}=\sigma_{\min}^+(A)^2=\min_{u\in J,\|u\|=1}\|A^\dagger u\|^2$, and $\sigma^+_{\min}(A)^{-1}$ is the norm of the Moore-Penrose inverse of $A$, whose value at $u$ is the least-norm preimage.

(3) Write $\phi=\sum_{i=1}^rc_is_i$ with $r=\chi(\phi)\le(k-1)/d$. Expanding $\phi^{\otimes k}$ over words in $\{1,\dots,r\}^k$, every word has a letter used at least $\lceil k/r\rceil\ge d+1=t$ times, because $k/r\ge k d/(k-1)>d$; the symmetrization of that word's product vector is $s_i^t\cdot y\in J_{k,d}$. As $\phi^{\otimes k}=P_k\phi^{\otimes k}$, $\phi^{\otimes k}\in J_{k,d}$ (this is the pigeonhole of [[S42200]] used in [[S42134]]). By (2), $\kappa_{k,t}\le\|(P_{V_t}\otimes I)\phi^{\otimes k}\|^2=\|P_{V_t}\phi^{\otimes t}\|^2$. Finally $P_{V_t}\le(1-R_t)^{-1}Q_t$ and $\langle\phi^{\otimes t}|Q_t|\phi^{\otimes t}\rangle=\sum_s|\langle s|\phi\rangle|^{2t}$. $\square$

**Consequence for DD'.** At the parameters of [[S42205]] ($k=\lceil n^C\rceil$, $d=\lfloor k/n^{2+\epsilon}\rfloor$, $C>3$, $0<\epsilon<C-3$) we have $t=d+1\ge k/n^{2+\epsilon}\ge n^{C-2-\epsilon}$ with $C-2-\epsilon>1$, so $t\ge2n+10$ for large $n$, and $\log_2\binom kt\le t\log_2(ek/t)=O(t\log n)=o(nt)$. By Proposition 3(1), for every $c<\theta$:

- if $\kappa_{k,d+1}\ge2^{-c'n(d+1)}$ for some $c'<c$ and all large $n$, then $\lambda_{k,d}\ge0.776\cdot2^{-c'n(d+1)}\ge2^{-cn(d+1)}$ for large $n$;
- if $\lambda_{k,d}\ge2^{-cn(d+1)}$, then $\kappa_{k,d+1}\ge2^{-cn(d+1)}/(1.224\binom kt)\ge2^{-c''n(d+1)}$ for every $c''>c$ and large $n$.

So DD' is equivalent to the same statement with $\lambda_{k,d}$ replaced by $\kappa_{k,d+1}$: every unit $u\in J_{k,d}$ keeps a fraction $2^{-cn(d+1)}$ of its norm squared in $V_{d+1}\otimes(\mathbb C^N)^{\otimes(k-d-1)}$, equivalently has a preimage $v=\sum_ss^{\otimes t}\otimes w_s$ under symmetrization with $\sum_s\|w_s\|^2\le2^{cn(d+1)}/(1-R_t)$ (Riesz bound of Proposition 2). The factor $\binom k{d+1}$ that appears in [[S42134]] disappears in this form, and Proposition 3(3) is the same test-vector bound without it.

The equivalence also isolates what is open. Nothing here bounds $\kappa$ from below: the subspaces $s^t\cdot\mathrm{Sym}^{k-t}$ overlap heavily when $k\ge2t$ (both $s^t\cdot\mathrm{Sym}^{k-t}$ and $s'^t\cdot\mathrm{Sym}^{k-t}$ contain $s^t\cdot s'^t\cdot\mathrm{Sym}^{k-2t}$), so the frame is highly redundant, and the near-orthogonality of the $s^{\otimes t}$ does not pass to the frame.

## 04-numerics

Program `bosonic_check.py` (Bombieri coordinates on $\mathrm{Sym}^k(\mathbb C^N)$; stabilizer states by breadth-first search over $H$, $S$, CNOT), run through `scripts/run_capped.py --gib 2`; peak memory 0.22 GiB. Floating point (numpy `eigvalsh`), tolerance $10^{-9}$ relative for "nonzero"; the minima of $M-\Sigma$ and $\binom kt\Sigma-M$ were never below $-2\cdot10^{-13}$.

`gram n 24`: overlap counts from $|0^n\rangle$ ($n=2$: $12,32$ at $j=1,2$; $n=3$: $28,224,512$), equal to $\binom nj_22^{j(j+3)/2}$. Gram matrix of $\{s^{\otimes t}\}$:

| $n$ | invertible from | $\lambda_{\min}\ge\frac12$ from | Gershgorin $R_t<\frac14$ from | $R_t$ at $t=2n+10$ |
|---|---|---|---|---|
| 2 | $t=6$ | $t=7$ | $t=12$ | $0.0957$ ($t=14$) |
| 3 | $t=7$ | $t=9$ | $t=14$ | $0.1128$ ($t=16$) |

`frame n t k ...`: $\Sigma\le M\le\binom kt\Sigma$ and $\mu\le\lambda\le\binom kt\mu$ hold in every case below.

| $n$ | $t$ | $k$ | $\lambda_{k,d}$ | $\mu_{k,t}$ | $\binom kt$ | $\kappa_{k,t}$ | $\|P_{V_t}T^{\otimes t}\|^2$ |
|---|---|---|---|---|---|---|---|
| 1 | 12 | 13 | 0.8125 | 0.06345 | 13 | 0.06250 | 0.2950 |
| 1 | 12 | 24 | 3.000 | 0.1077 | 2704156 | 0.1094 | 0.2950 |
| 1 | 12 | 40 | 3.104 | 0.1569 | $5.6\cdot10^9$ | 0.1608 | 0.2950 |
| 1 | 16 | 17 | 0.875 | 0.05187 | 17 | 0.05147 | 0.1581 |
| 1 | 16 | 20 | 0.875 | 0.005689 | 4845 | 0.005677 | 0.1581 |
| 1 | 16 | 48 | 3.009 | 0.05451 | $2.3\cdot10^{12}$ | 0.05460 | 0.1581 |
| 2 | 6 | 9 | 1.875 | 0.3237 | 84 | 0.5 | 0.6953 |
| 2 | 8 | 12 | 2.491 | 0.05458 | 495 | 0.07273 | 0.3232 |
| 2 | 10 | 12 | 0.2874 | 0.004381 | 66 | 0.004159 | 0.1646 |

At $n=1$, $t\ge12=2n+10$, $\mu/\kappa$ stays within $1\pm R_t$ ($R_{12}=0.0625$, $R_{16}=0.0156$), and Proposition 3(3) with $\phi=T$ (rank $2\le\lfloor(k-1)/d\rfloor$ for $k=24,40,48$) holds. Neither side of the sandwich is tight in general: $\lambda\approx\binom kt\mu$ at $(n,t,k)=(1,12,13),(2,10,12)$, while $\lambda\approx55\mu$ against $\binom kt\approx2\cdot10^{12}$ at $(1,16,48)$. At the DD' parameters the loss $\binom kt$ is $2^{o(nt)}$, which is all the equivalence of Section 03 needs.

## Log

- 2026-12-02 claim opened (PR 115); ids moved from S43500 to S43540 after PR 114 took S43500-S43539.
- 2026-12-02 Sections 01-04 written; numerics as above.
- 2026-12-02 one fresh referee per card (`referees.md#01-referee-s43540`, `referees.md#02-referee-s43541`, `referees.md#03-referee-s43542`), each Correct with minor remarks; remarks folded in (explicit division by $\binom kt$, $X$ commutes with slot permutations, one definition of $R_t$, sandwich on the full tensor space). S43540-S43542 refereed.
