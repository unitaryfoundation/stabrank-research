# L06 note: transfer to the real rank

Round 39, line L06, 2026-10-31. Every proof is here in full. Ids S4500 to S4509.

## 0. Conventions

$u_j=(-1)^{y_j}$. For $f:\mathbb F_2^n\to\mathbb C$, $H_uf(y)=\sum_x(-1)^{x\cdot y}f(x)$. $\mathrm{fs}$ is the full-support rank of the brief, the $\chi_{\mathrm{fs}}$ of S4260. A *phase* is a $\mu_4$-valued full-support Clifford phase $i^{a(y)}$. $\mathbb E$ is the uniform average on $\mathbb F_2^n$. $\mathrm{pk}(g)=\|g\|_\infty^2/\mathbb E|g|^2$ for $g\ne0$.

$F_{B,k}=H_uD_B\mathbf 1_{\Lambda_k}$, so $\mathbb E|F_{B,k}|^2=\binom nk$ (Parseval). $\mathbf W_k(n):=\min_{B\in\mathrm{Sym}_n(\mathbb F_2)}\mathrm{fs}(F_{B,k})$.

$\overline{\mathcal P}_n=\mathbb F_2^{2n}$ is the phase-free Pauli group, $[a,b]=X^aZ^b$ up to phase. $\mathcal Z_n=\{[0,b]\}$. A stabilizer state $s$ has phase-free group $S(s)$, a Lagrangian. Its support has codimension $t_0(s)$ with $2^{t_0}=|S\cap\mathcal Z_n|$, and dimension $d(s)=n-t_0(s)$. Its support is a coset of the projection of $S$ to the $X$-part.

For $B\in\mathrm{Sym}_n$ put $\mathcal L_B=\{[a,Ba]:a\in\mathbb F_2^n\}$. By S2322 (Description),
$$2^{t(H^{\otimes n}D_Bs)}=\#\{[a,b]\in S(s):Ba=b\}=|S(s)\cap\mathcal L_B|.\tag{0.1}$$

**Expansion fact.** A stabilizer state on a flat of codimension $t$ is a combination of exactly $2^t$ phases: extend its quadratic phase to $\mathbb F_2^n$ and expand the indicator of the flat in the $2^t$ characters of its annihilator. So for $\psi=\sum_{l\le M}c_ls_l$ and any Clifford $C$, with $C$ applied as a function on $\mathbb F_2^n$, $\mathrm{fs}(C\psi)\le\sum_l2^{t_0(Cs_l)}$.

**Right inequality.** A phase is a stabilizer state up to scale, so $\chi(\psi)\le\mathrm{fs}(C\psi)$ for every Clifford $C$. This is the right inequality of S4260(1).

## 1. Universal families replace $\mathrm{Sym}_n$

**Definition 1.1.** A finite multiset $\mathcal F\subseteq\mathrm{Sym}_n(\mathbb F_2)$ is *universal* if for all $a\ne0$ and all $b\in\mathbb F_2^n$,
$$\Pr_{B\in\mathcal F}[Ba=b]=2^{-n}.$$
S2321 says that $\mathrm{Sym}_n$ is universal. A set $\mathcal F$ of $2^n$ matrices is universal iff $B+B'$ is invertible for all distinct $B,B'\in\mathcal F$. Indeed, if all differences are invertible then $B\mapsto Ba$ is injective for $a\ne0$, hence bijective onto $\mathbb F_2^n$. Conversely a singular $B+B'$ with kernel vector $a$ gives $Ba=B'a$, so some $b$ is hit twice, which contradicts probability $2^{-n}$ on a set of size $2^n$.

**Proposition 1.2 (field family).** Let $\theta_1,\dots,\theta_n$ be a basis of $\mathbb F_{2^n}$ over $\mathbb F_2$ and $(B_\lambda)_{jl}=\mathrm{Tr}(\lambda\theta_j\theta_l)$ for $\lambda\in\mathbb F_{2^n}$. Then $\mathcal F_\theta=\{B_\lambda\}$ is universal, of size $2^n$. Every translate $\mathcal F+B_0$ of a universal family is universal.

*Proof.* For $a\ne0$ put $\alpha=\sum_la_l\theta_l\ne0$. Then $(B_\lambda a)_j=\mathrm{Tr}(\lambda\alpha\theta_j)$. If this vanishes for all $j$, then $\mathrm{Tr}(\lambda\alpha\mu)=0$ for all $\mu$, so $\lambda\alpha=0$ by nondegeneracy of the trace form, so $\lambda=0$. The map $\lambda\mapsto B_\lambda a$ is linear and injective, hence bijective. For a translate, $(B+B_0)a=b$ iff $Ba=b+B_0a$. $\square$

With the polynomial basis $\theta_j=\theta^{j-1}$ the $B_\lambda$ are Hankel matrices. Check at $n=2$, $\theta=(1,\zeta)$ with $\zeta^2=\zeta+1$: the family is $0$, $\begin{pmatrix}0&1\\1&1\end{pmatrix}$, $\begin{pmatrix}1&1\\1&0\end{pmatrix}$, $I$. All nonzero members are invertible and it is closed under addition.

**Theorem 1.3 (S4500).** Let $\mathcal F$ be universal. (a) For a stabilizer state $s$, $\mathbb E_{B\in\mathcal F}2^{t(H^{\otimes n}D_Bs)}=2-2^{t_0(s)-n}$. (b) For every nonzero $\psi$,
$$\tfrac12\big(\min_{B\in\mathcal F}\mathrm{fs}(H_uD_B\psi)+1\big)\le\chi(\psi)\le\min_{B\in\mathcal F}\mathrm{fs}(H_uD_B\psi).$$

*Proof.* (a) By (0.1) count pairs in $S(s)$. $[0,0]$ contributes $1$. The $2^{t_0}-1$ elements $[0,b]$, $b\ne0$, contribute $0$. The $2^n-2^{t_0}$ elements with $a\ne0$ contribute $2^{-n}$ each. The total is $1+(2^n-2^{t_0})2^{-n}$.

(b) The right inequality is Section 0. For the left one let $M=\chi(\psi)\ge1$ and $\psi=\sum_{l\le M}c_ls_l$. By (a) the average of the integer $\sum_l2^{t_l(B)}$ over $\mathcal F$ is below $2M$, so some $B\in\mathcal F$ has $\sum_l2^{t_l(B)}\le2M-1$. Apply the expansion fact. $\square$

*Remark 1.4 (size).* A family $\mathcal G$ with $\mathbb E_{B\in\mathcal G}|S\cap\mathcal L_B|\le C$ for all Lagrangians $S$ has $|\mathcal G|\ge2^n/C$: take $S=\mathcal L_{B_1}$ with $B_1\in\mathcal G$, which contributes $2^n/|\mathcal G|$. So $2^n$ is the right order. Checks: $n=1$, $\mathcal F=\{0,1\}$, $s=|+\rangle$ gives average $(2+1)/2=3/2=2-2^{-1}$; $s=|0\rangle$ gives $1=2-2^{0}$.

The sandwich cannot in general be improved to equality by this method. At $n=2$ the groups $\mathcal Z_2$, $\mathcal L_0$, $\mathcal L_{N}$ with $N=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ have no common Lagrangian complement: all four nonsingular $B\in\mathrm{Sym}_2$ have $B+N$ singular. So two terms with groups $\mathcal L_0,\mathcal L_N$ cost at least $3$ for every $B$.

**Alternating version.** A multiset $\mathcal K\subseteq\mathrm{Alt}_n$ is *alt-universal* if for all $a\ne0$, $b\in a^\perp$: $\Pr_{B\in\mathcal K}[Ba=b]=2^{1-n}$. S3500 says that $\mathrm{Alt}_n$ is alt-universal for $n\ge2$. For alternating $B$, $a\cdot Ba=0$, so $\Pr[Ba=b]=0$ for $b\notin a^\perp$. A set of $2^{n-1}$ alternating matrices with pairwise invertible differences (a Kerdock set) is alt-universal: $B\mapsto Ba$ is then injective into $a^\perp$, hence bijective.

**Proposition 1.5 (explicit Kerdock family).** Let $n$ be even, $m=n-1$ (odd), $V=\mathbb F_{2^m}\times\mathbb F_2$, and for $\lambda\in\mathbb F_{2^m}$
$$\beta_\lambda((x,\epsilon),(y,\delta))=\mathrm{Tr}(\lambda^2xy)+\mathrm{Tr}(\lambda x)\mathrm{Tr}(\lambda y)+\epsilon\mathrm{Tr}(\lambda y)+\delta\mathrm{Tr}(\lambda x).$$
In any $\mathbb F_2$-basis of $V$ these are $2^{n-1}$ alternating matrices with pairwise invertible differences. For odd $n$, deleting the last row and column of such a family for $n+1$ gives an alt-universal multiset of size $2^n$.

*Proof.* Symmetry and bilinearity are immediate. Alternating: on the diagonal $\mathrm{Tr}(\lambda^2x^2)+\mathrm{Tr}(\lambda x)^2+2\epsilon\mathrm{Tr}(\lambda x)=\mathrm{Tr}(\lambda x)+\mathrm{Tr}(\lambda x)=0$, by $\mathrm{Tr}(z^2)=\mathrm{Tr}(z)$. Let $\lambda\ne\mu$, $\nu=\lambda+\mu$, and let $(y,\delta)$ lie in the radical of $\beta_\lambda+\beta_\mu$. Put $A=\mathrm{Tr}(\lambda y)$, $C=\mathrm{Tr}(\mu y)$. Testing against $(0,1)$ gives $A+C=0$. Testing against $(x,0)$ for all $x$ gives $\nu^2y+A\lambda+C\mu+\delta\nu=0$, so $\nu^2y+(A+\delta)\nu=0$ and $y=(A+\delta)\nu^{-1}$. If $A+\delta=0$ then $y=0$, $A=0$, $\delta=0$. If $A+\delta=1$ then $y=\nu^{-1}$ and $A+C=\mathrm{Tr}(\nu y)=\mathrm{Tr}(1)=1$ since $m$ is odd, a contradiction. So the radical is zero.

Odd $n$: let $\mathcal K$ be the family for $n+1$, $a\in\mathbb F_2^n\setminus0$, $b\in a^\perp$. The map $B\mapsto B(a,0)$ is a bijection from $\mathcal K$ onto $(a,0)^\perp=a^\perp\times\mathbb F_2$, and the truncation $B'$ has $B'a$ equal to the first $n$ coordinates of $B(a,0)$. So exactly two of the $2^n$ members give $b$. $\square$

Check $n=2$, $m=1$: $\beta_0=0$, $\beta_1=\epsilon y+\delta x$, the whole of $\mathrm{Alt}_2$.

**Theorem 1.6 (S4501).** Let $\mathcal K$ be alt-universal. Clauses 1, 2, 3 of S4284 hold with $\mathrm{Unif}(\mathrm{Alt}_n)$ replaced by $\mathrm{Unif}(\mathcal K)$. In particular, for nonzero $\psi$, $\frac13(\min_{B\in\mathcal K}\mathrm{fs}(H_uD_B\psi)+1)\le\chi(\psi)$. For $\psi=\mathbf 1_{\Lambda_k}$ the functions $F_{B,k}$, $B\in\mathcal K$, are integer-valued.

*Proof.* The proof of S4284 uses $\mathrm{Alt}_n$ only through the law of S3500. By (0.1), $\mathbb E_{\mathcal K}2^t=1+2^{1-n}N_{\mathrm{iso}}(S)$, and the two cases for $N_{\mathrm{iso}}$ are the same. So the expected sum over $M$ terms is below $3M$ and some $B\in\mathcal K$ gives at most $3M-1$. Expand as in Section 0. $i^{x^TBx}=\pm1$ for alternating $B$. $\square$

## 2. A positive fraction of $B$ suffices

**Theorem 2.1 (S4502).** Let $\psi\ne0$, let $\mathcal F$ be universal, and let $\mathcal B_0\subseteq\mathcal F$ have density $\delta>0$ (with multiplicity). Then
$$\chi(\psi)>\frac\delta2\min_{B\in\mathcal B_0}\mathrm{fs}(H_uD_B\psi).$$
Consequently the median of $\mathrm{fs}(H_uD_B\psi)$ over $\mathcal F$ lies in $[\chi(\psi),4\chi(\psi)-1]$. For alt-universal $\mathcal K$ the same holds with $3$ in place of $2$ and $6\chi(\psi)-1$ in place of $4\chi(\psi)-1$.

*Proof.* Let $M=\chi(\psi)$, $\psi=\sum_{l\le M}c_ls_l$, $X(B)=\sum_l2^{t_l(B)}$. Then $\mathrm{fs}(H_uD_B\psi)\le X(B)$ and $\mathbb E_{\mathcal F}X<2M$ by Theorem 1.3(a). Let $T=\min_{\mathcal B_0}\mathrm{fs}\ge1$. Then $\delta\le\Pr[X\ge T]\le\mathbb E X/T<2M/T$.

Median: $\Pr[X\ge4M]<1/2$, so more than half of $\mathcal F$ has $\mathrm{fs}\le4M-1$; and $\mathrm{fs}\ge M$ everywhere. Alt case: $\mathbb E X<3M$ by Theorem 1.6. $\square$

So a lower bound on $\mathrm{fs}(H_uD_B\psi)$ for a positive fraction of $B$ is a lower bound on $\chi(\psi)$. Conversely a lower bound on $\chi$ gives one for all $B$. For the question of $\chi$, $B$ may be assumed generic. At density $\delta=n^{-\epsilon}$ the loss is $n^{\epsilon}$.

Check: $\psi=|+^n\rangle$, $\chi=1$. $\mathrm{fs}(H_uD_B\psi)=2^{\dim\ker B}$. In $\mathcal F_\theta$ only $B=0$ has a kernel, value $2^n$, density $2^{-n}$, and the theorem reads $1>\frac12$. The median is $1$.

## 3. One graph for all symmetric targets

For $a\ne0$ and $b$ the *type* of $(a,b)$ is $(|a\cap b|,|a\setminus b|,|b\setminus a|)$. Two pairs have the same type iff some coordinate permutation carries one to the other. Let $\mathcal T_n$ be the set of types, $T_n=|\mathcal T_n|=\binom{n+3}3-n-1$. Let $N_\theta$ be the number of pairs of type $\theta$. For $B\in\mathrm{Sym}_n$ let $X_\theta(B)=\#\{a\ne0:\mathrm{type}(a,Ba)=\theta\}$ and $\Delta(B)=\max_\theta X_\theta(B)/N_\theta$.

**Lemma 3.1.** $\mathbb E_{B\sim\mathrm{Sym}_n}\sum_\theta X_\theta(B)/N_\theta=T_n2^{-n}$. Hence some $B_0$ has $\Delta(B_0)\le T_n2^{-n}$, and $\Pr_B[\Delta(B)\le T_n2^{-n}/\delta]\ge1-\delta$.

*Proof.* $\mathbb EX_\theta=\sum_{a\ne0}\#\{b:\mathrm{type}(a,b)=\theta\}2^{-n}=N_\theta2^{-n}$ by S2321. Sum over $\theta$. Use that $\Delta$ is at most the sum, and Markov. $\square$

**Theorem 3.2 (S4503).** If $\Delta(B_0)\le\kappa2^{-n}$, then for every nonzero $S_n$-invariant $\psi$,
$$\chi(\psi)\le\mathrm{fs}(H_uD_{B_0}\psi)\le(1+\kappa)\chi(\psi).$$
So there is one matrix $B_0$ with $\chi(D^n_k)\le\mathrm{fs}(F_{B_0,k})\le(1+T_n)\chi(D^n_k)$ for all $k$ simultaneously, and a uniformly random $B_0$ has this with $1+2T_n$ with probability at least $1/2$.

*Proof.* Let $P_\pi$ be the permutation matrix of $\pi\in S_n$ and $B_\pi=P_\pi B_0P_\pi^{-1}$. For $(a,b)$ with $a\ne0$: $B_\pi a=b$ iff $B_0P_\pi^{-1}a=P_\pi^{-1}b$. For uniform $\pi$ the pair $(P_\pi^{-1}a,P_\pi^{-1}b)$ is uniform on the pairs of the type $\theta$ of $(a,b)$. So $\Pr_\pi[B_\pi a=b]=X_\theta(B_0)/N_\theta\le\kappa2^{-n}$. By (0.1), for a stabilizer state $s$,
$$\mathbb E_\pi2^{t(H^{\otimes n}D_{B_\pi}s)}\le1+(2^n-2^{t_0})\kappa2^{-n}\le1+\kappa.$$
For $\psi=\sum_{l\le M}c_ls_l$ some $\pi$ has $\sum_l2^{t_l(B_\pi)}\le(1+\kappa)M$, so $\mathrm{fs}(H_uD_{B_\pi}\psi)\le(1+\kappa)M$. Now $D_{B_\pi}=P_\pi D_{B_0}P_\pi^{-1}$ since $P_\pi^T=P_\pi^{-1}$. With $P_\pi^{-1}\psi=\psi$ and $H^{\otimes n}P_\pi=P_\pi H^{\otimes n}$ we get $H_uD_{B_\pi}\psi=P_\pi H_uD_{B_0}\psi$, and $\mathrm{fs}$ is invariant under coordinate permutations. $\square$

Check $n=1$: $T_1=2$. $B_0=0$ has $X_{(0,1,0)}=1$, $X_{(1,0,0)}=0$, so $\Delta=1=T_12^{-1}$. For $\psi=|+\rangle$, $\mathrm{fs}(H_uD_0\psi)=2\le3$. The loss $1+T_n\approx n^3/6$ comes from Markov over types. I do not know its true order. A smaller loss needs a bound on how much of a type class one Lagrangian can contain.

## 4. The peak of a generic $F_{B,k}$, and the cap on any uncertainty principle

**Definition 4.1.** $\Phi:\mathbb N\to\mathbb R$ is a *valid uncertainty function* if $\mathrm{pk}(g)\le\Phi(s)$ for every $n$ and every nonzero combination $g$ of at most $s$ phases on $\mathbb F_2^n$. By S3421(2), $\mathcal B_{\mathrm{DP}}$ is valid. Put $\Psi_\Phi(L)=\min\{s:\Phi(s)\ge L\}$. Then $\mathrm{fs}(g)\ge\Psi_\Phi(\mathrm{pk}(g))$ is what a peak argument proves.

**Lemma 4.2.** Every valid $\Phi$ has $\Phi(s)>s^2/4$, so $\Psi_\Phi(L)\le\lceil2\sqrt L\rceil$.

*Proof.* On $\mathbb F_2^2$, $\delta_0=\frac12\big(1-(-1)^{(1+y_1)(1+y_2)}\big)$, two phases. So $\delta_0$ on $\mathbb F_2^{2r}$ is a combination of $2^r$ phases, with $\mathrm{pk}=4^r$. Given $s$, take $r=\lfloor\log_2s\rfloor$: $2^r\le s<2^{r+1}$, so $\Phi(s)\ge4^r>s^2/4$. $\square$

**Theorem 4.3 (S4504).** Let $2\le k\le n$, $0<\delta\le1$. With probability at least $1-\delta$ over uniform $B\in\mathrm{Sym}_n$,
$$\mathrm{pk}(F_{B,k})\le P_k(n,\delta):=4\binom k2\binom{n-2}{k-2}\big(n\ln2+\ln(4/\delta)\big).$$
Moreover, for every decomposition of $D^n_k$ into $M$ stabilizer states, the set of $B$ with both $\mathrm{fs}(F_{B,k})<4M$ and $\mathrm{pk}(F_{B,k})\le P_k(n,\frac14)$ has density at least $\frac14$. At such $B$ a peak argument with a valid $\Phi$ gives $4M>\Psi_\Phi(\mathrm{pk}(F_{B,k}))$, and $\Psi_\Phi(\mathrm{pk}(F_{B,k}))\le\lceil2\sqrt{P_k(n,\frac14)}\rceil$. So the lower bound on $M$ it proves is at most $\frac14\lceil2\sqrt{P_k(n,\frac14)}\rceil=O_k(n^{(k-1)/2})$.

*Proof.* Fix the diagonal of $B$ and $y$. Let $\epsilon_e=(-1)^{B_e}$ for pairs $e$; these are independent uniform signs. $F_{B,k}(y)=\sum_{|T|=k}w_T\prod_{e\subset T}\epsilon_e$ with $|w_T|=1$, and each product is nonempty because $k\ge2$, so the conditional mean is $0$. Flipping $\epsilon_e$ changes only the $\binom{n-2}{k-2}$ terms with $T\supseteq e$, each by modulus at most $2$. McDiarmid's inequality for the real and for the imaginary part gives, with $\binom n2\binom{n-2}{k-2}=\binom nk\binom k2$ and $A=\binom nk\binom k2\binom{n-2}{k-2}$,
$$\Pr[|\mathrm{Re}F(y)|\ge\tau]\le2e^{-\tau^2/(2A)},$$
and the same for the imaginary part. A union over $2^n$ points $y$ and the two parts, with $\tau^2=2A(n\ln2+\ln(4/\delta))$, fails with probability at most $\delta$. Then $|F(y)|^2\le2\tau^2$ for all $y$. Divide by $\mathbb E|F|^2=\binom nk$.

For the second claim take $\delta=\frac14$ and $X(B)=\sum_l2^{t_l(B)}$. By S2322, $\Pr[X\ge4M]<\frac12$. So a set of density at least $\frac14$ has both properties. The last sentence is Lemma 4.2 and the monotonicity of $\Psi_\Phi$. $\square$

Numbers: $P_2\sim2.8n$, $P_3\sim8.3n^2$, $P_4\sim8.3n^3$, $P_5\sim4.6n^4$. The cap $\frac12\sqrt{P_k}$ is about $0.83\sqrt n$, $1.44n$, $1.44n^{3/2}$, $1.07n^2$. So **for $k\le5$ no uncertainty principle, however strong, gets $n^{2+\epsilon}$ from the peak of $F_{B,k}$ at the $B$ the transfer supplies**. Even $Q(n)=2^{n/2}$ would not help, because the obstacle is the peak and not $\Phi$. At $k=2$ the cap is below the known linear bound.

Comparison: a sum of $n$ orthonormal phases normalised at $0$ has $\mathrm{pk}=n$. So the peak of a generic $F_{B,2}$ does not separate it from $\mathrm{fs}=O(n)$. I expect $\mathrm{pk}(F_{B,k})=O_k(n)$ for generic $B$ at all $k$, which would remove the condition $k\le5$; the bounded-differences proof does not give it.

## 5. Type-$t$ frames: interpolation and barrier

A *frame* is a Lagrangian $\mathcal L\le\overline{\mathcal P}_n$. Choose a Clifford $C$ with $C\mathcal LC^\dagger=\mathcal Z_n$ and put $g_{\mathcal L}=C\mathbf 1_{\Lambda_k}$, a function on $\mathbb F_2^n$. The states $\phi_w=C^\dagger|w\rangle$ form a stabilizer basis with phase-free group $\mathcal L$, and $g_{\mathcal L}(w)=\langle\phi_w,\mathbf 1_{\Lambda_k}\rangle$ up to the choice of $C$. Write $2^t=|\mathcal L\cap\mathcal Z_n|$ and let $E$ be the $X$-projection of $\mathcal L$, $\dim E=n-t=:d$. Each $\phi_w$ has modulus $2^{-d/2}$ on one coset of $E$, and the $2^d$ basis states on a given coset form an orthonormal basis of the functions on it.

For a stabilizer state $s$, $Cs$ has group $CS(s)C^\dagger$, which meets $\mathcal Z_n$ in $|S(s)\cap\mathcal L|$ elements. So by the expansion fact,
$$\mathrm{fs}(g_{\mathcal L})\le\sum_l|S(s_l)\cap\mathcal L|\quad\text{for any decomposition }\mathbf 1_{\Lambda_k}=\sum_lc_ls_l.\tag{5.1}$$

**Lemma 5.1 (peak in a frame).** With $m_c=|(c+E)\cap\Lambda_k|$,
$$\frac{2^t\max_cm_c}{\binom nk}\le\mathrm{pk}(g_{\mathcal L})\le\frac{2^t\max_cm_c^2}{\binom nk}\le2^t\binom nk.$$

*Proof.* $\sum_w|g(w)|^2=\binom nk$, so $\mathbb E|g|^2=2^{-n}\binom nk$. On a coset with $m_c$ layer points, Parseval on that coset gives $\sum_w|g(w)|^2=m_c$ over its $2^d$ basis states, so some $|g(w)|^2\ge2^{-d}m_c$. Also $|g(w)|\le2^{-d/2}m_c$ for $\phi_w$ on that coset. $\square$

At $t=0$ this is the bound $\mathrm{pk}\le\binom nk$ of brief Fact 7. At $t=n$ it gives $\mathrm{pk}=2^n/\binom nk$.

**The family.** For $E\le\mathbb F_2^n$ of dimension $d=n-t$ and $B\in\mathrm{Sym}_n$ put
$$\mathcal L_{E,B}=\{[a,b]:a\in E,\ b+Ba\in E^\perp\}.$$
It has $2^d2^t=2^n$ elements. It is isotropic: for two elements, $a\cdot b'+a'\cdot b=a\cdot Ba'+a'\cdot Ba=0$, as $a\cdot E^\perp=a'\cdot E^\perp=0$ and $B$ is symmetric. So it is a Lagrangian, with $\mathcal L_{E,B}\cap\mathcal Z_n=\{[0,b]:b\in E^\perp\}$ of size $2^t$. $t=0$ gives $\mathcal L_B$ and $t=n$ gives $\mathcal Z_n$. In coordinates this is a partial Walsh transform along $E$ after $D_B$.

**Theorem 5.2 (S4505).** Let $E$ be uniform among $d$-dimensional subspaces and $B$ uniform in $\mathrm{Sym}_n$, independent. For a stabilizer state $s$ with support dimension $d(s)=n-t_0$,
$$\mathbb E|S(s)\cap\mathcal L_{E,B}|=1+(2^{t_0}-1)\frac{2^t-1}{2^n-1}+(2^n-2^{t_0})\frac{1-2^{-d}}{2^n-1}\le2+2^{t-d(s)}.$$
Hence for every decomposition $D^n_k=\sum_{l\le M}c_ls_l$ and every $0\le t\le n$, with $\Sigma_t=\sum_l(2+2^{t-d(s_l)})$ and $s=\lfloor\Sigma_t\rfloor$,
$$\mathcal B_{\mathrm{DP}}(s)\ge\frac{2^t}{\binom nk},\qquad\text{so}\qquad4\sqrt{s\log_2(2s)}\ge t-\log_2\binom nk.$$

*Proof.* Count $S=S(s)$. $[0,0]$ is always in $\mathcal L_{E,B}$. For $b\ne0$, $[0,b]\in\mathcal L_{E,B}$ iff $b\in E^\perp$, and $E^\perp$ is uniform of dimension $t$, probability $\frac{2^t-1}{2^n-1}$. For $a\ne0$: $\Pr[a\in E]=\frac{2^d-1}{2^n-1}$, and given $E\ni a$, $b+Ba$ is uniform by S2321, so it lies in $E^\perp$ with probability $2^{t-n}=2^{-d}$. The product is $\frac{1-2^{-d}}{2^n-1}$. This proves the identity.

The third term is at most $1$ since $2^n-2^{t_0}\le2^n-1$. For the second term, $(2^{t_0}-1)(2^t-1)2^n\le2^{t_0+t}(2^n-1)$, because the difference of the two sides is $2^n(2^{t_0}+2^t-1)-2^{t_0+t}\ge2^{n+t}-2^{t_0+t}\ge0$. So the second term is at most $2^{t_0+t-n}=2^{t-d(s)}$.

By linearity some $(E,B)$ has $\sum_l|S(s_l)\cap\mathcal L_{E,B}|\le\Sigma_t$. By (5.1), $g=g_{\mathcal L_{E,B}}$ is a combination of at most $s$ phases. By S3421(2), padded with zero coefficients, $\mathrm{pk}(g)\le\mathcal B_{\mathrm{DP}}(s)$. By Lemma 5.1, $\mathrm{pk}(g)\ge2^t/\binom nk$, since some coset meets $\Lambda_k$. The last inequality is S4391. $\square$

Checks. $t=0$ gives the identity of S2322. $t=n$ gives $2^{t_0}$. If all $d(s_l)\ge t$ then $\Sigma_t\le3M$: this is S4394(A) up to the factor $3$. The new content is that a few low-dimensional terms are allowed, each at the price $2^{t-d(s_l)}$. The price is exact on $|0^n\rangle$: it has $d=0$ and costs $2^t$ in every frame of type $t$.

**Corollary 5.3.** Put $W_t=\sum_{l:d(s_l)<t}2^{t-d(s_l)}$ and $s=\lfloor3M+W_t\rfloor$. If $t\ge\log_2\binom nk$ then $(t-\log_2\binom nk)^2\le16\,s\log_2(2s)$. In words: a decomposition with $M\ll t^2/\log n$ terms carries low-dimensional terms of total weight $W_t\gtrsim t^2/\log n$ at every scale $t\gg k\log n$.

*Proof.* $2+2^{t-d}\le3$ for $d\ge t$, and $2+2^{t-d}\le3+2^{t-d}$ for $d<t$. So $\Sigma_t\le3M+W_t$. The function $s\log_2(2s)$ increases in $s$. $\square$

**Proposition 5.4 (S4506, frame barrier).** Let $\mu$ be a probability distribution on frames with $\mathbb E_\mu|S\cap\mathcal L|\le\kappa$ for every Lagrangian $S$. Then $\mathbb E_\mu\mathrm{pk}(g_{\mathcal L})\le\kappa\binom nk$. For every $M$-term decomposition of $D^n_k$, a set of frames of $\mu$-measure at least $\frac14$ has both $\mathrm{fs}(g_{\mathcal L})\le2\kappa M$ and $\mathrm{pk}(g_{\mathcal L})\le4\kappa\binom nk$. So a peak argument with any valid $\Phi$ at these frames proves at most $M\ge\frac1{2\kappa}\lceil4\sqrt{\kappa\binom nk}\rceil$.

*Proof.* Take $S=\mathcal Z_n$: $\mathbb E_\mu2^{t(\mathcal L)}\le\kappa$, and Lemma 5.1 gives the first claim. By Markov the cost in (5.1) exceeds $2\kappa M$ with probability at most $\frac12$, and $\mathrm{pk}>4\kappa\binom nk$ with probability at most $\frac14$. The last claim is Lemma 4.2. $\square$

So a frame family that works for all decompositions has $\log_2\kappa+\log_2\binom nk$ bits at most, and the families with $\kappa=O(1)$ have $O(k\log n)$ bits. This is brief Fact 7 for all frames, not only the $\mathcal L_B$. To get more bits one must use frames adapted to the decomposition, as in Theorem 5.2, and those frames are expensive on low-dimensional terms.

## 6. Rank-separated decompositions

**Proposition 6.1 (S4509).** Let $F_{B,k}=\sum_{l\le s}c_l\tau_l$ with phases $\tau_l$ of bilinear forms $M^{(l)}$, and let $\lambda$ be the least eigenvalue of $G=(\mathbb E\bar\tau_l\tau_{l'})$. Then $s\ge\lambda/F(D^n_k)$. If $\mathrm{rk}(M^{(l)}+M^{(l')})\ge2\log_2(2s)$ for all $l\ne l'$, then $s>\frac1{2F(D^n_k)}$. For $k=3$, $n\ge10$ this reads $s>\frac4{225}\binom n3$.

*Proof.* If $\lambda=0$ there is nothing to prove. $\binom nk=\mathbb E|F|^2=c^*Gc\ge\lambda\|c\|_2^2$. The unit vector $F/\binom nk^{1/2}$ is Clifford-equivalent to $D^n_k$ and the $\tau_l$ are unit stabilizer states, so $|\mathbb E\bar F\tau_l|^2\le\binom nkF(D^n_k)$. Then $\binom nk=\sum_lc_l\mathbb E\bar F\tau_l\le\|c\|_1(\binom nkF)^{1/2}\le(s\|c\|_2^2\binom nkF)^{1/2}\le\binom nk(sF/\lambda)^{1/2}$. So $s\ge\lambda/F$.

The ratio $\bar\tau_l\tau_{l'}$ is a phase with bilinear form $M^{(l)}+M^{(l')}$, so its mean has modulus $0$ or $2^{-\mathrm{rk}/2}$ (S3505(3) with $J=[n]$, after multiplying by the character $(-1)^{|y|}$). Under the hypothesis, each off-diagonal entry of $G$ has modulus at most $\frac1{2s}$, and Gershgorin gives $\lambda>\frac12$. For $k=3$ use S0063. $\square$

So every full-support decomposition of $F_{B,3}$ with fewer than $\frac4{225}\binom n3$ terms contains two phases at rank distance below $2\log_2(2s)$, for every $B$. This is S1710 and S0063 in Walsh form; the point is that it replaces the peak by the correlation with $F$ itself, and that gains the full $\binom nk$ for every $B$, generic ones included. At orthonormal decompositions it gives $s\ge1/F$. If $\lambda\ge s^{-\theta}$ it gives $s\ge F^{-1/(1+\theta)}$, which is superquadratic for $\theta<\frac k2-1$.

## 7. Exact case $k=1$

Here $F_{B,1}=\sum_ja_ju_j$ with $a_j=i^{B_{jj}}$, so it depends only on the diagonal of $B$. Let $q=\sum_jB_{jj}$ count the entries $i$ and $p=n-q$.

Three identities.
- Pair: $u_1+iu_2=\varpi\,\psi$ with $\varpi=1+i$ and $\psi=i^{y_1-y_2+2y_1y_2}$. Check at $(0,0),(1,0),(0,1),(1,1)$: $\varpi$, $\varpi i$, $-\varpi i$, $-\varpi$.
- Triple: $u_1+u_2+u_3=2\mathrm{Maj}+u_1u_2u_3$, where $\mathrm{Maj}=\frac12(u_1+u_2+u_3-u_1u_2u_3)=(-1)^{y_1y_2+y_1y_3+y_2y_3}$ is the majority sign, a real phase.
- Value set: if $F=c_1\tau_1+c_2\tau_2$ with $\mu_4$-valued $\tau_j$ and $F$ has a zero, then every nonzero value of $|F|$ lies in $|c_1|\{\sqrt2,2\}$. Indeed $\rho=\tau_2/\tau_1$ takes a value $\lambda\in\mu_4$ with $c_1+c_2\lambda=0$ at the zero, so $|F|=|c_1||1-\rho/\lambda|$ everywhere, and $|1-\zeta|\in\{0,\sqrt2,2\}$ for $\zeta\in\mu_4$.

**Theorem 7.1 (S4507).** (a) $\lceil n/2\rceil\le\mathrm{fs}(F_{B,1})\le\min(p,q)+\lceil\frac23|p-q|\rceil$. (b) $\mathbf W_1(n)=\lceil n/2\rceil=\chi(W_n)$, attained at every $B$ with $|p-q|\le1$. (c) $\mathrm{fs}(\sum_{j\le n}u_j)=1,2,2,3$ for $n=1,2,3,4$. So for $n=4$ no alternating $B$ attains $\mathbf W_1(4)=2$; the diagonal of $B$ is needed for exactness.

*Proof.* (a) The lower bound is Section 0 with S0030. Upper bound: pair $\min(p,q)$ entries $1$ with entries $i$ by the pair identity, one phase each. Split the remaining $r=|p-q|$ equal entries into triples and at most one rest of size $1$ or $2$. The triple identity costs $2$ per triple, a rest of size $j$ costs $j$. The total for the rest is $\lceil2r/3\rceil$.

(b) follows from (a), and S0030 gives $\chi(W_n)=\lceil n/2\rceil$.

(c) $n=1$ is a character. $n=2$: $u_1+u_2$ has a zero, so it is not a multiple of a phase, and it has two terms. $n=3$: (a) gives $2$. $n=4$: (a) gives at most $3$; a single phase is excluded by the zero at $|y|=2$. $F=\sum_{j\le4}u_j$ has a zero at $|y|=2$, and $|F|$ takes the values $2$ and $4$, with ratio $2$. The value set allows only ratios $1,\sqrt2,1/\sqrt2$. So two phases are impossible. $\square$

The optimal decomposition at $p=q$ is orthogonal: the phases $\psi_m$ on disjoint pairs have mean zero, so they are orthonormal. Proposition 6.1 then gives $s\ge n/\rho_1$ with $\rho_1=9/4$ (S3796), that is $\frac49n$, against the true $\frac12n$. So at $k=1$ the correlation bound for orthogonal decompositions is within a factor $\frac98$ of the truth.

## 8. Exact case $k=2$, $n\le6$, and the upper side

$E_n$ is the even-weight subspace. On $E_n$, $(-1)^{e_2(x)}=(-1)^{|x|/2}$, and the bilinear form of the $\mathbb Z_4$-phase $2e_2$ is $x^T(J+I)y$, which on $E_n$ equals the dot product. So $s_1=\mathbf 1_{E_n}$ has form $0$ and $s_2=\mathbf 1_{E_n}(-1)^{e_2}$ has form $\mathrm{dot}$. By weights: for $n\le5$, $\mathbf 1_{\Lambda_2}=\frac12(s_1-s_2)$; for $n=6$, $\mathbf 1_{\Lambda_2}=\frac12(s_1-s_2)-\delta_{\mathbf 1}$. The weights $0,2,4,6$ have $e_2$ even, odd, even, odd.

By S3507(1), $t(H^{\otimes n}D_Bs)=\dim\ker((Q+B)|_U)$. So $s_1,s_2$ both map to single phases iff $\beta=B|_{E_n}$ and $\beta+\mathrm{dot}$ are nondegenerate on $E_n$. The radical of $\beta$ is $\{v\in E_n:Bv\in E_n^\perp\}$, and $E_n^\perp=\{0,\mathbf 1\}$.

**Theorem 8.1 (S4508).** $\mathbf W_2(n)=\chi(D^n_2)$ for $2\le n\le6$, with values $1,2,2,2,3$. Witnesses: any $B$ for $n=2$; $B=\mathrm{diag}(0,0,1)$ for $n=3$; for $n=4$,
$$B_4=\begin{pmatrix}1&0&0&0\\0&1&1&0\\0&1&0&0\\0&0&0&0\end{pmatrix};$$
$B_5=A(C_5)$, the adjacency matrix of the $5$-cycle, for $n=5$; $B_6=A(C_5)\oplus(1)$ for $n=6$.

*Proof.* Lower bounds: $\chi(D^2_2)=1$; $\chi(D^3_2)\ge2$ by S0315; $\chi=2,2,3$ at $n=4,5,6$ by S4201. With Section 0 it remains to give the upper bounds.

$n=2$: $F_{B,2}$ is a unit times the character $u_1u_2$. $n=3$: $a=(1,1,i)$, $F_{B,2}=u_1u_2+iu_1u_3+iu_2u_3=u_2(u_1+iu_3)+iu_1u_3=\varpi u_2\psi(y_1,y_3)+iu_1u_3$, two phases.

$n=4$: $B_4v=(v_1,v_2+v_3,v_2,0)$ and $(B_4+I)v=(0,v_3,v_2+v_3,v_4)$. Neither can equal $\mathbf 1$, by the last and the first coordinate. $B_4v=0$ forces $v_1=v_2=v_3=0$, then $v_4=0$ as $v\in E_4$. $(B_4+I)v=0$ forces $v_2=v_3=v_4=0$, then $v_1=0$. So both forms are nondegenerate.

$n=5$: identify $\mathbb F_2^5$ with $\mathbb F_2[x]/(x^5+1)$. $A=A(C_5)$ is multiplication by $x+x^4$. $E_5$ is the ideal $(x+1)$, isomorphic to $\mathbb F_{16}$, as $x^4+x^3+x^2+x+1$ is irreducible over $\mathbb F_2$. On $E_5$, $A$ is multiplication by $\zeta=\alpha+\alpha^{-1}$, $\alpha$ of order $5$. $\zeta\ne0$ as $\alpha^2\ne1$, and $\zeta\ne1$ as $\alpha^3\ne1$. So $A$ and $A+I$ are injective on $E_5$ and map it into $E_5$, and $\mathbf 1\notin E_5$. So both forms are nondegenerate. Direct check: $A(11000)=11101$, $A(10100)=00011$, $A(11110)=10010$.

$n=6$: write $v=(v',v_6)$. $B_6v=(Av',v_6)$. $\mathrm{im}A\subseteq E_5$ and $\ker A=\{0,\mathbf 1_5\}$. If $B_6v=0$ then $v_6=0$, so $v'\in E_5$ and $Av'=0$, so $v'=0$. $B_6v=\mathbf 1$ needs $Av'=\mathbf 1_5\notin E_5$. Next $(B_6+I)v=((A+I)v',0)$, which is not $\mathbf 1$. $A+I$ is invertible on $\mathbb F_2^5=E_5\oplus\langle\mathbf 1_5\rangle$, so $(B_6+I)v=0$ forces $v'=0$, then $v_6=0$. Both forms are nondegenerate, and $\delta_{\mathbf 1}$ maps to a character. So $\mathrm{fs}(F_{B_6,2})\le3$. $\square$

So at $k=2$ the factor $2$ of S4260 is not lost for $n\le6$. At $n=4$ an alternating $B$ cannot work with the sieve pair, since an alternating form on the $3$-dimensional $E_4$ is degenerate. At $n=3$ no $B$ works with the sieve pair: $\mathrm{dot}$ on $E_3$ is the matrix $\sigma=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ in the basis $110,011$, and adding $\sigma$ to each of the four invertible symmetric $2\times2$ matrices gives a singular matrix. That is why the witness at $n=3$ is pair plus point.

**Lemma 8.2 (pointwise product).** $\mathrm{fs}(fg)\le\mathrm{fs}(f)\mathrm{fs}(g)$ and $\mathrm{fs}(f^2)\le\binom{\mathrm{fs}(f)+1}2$, since a product of phases is a phase.

This gives the upper side in Walsh form. For even $n$ and a balanced diagonal $B$, $f=F_{B,1}=\varpi\sum_{m\le n/2}\psi_m$ and $\sum_ja_j^2=0$, so $F_{B,2}=\frac12f^2=i\sum_m\psi_m^2+2i\sum_{m<m'}\psi_m\psi_{m'}$. That is $\binom{n/2+1}2\sim\frac14\binom n2$ orthonormal phases ($\psi_m$ and $\psi_m^2=u_{2m-1}u_{2m}$ have mean zero and live on disjoint pairs). The map $y\mapsto(\psi_m(y))_m$ is the Gray bijection $\mathbb F_2^n\to\mu_4^{n/2}$, so these are the low-weight characters of $\mathbb Z_4^{n/2}$. The record $c_2^*\le\frac3{16}$ of S0312 is below this $\frac14$; the bound of Proposition 6.1 for orthogonal decompositions is $\frac{32}{225}$ (S0345).

**Why $k=2$ resists.** Four separate reasons, each a statement above.

1. *The sign pattern.* $F_{B,1}$ sees only $(p,q)$. $F_{B,2}$ sees the whole graph $B$ modulo $\langle I,J\rangle$, because $I$ and $J$ act on $\Lambda_2$ by scalars. By Theorem 2.1 the relevant $B$ is generic. A bound at one structured $B$ does not transfer: such a $B$ has density too small for Theorem 2.1.
2. *Capacity of descent.* At $k=1$, the proof of S0030 removes one term per two qubits, and the pairs show that this is exact. A projection descent that kills $L$ terms per $q$ qubits certifies $\frac Lqn$ and no more (S0311, Note 3, Theorem 5). A quadratic bound needs $L\sim n$: a Pauli with nonzero $X$-part shared by $\Omega(n)$ terms (S0336). Nothing forces such a Pauli.
3. *Analysis sees too little.* The peak of a generic $F_{B,2}$ is at most $O(n)$ times the average (Theorem 4.3), the same as for a sum of $n$ orthonormal phases. Level sets are capped at linear (Section 9). At $k=1$ this did not matter since the truth is linear.
4. *Additive structure of the layer.* $\Lambda_1$ is affinely independent, so a $d$-flat holds at most $d+1$ of its points, and the orthogonal pairs are optimal at every $n$. $\Lambda_2$ contains $2$-flats (4-cycles), and the constant state on the even-weight flat of six qubits has squared overlap $225/32$ with $\mathbf 1_{\Lambda_2}$ (S0345). The two sieve phases are non-orthogonal for $n=3,4,5$ (overlap $-\frac12,-\frac12,-\frac14$) and they carry the optimal decompositions for $n=4,5,6$. Their Walsh support is all weights $\equiv2\pmod4$. Up to $n=6$ the junk is empty or one point. From $n=7$ it is the layer $\Lambda_6$ of S1160, and the rank jumps to at least $5$ (S0328). So the sieve route needs the truncation of a phase to low degree, which is not a stabilizer operation.

## 9. Level sets: $n$ bits, but only a linear bound

**Proposition 9.1.** If $g$ is a combination of $s$ phases, every nonempty level set of $|g|$ has density at least $2^{-3(s-1)}$.

*Proof.* Let $\rho_l=\tau_l/\tau_1=i^{a_l}$ for $2\le l\le s$. The fibre of $(\rho_l)_l$ through $y_0$ is cut out by $s-1$ linear and $s-1$ quadratic equations over $\mathbb F_2$, one pair for the two bits of $a_l$. By Warning's second theorem a nonempty solution set has density at least $2^{-3(s-1)}$. On it, $g=\tau_1\sum_lc_l\rho_l(y_0)$ has constant modulus. $\square$

This is the fibre bound behind $2^{2d+\ell'}$ in S2385, read on level sets. It extracts up to $n$ bits on the Walsh side: for $B=0$ the level set $\{|F_{0,k}|=\binom nk\}=\{0,\mathbf 1\}$ has density $2^{1-n}$, so $\mathrm{fs}(F_{0,k})\ge1+\frac{n-1}3$. It cannot go further. $g=\sum_{j\le n}u_j$ has the same smallest level set and $\mathrm{fs}(g)\le\lceil\frac23n\rceil$ by Theorem 7.1. At $n=3m$, $s=2m$ this is a combination of $s$ phases with a level set of density $2^{1-3s/2}$. So the exponent in Proposition 9.1 is right up to a factor $2$, and the analogue of $\log_2\mathcal B(s)\approx\sqrt s$ is false for level sets.

**Remark 9.2 (degree, depth, flattening on the Walsh side).** These tools are vacuous here, for the following reasons.
- Depth. S1481 gives $v_\varpi(a_T)\ge|T|-D$. By S3502, $a_T(F_{B,k})=(-2)^{|T|}C_{B,T}$ has $v_\varpi\ge2|T|$. So $D=0$ satisfies it for every $T$, and no depth is forced. This is the contrast with $\delta_0$, where the degree is $n$.
- Top degree. S3515 asks for a donor at each $k$-set $S$. The single character $(-1)^{|y|}$ has $[z^S]=(-2)^k$ at every $S$, the valuation of $F_{B,k}$. So one term can serve as donor at all $S$. What is forced is the vanishing of all coefficients of degree above $k$, that is, the truncation.
- Flattening. The Cayley matrix $F(a+b)$ has rank $\binom nk$ on $\mathbb F_2^n$, and a phase of rank $r$ has rank $2^r$. Rank is subadditive, but it is larger on the terms than on the target unless all $r\lesssim k\log n$. It gives only $\sum_l2^{r_l}\ge\binom nk$.

## 10. What an fs statement must say, and the simplest open cases

Let $k$ be fixed.

1. S0622 at $k$: $\chi(D^n_k)\ge n^{2+\epsilon}$.
2. $\mathbf W_k(n)\ge n^{2+\epsilon}$. Equivalent to item 1 up to the factor $2$ (Theorem 1.3).
3. $\mathrm{fs}(F_{B,k})\ge n^{2+\epsilon}$ for all $B$ in a subset of density $n^{-\epsilon/2}$ of a chosen universal family, for example the Hankel matrices. It implies item 1 with exponent $2+\epsilon/2$ (Theorem 2.1). Item 1 implies it for all $B$.
4. $\mathrm{fs}(F_{B_0,k})\ge n^{5+\epsilon}$ for one graph $B_0$ with $\Delta(B_0)\le T_n2^{-n}$. It implies item 1 up to the loss $1+T_n$ (Theorem 3.2). This is a statement on one sequence of polynomials once $B_0$ is fixed. Only $k\ge6$ can satisfy it, as $\mathrm{fs}\le\binom nk$.

With S0623, each implies S0023. A hypothesis of a different kind: if rank-attaining full-support decompositions of $F_{B,k}$ have $\lambda_{\min}(G)\ge s^{-\theta}$ with $\theta<\frac k2-1$ then item 1 holds (Proposition 6.1).

At $k=2$: S1125 is equivalent to $\mathbf W_2(n)\ge n^{1+\epsilon}$.

**Simplest open case.** The bipartite form. For $A\in\{\pm1\}^{m\times m}$ and $a,b\in\{1,i\}^m$ put $G_{A,a,b}(u,v)=\sum_{j,l}a_jA_{jl}b_lu_jv_l$. Every $B$ on $L\sqcup R$ gives such a form for $W_m\otimes W_m$, with $A_{jl}=(-1)^{B_{jl}}$ across the cut; the blocks inside $L$ and $R$ enter only through their diagonals. By Theorem 2.1 with $\mathcal F=\mathrm{Sym}_{2m}$: if for a uniformly random $(A,a,b)$ one has $\mathrm{fs}(G_{A,a,b})\ge T$ with probability at least $\delta$, then $\gamma(m,m)>\delta T/2$, and $\chi(D^{2m}_2)\ge\gamma(m,m)$ by S0320. So the question is: is a random bilinear form in $\pm1$ variables a sum of $O(m)$ quadratic phases? By Theorem 2.1 and $\gamma(m,m)\le\lceil m/2\rceil^2$, more than half of the forms have $\mathrm{fs}\le4\lceil m/2\rceil^2-1$. Even $\mathrm{fs}\ge m^{1+\epsilon}$ with probability $m^{-\epsilon/2}$ is open and would give S1125.

The smallest numerical instance is the $3\times b$ form: is $\gamma(3,b)\ge(\frac12+\epsilon)b$? This is the target of the open question S0368.

**Proposition 10.1 (double count on one side).** Let $\sum_{j,l}\alpha_{jl}|e_j\rangle|f_l\rangle$, all $\alpha_{jl}\ne0$, on $L\sqcup R$ with $|L|=|R|=m$, be $\sum_lc_ls_l$ with stabilizer states on flats $A_l$, and let $\pi_L$ be the projection to the coordinates of $L$. Then $\sum_l(\dim\pi_L(A_l)+1)\ge m\lceil m/2\rceil$. So if all $\dim\pi_L(A_l)\le r$, the number of terms is at least $m\lceil m/2\rceil/(r+1)$.

*Proof.* Restrict to $x_L=e_j$. The target becomes a nowhere-zero weighting of $W_m$ on $R$, of rank at least $\lceil m/2\rceil$ by S0317. A term survives only if $e_j\in\pi_L(A_l)$. So each $e_j$ lies in at least $\lceil m/2\rceil$ of the flats $\pi_L(A_l)$. The $e_j$ are affinely independent, so a flat of dimension $r$ contains at most $r+1$ of them. Sum over $j$. $\square$

This is quadratic when the flats project to bounded dimension on one side, and it is only linear for large projections. In the phase picture, the term with cross block $C_l$ and no quadratic part on $L$ has $\dim\pi_L(A_l)=\mathrm{rk}\,C_l$. The other extreme, terms maximally entangled across the cut, is the operator bound of S3421, which gives $m^2/\log m$. Between the two extremes nothing is known.

For $k=3$ the same reduction gives the tripartite form $\sum a_jb_lc_m(-1)^{C_{jl}+C'_{lm}+C''_{jm}}u_jv_lw_m$, by S3796. Note that its sign tensor has only $3m^2$ free bits against $m^3$ monomials. That is why counting gives nothing at any $k$: the family $\{F_{B,k}\}$ has $2^{O(n^2)}$ members, about the number of phases, so one phase's worth of information already names $B$. Random signs on $\binom nk$ monomials would have $\mathrm{fs}\ge\binom nk/O(n^2)$ by counting (Odlyzko), and these are not the $F_{B,k}$.
