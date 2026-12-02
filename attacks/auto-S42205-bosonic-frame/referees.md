# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s43540

Verdict: Correct with minor remarks

## Referee report on S43540 (fresh context)

Card: `ledger/cards/S43540-fat-point-frame-is-a-bosonic-moment-operator.md`.
Proof read: `attacks/auto-S42205-bosonic-frame/README.md`, sections "Notation" and "01-bosonic-sandwich" (Lemma 1.1, Lemma 1.2, Proposition 1). Definitions from S0001, S42200, S42205.

### Checks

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

### Hand computation n=1, k=3, t=2

Take $e=s=|0\rangle$, basis $|\alpha\rangle$ for $\alpha=(3,0),(2,1),(1,2),(0,3)$, e.g. $|(2,1)\rangle=(|001\rangle+|010\rangle+|100\rangle)/\sqrt3$.

- $s^2\cdot\mathrm{Sym}^1$: $P_3(|00\rangle\otimes|0\rangle)=|000\rangle$, $P_3(|00\rangle\otimes|1\rangle)=\frac1{\sqrt3}|(2,1)\rangle$. Span $=\{|(3,0)\rangle,|(2,1)\rangle\}$ $=\{\alpha_1\ge2\}$, as in (a).
- $3P_3(|00\rangle\langle00|\otimes I)P_3$: on $|000\rangle$ gives $3$; on $|(2,1)\rangle$ the projector keeps only $|001\rangle/\sqrt3$, then $P_3$ gives $\frac13|(2,1)\rangle$, times $3$ gives eigenvalue $1$; on $|(1,2)\rangle$ and $|(0,3)\rangle$ it gives $0$. These are $\binom{3}{2},\binom22,\binom12,\binom02=3,1,0,0$, as in (b). The operator is diagonal here because it commutes with $n_s$ and the $n_s$-eigenspaces in $\mathrm{Sym}^3(\mathbb C^2)$ are one-dimensional.
- Sandwich for this $s$: $\Pi_s=\mathrm{diag}(1,1,0,0)\le\mathrm{diag}(3,1,0,0)\le3\,\Pi_s$. Both inequalities hold and neither is an equality, so the constant $\binom kt=3$ is attained on $|(3,0)\rangle$ and the lower constant $1$ on $|(2,1)\rangle$.
- Kernel: $J_{3,1}=\sum_s s^2\cdot\mathrm{Sym}^1$ over the 6 one-qubit stabilizer states. Dually $J_{3,1}^\perp$ is the binary cubics $f$ with $\partial_s^2f=0$ for all 6 directions; the 6 squares $s^{\otimes2}$ span $\mathrm{Sym}^2(\mathbb C^2)$, so all second derivatives of $f$ vanish and $f=0$. So $J_{3,1}=\mathrm{Sym}^3$ and both $\Sigma_{3,1}$ and $M_{3,2}$ are positive definite, consistent with the common-kernel claim.
- Degenerate case $k=t$ (e.g. $k=t=2$): $\binom{n_s}k=\mathbf 1[n_s=k]=\Pi_s$, so $\Sigma=M$ and $\binom kk=1$; the sandwich is tight, as it should be.

### Remarks

No gap, wrong constant or wrong direction found. Every claim of items 1, 2, 3 follows from the proof as written. Minor presentational points, none affecting correctness:

1. Proposition 1's proof ends with "$\lambda^+(M_{k,t})=\binom kt\mu_{k,t}$" and leaves the reader to divide the sandwich $\lambda\le\lambda^+(M)\le\binom kt\lambda$ by $\binom kt$; one line (as in check 10) would make $\mu\le\lambda\le\binom kt\mu$ explicit.
2. Lemma 1.2 uses $X=P_kXP_k$ on $\mathrm{Sym}^k$; the reason (X commutes with every slot permutation, so preserves $\mathrm{Sym}^k$) is implicit.
3. The README defines $Q_t$ on $\mathrm{Sym}^t$, the card on $(\mathbb C^N)^{\otimes t}$. They give the same $P_k(Q_t\otimes I)P_k$; worth one phrase for readers comparing the two.
4. Lemma 1.1's "nonzero multiple" relies on the symmetrization of a product of orthonormal basis vectors being nonzero; standard, and correctly flagged as such.
5. The second-quantisation sentence after Proposition 1 ($\binom{n_s}t=\frac1{t!}(a_s^\dagger)^ta_s^t$, $\langle u|M|u\rangle=\frac1{t!}\sum_s\|a_s^tu\|^2$) is correct but not part of the Statement and was not needed for it.

The card is fit to be marked refereed on this report, provided a second referee is not required by the ledger protocol for this round.

# 02-referee-s43541

Verdict: Correct with minor remarks

## Referee report on S43541 (stabilizer tensor powers nearly orthonormal)

Referee: independent agent, 2026-12-02. Read: the card, [[S0001]], README sections "Notation", "02-riesz", and the first table of "04-numerics".

### Checks

1. (a) Overlap values. Correct. The Clifford group acts transitively on $S_n$ and preserves $|\langle s|s'\rangle|$, so $s=|0^n\rangle$ is no loss. In the normal form $s'=2^{-j/2}\sum_{x\in A}i^{\ell(x)}(-1)^{q(x)}|x\rangle$ the overlap with $|0^n\rangle$ is the amplitude at $0$: zero if $0\notin A$, of modulus $2^{-j/2}$ if $0\in A$ (then $A$ is linear). $j=0$ means $A=\{0\}$, i.e. $s'=s$ as a ray. So the values for $s'\ne s$ are $0$ or $2^{-j/2}$, $1\le j\le n$. The same transitivity shows the row sums of $G^{(t)}$ do not depend on $s$.

2. (b) Count via the normal form. Correct. Only surjectivity of $(A,\ell,q)\mapsto$ ray is needed for the upper bound, and it holds: every stabilizer ray with $0\in A$ has such a representative, and since $\ell$ is linear, $\ell(0)=0$, so the amplitude at $0$ is (global phase)$\cdot(-1)^{q(0)}$; replacing $q$ by $q+q(0)$ (still quadratic) and absorbing the sign gives $q(0)=0$. With a fixed linear isomorphism $\mathbb F_2^j\to A$ (linear and quadratic polynomials are preserved by linear changes of coordinates, so the choice does not matter): $2^j$ linear forms $\ell$; quadratic $q$ with $q(0)=0$ are spanned by the $j(j-1)/2$ monomials $y_ay_b$, $a<b$, and the $j$ monomials $y_a$ (as $y_a^2=y_a$), so $2^{j(j+1)/2}$ of them. Product $2^{j}2^{j(j+1)/2}=2^{j(j+3)/2}$, times $\binom nj_2$ choices of $A$. Every ray is counted.

   The bound is in fact an equality for all $n$ (not only $n\le3$ as in the text): the phase $f=i^{\ell}(-1)^q$ takes values in $\{\pm1,\pm i\}$ and determines $\ell$ (whether $f$ is imaginary) and then $q$, so distinct $(\ell,q)$ with $f(0)=1$ give distinct rays; and every such vector is a stabilizer state, since $i^{(\ell\bmod2)}=i^{\sum_{a\in\mathrm{supp}\,\ell}y_a}(-1)^{e_2(y_{\mathrm{supp}\,\ell})}$ (Lucas: $\binom m2\equiv\lfloor m/2\rfloor\pmod2$), i.e. $S$ gates and $CZ$ gates on $H^{\otimes j}|0\rangle$, embedded in $A$ by CNOTs.

3. (b') Hand checks. $n=1$: $\binom11_2\,2^{2}=4$, namely $|\pm\rangle,|\pm i\rangle$; with $|0\rangle$ itself and the orthogonal $|1\rangle$ this is all $6$ states. $n=2$: $j=1$: $3\cdot2^2=12$; $j=2$: $1\cdot2^5=32$. Total check: $|S_2|=60$; the states orthogonal to $|00\rangle$ are $3$ basis states plus $3$ lines not through $0$ times $4$ phases $=15$, and $1+12+32+15=60$. $n=3$: $7\cdot4=28$, $7\cdot32=224$, $1\cdot512=512$, sum with $s$ itself $765$ out of $|S_3|=1080$. All agree with Section 04.
4. (c) Gaussian binomial bound. Correct. $\frac{2^{n-i}-1}{2^{j-i}-1}\le\frac{2^{n-i}}{2^{j-i}(1-2^{-(j-i)})}=\frac{2^{n-j}}{1-2^{-(j-i)}}$; the product over $i=0,\dots,j-1$ is $2^{j(n-j)}\prod_{m=1}^j(1-2^{-m})^{-1}$. $\prod_{m\ge1}(1-2^{-m})=0.288788\ldots$, inverse $3.462746\ldots<3.463$. Then $N_j\le3.463\cdot2^{j(n-j)+j(j+3)/2}=3.463\cdot2^{jn-j(j-3)/2}$ (exponent: $-j^2+j^2/2+3j/2=-j(j-3)/2$). $j(j-3)/2$ equals $-1,-1,0$ at $j=1,2,3$ and is $\ge0$ for $j\ge3$, so $N_j\le2\cdot3.463\cdot2^{jn}=6.926\cdot2^{jn}$.

5. (d) Geometric series. Correct. With $x=2^{-(t/2-n)}<1$ (as $t>2n$), $R_t\le6.926\sum_{j=1}^nx^j\le6.926\,x/(1-x)=6.926/(2^{t/2-n}-1)\le6.93/(2^{t/2-n}-1)$. For $t\ge2n+10$ (odd $t$ included) $t/2-n\ge5$, so $R_t\le6.926/31=0.22342<0.224$ (also $6.93/31=0.22355<0.224$).

6. (e) Gershgorin and the sandwich. Correct. $G^{(t)}_{ss'}=\langle s|s'\rangle^t=\langle s^{\otimes t}|s'^{\otimes t}\rangle$, Hermitian, unit diagonal; off-diagonal moduli $2^{-jt/2}$, so every Gershgorin radius equals $\sum_jN_j2^{-jt/2}$ and, $G-I$ being Hermitian, $\|G-I\|=\max|\mathrm{eig}(G-I)|\le R_t$. For $R_t<1$, $G\succ0$, so the $s^{\otimes t}$ are linearly independent and $\dim V_t=|S_n|$. With $Be_s=s^{\otimes t}$: $(B^\dagger B)_{ss'}=\langle s^{\otimes t}|s'^{\otimes t}\rangle=G_{ss'}$ and $BB^\dagger=\sum_s|s^{\otimes t}\rangle\langle s^{\otimes t}|=Q_t$. $BB^\dagger$ has the nonzero spectrum of $B^\dagger B$ (all of it, inside $[1-R_t,1+R_t]$), range $\mathrm{ran}\,B=V_t$, and vanishes on $V_t^\perp$; hence $(1-R_t)P_{V_t}\le Q_t\le(1+R_t)P_{V_t}$. Changing the phase representatives of the rays replaces $G$ by $D^\dagger GD$ with $D$ diagonal unitary and leaves $Q_t$ unchanged, so the choice is immaterial.

7. Cross-check with Section 04. $R_{14}(n{=}2)=12\cdot2^{-7}+32\cdot2^{-14}=0.0957$; $R_{16}(n{=}3)=28\cdot2^{-8}+224\cdot2^{-16}+512\cdot2^{-24}=0.1128$; $R_{12}(1)=0.0625$, $R_{16}(1)=0.0156$; "$R_t<\frac14$ from" $t=12$ ($n=2$: $0.195$ vs $0.265$ at $t=11$) and $t=14$ ($n=3$: $0.233$ vs $0.309$ at $t=13$). All match.

### Remarks

1. Two definitions of $R_t$. The card defines $R_t=\sum_j\binom nj_2 2^{j(j+3)/2}2^{-jt/2}$, the proof $R_t=\sum_jN_j(n)2^{-jt/2}$. Since $N_j\le\binom nj_22^{j(j+3)/2}$, the card's quantity is at least the proof's, so every inequality of the card follows from the proof as written; by the equality argument in check 2 they coincide anyway. Harmless; a future restatement could use one definition.
2. The sentence "The bound is an equality" after Lemma 2.1 is supported in the README only by the $n=3$ computation; check 2 gives the general argument (distinct $(\ell,q)$ give distinct rays, and every such form is a stabilizer state). Not needed for the card.
3. The normal form is used as a black box (Dehaene–De Moor 2003; Van den Nest 2010). That is standard and acceptable; only the direction "every stabilizer state has this form" is used.
4. No wrong constant found: $3.463$, $6.926\le6.93$, $31$, $0.224$ all check.

# 03-referee-s43542

Verdict: Correct with minor remarks

## Referee report on S43542 (DD' is a symmetrization constant)

Fresh-context referee, 2026-12-02. Read: card S43542; `README.md` sections "Notation", "01" to "03" (stopping at "04-numerics"); Statements of S43540, S43541 (taken as given), S42200, S42205.

### Checks

1. Item 1, sandwich and kernel. S43541 gives $(1-R_t)P_{V_t}\le Q_t\le(1+R_t)P_{V_t}$ for $t\ge2n+10$, with $R_t<0.224$. It holds as an inequality on all of $(\mathbb C^N)^{\otimes t}$: $Q_t=BB^\dagger$ and $P_{V_t}$ both vanish on $V_t^\perp$, and on $V_t$ the spectrum of $BB^\dagger$ lies in $[1-R_t,1+R_t]$. For $X\le Y$ we get $X\otimes I\le Y\otimes I$, since $(Y-X)\otimes I\ge0$, and $P_kXP_k\le P_kYP_k$. So $(1-R_t)K\le L\le(1+R_t)K$, where $K=P_k(P_{V_t}\otimes I)P_k$ and $L=P_k(Q_t\otimes I)P_k$. Since $1-R_t>0$ and both operators are positive semidefinite, $Lu=0\iff\langle u,Lu\rangle=0\iff\langle u,Ku\rangle=0\iff Ku=0$. Also $\ker L=\ker M_{k,t}$ because $M_{k,t}=\binom ktL$, and by S43540(2) this kernel is $J_{k,d}^\perp\cap\mathrm{Sym}^k$. Correct.
2. Item 1, eigenvalue inequalities. The two kernels are equal, so both least nonzero eigenvalues are minima of Rayleigh quotients over the same subspace $J_{k,d}$. This gives $(1-R_t)\kappa\le\mu\le(1+R_t)\kappa$. With S43540(3), $\mu\le\lambda\le\binom kt\mu$, we get $\lambda\ge\mu\ge(1-R_t)\kappa$ and $\lambda\le\binom kt\mu\le(1+R_t)\binom kt\kappa$. The directions and factors match the Statement. Correct.
3. Item 2, $P_k(I\otimes P_{k-t})=P_k$ and $K=AA^\dagger$. $P_{k-t}$ is the average of the permutations of the last $k-t$ slots. Each of these is in $S_k$, and $P_k\pi=\pi P_k=P_k$, so averaging gives $P_k(I\otimes P_{k-t})=(I\otimes P_{k-t})P_k=P_k$. Hence $K=P_k\Pi'P_k$ with $\Pi'=P_{V_t}\otimes P_{k-t}$, the projector onto $H'=V_t\otimes\mathrm{Sym}^{k-t}$. For $A=P_k|_{H'}:H'\to\mathrm{Sym}^k$ and $u\in\mathrm{Sym}^k$, $v\in H'$ we have $\langle u,Av\rangle=\langle u,v\rangle=\langle\Pi'u,v\rangle$. So $A^\dagger u=\Pi'u$, and $AA^\dagger=P_k\Pi'|_{\mathrm{Sym}^k}=K$ on $\mathrm{Sym}^k$. Moreover $(I\otimes P_{k-t})u=u$ for symmetric $u$, so $\Pi'u=(P_{V_t}\otimes I)u$. Correct.
4. Item 2, range and the two formulas. $H'$ is spanned by the vectors $s^{\otimes t}\otimes y$ with $y\in\mathrm{Sym}^{k-t}$, so $\mathrm{ran}A=\mathrm{span}\{s^t\cdot y\}=J_{k,d}$, which agrees with $\ker K=J^\perp\cap\mathrm{Sym}^k$. $K$ is positive definite on $\mathrm{ran}A=J$ with $\langle u,Ku\rangle=\|A^\dagger u\|^2=\|(P_{V_t}\otimes I)u\|^2$, so the first formula, a minimum over unit $u\in J$, is the Rayleigh characterisation of $\lambda^+(K)$. For $u\in J$, the set $\{v\in H':P_kv=u\}=\{v:Av=u\}$ is a nonempty affine subspace whose least-norm point is $A^+u$. Then $\max_{\|u\|=1,u\in J}\|A^+u\|^2=\|A^+\|^2=\sigma^+_{\min}(A)^{-2}=\kappa^{-1}$. Correct.
5. Item 3, the pigeonhole. Write $\phi=\sum_{i\le r}c_is_i$ with $1\le r=\chi(\phi)\le\lfloor(k-1)/d\rfloor$, which is equivalent to $rd<k$. Then $k/r>d$, so in every word in $[r]^k$ some letter occurs at least $d+1=t$ times. Permuting slots, the symmetrization of that product vector is $P_k(s_i^{\otimes t}\otimes y')=s_i^t\cdot P_{k-t}y'\in J_{k,d}$. Since $\phi^{\otimes k}=P_k\phi^{\otimes k}$, $\phi^{\otimes k}\in J_{k,d}$, and it is a unit vector. This is the argument of S42200. For $r=1$ the condition needs $k-1\ge d$, which holds. Correct.
6. Item 3, the two inequalities. By item 2, $\kappa\le\|(P_{V_t}\otimes I)\phi^{\otimes k}\|^2=\|P_{V_t}\phi^{\otimes t}\|^2\,\|\phi^{\otimes(k-t)}\|^2=\|P_{V_t}\phi^{\otimes t}\|^2$. Next, $\|P_Vx\|^2=\langle x,P_Vx\rangle\le(1-R_t)^{-1}\langle x,Q_tx\rangle$, and $\langle\phi^{\otimes t},Q_t\phi^{\otimes t}\rangle=\sum_s|\langle s|\phi\rangle|^{2t}$. The terms do not depend on the phase chosen for each ray. Correct.
7. Consequence: $t\ge2n+10$ and the binomial. With $k=\lceil n^C\rceil$ and $d=\lfloor k/n^{2+\epsilon}\rfloor$, $t=d+1>k/n^{2+\epsilon}\ge n^{C-2-\epsilon}$, and $C-2-\epsilon>1$ because $\epsilon<C-3$. So $t\ge2n+10$ and $d\ge1$ for large $n$, and $k>d$ always holds. Since $t\le k$ and $k/t\le n^{2+\epsilon}$, $\log_2\binom kt\le t\log_2(ek/t)\le t\log_2(e\,n^{2+\epsilon})=O(t\log n)=o(nt)$. Correct.
8. Consequence: both directions and quantifiers. ($\Leftarrow$) Suppose $\kappa\ge2^{-c'nt}$ with $c'<\theta$ for large $n$. Pick $c\in(c',\theta)$. Then $\lambda\ge(1-R_t)\kappa\ge0.776\cdot2^{-c'nt}\ge2^{-cnt}$ once $2^{-(c-c')nt}\le0.776$. ($\Rightarrow$) Suppose $\lambda\ge2^{-cnt}$ with $c<\theta$. Then $\kappa\ge\lambda/((1+R_t)\binom kt)\ge2^{-cnt-\log_2 1.224-o(nt)}\ge2^{-c''nt}$ for any $c''\in(c,\theta)$ and large $n$. Both sides are "there is $c<\theta$", the open interval leaves room to shift $c$, and $C,\epsilon$ are fixed throughout. So DD' (which says there exist $C,\epsilon,c$) is equivalent to the $\kappa$-statement for some such $C,\epsilon$. Correct.

### Remarks

1. Notation lists $Q_t$ "on $\mathrm{Sym}^t$", but $Q_t\otimes I$ and $P_{V_t}\otimes I$ act on $(\mathbb C^N)^{\otimes k}$. The S43541 sandwich holds on all of $(\mathbb C^N)^{\otimes t}$ (check 1), so nothing breaks. One sentence in the proof of (1) would close this.
2. The proof of (1) says "as in the proof of Proposition 1". The fact used is: $0\le A\le B\le cA$ implies equal kernels and $\lambda^+(A)\le\lambda^+(B)\le c\lambda^+(A)$, applied with $A=(1-R_t)K$, $B=L$, $c=(1+R_t)/(1-R_t)$. Fine.
3. Item 3 holds for every $r$ with $rd<k$. $\lfloor(k-1)/d\rfloor$ is exactly the largest such $r$, so the hypothesis is sharp for the pigeonhole.
4. The card's Description states the preimage form as $\sum_s\|w_s\|^2\le2^{cn(d+1)}$, while the README has the factor $(1-R_t)^{-1}$ that comes from the Riesz lower bound $\|\sum_ss^{\otimes t}\otimes w_s\|^2\ge(1-R_t)\sum_s\|w_s\|^2$. The factor is absorbed by shifting $c$. It is outside the Statement, so this is not an error.
5. No gap, wrong constant, wrong direction or quantifier problem was found in the Statement or its proof, given S43540 and S43541.
