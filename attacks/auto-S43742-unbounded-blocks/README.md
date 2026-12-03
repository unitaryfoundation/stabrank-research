# auto-S43742-unbounded-blocks (agent E, run 35, 2026-12-03)

**Card.** [[S43742]] (Conj HF): every span of $t$ stabilizer states lies in the span of at most $At^C$ unit stabilizer states with Gram $\lambda_{\min}\ge1/(At^C)$.

**Ids reserved.** S44820-S44859.

**Why this card.** HF reaches the goal through S43743 → S42120 → [[S41800]]. [[S44460]] proves HF for block-product lists with linearly independent letters on each block, with the list as its own frame, but its exponent $C_b$ depends on the block size $b$. The block size enters only through the least Gram eigenvalue of the letters on a block, and [[S44621]] bounds that eigenvalue below by a function of the number of letters alone, uniformly in the number of qubits.

**Method.**
1. Combine [[S44460]](part 1) with [[S44621]](1): the exponent depends only on the largest number $L$ of distinct letters on a block, not on block sizes.
2. Lower bound on the self-frame exponent: grids of words over the letters of the chain [[S44580]] force $C\ge\log_L(2^L-1)$.

## 01-unbounded-blocks

**Setting.** $\mathfrak B=\{B_1,\dots,B_N\}$ is a partition of $[n]$ into nonempty blocks of any sizes. $s_1,\dots,s_k$ ($k\ge1$) are pairwise non-proportional unit stabilizer states, each equal up to a phase to $\bigotimes_js_{i,j}$ with $s_{i,j}$ a unit stabilizer state on $B_j$. On block $j$ let $e_{j,1},\dots,e_{j,L_j}$ be unit representatives of the distinct rays among $s_{1,j},\dots,s_{k,j}$, assumed linearly independent, and $L=\max(2,\max_jL_j)$. $c(\cdot)$ is the floor of [[S44621]]: $c(1)=1$, $c(q)=\frac12q^{-5q/2}2^{-6q\log_2(2q)(2q)^{q(q-1)}}$ for $q\ge2$.

**Theorem.** Put $C_L=1+\log_2L+2\log_2(1/c(L))$. For every Clifford $F$:
1. the Gram matrix of $(Fs_1,\dots,Fs_k)$ has least eigenvalue at least $k^{-C_L}$;
2. every $v\in V=\mathrm{span}\{Fs_i\}$ has $\xi(v)\le k^{1+C_L}\|v\|^2$, and $\tau_{\rm stab}(V)\le k^{1+C_L}$ ([[S40887]]).

None of these bounds depends on $n$ or on the block sizes.

**Proof.**
- $F$ is unitary, so it does not change the Gram matrix; take $F=I$.
- Write $s_i=\theta_i\bigotimes_je_{j,x_i(j)}$ with $|\theta_i|=1$. Non-proportional states have distinct words $x_i$, so the Gram matrix of $(s_i)$ is $D^*KD$, with $D=\mathrm{diag}(\theta_i)$ and $K$ the principal submatrix of $\bigotimes_jg_j$ on $S=\{x_1,\dots,x_k\}$, $g_j$ the Gram matrix of $(e_{j,a})_a$. It has the eigenvalues of $K$.
- $(e_{j,a})_a$ is a linearly independent list of $L_j$ unit stabilizer states, so $\mu_j=\lambda_{\min}(g_j)\ge c(L_j)$ by [[S44621]](1). The function $c$ is decreasing ($c(1)=1>c(2)$, and every factor of $c(q)$ decreases for $q\ge2$), so $\mu_j\ge c(L)$.
- [[S44460]] (first paragraph of its Statement, for the Hilbert spaces $H_j=(\mathbb C^2)^{\otimes B_j}$ and the letters $e_{j,a}$) holds with $C=\max_j(1+\log_2L_j+2\log_2(1/\mu_j))\le C_L$. Its condition is a lower bound on $C$, so $C_L$ is admissible too: $\lambda_{\min}(K)\ge k^{-C_L}$.
- Item 2: for $v=\sum_ic_is_i$, $\xi(v)\le\|c\|_1^2$ by the definition of extent ([[S2301]]), $\|c\|_1^2\le k\|c\|^2$, and $\|c\|^2\le\|v\|^2/\lambda_{\min}\le k^{C_L}\|v\|^2$. The list is a stabilizer basis of $V$, so $\tau_{\rm stab}(V)\le\dim V/\lambda_{\min}\le k\cdot k^{C_L}$. $\square$

**Proposition (the self-frame exponent must grow with $L$).** For every $L\ge2$ and $m\ge1$ there is such a list with $L$ letters on each of $m$ blocks of $L$ qubits, $k=L^m$ states, and Gram least eigenvalue at most $k^{-\log_L(2^L-1)}$. So any bound $\lambda_{\min}\ge A^{-1}k^{-C}$ valid for all block-product lists with at most $L$ independent letters per block needs $C\ge\log_L(2^L-1)\ge(L-1)/\log_2L$.

**Proof.**
- Let $e_0,\dots,e_{L-1}$ be the list of [[S44580]] with $N=L$: linearly independent $L$-qubit product stabilizer states whose Gram matrix $G$ has $\lambda_{\min}(G)\le1/(2^L-1)$.
- On $n=mL$ qubits with blocks $B_j=\{(j-1)L+1,\dots,jL\}$, take all words $\psi_x=\bigotimes_{j=1}^me_{x_j}$, $x\in\{0,\dots,L-1\}^m$. On each block the distinct factors are $e_0,\dots,e_{L-1}$, independent. The Gram matrix is $G^{\otimes m}$, so $\lambda_{\min}=\lambda_{\min}(G)^m\le(2^L-1)^{-m}=k^{-\log_L(2^L-1)}$. Since $\lambda_{\min}>0$ the words are linearly independent, hence pairwise non-proportional unit product stabilizer states: the grid is a list as in the Theorem.
- If $\lambda_{\min}\ge A^{-1}k^{-C}$ for all $m$, then $C\ge\log_L(2^L-1)-\log_2A/(m\log_2L)$ for every $m$. Let $m\to\infty$. Finally $\log_2(2^L-1)\ge L-1$. $\square$

**Remarks.**
- The proposition limits only the *self-frame* method. The span of each grid has the product stabilizer basis $\bigotimes_jf_{x_j}$ of [[S44580]], whose Gram has $\lambda_{\min}\ge(3-2\sqrt2)^m=k^{-\log_L(3+2\sqrt2)}$. That exponent tends to $0$ as $L$ grows, so HF itself is not threatened.
- So the self-frame exponent lies between $\log_L(2^L-1)$ and $C_L$. The upper end is $C_L=2^{\Theta(L^2\log L)}$, because $1/c(L)$ is doubly exponential, and it would become polynomial in $L$ if the floor of [[S44621]] were improved to $2^{-\mathrm{poly}(L)}$ (pull request 149, pending, named only).

## 02-product-frames-attempts

Polynomial HF for *all* product stabilizer lists (dependent letters allowed) was examined before choosing the result above. [[S44100]] already gives quasi-polynomial frames there, which suffices for the goal through HF_qp. So only the polynomial form is open, and these routes stall:

- **Branch-dependent letter pairs.** At each tree node, choose two present letters $(a,b)$ on the next qubit and send each other letter to both branches. The branch sizes $s-s_b$ and $s-s_a$ give frame size $s^{C}$ with $C=\log2/\log(L/(L-1))$, independent of $n$. But a non-orthogonal pair costs a factor $1-2^{-1/2}$ in $\lambda_{\min}$ per level, and the depth can be linear in $s$. The merged-measure argument of [[S44460]] would remove that loss, but it needs the union of the two child frames to be a frame, which branch-dependent choices break.
- **Orthogonal pairs only.** No loss in $\lambda_{\min}$, but a dominant letter leaves the majority branch at full size. That gives $\sum_{i\le O(\log k)}\binom mi$ leaves on $m$ active qubits, the quasi-polynomial bound of [[S43860]] and [[S44100]].
- **Balanced/dominant hybrid.** Non-orthogonal splits only when the second letter has a constant fraction (depth $O(\log k)$, polynomial loss), orthogonal splits otherwise. The dominant case is still quasi-polynomial in $m$.
- **Global per-qubit pairs.** These are consistent, so [[S44460]] applies, but a state pays $2^{e}$ words, with $e$ the number of qubits where its letter is the excluded one. That is exponential on chains.

The obstacle in each route is the dominant-letter case with a third, dependent letter: [[S44660]] and [[S44460]] handle a dominant letter without loss, but only for consistent (global) letter pairs.

## Log

- 2026-12-03 claim opened.
- 2026-12-03 theorem and proposition written (section 01); card S44820.
- 2026-12-03 referee `referees.md#02-referee-s44820`: Correct with minor fixes; required fix 1 (growth of $C_L$) and optional fixes 1-4 applied. The proof uses only $L_j\le L$, so it holds for any integer $L\ge2$ bounding the letter counts. S44820 refereed.
