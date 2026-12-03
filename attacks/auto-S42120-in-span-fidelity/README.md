# auto-S42120-in-span-fidelity

Agent B, claim on S42120 (Q: is the optimal rank-extent function polynomial, $\mathcal S_{\rm opt}(k)\le Ak^C$). Opened 2026-12-03. Reserved ids S44540-S44579 (the open pull requests reserve up to S44539, PR 140).

## Card and why

S42120 reaches the goal S41800 through S42121 (refereed). It is implied by IN-SPAN S43822 (S43823, degree $C+1$) and by HF S43742 (S43743). Both ask for a well-conditioned *basis* or *frame*. This round asks for less: one good stabilizer state per vector, inside the span.

## Method

Question IN-FID: is there $(A,C)$ such that every unit vector $u$ in a span $W$ of $k$ stabilizer states has a stabilizer state $s\in W$ with $|\langle s|u\rangle|^2\ge A^{-1}k^{-C}$?

Planned steps:
1. IN-FID $\Rightarrow$ S42120 with the same $(A,C)$, by the dual form of the extent (atomic-norm duality) and $\langle s|\omega\rangle=\langle s|P_W\omega\rangle$ for $s\in W$. NORM-BASED.
2. IN-SPAN $\Rightarrow$ IN-FID with degree $C+1$: $\sum_i|\langle b_i|u\rangle|^2=c^*G^2c\ge\lambda_{\min}(G)$.
3. IN-FID is equivalent to polynomial *in-span* extent ($\ell^1$ decompositions using only stabilizer states of $W$).
4. Test IN-FID on closed lists: there it is an $\ell^1$ conditioning of the unique list coefficients.

## Log

- Run 41: claim opened (PR 141). Proofs in `README.md#01-in-span-fidelity`: Lemma 1 (duality), Theorem 2 (IN-FID iff polynomial in-span extent), Theorem 3 (IN-FID implies S42120, same degree), Theorem 4 (IN-SPAN implies IN-FID, degree +1), Theorem 5 (closed lists: in-span extent is the $\ell^1$ conditioning, between $1/\lambda$ and $k/\lambda$).
  - Cards: S44540 (question IN-FID), S44541 (Theorems 2 and 3), S44542 (Theorem 4), S44543 (Theorem 5). The build is clean.
  - Fresh-context referees launched: `referees.md#02-referee-s44541`, and `03-`/`04-` for S44542 and S44543.
- Verdicts: S44541, S44542 and S44543 are all Correct, with optional fixes only. Their readings are recorded in each card's History, and the proof file now has $\subseteq$ in Theorem 5. The three cards are refereed.
- For a later claim: then attack IN-FID on spans with many in-span states (code spaces, where IN-SPAN and IN-FID may differ), or look for a converse from S42120.

# 01-in-span-fidelity

## 01 In-span fidelity

### Setting

- $\mathrm{Stab}_n$ is the finite set of unit stabilizer states on $n$ qubits ([[S0001]]).
- For a subspace $W$, $S(W)=\{s\in\mathrm{Stab}_n:s\in W\}$.
- A *stabilizer span of size $k$* is $W=\mathrm{span}(\phi_1,\dots,\phi_k)$ with $\phi_i\in\mathrm{Stab}_n$ and $k\ge1$. Then $S(W)\ni\phi_i$ spans $W$.
- For $0\ne u\in W$, the *in-span fidelity* is $F_W(u)=\max_{s\in S(W)}|\langle s|u\rangle|^2/\|u\|^2$.
- The *in-span extent* is $\xi_W(v)=\min\{(\sum_s|c_s|)^2:v=\sum_{s\in S(W)}c_ss\}$, with complex $c_s$.
- The extent is $\xi(v)$, the same minimum over all of $\mathrm{Stab}_n$ (this is $\Lambda_S(v)^2$ of [[S2301]]). Since $S(W)\subseteq\mathrm{Stab}_n$, $\xi(v)\le\xi_W(v)$.

**Question IN-FID$(A,C)$**, with $A\ge1$ and $C\ge0$: for every $n$, every stabilizer span $W$ of size $k$ and every $0\ne u\in W$, is $F_W(u)\ge A^{-1}k^{-C}$?

### Lemma 1 (atomic-norm duality)

Let $E$ be a finite-dimensional complex inner-product space and $X\subset E$ a finite set of unit vectors spanning $E$. Put $N(v)=\min\{\sum_x|c_x|:v=\sum_{x\in X}c_xx\}$. For $v\ne0$,
$$N(v)=\max_{0\ne\omega\in E}\frac{|\langle\omega|v\rangle|}{\max_{x\in X}|\langle\omega|x\rangle|}.$$

*Proof.*
- The minimum exists: the feasible set is a nonempty closed affine subspace of $\mathbb C^X$ and $\|\cdot\|_1$ is coercive.
- Each denominator is positive: $X$ spans $E$, so $\omega\ne0$ is not orthogonal to all of $X$.
- ($\ge$) For any decomposition, $|\langle\omega|v\rangle|\le\sum_x|c_x||\langle\omega|x\rangle|\le(\sum_x|c_x|)\max_x|\langle\omega|x\rangle|$.
- ($\le$) $N$ is a norm on $E$ (it is finite since $X$ spans, and it is positive since $N(v)=0$ forces $v=0$). Its closed unit ball is $B=\{\sum_xc_xx:\sum_x|c_x|\le1\}$, a compact convex set with $e^{i\theta}B=B$.
  - The point $p=v/N(v)$ has $N(p)=1$, so $p\notin\mathrm{int}\,B$.
  - Regard $E$ as a real vector space. The supporting hyperplane theorem gives a nonzero real-linear $\ell$ with $\ell(p)\ge\sup_B\ell$.
  - Every real-linear functional is $\ell(y)=\mathrm{Re}\langle\omega|y\rangle$ for a unique $\omega\in E$, and $\omega\ne0$.
  - By the phase invariance of $B$, $\sup_B\ell=\sup_B|\langle\omega|y\rangle|=\max_x|\langle\omega|x\rangle|$ (the supremum of a linear map's modulus over the absolutely convex hull is attained at a generator).
  - So $\max_x|\langle\omega|x\rangle|\le\mathrm{Re}\langle\omega|p\rangle\le|\langle\omega|v\rangle|/N(v)$. $\square$

### Theorem 2 (IN-FID is polynomial in-span extent)

IN-FID$(A,C)$ holds iff $\xi_W(v)\le Ak^C\|v\|^2$ for every stabilizer span $W$ of size $k$ and every $v\in W$.

*Proof.*
- ($\Rightarrow$) Apply Lemma 1 with $E=W$ and $X=S(W)$ (vectors of $S(W)$ that differ by a phase may be kept once; $N$ does not change).
  - For $0\ne\omega\in W$, IN-FID gives $\max_{s\in S(W)}|\langle\omega|s\rangle|^2\ge A^{-1}k^{-C}\|\omega\|^2$.
  - Also $|\langle\omega|v\rangle|^2\le\|\omega\|^2\|v\|^2$.
  - So each ratio squared is at most $Ak^C\|v\|^2$, and $\xi_W(v)=N(v)^2\le Ak^C\|v\|^2$ ($v=0$ is trivial).
- ($\Leftarrow$) Let $u\in W$ with $\|u\|=1$, and write $u=\sum_sc_ss$ with $(\sum|c_s|)^2=\xi_W(u)\le Ak^C$.
  - Then $1=\langle u|u\rangle=\sum_sc_s\langle u|s\rangle\le(\sum_s|c_s|)\max_s|\langle s|u\rangle|$.
  - So $F_W(u)\ge1/\xi_W(u)\ge A^{-1}k^{-C}$. $\square$

### Theorem 3 (IN-FID implies S42120 with the same constants)

If IN-FID$(A,C)$ holds, then $\xi(v)\le Ak^C\|v\|^2$ whenever $\chi(v)\le k$. That is, $\mathcal S_{\rm opt}(k)\le Ak^C$, a positive answer to [[S42120]].

*Proof.*
- Let $v\ne0$ have $\chi(v)=k'\le k$, with $v=\sum_{i\le k'}c_i\phi_i$, and let $W=\mathrm{span}(\phi_i)$. This is a stabilizer span of size $k'$ containing $v$.
- Theorem 2 at $k'$ gives $\xi(v)\le\xi_W(v)\le Ak'^C\|v\|^2\le Ak^C\|v\|^2$, using $C\ge0$. $\square$

*Direct form.* For $\omega\in(\mathbb C^2)^{\otimes n}$ put $u=P_W\omega$. Every $s\in S(W)$ has $\langle s|\omega\rangle=\langle s|u\rangle$, and $\langle\omega|v\rangle=\langle u|v\rangle$. So the dual certificate of the extent (Lemma 1 on the whole space) only ever sees $P_W\omega$. A low-rank vector has large extent only if some vector of its own span has small fidelity *with the stabilizer states of that span*.

### Theorem 4 (IN-SPAN implies IN-FID)

If [[S43822]] holds with constants $(A,C)$, then IN-FID$(A,C+1)$ holds.

*Proof.* NORM-BASED.
- Let $W$ be a stabilizer span of size $k$. [[S43822]] gives a basis $b_1,\dots,b_d$ of $W$ ($d=\dim W\le k$) of unit stabilizer states in $W$, with Gram matrix $G$ and $\lambda:=\lambda_{\min}(G)\ge A^{-1}k^{-C}$.
- Let $u=\sum_ic_ib_i$ with $\|u\|=1$, so $c^*Gc=1$. Put $g_i=\langle b_i|u\rangle=(Gc)_i$.
- $G^2-\lambda G=G^{1/2}(G-\lambda I)G^{1/2}\succeq0$, so $\sum_i|g_i|^2=c^*G^2c\ge\lambda c^*Gc=\lambda$.
- Each $b_i\in S(W)$, so $F_W(u)\ge\max_i|g_i|^2\ge\lambda/d\ge A^{-1}k^{-C-1}$. $\square$

Combined with Theorem 3, this re-derives [[S43823]] with the same degree $C+1$. So IN-FID sits between IN-SPAN and [[S42120]]: it asks for one good in-span stabilizer state per vector instead of a well-conditioned basis.

### Theorem 5 (closed lists)

Let $\phi_1,\dots,\phi_k$ be a linearly independent list that is closed in the sense of [[S43820]], with span $W$ and Gram matrix $G$, $\lambda=\lambda_{\min}(G)$. Put
$$\rho(W)=\max_{c\ne0}\frac{\|c\|_1^2}{c^*Gc}.$$
Then $\xi_W(\sum_ic_i\phi_i)=\|c\|_1^2$ for every $c$, $\sup_{0\ne v\in W}\xi_W(v)/\|v\|^2=\rho(W)$, and $\lambda^{-1}\le\rho(W)\le k\lambda^{-1}$.

*Proof.*
- By closedness, $S(W)\subseteq\{\theta\phi_i:|\theta|=1,i\le k\}$. (For $k=1$ every list is closed: a stabilizer state in a line is a multiple of $\phi_1$.) A decomposition over $S(W)$ therefore collects into $v=\sum_ic'_i\phi_i$ with $|c'_i|\le$ the sum of the moduli used on $\phi_i$'s ray.
- By independence, $c'=c$. So $\xi_W(v)\ge\|c\|_1^2$, and the decomposition $c$ itself attains it.
- $\|v\|^2=c^*Gc$, which gives the formula for the supremum.
- Lower bound: take $c$ a unit eigenvector for $\lambda$; then $\|c\|_1^2\ge\|c\|_2^2=1$ and $c^*Gc=\lambda$.
- Upper bound: $\|c\|_1^2\le k\|c\|_2^2\le k\,c^*Gc/\lambda$. $\square$

**Consequence.**
- On independent closed lists, IN-FID and IN-SPAN agree up to one degree:
  - a closed list with $\lambda<A^{-1}k^{-C}$ refutes IN-FID$(A,C)$ (via Theorem 2);
  - IN-FID$(A,C)$ forces $\lambda\ge A^{-1}k^{-C}$ there.
- So any proof of IN-FID must also handle closed lists, where the only in-span stabilizer basis is the list itself. IN-FID is weaker than IN-SPAN only on spans that hold more stabilizer states than their spanning list.
- The stars of pending PR 133 (card S44220, named here only) are closed lists with $\lambda\le7/(8+d)$ at $k=d+1$. So IN-FID needs $C\ge1$ as well.

### Not shown

- Whether [[S42120]] implies IN-FID. Extent decompositions may use stabilizer states outside $W$, and no projection back into $W$ preserves the $\ell^1$ norm.
- IN-FID itself.
