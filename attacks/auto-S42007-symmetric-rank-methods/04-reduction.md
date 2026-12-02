# 04. Reduction: Conjecture DD implies S41800

Agent E, 2026-12-02. (Notation added after refereeing, no change to the mathematics: $\ell'$ below is the constant called $\ell$ in [[S42202]]; $s^\alpha$ and $s^{d+1}\cdot y$ are symmetric products in $\mathrm{Sym}^k$.) Replaces the SKETCH in Section 5(b) of `03-directional-degree.md`, with the constants of [[S41581]] read from its card and the monotonicity taken from [[S41577]].

## Notation

$n$ qubits, $N=2^n$, $S=\mathrm{Stab}_n$. For integers $k>d\ge0$, $J_{k,d}=\mathrm{span}\{s^{d+1}\cdot y:\ s\in S,\ y\in\mathrm{Sym}^{k-d-1}(\mathbb C^N)\}\subseteq\mathrm{Sym}^k(\mathbb C^N)\subseteq(\mathbb C^N)^{\otimes k}$, with $s^{d+1}\cdot y$ the symmetric product. $\chi_\delta$ as in [[S0040]]: the least $M$ such that some span of $M$ stabilizer states is within distance $\delta$ of the unit vector.

**Conjecture DD.** There are constants $C,\epsilon,\ell'>0$ such that for all large $n$, with $k=\lceil n^C\rceil$ and $d=\lfloor k/n^{2+\epsilon}\rfloor$,
$$\mathrm{dist}\big((T^{\otimes n})^{\otimes k},\,J_{k,d}\big)\ \ge\ n^{-\ell'} .$$

## Step 1 (certificate, Proposition 1.3' of 03)

If $\delta<1$ and $\mathrm{dist}(\psi^{\otimes k},J_{k,d})>\sqrt{1-(1-\delta^2)^k}$ then $\chi_\delta(\psi)\ge k/d$ (more precisely, every span of fewer than $k/d$ stabilizer states is at distance more than $\delta$ from $\psi$).

Proof. Let $W$ be a span of $r<k/d$ stabilizer states, $\varphi=P_W\psi$, and suppose $\|\psi-\varphi\|\le\delta$. Then $\|\varphi\|^2=1-\|\psi-\varphi\|^2\ge1-\delta^2>0$, and $\hat\varphi=\varphi/\|\varphi\|$ has $\langle\psi|\hat\varphi\rangle=\|\varphi\|$. Write $\hat\varphi=\sum_{j\le r}c_js_j$. Then $\hat\varphi^{\otimes k}=\sum_{|\alpha|=k}\binom k\alpha c^\alpha s_1^{\alpha_1}\cdots s_r^{\alpha_r}$, and $k>dr$ forces some $\alpha_j\ge d+1$, so every term is in $J_{k,d}$. With $\lambda=\langle\hat\varphi|\psi\rangle^k$, $\|\psi^{\otimes k}-\lambda\hat\varphi^{\otimes k}\|^2=1-|\langle\psi|\hat\varphi\rangle|^{2k}\le1-(1-\delta^2)^k$, so $\mathrm{dist}(\psi^{\otimes k},J_{k,d})\le\sqrt{1-(1-\delta^2)^k}$. $\square$

Also $1-(1-\delta^2)^k\le k\delta^2$ (Bernoulli), so the hypothesis holds when $\mathrm{dist}>\sqrt k\,\delta$.

## Step 2 (DD gives a bound at polynomially small error)

Assume DD with constants $C,\epsilon,\ell'$. Put $\delta_1(n)=\frac12n^{-\ell'-C/2-1}$. For large $n$, $k=\lceil n^C\rceil\le2n^C$, so $\sqrt k\,\delta_1\le\frac{\sqrt2}2n^{-\ell'-1}<n^{-\ell'}\le\mathrm{dist}$. By Step 1, $\chi_{\delta_1(n)}(T^{\otimes n})\ge k/d\ge n^{2+\epsilon}$, since $d\le k/n^{2+\epsilon}$. (If $d=0$, $J_{k,0}$ contains every $\varphi^{\otimes k}$ with $\varphi$ in a stabilizer span of any size; DD then fails, so under DD $d\ge1$ automatically; the inequality $k/d\ge n^{2+\epsilon}$ holds in any case.)

Monotonicity in $\delta$: a smaller error can only raise $\chi_\delta$, so $\chi_\eta(T^{\otimes n})\ge n^{2+\epsilon}$ for every $\eta\le\delta_1(n)$.

## Step 3 (S41581 moves the error to a constant)

[[S41581]] (refereed): for $m,\ell\ge1$, $M=15^\ell m$, $0<\delta\le\frac14$: $\chi_{\delta_\ell}(T^{\otimes m})\le2\chi_\delta(T^{\otimes M})$ with $\delta_\ell=7\delta\,56^{\ell/2}15^{\ell(\ell-1)/2}M^{-\ell}$.

Fix $\delta=\frac14$ and an integer $\ell\ge\ell'+C/2+2$. Then $\delta_\ell=c_\ell\,m^{-\ell}$ with $c_\ell=\frac74\,56^{\ell/2}15^{\ell(\ell-1)/2}15^{-\ell^2}$, a constant, so $\delta_\ell\le\delta_1(m)=\frac12m^{-\ell'-C/2-1}$ for all large $m$. By Step 2 with $n=m$, $\chi_\delta(T^{\otimes M})\ge\frac12\chi_{\delta_\ell}(T^{\otimes m})\ge\frac12m^{2+\epsilon}=\frac12\,15^{-\ell(2+\epsilon)}M^{2+\epsilon}$ for all large $M$ divisible by $15^\ell$.

## Step 4 (all large $M$)

[[S41577]] with $\psi=T^{\otimes M_0}$, $M_0\le M$ (a circuit with $M_0$ $T$ gates prepares it exactly, so $\tau_0(\psi)\le M_0$) and $\epsilon=0$: $\chi_\delta(T^{\otimes M})\ge\chi_\delta(T^{\otimes M_0})$. Take $M_0=15^\ell\lfloor M/15^\ell\rfloor\ge M/2$ for $M\ge2\cdot15^\ell$. So $\chi_{1/4}(T^{\otimes M})\ge c\,M^{2+\epsilon}$ with $c=2^{-3-\epsilon}15^{-\ell(2+\epsilon)}>0$, for all large $M$; with $\epsilon/2$ in place of $\epsilon$ the constant is absorbed: $\chi_{1/4}(T^{\otimes M})\ge M^{2+\epsilon/2}$ for large $M$. This is S41800 with $\delta=\frac14$. $\square$

Status: PROVED given the Statements of [[S41581]] (refereed) and [[S41577]] (as carded) and Step 1. NORM-BASED (Step 1).

# A spectral sufficient condition: DD' implies DD

Let $V_s=s^{d+1}\cdot\mathrm{Sym}^{k-d-1}$, $\Sigma_{k,d}=\sum_{s\in S}\Pi_{V_s}$ (orthogonal projectors; one $s$ per ray), so $\mathrm{range}\,\Sigma_{k,d}=J_{k,d}$, and let $\lambda_{k,d}$ be its least nonzero eigenvalue. Put $\theta=\log_2(1/\cos^2\frac\pi8)=0.2284\ldots$, so that every stabilizer state $s$ has $|\langle s|T^{\otimes n}\rangle|^2\le2^{-\theta n}$ (the largest stabilizer fidelity of $T^{\otimes n}$ is $\cos^{2n}\frac\pi8$; multiplicativity of stabilizer fidelity for single-qubit products is standard, Bravyi et al. 2019).

**Conjecture DD'.** There are constants $C>3$, $\epsilon\in(0,C-3)$ and $c<\theta$ such that for all large $n$, with $k=\lceil n^C\rceil$ and $d=\lfloor k/n^{2+\epsilon}\rfloor$: $\lambda_{k,d}\ge2^{-cn(d+1)}$.

**Lemma (frame bound).** For a unit $\psi$, $\|\Pi_{J}\psi^{\otimes k}\|^2\le\lambda_{k,d}^{-1}\binom k{d+1}\sum_{s\in S}|\langle s|\psi\rangle|^{2(d+1)}$.

Proof. $\Sigma\succeq0$ has range $J$ and least nonzero eigenvalue $\lambda$, so $\Sigma\succeq\lambda\Pi_J$. Fix $s$ and an orthonormal basis $e_1=s,e_2,\dots,e_N$; the normalised symmetric monomials $|\alpha\rangle\propto e^\alpha$ ($|\alpha|=k$) are an orthonormal basis of $\mathrm{Sym}^k$ and $V_s=\mathrm{span}\{|\alpha\rangle:\alpha_1\ge d+1\}$. Since $\psi^{\otimes k}=\sum_\alpha\binom k\alpha^{1/2}\prod_i\psi_i^{\alpha_i}|\alpha\rangle$ with $\psi_i=\langle e_i|\psi\rangle$, $\|\Pi_{V_s}\psi^{\otimes k}\|^2=\Pr[\mathrm{Bin}(k,|\psi_1|^2)\ge d+1]\le\binom k{d+1}|\langle s|\psi\rangle|^{2(d+1)}$ (union bound over $(d+1)$-sets of trials). Sum over $s$. $\square$

**DD' implies DD.** With $\psi=T^{\otimes n}$, $|S|\le2^{n^2/2+3n/2+2}$, $\binom k{d+1}\le k^{d+1}\le2^{(d+1)(C\log_2n+1)}$:
$$\|\Pi_J\psi^{\otimes k}\|^2\le2^{(d+1)\left(cn+C\log_2n+1-\theta n\right)+n^2/2+3n/2+2}.$$
For large $n$, $(\theta-c)n-C\log_2n-1\ge\gamma n$ with $\gamma=(\theta-c)/2>0$, and $d+1\ge n^{C-2-\epsilon}/2$ with $C-2-\epsilon>1$, so the exponent is at most $-\gamma n^{C-1-\epsilon}/2+n^2/2+3n/2+2\to-\infty$ (as $C-1-\epsilon>2$). So $\mathrm{dist}(\psi^{\otimes k},J)^2=1-\|\Pi_J\psi^{\otimes k}\|^2\to1$, and DD holds with the same $C,\epsilon$ and any $\ell'>0$. $\square$ NORM-BASED.

Caveat. The frame bound is lossy when the $V_s$ overlap; a small $\lambda_{k,d}$ does not refute DD.
