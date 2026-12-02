Verdict: Correct with minor remarks

# Referee report on S43540 (fresh context)

Card: `ledger/cards/S43540-fat-point-frame-is-a-bosonic-moment-operator.md`.
Proof read: `attacks/auto-S42205-bosonic-frame/README.md`, sections "Notation" and "01-bosonic-sandwich" (Lemma 1.1, Lemma 1.2, Proposition 1). Definitions from S0001, S42200, S42205.

## Checks

1. Setting. $t=d+1$ and $k>d$ give $2\le t\le k$, so $\mathrm{Sym}^{k-t}$ is defined (it is $\mathbb C$ when $k=t$). $s^t\cdot\mathrm{Sym}^{k-t}=\{P_k(s^{\otimes t}\otimes y)\}$ is the image of a linear map, hence a subspace, and depends only on the ray of $s$. The card's $Q_t$ on $(\mathbb C^N)^{\otimes t}$ and the README's $Q_t$ on $\mathrm{Sym}^t$ agree, since $(|s\rangle\langle s|)^{\otimes t}=|s^t\rangle\langle s^t|$. Correct.

2. Lemma 1.1, occupation basis. With $e_1=e$ and an orthonormal completion, the $|\alpha\rangle$ are orthonormal (symmetrizations of disjoint orbits of product basis vectors, each nonzero) and span $\mathrm{Sym}^k$. Correct.

3. Lemma 1.1, check (a). $P_k(I^{\otimes t}\otimes\pi)=P_k$ for every permutation $\pi$ of the last $k-t$ slots, so $P_k(I\otimes P_{k-t})=P_k$ and $e^t\cdot|\beta\rangle$ is a positive multiple of $P_k(e_1^{\otimes(\beta_1+t)}\otimes e_2^{\otimes\beta_2}\otimes\cdots)$, i.e. of $|\beta+t\epsilon_1\rangle$. As $\{|\beta\rangle\}$ is a basis of $\mathrm{Sym}^{k-t}$ and the map $y\mapsto e^t\cdot y$ is linear, $e^t\cdot\mathrm{Sym}^{k-t}=\mathrm{span}\{|\alpha\rangle:\alpha_1\ge t\}$; the map $\beta\mapsto\beta+t\epsilon_1$ is a bijection onto $\{\alpha:\alpha_1\ge t\}$. Correct.

4. Number operator. $n_e=\sum_i(|e\rangle\langle e|)_i$ acts on a product basis vector by the number of slots equal to $e_1$ (as $\langle e|e_j\rangle=\delta_{1j}$); it commutes with permutations, preserves $\mathrm{Sym}^k$, and $n_e|\alpha\rangle=\alpha_1|\alpha\rangle$. With 3, $\Pi_s=\mathbf 1[n_s\ge t]$. Item 1, first half: correct.

5. Lemma 1.2, check (b). $X=\sum_{|A|=t}(|e\rangle\langle e|)^{\otimes A}\otimes I$ acts on a product basis vector with $m$ slots equal to $e_1$ by $\binom mt$ (term $A$ survives iff all slots of $A$ are $e_1$). Hence $X|\alpha\rangle=\binom{\alpha_1}t|\alpha\rangle$, so $X|_{\mathrm{Sym}^k}=\binom{n_e}t$ by functional calculus (both diagonal in the $|\alpha\rangle$ basis with the same eigenvalues). $X$ commutes with $S_k$, so $X=P_kXP_k$ on $\mathrm{Sym}^k$. Each term $X_A$ equals $\pi^{-1}X_{[t]}\pi$ for a permutation $\pi$, and $P_k\pi^{-1}=\pi P_k=P_k$, so $P_kX_AP_k=P_kX_{[t]}P_k$ and $P_kXP_k=\binom ktP_kX_{[t]}P_k$. Constant $\binom kt$ correct. Item 1, second half: correct.

6. Equality in item 2. Sum of 5 over $s\in S_n$ (one per ray) by linearity: $M_{k,t}=\binom ktP_k(Q_t\otimes I^{\otimes(k-t)})P_k$. Correct.

7. Scalar inequality, check (c). On $m\in\{0,\dots,k\}$: for $m<t$ all three of $\mathbf 1[m\ge t]$, $\binom mt$, $\binom kt\mathbf 1[m\ge t]$ vanish; for $t\le m\le k$, $1\le\binom mt\le\binom kt$. So $\mathbf 1[m\ge t]\le\binom mt\le\binom kt\mathbf 1[m\ge t]$. Since $n_s|_{\mathrm{Sym}^k}$ is Hermitian with spectrum in $\{0,\dots,k\}$, functional calculus gives $\Pi_s\le\binom{n_s}t\le\binom kt\Pi_s$; summing, $\Sigma_{k,d}\le M_{k,t}\le\binom kt\Sigma_{k,d}$. Directions correct.

8. Kernels. For $0\le A\le B\le cA$ ($c>0$): $Bx=0\Rightarrow\langle x,Ax\rangle\le0\Rightarrow Ax=0$, and $Ax=0\Rightarrow\langle x,Bx\rangle\le0\Rightarrow Bx=0$. So $\ker\Sigma_{k,d}=\ker M_{k,t}$. Correct.

9. Kernel identification, check (d). For PSD $A_i$, $\ker\sum A_i=\bigcap\ker A_i$, so in finite dimension $\mathrm{ran}\sum A_i=\sum\mathrm{ran}A_i$. With $A_s=\Pi_s$: $\mathrm{ran}\,\Sigma_{k,d}=\sum_s s^t\cdot\mathrm{Sym}^{k-t}=J_{k,d}$ (the span in S42200, since each summand is already a subspace). As an operator on $\mathrm{Sym}^k$, $\ker\Sigma_{k,d}=J_{k,d}^\perp\cap\mathrm{Sym}^k$. Correct.

10. Eigenvalues, item 3. With common kernel, restrict both to $W=J_{k,d}$; Rayleigh quotients on $W$ give $\lambda^+(\Sigma)\le\lambda^+(M)\le\binom kt\lambda^+(\Sigma)$. Since $M=\binom kt\,P_k(Q_t\otimes I)P_k$, $\lambda^+(M)=\binom kt\mu_{k,t}$, so $\lambda_{k,d}\le\binom kt\mu_{k,t}$ and $\binom kt\mu_{k,t}\le\binom kt\lambda_{k,d}$, i.e. $\mu_{k,t}\le\lambda_{k,d}$. Both directions and the constant agree with the card.

## Hand computation n=1, k=3, t=2

Take $e=s=|0\rangle$, basis $|\alpha\rangle$ for $\alpha=(3,0),(2,1),(1,2),(0,3)$, e.g. $|(2,1)\rangle=(|001\rangle+|010\rangle+|100\rangle)/\sqrt3$.

- $s^2\cdot\mathrm{Sym}^1$: $P_3(|00\rangle\otimes|0\rangle)=|000\rangle$, $P_3(|00\rangle\otimes|1\rangle)=\frac1{\sqrt3}|(2,1)\rangle$. Span $=\{|(3,0)\rangle,|(2,1)\rangle\}$ $=\{\alpha_1\ge2\}$, as in (a).
- $3P_3(|00\rangle\langle00|\otimes I)P_3$: on $|000\rangle$ gives $3$; on $|(2,1)\rangle$ the projector keeps only $|001\rangle/\sqrt3$, then $P_3$ gives $\frac13|(2,1)\rangle$, times $3$ gives eigenvalue $1$; on $|(1,2)\rangle$ and $|(0,3)\rangle$ it gives $0$. These are $\binom{3}{2},\binom22,\binom12,\binom02=3,1,0,0$, as in (b). The operator is diagonal here because it commutes with $n_s$ and the $n_s$-eigenspaces in $\mathrm{Sym}^3(\mathbb C^2)$ are one-dimensional.
- Sandwich for this $s$: $\Pi_s=\mathrm{diag}(1,1,0,0)\le\mathrm{diag}(3,1,0,0)\le3\,\Pi_s$. Both inequalities hold and neither is an equality, so the constant $\binom kt=3$ is attained on $|(3,0)\rangle$ and the lower constant $1$ on $|(2,1)\rangle$.
- Kernel: $J_{3,1}=\sum_s s^2\cdot\mathrm{Sym}^1$ over the 6 one-qubit stabilizer states. Dually $J_{3,1}^\perp$ is the binary cubics $f$ with $\partial_s^2f=0$ for all 6 directions; the 6 squares $s^{\otimes2}$ span $\mathrm{Sym}^2(\mathbb C^2)$, so all second derivatives of $f$ vanish and $f=0$. So $J_{3,1}=\mathrm{Sym}^3$ and both $\Sigma_{3,1}$ and $M_{3,2}$ are positive definite, consistent with the common-kernel claim.
- Degenerate case $k=t$ (e.g. $k=t=2$): $\binom{n_s}k=\mathbf 1[n_s=k]=\Pi_s$, so $\Sigma=M$ and $\binom kk=1$; the sandwich is tight, as it should be.

## Remarks

No gap, wrong constant or wrong direction found. Every claim of items 1, 2, 3 follows from the proof as written. Minor presentational points, none affecting correctness:

1. Proposition 1's proof ends with "$\lambda^+(M_{k,t})=\binom kt\mu_{k,t}$" and leaves the reader to divide the sandwich $\lambda\le\lambda^+(M)\le\binom kt\lambda$ by $\binom kt$; one line (as in check 10) would make $\mu\le\lambda\le\binom kt\mu$ explicit.
2. Lemma 1.2 uses $X=P_kXP_k$ on $\mathrm{Sym}^k$; the reason (X commutes with every slot permutation, so preserves $\mathrm{Sym}^k$) is implicit.
3. The README defines $Q_t$ on $\mathrm{Sym}^t$, the card on $(\mathbb C^N)^{\otimes t}$. They give the same $P_k(Q_t\otimes I)P_k$; worth one phrase for readers comparing the two.
4. Lemma 1.1's "nonzero multiple" relies on the symmetrization of a product of orthonormal basis vectors being nonzero; standard, and correctly flagged as such.
5. The second-quantisation sentence after Proposition 1 ($\binom{n_s}t=\frac1{t!}(a_s^\dagger)^ta_s^t$, $\langle u|M|u\rangle=\frac1{t!}\sum_s\|a_s^tu\|^2$) is correct but not part of the Statement and was not needed for it.

The card is fit to be marked refereed on this report, provided a second referee is not required by the ledger protocol for this round.
