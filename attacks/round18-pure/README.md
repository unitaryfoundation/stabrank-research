# Round 18: heterogeneous contraction recursions (pure math, no computation)

Started 2026-09-19. User instruction: look at round16-ideas, take the most promising findings, and try new methods. **No Python and no computing of any kind.** Everything here is hand work.

Conventions follow `attacks/round16-ideas/00-brief.md`: $\ket T=\ket0+\omega\ket1$, $\omega=e^{i\pi/4}$, $T^{\otimes n}=\mathrm{cat}_n+\omega D_n$ with $\mathrm{cat}_n=\sum_{\lvert x\rvert\ \mathrm{even}}i^{\lvert x\rvert/2}\ket x$ and $D_n=\sum_{\lvert x\rvert\ \mathrm{odd}}i^{(\lvert x\rvert-1)/2}\ket x=-i\,\mathrm{cat}^o_n$. Write $\chi(n)=\chi(T^{\otimes n})$, so $\chi(0..6)=1,2,2,3,4,6,6$ and $7\le\chi(7)\le9$.

## 1. The new object: heterogeneous recursions (Proved)

Every framework so far (QPG gluing, uniform lifts $\nu$, the $w$-folds $\nu_w$, multi-input maps) uses **one** input size. Here is the version with mixed sizes.

A *stabilizer map* $F:(\mathbb C^2)^{\otimes m}\to(\mathbb C^2)^{\otimes n}$ is a linear map whose Choi state is a stabilizer state, up to a scalar. Normal form: $F(v)=C_{\rm out}\big((\bra{0^k}C_{\rm in}v)\otimes\ket{0^{\,n-m+k}}\big)$, with $C_{\rm in},C_{\rm out}$ Clifford. Such a map sends stabilizer states to stabilizer states or $0$, and $F\otimes I$ is again a stabilizer map.

**Proposition 1.1 (heterogeneous recursion).** Suppose
$$T^{\otimes n}=\sum_{j=1}^kF_j\big(T^{\otimes m_j}\big),\qquad F_j\ \text{stabilizer maps},\ m_j<n .$$
Then $\chi(N+n)\le\sum_j\chi(N+m_j)$ for all $N\ge0$. Put $d_j=n-m_j$ (the *savings*). Then $\chi(N)=O(\lambda^N)$, where $\lambda>1$ is the root of $\sum_j\lambda^{-d_j}=1$, and the exponent is $\alpha=\log_2\lambda$.

*Proof.* Tensor the identity with $T^{\otimes N}$: $T^{\otimes(n+N)}=\sum_j(F_j\otimes I_N)(T^{\otimes(m_j+N)})$. Apply this to an optimal decomposition of each $T^{\otimes(m_j+N)}$, term by term. The growth rate is the standard one for a linear recurrence with nonnegative coefficients. $\square$

Special cases:
- $d_j=n$ means a plain stabilizer term, $F_j(1)$.
- $d_j=n-1$ means a Pauli pair $a+\omega\mu Pa$, which is an image of $T$.
- QPG's gluing is $\{4,4,4\}$: $T^{\otimes(n+4)}=\sum_{j\le3}\langle\mathrm{cat}_2\rvert(T^{\otimes n}\otimes s_j)$.
- $\nu(T^{\otimes(b+1)})$ covers the patterns with all $d_j\in\{b,b+1\}$.
- $\nu_w$ covers the patterns with all $d_j$ equal.

**What beats QPG.** QPG is $\lambda_0=3^{1/4}=1.3161$. A pattern beats it iff $\sum_j\lambda_0^{-d_j}<1$. The weights are $\lambda_0^{-d}=0.760,0.577,0.439,0.333,0.253,0.192,0.146$ for $d=1..7$.

**Counting test at size $n$ (Proved, trivial).** A pattern can occur at size $n$ only if $\chi(n)\le\sum_j\chi(n-d_j)$.

The patterns at $n=6$ that beat QPG and pass the counting test ($\chi(6)=6$):

| pattern $\{d_j\}$ | ranks $\chi(6-d_j)$ | weight sum | $\lambda$ | $\alpha$ |
|---|---|---|---|---|
| $\{2,4\}$ (Fibonacci) | $4+2$ | $0.910$ | $\varphi^{1/2}=1.272$ | $0.347$ |
| $\{1,6\}$ | $6+1$ | $0.952$ | $1.300$ | $0.379$ |
| $\{4,4,5\}$ | $2+2+2$ | $0.920$ | $1.290$ | $0.368$ |
| $\{3,5,5\}$ | $3+2+2$ | $0.945$ | $1.298$ | $0.376$ |
| $\{3,4,6\}$ | $3+2+1$ | $0.964$ | $1.304$ | $0.383$ |
| $\{4,5,6,6\}$ | $2+2+1+1$ | $0.970$ | $1.306$ | $0.385$ |
| $\{5,5,6,6\}$ | $2+2+1+1$ | $0.890$ | $1.281$ | $0.357$ |
| $\{5,5,5,6\}$ | $2+2+2+1$ | $0.951$ | $1.304$ | $0.383$ |
| $\{5,5,5\}$ ($T^{\otimes6}$ as 3 pairs) | $2+2+2$ | $0.759$ | $1.246$ | $0.317$ |
| $\{4,5,5\}$ | $2+2+2$ | $0.839$ | $1.268$ | $0.342$ |
| $\{3,5,6\}$ | $3+2+1$ | $0.884$ | | |
| $\{2,6,6\}$ | $4+1+1$ | $0.961$ | | |

(Rows 9–12 were added in entry 3. Hand enumeration: these are all winning patterns at $n=6$ that pass the counting test.)

(The $\lambda$ values are approximate hand evaluations.) At $n=5$ every winning pattern fails the counting test. For example, $\{2,4\}$ gives $\chi(3)+\chi(1)=5<6$.

Already excluded, by the exact computer result $\nu(T^{\otimes6})\ge5$ of round 13: $\{5,5,5\}$, $\{5,5,6,6\}$ and $\{5,5,5,6\}$. These use at most 4 units, each a stabilizer ray or a pair.

## 2. Two tools, and every Pauli projection of $T^{\otimes6}$ has rank at least 3

**Lemma 2.1 (Galois span lemma, Proved; a sharpening of route 09).** Let $v=v_0+\omega v_1$ with $v_0,v_1\in\mathbb Q(i)^{2^n}$. Then $\chi(v)\ge\chi(u)$ for **every** $u\in\mathrm{span}_{\mathbb C}(v_0,v_1)$. If moreover $v_0,v_1$ are linearly independent, have disjoint supports, neither is proportional to a stabilizer state, and $\lvert\mathrm{supp}\,v_0\rvert+\lvert\mathrm{supp}\,v_1\rvert$ is not a power of 2, then $\chi(v)\ge3$.

*Proof.* Take an optimal decomposition, and let $W$ be the span of its $r$ terms. Each stabilizer state is a scalar times a $\mathbb Q(i)$-vector, so $W$ has a $\mathbb Q(i)$-basis $w_k$. Solving $v=\sum c_kw_k$ over $\mathbb Q(\omega)$ gives $c_k=a_k+\omega b_k$ with $a_k,b_k\in\mathbb Q(i)$. Since $\mathbb Q(\omega)=\mathbb Q(i)\oplus\omega\,\mathbb Q(i)$, this yields $v_0=\sum a_kw_k\in W$ and $v_1\in W$. So $u\in W$, and $u$ is a combination of the same $r$ stabilizer states.

For the second part, suppose $r=2$. Then $W=\mathrm{span}(v_0,v_1)=\mathrm{span}(s_1,s_2)$. Neither $v_0$ nor $v_1$ is a stabilizer ray, so each $s_k=\alpha v_0+\beta v_1$ has $\alpha\beta\ne0$. Then its support is $\mathrm{supp}\,v_0\sqcup\mathrm{supp}\,v_1$, which has size not a power of 2. That is a contradiction. $\square$

**Lemma 2.2 (peeling, Proved).** Let $Q=\bigotimes_iQ_i$ be a Pauli and $i$ a site with $Q_i\ne I$. For an eigenbra $\bra p$ of $Q_i$ with eigenvalue $\varepsilon$,
$$\bra p_i\,\Pi_{\sigma Q}T^{\otimes n}=\langle p\vert T\rangle\,\Pi_{\sigma\varepsilon Q'}T^{\otimes(n-1)},$$
with $Q'$ the restriction of $Q$ to the other sites. Here $\langle p\vert T\rangle\ne0$ for all six single-qubit stabilizer bras, so both signs $\sigma\varepsilon$ are reachable. Hence $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(\Pi_{\pm Q_S}T^{\otimes\lvert S\rvert})$ for every proper subset $S$ of the support and either sign.

**Local symmetry used below.** $K=(X+Y)/\sqrt2$ is a Clifford with $KT=T$, $KXK=Y$ and $KZK=-Z$. So up to local Cliffords that fix $T^{\otimes n}$, a full-weight Pauli is $\pm Z^{\otimes A}\otimes X^{\otimes B}$ with $a=\lvert A\rvert$ and $b=\lvert B\rvert$.

**Lemma 2.3 ($\pi(6)\ge3$, Proved).** For every signed Pauli $\sigma Q\ne\pm I$ on 6 qubits, $\chi(\Pi_{\sigma Q}T^{\otimes6})\ge3$.

*Proof.* The cases:

- **Weight $1..5$.** Lemma R of route 20 gives $\ge\chi(4)=4$.
- **Full weight, $b$ odd.** $Q$ anticommutes with $Z^{\otimes6}$. By Lemma 2.1, $\chi\ge\chi(\Pi_{\sigma Q}\mathrm{cat}_6)\ge\chi(\Pi_{+Z^{\otimes6}}\Pi_{\sigma Q}\mathrm{cat}_6)=\chi(\tfrac12\mathrm{cat}_6)=3$.
- **$a=6$.** $\Pi_\pm T^{\otimes6}\in\{\mathrm{cat}_6,\omega D_6\}$, rank 3.
- **$a=4$, $Q=Z^{\otimes4}X_5X_6$.** Use $\Pi_{+XX}T^{\otimes2}=\tfrac{1+i}2\Phi^++\omega\Psi^+$ and $\Pi_{-XX}T^{\otimes2}=\tfrac{1-i}2\Phi^-$. Then $\bra{00}_{56}\Pi_{\pm Q}T^{\otimes6}=\tfrac{1\pm i}2\mathrm{cat}_4+\omega\tfrac{1\mp i}2D_4$. Its Galois parts are nonzero $\mathbb Q(i)$-multiples of $\mathrm{cat}_4$ and $D_4$, so by 2.1 the rank is $\ge\chi(\mathrm{cat}_4+\omega D_4)=\chi(4)=4$.
- **$a=2$, $Q=Z_1Z_2X^{\otimes4}$.** Split $\mathrm{cat}_6=\mathrm{cat}_2\otimes\mathrm{cat}_4+\Psi^+\otimes\mathrm{cat}^o_4$ and $D_6=-i\,\mathrm{cat}_2\otimes\mathrm{cat}^o_4+\Psi^+\otimes\mathrm{cat}_4$. The four projections needed are
$$\Pi_{+X^4}\mathrm{cat}_4=iD^4_2,\quad\Pi_{-X^4}\mathrm{cat}_4=\ket{0^4}-\ket{1^4},\quad\Pi_{+X^4}\mathrm{cat}^o_4=\tfrac{i-1}2O_4,\quad\Pi_{-X^4}\mathrm{cat}^o_4=\tfrac{1+i}2(D^4_1-D^4_3),$$
where $O_4$ is the odd-weight vector. For $\sigma=+$:
  - $v_0=i\,\mathrm{cat}_2\otimes D^4_2+\tfrac{1+i}2\Psi^+\otimes(D^4_1-D^4_3)$, support $12+16=28$;
  - $v_1=\tfrac{1+i}2\mathrm{cat}_2\otimes O_4+\Psi^+\otimes(\ket{0^4}-\ket{1^4})$, support $16+4=20$.

  For $\sigma=-$ the supports are $20$ and $28$. The parts are disjoint (even vs odd total weight), neither support is a power of 2, and $48$ is not a power of 2, so 2.1 gives $\ge3$.
- **$a=0$, $Q=X^{\otimes6}$.** Here $X^{\otimes6}\mathrm{cat}_6=-i\,\overline{\mathrm{cat}_6}$. In the $\lvert x\rvert/2=0,1,2,3$ pattern, $\Pi_+\mathrm{cat}_6\propto(1,-1,-1,1)$ and $\Pi_-\mathrm{cat}_6\propto(1,1,-1,-1)$. These are the symmetric vectors $-E_6+2(\ket{0^6}+\ket{1^6})$ and $-K_6+2(\ket{0^6}-\ket{1^6})$, and neither is one of the 18 symmetric stabilizer rays (round 15). The odd parts are $\Pi_+D_6\propto D^6_3$ and $\Pi_-D_6\propto D^6_1-D^6_5$. The support sums are $32+20=52$ and $32+12=44$, so 2.1 gives $\ge3$.

Local $K$'s reduce every full-weight $Q$ to one of these cases. $\square$

**Theorem 2.4 (complement bound at $n=6$, Proved).** If $T^{\otimes6}=A+B$ and some signed Pauli $\sigma Q\ne\pm I$ fixes $A$, then $\chi(B)\ge3$.

*Proof.* $\Pi_{-\sigma Q}T^{\otimes6}=\Pi_{-\sigma Q}B$. A Pauli projection does not increase stabilizer rank. Apply 2.3. $\square$

Every image $F(T^{\otimes m})$ with $m\le5$ has at least $6-m\ge1$ ancilla stabilizers, so it is fixed by a nontrivial Pauli. Hence:

**Corollary 2.5 (Proved).** At $n=6$, a winning pattern survives only if the complement of **every** term has summed rank $\ge3$. This kills:
- $\{2,4\}$: the Fibonacci recursion $T^{\otimes6}=F_1(T^{\otimes4})+F_2(T^{\otimes2})$, whose complement rank is 2;
- $\{1,6\}$: $T^{\otimes6}=F(T^{\otimes5})+$ one stabilizer state, whose complement rank is 1.

It leaves $\{4,4,5\}$, $\{3,5,5\}$, $\{3,4,6\}$ and $\{4,5,6,6\}$.

## 3. Entry 3 (2026-09-19): the $XX$-contraction and a complement bound for all $n$

**Lemma 3.1 ($XX$-contraction, Proved).** Let $Q=Q_r\otimes X_jX_k$, where $Q_r$ is any Pauli on the other $n-2$ sites, possibly $I$. Then
$$\bra{00}_{jk}\,\Pi_{\sigma Q}T^{\otimes n}=\tfrac12\,(I+\sigma i\,Q_r)\,T^{\otimes(n-2)}=\tfrac1{\sqrt2}\,e^{i\sigma\pi Q_r/4}\,T^{\otimes(n-2)} .$$
Hence $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(n-2)$ whenever $Q$ has **at least two sites of type $X$ or $Y$**. The $Y$-sites are handled by the local Clifford $K$, which fixes $T$.

*Proof.* $\bra{00}T^{\otimes2}=1$ and $\bra{00}XX\,T^{\otimes2}=\langle11\vert T^{\otimes2}\rangle=\omega^2=i$. So $\bra{00}_{jk}(I+\sigma Q_rX_jX_k)(T^{\otimes(n-2)}\otimes T^{\otimes2})=(I+\sigma iQ_r)T^{\otimes(n-2)}$. For a Hermitian Pauli, $I+iQ_r$ is $\sqrt2$ times a Clifford. $\square$

This is the reason $T$-pairs behave well under $X$-type checks: the ratio $\langle11\vert T^{\otimes 2}\rangle/\langle00\vert T^{\otimes 2}\rangle=i$ is a Clifford phase. For $Z$-type or mixed site pairs, every stabilizer bra gives a ratio that is either not unimodular or equal to $\pm1$.

**Lemma 3.2 (Pauli projections of $T^{\otimes n}$, Proved).** For every signed Pauli $\sigma Q\ne\pm I$ on $n\ge3$ qubits, $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(n-2)$, except in two cases:
- $Q=Z^{\otimes n}$;
- $Q$ has full weight and exactly one $X/Y$ site.

In these two cases the bound is $\ge c_n=\chi(\mathrm{cat}_n)$.

*Proof.* The cases:
- **$b\ge2$** $X/Y$ sites: Lemma 3.1.
- **Weight $\le n-1$**: Lemma R (route 20).
- **$b=0$ and $Q=Z^A$ with $1\le a<n$**: the projection is $T^{\otimes(n-a)}\otimes\mathrm{cat}_a$ up to a Clifford. The gluing identity $\langle\mathrm{cat}_2\rvert_{(t,c)}(T\otimes\mathrm{cat}_a)=T^{\otimes(a-1)}$ (checked on even and odd $\lvert y\rvert$) gives $\ge\chi(n-2)$.
- **The two exceptions**: $\pm Z^{\otimes n}$ gives $\mathrm{cat}_n$ or $\omega D_n$. The full-weight $b=1$ case anticommutes with $Z^{\otimes n}$, so Lemma 2.1 gives $\ge c_n$. $\square$

At $n=6$ this sharpens Lemma 2.3: the minimum over all $Q$ is exactly $3=c_6$, attained by $Z^{\otimes6}$. Every $Q$ other than the two exceptions gives $\ge4$.

**Theorem 3.3 (complement bound, all $n$, Proved).** Let $T^{\otimes n}=A+B$.
1. If $A$ is fixed by two independent commuting signed Paulis, then $\chi(B)\ge\chi(n-2)$.
2. If $A$ is fixed by one signed Pauli, then $\chi(B)\ge c_n$.

*Proof.* In a 2-dimensional group $\langle Q_1,Q_2\rangle$, at most two of $Q_1,Q_2,Q_1Q_2$ are exceptions. Check the combinations:
- $Z^{\otimes n}$ times a full-weight $b=1$ Pauli has weight 1.
- Two full-weight $b=1$ Paulis whose $X/Y$ sites are distinct multiply to $b=2$.
- Two full-weight $b=1$ Paulis on the same site multiply to a weight-1 $Z$.

So some element of the group is not an exception. Take it, with its sign, as $\sigma Q$. Then $\Pi_{-\sigma Q}T^{\otimes n}=\Pi_{-\sigma Q}B$, and Lemma 3.2 applies. $\square$

**Corollary 3.4 (Proved).** In a heterogeneous identity $T^{\otimes n}=\sum_jF_j(T^{\otimes m_j})$, every term with $d_j\ge2$ has at least two ancilla stabilizers, and so
$$\sum_{i\ne j}\chi(n-d_i)\ \ge\ \chi(n-2).$$
A $d_j=1$ term needs $\sum_{i\ne j}\chi(n-d_i)\ge c_n$ at least. It needs $\ge\chi(n-2)$ unless its single ancilla check is conjugated to $Z^{\otimes n}$ or to a full-weight $b=1$ Pauli.

Consequences:
- **The Fibonacci recursion $\{2,4\}$ is impossible at every $n$.** It would need $\chi(n-4)\ge\chi(n-2)$, but $\chi(m)\ge\chi(m-2)+1$ (route 20, Cor B).
- More generally, no identity has a $d\ge2$ term whose complement is lighter than $\chi(n-2)$. Two-term patterns with both $d\ge2$ are dead.
- **Heuristic.** If $\chi(n)\approx C\mu^n$ with $\mu\le3^{1/4}$, a $d_j\ge2$ term needs $1-\mu^{-d_j}\gtrsim\mu^{-2}$, which forces $d_j\ge4$. So a sub-QPG recursion is built from terms with savings $\ge4$ (images of $T^{\otimes(n-4)}$ or smaller), plus possibly $d=1$ terms whose check is $Z^{\otimes n}$-like.

**Updated $n=6$ table.** Here the complement of each $d\ge2$ term must be $\ge\chi(4)=4$.

| pattern | status |
|---|---|
| $\{2,4\}$, $\{2,6,6\}$, $\{3,4,6\}$, $\{3,5,6\}$ | **killed** (a complement of 2 or 3 is below 4) |
| $\{1,6\}$ | **killed**: complement 1 is below $c_6=3$ |
| $\{5,5,5\}$, $\{5,5,6,6\}$, $\{5,5,5,6\}$ | killed by $\nu(T^{\otimes6})\ge5$ (computer, round 13) |
| $\{4,5,5\}$ ($\alpha\approx0.342$), $\{4,4,5\}$ ($0.368$), $\{3,5,5\}$ ($0.376$), $\{4,5,6,6\}$ ($0.385$) | **open**; every complement is exactly $4$ or more |

All four survivors contain Pauli pairs ($d=5$) together with one image of $T^{\otimes2}$ or $T^{\otimes3}$. They are the natural "mixed unit" extensions of $\nu(T^{\otimes6})$. In each, some complement equals exactly $\chi(4)=4$, so the projections are **tight**. For the chosen check $Q$, $\Pi_{-Q}T^{\otimes6}$ must have rank exactly 4, and the surviving terms must form an optimal decomposition of it. That is the lever for the next entry.

## 4. Entry 4: what the four survivors need (reductions, partly Sketch)

Every survivor is **tight**. Some complement has rank exactly $\chi(4)=4$, so the check used in Theorem 3.3 must leave a rank-4 projection. For a term $A_j$ with stabilizer group $S_j$ (dimension $\ge4$ for $T^{\otimes2}$-images, $\ge5$ for pairs), every signed $Q\in S_j$ must therefore satisfy
$$\chi(\Pi_{-Q}T^{\otimes6})\ \le\ \sum_{i\ne j}\chi(A_i)\qquad(=4\text{ in }\{4,5,5\}).$$

**Proved facts about which $Q$ are cheap** (the "cheap set" of this new problem):
- weight 1: $\Pi_{\pm Q}T^{\otimes6}\cong\ket p\otimes T^{\otimes5}$, rank $6$, so never cheap. **So no term of a $\{4,5,5\}$ or $\{4,4,5\}$ identity has a single-qubit stabilizer.** Consequently no term is a product across any qubit.
- weight 2, $ZZ$: $\mathrm{cat}_2\otimes T^{\otimes4}$ or $\Psi^+\otimes T^{\otimes4}$, rank exactly $4$, so cheap.
- weight 2, $XX$ with sign $-$: $\Phi^-\otimes T^{\otimes4}$, rank $4$, so cheap. With sign $+$: $\varphi\otimes T^{\otimes4}$ with $\varphi\propto\Phi^++\sqrt2\,\Psi^+$ (logical state $\ket0+\sqrt2\ket1$, not Clifford-equivalent to $T$).
- weight 2, $ZX$: $\varphi'\otimes T^{\otimes4}$, with logical state $\cos\frac\pi8\ket0+\bar\omega\sin\frac\pi8\ket1$ (Bloch vector $(\frac12,-\frac12,\frac1{\sqrt2})$, neither an $H$- nor an $F$-type point).
- full weight: $Z^{\otimes6}$ gives $3$. Everything else gives $\ge4$ (Lemma 3.2).

**Open sub-question (the one finite lemma that decides the survivors).** Is $\chi(\varphi\otimes T^{\otimes4})\ge5$ for the two non-stabilizer 1-qubit states $\varphi,\varphi'$ above? If yes, every weight-2 element of a term's stabilizer group must be a $ZZ$-type or $(XX,-)$-type check. For a 5-dimensional isotropic group, together with "no weight 1", this is a strong restriction. I expect (Heuristic) that it forces the group to be CSS-like and GHZ-aligned. That would reduce $\{4,5,5\}$ and $\{4,4,5\}$ to $Z$/$X$-aligned terms, where round 15's weight-mod-4 wall applies. I could not prove the absorption bound by hand. The naive statement $\chi(\varphi\otimes\psi)\ge\chi(\psi)+1$ is **false** in general ($\chi(T\otimes T)=\chi(T)=2$), so any proof must use the specific $\varphi$.

## Verdict

- **New framework (Proved):** heterogeneous recursions $T^{\otimes n}=\sum_jF_j(T^{\otimes m_j})$, with rate given by the root of $\sum_j\lambda^{-d_j}=1$. This strictly contains QPG gluing, $\nu$, $\nu_w$ and the family lifts. There is a complete table of winning patterns at $n=6$.
- **New tools (Proved):**
  - the Galois span lemma 2.1, with a support-counting corollary;
  - the $XX$-contraction 3.1: $\bra{00}\Pi_{\sigma Q_rXX}T^{\otimes n}\propto e^{i\sigma\pi Q_r/4}T^{\otimes(n-2)}$;
  - Lemma 3.2: every Pauli projection of $T^{\otimes n}$ has rank $\ge\chi(n-2)$, except $Z^{\otimes n}$ and full-weight single-$X$ checks, which give $\ge c_n$;
  - Theorem 3.3 (complement bound): if $T^{\otimes n}=A+B$ with $A$ fixed by two independent Paulis, then $\chi(B)\ge\chi(n-2)$.
- **Kills (Proved):**
  - the Fibonacci recursion $\{2,4\}$, which would give $\alpha=0.347$, is impossible at **every** $n$;
  - at $n=6$, $\{1,6\}$, $\{2,6,6\}$, $\{3,4,6\}$ and $\{3,5,6\}$ are impossible.
- **Heuristic:** a sub-QPG recursion must use terms with savings $d\ge4$ (plus $Z^{\otimes n}$-type $d=1$ terms). Savings below 4 are "too greedy" for the complement bound. This is a structural reason why QPG's $d=4$ is where things live.
- **Open:** $\{4,5,5\}$ ($\alpha\approx0.342$), $\{4,4,5\}$ ($0.368$), $\{3,5,5\}$ ($0.376$) and $\{4,5,6,6\}$ ($0.385$) at $n=6$. These are "mixed-unit" decompositions of $T^{\otimes6}$: pairs plus one image of $T^{\otimes2}$ or $T^{\otimes3}$. They are decided by the absorption question $\chi(\varphi\otimes T^{\otimes4})\ge5$, or else by one small exact computation (the round-13 $\nu$ machinery extended to $T^{\otimes2}$-image units).
- **Confidence:**
  - Lemmas 2.1, 2.2, 3.1 and Proposition 1.1: 95%.
  - Lemma 3.2 and Theorem 3.3: 90%. They rely on route 20's Lemma R and on the stabilizer-map normal form (at least 2 ancillas when $m\le n-2$).
  - Fibonacci impossible at all $n$: 90%.
  - That a survivor actually beats QPG: under 5%.

## Wave 2: 15 agents (launched 2026-09-19)

The user asked for 15 agents that tinker boldly, with no computation. The shared brief is `00-brief.md`.

| # | file | route |
|---|---|---|
| 01 | `01-absorption.md` | $\chi(\varphi\otimes T^{\otimes4})\ge5$?; decide the four $n=6$ survivors |
| 02 | `02-construct-n6.md` | constructive: build $\{4,5,5\}$ / $\{4,4,5\}$ / $\{3,5,5\}$ / $\{4,5,6,6\}$ |
| 03 | `03-patterns-n7-n8.md` | pattern tables and complement pruning at $n=7,8,9$; structural theorem |
| 04 | `04-two-species.md` | multi-species systems $\varphi^{a}\varphi'^{b}T^{c}$ from Pauli projections; Perron roots |
| 05 | `05-contraction-gadgets.md` | classify Clifford-ratio contractions; new identities / stronger Lemma 3.2 |
| 06 | `06-lower-t7.md` | new exact lower bounds: $\chi(T^{\otimes7})\ge8$, $c_9\ge8$ |
| 07 | `07-cat9-hand.md` | hand construction of a $\mu_8$-phased 8-term $\mathrm{cat}_9$ |
| 08 | `08-mixed-cat-T-systems.md` | joint $T$/cat recursion systems, $\mu_8$-closed real-linear maps |
| 09 | `09-qutrit.md` | port the round-18 tools to qutrit $T_3$ |
| 10 | `10-z8-lift.md` | $\mathbb Z_8$ / $\mathbb Z_4$ lifts, Gray map, Gauss sums |
| 11 | `11-rank-preserving-maps.md` | maps with stabilizer amplification 2 (e.g. $I+\tau Z^{\otimes n}$) |
| 12 | `12-galois-sharing.md` | shared Galois parts: $\chi(T^{\otimes8})\le8$ or Conjecture P at $n=8$ |
| 13 | `13-global-schemes.md` | global (non-recursive) constructions, code families, smaller-group orbit sums |
| 14 | `14-sidestep.md` | catalysts, Clifford-orbit Waring identities, near-equivalent targets |
| 15 | `15-referee.md` | referee of this README |

## Wave 2 log

- 2026-09-19 **Route 11 done** (`11-rank-preserving-maps.md`). Negative, with caps.
  - Thm 1.1: once a map is tensored with $I_N$, its amplification equals its Choi rank. So general maps reduce to Prop 1.1 with multiplicity.
  - **Thm 3.4: if $T^{\otimes n}=A+B$ and $A$ has a Pauli symmetry, then $\dim\mathrm{Stab}(B)\le2$.** Hence Choi-rank-2 maps save $\le2$ qubits and every two-term recursion has rate $\ge1/2$.
  - **Erratum to Cor 3.4 above:** "two-term patterns with both $d\ge2$ are dead" was not justified for $\{3,3\}$ when $\chi(n-3)=\chi(n-2)$, first at $n=8$. That pattern would give $\alpha=1/3$. It is now closed by Thm 3.4. $\{1,d\ge3\}$ is dead at every $n$ too.
  - $\nu(T^{\otimes4})=3$ by hand.
  - Rank 3: $D_2\le4$ (route 07's conjecture) would imply no Choi-rank-3 map beats QPG.
- 2026-09-19 **Referee (route 15) done** (`15-referee.md`).
  - CORRECT: Prop 1.1, Lemmas 2.1–2.3 (all amplitudes and supports recomputed), Lemma 3.1, Theorem 3.3 part 1, and the Fibonacci kill at all $n\ge4$ (93%).
  - WRONG: "two-term patterns with both $d\ge2$ dead" fails for $\{3,3\}$. This is the same gap route 11 found, and route 11's Thm 3.4 closes it at all $n$. The referee also flags $\{3,4,6\}$ at $n=8$ as passing every README test; it stays open.
  - Corrected $\alpha$ values: $\{1,6\}$ 0.362, $\{5,5,6,6\}$ 0.366, $\{4,5,6,6\}$ 0.388.
  - FIXABLE: entry 4's claim "no term is a product" should read "no weight-1 stabilizer".
  - **New Lemma 3.2':** a full-weight check with exactly one $X/Y$ site gives rank $\ge\chi(n-1)$, via the Galois span, then $H$ and CNOTs down to $T^{\otimes(n-1)}$. So $Z^{\otimes n}$ is the only exception in Lemma 3.2, and Theorem 3.3 part 2 becomes $\chi(B)\ge\min(c_n,\chi(n-2))$ in general, strengthened by 3.2'.
- 2026-09-19 **Route 02 done** (`02-construct-n6.md`). No construction, but **all four $n=6$ survivors are dead** (90%; uses round-13 computer data, read from logs, not recomputed).
  - Lemma 1.1, unit accounting: $\nu(T^{\otimes n})\le\sum_j\nu(T^{\otimes m_j})$, since stabilizer maps send units to units. With $\nu(T^{\otimes2})=\nu(T^{\otimes3})=2$ and $\nu(T^{\otimes6})\ge5$, this kills $\{4,5,5\}$ and $\{3,5,5\}$. The coordinator missed this one-liner.
  - Thm 3.2, aligned-group test: the 3-cheap set of $T^{\otimes6}$ (524 Paulis, all in hand-verifiable classes) contains no isotropic subspace of dimension $\ge4$ beyond weight 1. This kills $\{4,4,5\}$ and $\{4,5,6,6\}$.
  - So **no heterogeneous recursion at $n=6$ beats QPG.**
  - QPG's three $T^{\otimes2}$-images cannot merge into image + pair.
  - At $n=7$ six coarse survivors remain; the best is $\{5,5,6,6\}$ (0.366, needs $\chi(T^{\otimes7})\le8$).
  - Conjecture A: cheap sets are always "aligned".
- 2026-09-19 **Route 14 done** (`14-sidestep.md`). Negative.
  - Postselected and Clifford-equivalent targets reduce to $T^{\otimes n}$ itself.
  - Clifford-orbit Waring is the stabilizer-rank problem; its groupings reproduce code states and round-16 route 14.
  - **Catalysed recursions** $T^{\otimes n}\otimes R=\sum_jF_j(T^{\otimes m_j}\otimes R)$ form a genuinely larger class. Catalysed complement bound: $\chi(B)\ge\min(f_R(n-2),\chi(T^{\otimes n}))$ with $f_R(m)=\chi(T^{\otimes m}\otimes R)$. It fails only when $A$ has a check on the catalyst alone.
  - The exact kills (Fibonacci etc.) do not survive a catalyst, but a catalysed Fibonacci identity forces $T^{\otimes M}=G(T^{\otimes(M-4)}\otimes R)$ infinitely often ("$R$ is secretly worth $T^{\otimes4}$"). No instance found; below 3%.
  - WLOG $R$ is Pauli-free.
- 2026-09-19 **Route 04 done** (`04-two-species.md`). Negative.
  - The species from $T^{\otimes2}$ projections are $\phi\propto\ket0+\sqrt2\ket1$ and $\phi'=T^\dagger_{\rm gate}\ket H$; neither is $H$- nor $F$-type.
  - Stabilizer nullity does not increase under one-term stabilizer maps, so multi-species systems reduce to Prop 1.1 counted in nullity units. The $\{T,\phi,\phi'\}$ system has Perron root $\ge\sqrt2$.
  - $\chi(u\otimes v)=2$ for magic $u,v$ only for $H$/$F$ eigen-partners; $\chi(\phi\otimes T)=\chi(\phi^{\otimes2})=3$.
  - Every one-qubit state has rate $\le1/2$ via its own odd-part "cat".
  - Only $H$ and $F$ reach $\log_23/4$ symmetrically.
- 2026-09-19 **Route 06 done** (`06-lower-t7.md`). No new bound.
  - Lemma 1.1: at rank $\chi(n-2)+1$ no two terms share a signed check. So $\chi(T^{\otimes7})\ge8$ is equivalent to "two terms share a check".
  - Thm 1.2: a 7-term $T^{\otimes7}$ has 7 even parts, pairwise non-proportional, inside an optimal 6-dim $\mathrm{cat}_7$ space, with a single relation of support $\ge6$. This reduces the target to the finite statement (C7): no optimal $\mathrm{cat}_7$ space has $\ge6$ rays with a single relation. Estimated 70% true.
  - The Galois two-kill is negative: only $\pm Z^{\otimes n}$ preserves the Galois pencil.
  - Settling (C7) on the known optimal $\mathrm{cat}_7$ spaces would give $\chi(T^{\otimes7}),\chi(T^{\otimes8})\ge8$ (a small computation).
- 2026-09-19 **Route 01 done** (`01-absorption.md`).
  - **Absorption answered:** $\chi(\psi\otimes T^{\otimes4})\ge5$ for every non-stabilizer 1-qubit $\psi$ (flatness criterion, Thm 1.2; 90%; uses round-10 computer facts on optimal $T^{\otimes4}$ coefficients). The round-10 logs already give $\chi(\varphi\otimes T^{\otimes3})\ge5$.
  - Cheap classes at $n=6$ are listed.
  - Pair fixing groups have 3 types.
  - Support lemma (all $n$): if a term of $T^{\otimes n}$ is fixed by a Pauli, the rest has computational support $\ge2^{n-2}$.
  - Does not itself close the survivors; route 02 already closed all four by unit accounting plus the aligned-group test. The two routes are consistent.
- 2026-09-19 **Route 03 done** (`03-patterns-n7-n8.md`).
  - **Descent Lemma D:** deleting any term with a non-exceptional check leaves an identity for $T^{\otimes(n-2)}$ with the same inputs; Cor 3.4 is its rank count.
  - $\nu(T^{\otimes2})=2$ and $\nu(T^{\otimes4})=3$ by hand.
  - **Theorem 1 (85%):** if any heterogeneous recursion beats QPG, an irreducible one does. It has all savings $\ge4$, no $d=1$ term, at least 3 terms, and $W-w_j\ge3^{-1/2}$ for every term. The "savings $\ge4$" heuristic becomes a theorem.
  - At $n=6$ it kills three survivors by hand. $\{4,5,6,6\}$ hinges on Q1 ($T^{\otimes4}$ = pair + 2 rays?); route 02 already killed it via round-13 cheap-set data.
  - $n=7$ survivor table (9 rows): A1 $\{4,6,6,6\}$ (0.371) and A2 fit $\chi(7)\le9$; B1–B7 (best $\{5,6,6,6\}$, 0.349) need $\chi(T^{\otimes7})\le8$.
  - Cat inputs add nothing unless $c_{10}\le8$.
  - Most plausible survivor: **A1** = QPG's 3 units of $T^{\otimes5}$ lifted to $T^{\otimes7}$ plus one $T^{\otimes3}$-image; the naive uniform twist fails.
- 2026-09-19 **Route 13 done** (`13-global-schemes.md`). No gain.
  - Caps (Proved):
    - Faithful Möbius schemes need $\ge2^{n/2}$ terms.
    - Doubly-even self-dual code splitting has rate $\frac12+o(1)$.
    - Orbit sums over $G\supseteq\mathrm{Alt}(B)$ cost $\binom b{b/6}$.
    - Auxiliary-variable sums reduce to stabilizer maps; cyclic gluing graphs lose to trees.
  - **New open mechanism: overlapping symmetric blocks.** $T^{\otimes v}=\sum_jT^{\otimes\Delta_j}\otimes w_j$ with $w_j$ in the symmetric span of block $A_j$. This is equivalent to the polynomial identity $\sum_{j,p}c_{jp}\prod_{i\in A_j}(1+t_pz_i)=1$, and it wins iff $\sum3^{-s_{jP}/4}<1$.
  - Necessary conditions: window lemma, $N\ge a-3$ blocks overlapping heavily, complete clusters dead (Gottlieb–Kantor), no uniform block size $\ge6$, not 6-polychromatic.
  - Counting alone does not cap it (it would allow rate 0.263). A winner needs a block of size $\ge14$. Estimated 80% that no winner exists.
  - Settling it is a linear solve over Johnson-scheme block systems with $v\le24$.
- 2026-09-19 **Route 08 done** (`08-mixed-cat-T-systems.md`). **Lead: parity bump.**
  - Collapse theorem: joint $T$/cat/projection systems win iff a single-family identity does.
  - Bridge: $\nu(T^{\otimes n})\le c_{n+1}$, which gives $\nu(T^{\otimes7})\le6$ by hand.
  - Lemma K+: every check other than $Z^{\otimes m}$ projects $\mathrm{cat}_m$ to rank $\ge c_{m-2}$.
  - No winning cat pattern for $m\le8$; 7 survive at $m=9$.
  - **Parity bump (Proved, 85%):** with $\mu_8$-phased coefficients, $\chi_8(T^{\otimes(2j-1)})=\chi_8(T^{\otimes2j})$ (conjugation lift, as in route 23's Lemma P). So in a $\mu_8$-phased heterogeneous identity odd savings round up for free. QPG = bump of $\nu(T^{\otimes4})=3$.
  - New weaker targets:
    - **$\nu_8(T^{\otimes6})\le5$ gives $\alpha\le\log_25/6\approx0.387$.** The known range is $5\le\nu(T^{\otimes6})\le\nu_8\le6$. If it holds, $\chi(T^{\otimes8})\le10$, which refutes Conjecture P.
    - $\nu_8(T^{\otimes8})\le8$ gives 0.375.
  - Settle by extending round 13's exact solver (the $\nu$ code) to decide $\nu(T^{\otimes6})=5$ with $\mu_8$ phases. Estimated 15% to hold.
- 2026-09-19 **Route 12 done** (`12-galois-sharing.md`). No construction, no proof of Conjecture P.
  - Labels $\lambda_j=-a_j/b_j$ per term give $r\ge m_\lambda+\chi(\mathrm{cat}_n+\lambda D_n)$.
  - **Pencil theorem:** $\chi(T^{\otimes n})\ge\min(2c_n,1+R^*_n)$, where $R^*_n=\min_{\lambda\in\mathbb Q(i)^\times}\chi(\mathrm{cat}_n+\lambda D_n)$.
  - **Hand proof of $\chi(T^{\otimes4})=4$** (was computer-only; 90%).
  - Reformulation: $\chi(T^{\otimes n})$ = least number of one-qubit-product terms $\varphi_j\otimes s_j$ summing to $\mathrm{cat}_{n+1}$.
  - All known sharing has labels in $\mu_4$.
  - Necessary conditions for $\chi(T^{\otimes8})\le8$ listed.
  - Conjecture 3.2: $R^*_n=c_{n+1}$ for even $n$. It gives $\chi(T^{\otimes n})\ge\min(2c_n,1+c_{n+1})$, which is tight for $n=2,4,6$.
- 2026-09-19 **Route 05 done** (`05-contraction-gadgets.md`).
  - **Singlet gadget (95%):** if $Q_j\ne Q_k$, contracting $j,k$ with the singlet sends $\Pi_{\sigma Q}T^{\otimes n}$ to a nonzero multiple of $Q_rT^{\otimes(n-2)}$. Hence $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(n-2)$ for **every** $Q\notin\{I,Z^{\otimes n}\}$. $Z^{\otimes n}$ is the only exception, consistent with referee 3.2'.
  - **Erratum:** the remark after Lemma 3.1 ("mixed $Z/X$ site pairs never give a Clifford ratio") is false; the bra $\langle+|\otimes\langle-i|$ on a $ZX$ pair gives ratio $-i$.
  - **Descent criterion (90%):** with sorted savings, if $d_{(t)}\ge2t$ for $t<k$ and $d_{(k)}\ge2k-1$, the pattern is impossible at every $n$. This kills $\{4,5,5\}$, $\{4,4,5\}$, $\{3,5,5\}$ by hand.
  - Also by hand: $\nu(T^{\otimes4})=3$, $\nu(T^{\otimes6})\ge4$, and in general $\nu(T^{\otimes n})\ge\lfloor n/2\rfloor+1$.
  - QPG $\{4,4,4\}$ sits on the boundary; $\{6,6,6,6\}$ (rate $1/3$) survives the criterion.
  - $\{4,5,6,6\}$ reduces to a lookup: does any of the 449 optimal $T^{\otimes4}$ decompositions contain a pair $a,Pa$ with coefficient ratio in $\omega\mu_4$? Route 02 already killed it via round-13 cheap-set data.
- 2026-09-19 **Route 10 done** (`10-z8-lift.md`). Negative.
  - Thm 1: encoded $\mathbb Z_4$ stabilizer states are stabilizer maps of nonclassical cubic phase states, i.e. QPG code states, so they are capped by round 16 route 03.
  - $\mathbb Z_8$ lifts need $\sqrt T$ or quartic carries (Heuristic).
  - Prop 2: symmetric Gauss-sum kernels are 4-periodic in $w$, so they are impossible for $n\ge4$.
  - Gray map: $\mathbb Z_4$-coset splitting is never better than linear splitting. The new class of "Lee support states" has trivial rate 1/2; sharing across fibres is bounded by a factor $2s/e$.
  - The Nordstrom–Robinson code gives $\chi\le8$ via the Kerdock set, but has excess 0.
  - Open (computation): $\mathbb Z_4$ codes with $N\le6$, $e\in\{6,8\}$; a win needs $\chi\le5$ at $e=6$ or $\chi\le8$ at $e=8$.
- 2026-09-19 **Route 07 done** (`07-cat9-hand.md`). No 8-term $\mathrm{cat}_9$/$\mathrm{cat}_{10}$.
  - **Thm S (95%):** terms sharing a signed stabilizer other than $\pm Z^{\otimes m}$ number $\le r-c_{m-2}$. At 8 terms no three share a stabilizer. This kills heterogeneous cat patterns containing an image of $\mathrm{cat}_5$ or $\mathrm{cat}_6$, and gluings where one factor term feeds $\ge3$ final terms.
  - $c_9\ge8$ is equivalent to: 7 pairwise stabilizer-disjoint even stabilizer states never span $\mathrm{cat}_9$.
  - **Thm B3 (92%):** if every term is symmetric on a block of size $\ge3$, then $r\ge\frac32c_{m-2}\ge9$. The $S_3^3$ model is now proved $\ge9$ (was heuristic). Only pair-swap Young models remain open.
  - Cor S1: route 12's label form of $\chi(T^{\otimes8})\le8$ forces $c_9=7$ with label profile $(2,2,1,1,1,1)$.
  - One surviving ansatz: four $\mu_8$-phased rank-2 pieces $\mathrm{glue}(a_j,\mathrm{cat}_4)$ on different 3-sets with no pair in three sets. Undecided by hand; a small finite search would settle it (~15%).
- 2026-09-19 **Route 09 done** (`09-qutrit.md`). No $\alpha<1/2$ for $T_3$.
  - Proved: shift lemma ($T_3$ is an eigenvector of the Clifford $M=D^{-1}X$); a degree-3 Galois span lemma giving $\chi(T_3^{\otimes n})\ge\chi(\Phi_{n-1})+2$; good contractions $X\otimes X^{-1}$ and $X^{\otimes3}$; a projection/complement bound; the qutrit Fibonacci $\{1,2\}$ is dead at $n=2$.
  - Heuristic: for qutrits the complement bound caps nothing asymptotically.
  - **New mechanism:** in round 16's gluing, a term that is a $Z$-product on the glued qutrit consumes one more $T_3$. The pattern $\{b^p,(b+1)^q\}$ wins iff $p+q/\sqrt3<3^{b/2}$.
  - **Targets (need computation):**
    - a rank-6 $K_5\cong\Phi_4$ with $\ge2$ terms in one hyperplane $\sum x\equiv c$ (shapes $(4,2)$, $(3,3)$, $(2,4)$ give $\alpha\approx0.498$, $0.474$, $0.451$; estimated 15%);
    - $T_3^{\otimes3}$ as 2 triples + 1 ray ($0.438$).

## Synthesis of round 18 (2026-09-19)

**No exponent improvement.** 1 coordinator entry + 15 agents, all pure math.

**New theory (proved, most parts refereed or independently rediscovered):**
1. **Heterogeneous recursions** $T^{\otimes n}=\sum_jF_j(T^{\otimes m_j})$ with rate given by $\sum\lambda^{-d_j}=1$. This is the common roof of QPG, $\nu$, $\nu_w$ and family lifts.
   - General maps reduce to it with multiplicity: amplification equals Choi rank (route 11).
   - Joint $T$/cat/projection systems collapse to single-family identities (route 08).
   - Multi-species magic states reduce to it counted in nullity units (route 04).
   - Postselected targets reduce to it (route 14). Catalysed versions are genuinely larger; see open lead 4.
2. **Projection bound:** $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(n-2)$ for every $Q\notin\{I,Z^{\otimes n}\}$. The tools are the $XX$ gadget (coordinator), the singlet gadget (route 05) and referee Lemma 3.2'. The cat analogue is $\ge c_{m-2}$ (routes 07, 08).
3. **Descent:** a term with such a check can be deleted, giving an identity at $n-2$ (routes 03, 05). Consequences:
   - the descent criterion kills patterns at every $n$;
   - an irreducible winner has all savings $\ge4$, no $d=1$ term, and $\ge3$ terms (route 03, Thm 1);
   - $\dim\mathrm{Stab}(B)\le2$, so every two-term recursion has rate $\ge1/2$ (route 11).
4. **Galois tools:** the span lemma with support counting, and the pencil theorem $\chi(T^{\otimes n})\ge\min(2c_n,1+R^*_n)$ (route 12).
5. **Hand proofs of computer facts:** $\chi(T^{\otimes4})=4$ (route 12), $\nu(T^{\otimes2})=2$, $\nu(T^{\otimes4})=3$, $\nu(T^{\otimes6})\ge4$, and $\nu(T^{\otimes n})\ge\lfloor n/2\rfloor+1$ (routes 03, 05, 11).
6. **Kills:**
   - Fibonacci $\{2,4\}$ (0.347) and $\{3,3\}$ (1/3) are dead at every $n$.
   - **Every winning pattern at $n=6$ is dead:** by hand except $\{4,5,6,6\}$, which uses round-13 computer data (route 02).
   - Symmetric blocks of size $\ge3$ force $\ge9$ terms for $\mathrm{cat}_9$/$\mathrm{cat}_{10}$ (route 07), and no three terms of an 8-term $\mathrm{cat}_9$ share a stabilizer.
   - $\mathbb Z_4$ lifts are code states (route 10). Faithful Möbius schemes need $2^{n/2}$ terms (route 13).

**Open leads, ranked by plausibility × impact (all need a small computation or a new idea):**
1. **Parity bump (route 08).** $\nu_8(T^{\otimes6})\le5$ ($\mu_8$-phased 5 units) gives $\alpha\le0.387$ and $\chi(T^{\otimes8})\le10$, refuting Conjecture P. Decide by extending round 13's exact solver. About 15%.
2. **$n=7$ survivors (route 03).** A1 $\{4,6,6,6\}$ (0.371) is QPG's $T^{\otimes5}$ lifted plus one $T^{\otimes3}$-image. B1–B7 need $\chi(T^{\otimes7})\le8$, and route 06 reduces $\chi(T^{\otimes7})\ge8$ to a finite check (C7).
3. **Overlapping symmetric blocks (route 13).** A polynomial-identity model not capped by counting; a winner needs a block of size $\ge14$. Linear solve over Johnson-scheme block systems, $v\le24$. Estimated 20%.
4. **Catalysed recursions (route 14)** and the **$\mathrm{glue}(a_j,\mathrm{cat}_4)$ ansatz for 8-term $\mathrm{cat}_9$ (route 07)**, about 15%.
5. **Qutrit:** a rank-6 $\Phi_4$ with a hyperplane-supported pair (route 09, 15%).

**Errata to entries 1–4 above:**
- Cor 3.4's two-term claim fails for $\{3,3\}$; fixed by route 11.
- The remark after Lemma 3.1 is false for mixed pairs (route 05).
- Three $\alpha$ values in the $n=6$ table were off (referee).
- "No product terms" should read "no weight-1 stabilizers".
