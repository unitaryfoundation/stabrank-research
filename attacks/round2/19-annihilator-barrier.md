# The annihilator barrier, general form

Written 7 Sept 2026, generalising note 18 in answer to "make the theorem as broad and as elegant as possible". Labels: **Proved** / **Plausible** / **Open**.

## (i) The framework

$D=2^n$, $\operatorname{Stab}_n$ the stabilizer states, $N_n=\lvert\operatorname{Stab}_n\rvert$, $\log_2N_n=\tfrac{n^2}2+\tfrac{3n}2+O(1)$.

For a family $S$ of stabilizer states and a state $\psi$: $\psi\notin\operatorname{span}(S)$ iff some $W\in S^\perp$ has $\langle W,\psi\rangle\ne0$; and $\operatorname{dist}(\psi,\operatorname{span}S)>\delta$ iff some unit $W\in S^\perp$ has $\lvert\langle W,\psi\rangle\rvert>\delta$. Call such a $W$ an **annihilator** (of $S$, witnessing $\psi$). Every proof of $\chi(\psi)>s$ or $\chi_\delta(\psi)>s$ asserts the existence of annihilators for all families of size $s$.

**Definition (linear covering number).** For $\mathcal W\subseteq\mathbb C^{D}\setminus\{0\}$ and $r\ge1$, $\operatorname{cov}_r(\mathcal W)$ is the least number of linear subspaces of dimension $\le r$ whose union contains $\mathcal W$.

Examples: $\operatorname{cov}_1(\operatorname{Stab}_n)=N_n$; $\operatorname{cov}_r(\{\chi\le r\})\le N_n^{\,r}$; $\operatorname{cov}_1(\{\text{T-count}\le t\})\le2^{O((n+t)^2)}$ (Plausible: the count of Clifford+T states from the BCHK20 canonical form, as used in round-1 route 6, Theorem D); $\operatorname{cov}_1(\{U\psi_0:U\in\mathcal C_n\})\le\lvert\mathcal C_n\rvert=2^{O(n^2)}$ for any fixed $\psi_0$ and the Clifford group $\mathcal C_n$.

## (ii) Results

**Lemma 1. Proved** (note 18). For every nonzero $W\in\mathbb C^{D}$, $\Pr_{s\sim\operatorname{Stab}_n}[\langle W,s\rangle=0]\le q_D:=\frac{D-1}{2D}<\tfrac12$.

**Theorem 2 (annihilator barrier). Proved.** Let $\mathcal W\subseteq\mathbb C^{D}\setminus\{0\}$, $r\ge1$, and let $s$ satisfy
$$\operatorname{cov}_r(\mathcal W)\cdot\Big(\frac{es}{r-1}\Big)^{r-1}q_D^{\,s-r+1}<1\qquad(\text{for }r=1:\ \operatorname{cov}_1(\mathcal W)\,q_D^{\,s}<1).$$
Then there exist $s$ stabilizer states $s_1,\dots,s_s$ with $\mathcal W\cap\{s_1,\dots,s_s\}^\perp=\emptyset$. In particular this holds for $s\ge\log_2\operatorname{cov}_r(\mathcal W)+r\log_2(es)+1$.

*Proof.* Identical to note 18, Theorem 2: for each covering subspace $U$ pick a basis $w_1,\dots,w_{r'}$ ($r'\le r$, arbitrary vectors); the overlap matrix $(\langle w_i,s_j\rangle)_{j,i}$ of i.i.d. uniform $s_j$ has rank $<r'$ only if at least $s-r'+1$ rows lie in the span of the previous ones, each such event having conditional probability $\le q_D$ by Lemma 1 applied to the corresponding nonzero vector of $U$; union bound over the $\operatorname{cov}_r(\mathcal W)$ subspaces. $\square$

**Corollary 3 (what a super-quadratic proof must contain). Proved.** Let $\psi$ be any state and $\delta\ge0$. If $\chi_\delta(\psi)>s$ with $s\ge\tfrac r2n^2(1+o(1))$, then for some family $S$ of $s$ stabilizer states with $\operatorname{dist}(\psi,\operatorname{span}S)>\delta$, **every** annihilator of $S$ has stabilizer rank $>r$. Concretely, a proof of $\chi(\lvert T\rangle^{\otimes n})\ge n^{2+\epsilon}$ must, for some families, rely on annihilators of stabilizer rank $\ge2n^{\epsilon}(1-o(1))$, equivalently (via the T-count covering number) of T-count $\ge cn^{1+\epsilon/2}$. *The witness of magic must itself be magic.*

**Proposition 4 (exact annihilation is the coefficient-free regime). Proved.** If $W$ satisfies $\lvert\langle W,s_j\rangle\rvert\le\eta$ for all $j$ and $\lvert\langle W,\psi\rangle\rvert\ge\gamma$, then every decomposition $\psi=\sum_jc_js_j$ has $\lVert c\rVert_1\ge\gamma/\eta$, and nothing about $s$ follows without a bound on $\lVert c\rVert_1$. So an approximate annihilator is a coefficient bound, not a rank bound; rank bounds via witnesses need $\eta=0$, which is the setting of Theorem 2. (Coefficient bounds are themselves capped: by round-2 route 3, Theorem 1, $\lVert c\rVert_1$ can be $2^{(s-1)/2}$, so $\gamma/\eta\le2^{(s-1)/2}$ gives only $s\ge2\log_2(\gamma/\eta)+1$, and with $\eta\ge2^{-\operatorname{poly}(n)}$ this is polynomial only through $\log(1/\eta)$.)

*Proof.* $\gamma\le\lvert\langle W,\psi\rangle\rvert\le\sum_j\lvert c_j\rvert\lvert\langle W,s_j\rangle\rvert\le\eta\lVert c\rVert_1$. $\square$

**Proposition 5 (linearity-blind arguments cap at $n$). Proved.** Every $\psi\in\mathbb C^{D}$ is a function $F(g_1(x),\dots,g_n(x))$ of the $n$ stabilizer functions $g_i=$ amplitude of $\lvert0\rangle_i\otimes\lvert+\rangle^{\otimes(n-1)}$, since $g_i(x)\propto[x_i=0]$ and $(g_1,\dots,g_n)$ determines $x$. Hence any argument that shows "$\psi$ is not an arbitrary function of $s$ stabilizer functions" (i.e. never uses that the combination is linear) proves at most $s\le n$.

**Proposition 6 (tightness for rank-$1$ annihilators; the threshold $s^\ast(n)$). Proved bounds, Open asymptotics.** Let $s^\ast(n)$ be the least $s$ for which some $s$ stabilizer states have no stabilizer state in their orthogonal complement. Then
$$\tfrac{n}{2\log_2n}(1-o(1))\ \le\ s^\ast(n)\ \le\ \frac{\log_2N_n}{\log_2(1/q_D)}+1=\tfrac{n^2}2+\tfrac{3n}2+O(1).$$
*Lower bound.* For $W$ with Lagrangian $L$ and character $\sigma$, $\langle W,s_j\rangle=0$ iff $\sigma$ and $\sigma_j$ differ on $L\cap L_j$, which excludes a coset of $(L\cap L_j)^\perp$ in $\hat L$ of relative size $2^{-\dim(L\cap L_j)}$. If $\dim(L\cap L_j)\ge t$ for all $j$ and $s<2^{t}$, some $\sigma$ avoids all cosets. Choosing $t$-dimensional isotropic $U_j\subseteq L_j$ in direct sum and mutually orthogonal (greedily, which needs $(2s-1)t\le n$) and $L\supseteq\bigoplus U_j$ gives the bound. *Upper bound.* Theorem 2 with $\mathcal W=\operatorname{Stab}_n$. (Numerically: $s^\ast(1,2,3)=2,3,4$, $s^\ast(4)\le7$; random families are annihilator-free at $\approx\tfrac12\log_2N_n$, note 18.)

The lower bound is the Lagrangian form of the common-corank problem (note 16): $\dim(L_P\cap L_{B})=\operatorname{corank}(P-B)$ for graph Lagrangians. Dimension counting predicts $s^\ast(n)=\tilde\Theta(n^2)$, i.e. Theorem 2 is tight up to logarithms for $r=1$; proving $s^\ast(n)\ge cn^2/\log^2n$ is the same open problem. Note 17 shows the parity obstruction that a proof must overcome.

## (iii) Scope

Covered by Theorem 2 (any target, exact or approximate rank): every argument whose final step exhibits an annihilator from a class of small linear covering number: stabilizer states, bounded stabilizer rank, bounded T-count, Clifford orbits of a fixed state, and unions of polynomially many such. This includes all certificate-type arguments in notes 14–17.

Covered by Proposition 5: arguments that never use linearity.

Not covered, with their own status: counting/first-moment (round-1 route 6, Theorem D: $O(k^2/\log^2k)$); linear flattenings / rank subadditivity (round-2 route 10: ceiling $(6/5)^n$, nothing beyond $O(1)$ achieved); analytic invariants (reduce to the fidelity–rank function, open). Note that a flattening argument is coefficient-free but *not* quadratic-capped by any known theorem: the informal claim "coefficient-free implies at most quadratic" is false as stated, and Theorem 2 is the correct precise version.

## (iv) Publication assessment

A short barrier paper is viable and has precedent (Efremenko–Garg–Oliveira–Wigderson, barriers for rank methods, ITCS 2018). Its content would be Lemma 1, Theorem 2 with Corollaries, Propositions 4–6 and the Lagrangian reformulation, note 17's identity as the rigidity example, and the small-$n$ data. Weaknesses a referee will raise: the proof is a union bound; the community already expected counting to cap at quadratic (MT say so); tightness is open. Strengths: it applies to every target and to approximate rank, it names exactly what a super-quadratic proof must contain (a magic annihilator), and it unifies the $n^2/2$-bits-per-stabilizer-state intuition. Recommendation: publish it bundled with the positive results of this folder (Conjecture B, note 11; the quadratic uncertainty principle, note 15; the $t=2$ impossibility, note 13) as one paper on structure and barriers for stabilizer-rank lower bounds, rather than alone.
