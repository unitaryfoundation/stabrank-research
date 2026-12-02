# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42047-a

## Referee report: S42047 and S42051 (referee a)

Verdict: Correct with minor fixes

### Scope

Refereed: the `## Statement` sections of S42047 (Vandermonde reduction) and S42051 (S42050 implies $c_T\ge0.014$). Proof read: Section 1 (Lemma 1.1, Lemma 1.2, Theorem 1.3) and the preamble paragraphs "Stabilizer maps" and "Power states and rates" of `attacks/auto-S42161-vandermonde-heights/README.md#01-vandermonde-heights`. Inputs taken as given: the Statement of S42163, the definitions S0001 and S0300 ($c_T$ is a limit and an infimum). Sections 2 and 3 of the file were not refereed.

Both statements are true and the proof is sound. The two defects below are gaps in the written proof (one of which concerns a parenthetical claim inside the S42047 Statement), each closed by one line; neither changes a statement.

### Step-by-step checks

**1. Stabilizer maps do not raise $\chi$.** $\Phi(v)=(I_l\otimes\langle0^a|)C(v\otimes|0^b\rangle)$ is linear. For a stabilizer state $s$, $C(s\otimes|0^b\rangle)$ is a stabilizer state, and contracting $a$ qubits with $\langle0|$ restricts its affine support to an affine subspace (or the empty set) and restricts the $\mathbb Z_4$-quadratic phase to a quadratic phase, so the image is a multiple of a stabilizer state or $0$. Hence $\chi(\Phi v)\le\chi(v)$. Qubit permutations are Cliffords, and $u\mapsto|1\rangle^S\otimes u$ is of this form (ancilla $|0\rangle$ then $X$). Checked.

**2. Subadditivity of $m_l$.** If $P_\lambda^{\otimes l}=c\,\Phi(T^{\otimes m})$ and $P_\lambda^{\otimes l'}=c'\Phi'(T^{\otimes m'})$ with $c,c'\ne0$, then $\Phi\otimes\Phi'$ (after reordering ancillas, a Clifford) is a stabilizer map from $m+m'$ to $l+l'$ qubits with $P_\lambda^{\otimes(l+l')}=cc'(\Phi\otimes\Phi')(T^{\otimes(m+m')})$. So $m_{l+l'}\le m_l+m_{l'}$. Checked.

**3. Existence of the limit $r(\lambda)$ (gap, Defect 1).** Fekete's lemma as usually stated needs finite values; with values in $\mathbb Z_{\ge0}\cup\{\infty\}$ subadditivity alone does not give a limit (the sequence $\infty,0,\infty,0,\dots$ is subadditive). The claim in the Statement is nevertheless true because $m_l$ is nondecreasing: $(I_l\otimes\langle0|)P_\lambda^{\otimes(l+1)}=P_\lambda^{\otimes l}$ since $\langle0|P_\lambda\rangle=1$, and $(I_l\otimes\langle0|)\circ\Phi$ is again a stabilizer map (take $a+1$ postselected qubits), so $m_l\le m_{l+1}$. Hence either all $m_l=\infty$ ($r=\infty$, limit trivially $\infty$), or $m_{l_0}<\infty$ for some $l_0$, then $m_l\le\lceil l/l_0\rceil m_{l_0}<\infty$ for every $l$, Fekete applies to the finite sequence, $r=\lim m_l/l=\inf m_l/l$, and $m_l\le(r+\varepsilon)l+C_\varepsilon$ for all $l\ge0$ (with $m_0=0$). The bound $m_l\le(r+\varepsilon)l+C_\varepsilon$ at every $l$, which Theorem 1.3 uses at $l=K-k$, also needs this finiteness.

**4. Lemma 1.1 (product form).** For $|S|=k$, the amplitude of $|1\rangle^S\otimes P_\lambda^{\otimes S^c}$ at $x$ is $\prod_{i\in S}[x_i=1]\prod_{i\notin S}\lambda^{x_i}=[S\subseteq x]\lambda^{|x|-k}$. Summing over $S$ gives $\binom{|x|}k\lambda^{|x|-k}$. For $\lambda=0$ with $0^0=1$ the term is $|S\rangle$ and the sum is $[|x|=k]=\varphi_{0,k}(|x|)$. Checked.

**5. Lemma 1.2 (confluent Vandermonde), including $\lambda=0$.** $\sum_{w\ge0}\binom wk\lambda^{w-k}z^w=z^k(1-\lambda z)^{-k-1}$ (also for $\lambda=0$: $z^k$). If $g=\sum a_{\lambda,k}\varphi_{\lambda,k}$ vanishes on $\{0..N\}$, then $G(z)=\sum_w g(w)z^w=O(z^{N+1})$, and $G\cdot\prod_\lambda(1-\lambda z)^{d_\lambda}=Q$ where the $(\lambda,k)$ contribution $z^k(1-\lambda z)^{d_\lambda-1-k}\prod_{\mu\ne\lambda}(1-\mu z)^{d_\mu}$ has degree $\le k+(d_\lambda-1-k)+\sum_{\mu\ne\lambda}d_\mu=N$. The product is a unit power series, so $Q=O(z^{N+1})$ and $\deg Q\le N$ give $Q=0$, $G=0$. For $\lambda\ne0$, $z=(1-(1-\lambda z))/\lambda$ gives $z^k(1-\lambda z)^{-k-1}=\lambda^{-k}\sum_{j\le k}\binom kj(-1)^j(1-\lambda z)^{j-k-1}$, triangular in $(1-\lambda z)^{-1},\dots,(1-\lambda z)^{-d_\lambda}$ with nonzero diagonal $\lambda^{-k}$; for $\lambda=0$ the functions are $z^0,\dots,z^{d_0-1}$, a polynomial part. Uniqueness of partial fractions (distinct poles $1/\lambda$, plus polynomial part) gives all $a_{\lambda,k}=0$. $N+1$ independent functions in an $(N+1)$-dimensional space form a basis. $d_\lambda=0$ contributes nothing and is allowed. Checked.

**6. Choice of $d_\lambda$ and $f$.** $t=\lfloor\alpha\lfloor\theta K\rfloor\rfloor\ge\alpha(\theta K-1)-1\ge\alpha\theta K-2$, so $N+1=K-t+1\le(1-\alpha\theta)K+3$, while $\sum_\lambda(\lceil\delta_\lambda K\rceil+1)\ge(\sum\delta_\lambda)K$; since $\sum\delta_\lambda>1-\alpha\theta$ strictly, this exceeds $N+1$ for large $K$. Lowering some $d_\lambda$ to reach $\sum d_\lambda=N+1$ keeps $0\le d_\lambda\le\delta_\lambda K+2$, so $d_\lambda/K\le\delta_\lambda+\varepsilon$ for large $K$. By Lemma 1.2 there is $f$ in the span with $f=1$ on $\{0..t\}$ and $f=0$ on $\{t+1..K-t\}$ (nonempty since $t<K/4$). Checked.

**7. Support bound, including the top layers.** $f$ is evaluated on all of $\{0..K\}$ through the formula. The support of $\psi_K$ is contained in weights $\{0..t\}\cup\{K-t+1..K\}$; the second set has $\sum_{j=0}^{t-1}\binom Kj<|B(K,t)|$ strings, so the support is at most $2|B(K,t)|$. With $p=t/K\le\alpha\theta<1/2$: $\binom K{j-1}/\binom Kj=j/(K-j+1)\le p/(1-p)$ for $j\le t$, so $|B(K,t)|\le\frac{1-p}{1-2p}\binom Kt$; $\binom Kt\le(2\pi p(1-p)K)^{-1/2}e^{1/(12K)}2^{h(p)K}=O(K^{-1/2})2^{h(p)K}$ as $p\to\alpha\theta\in(0,1/2)$; and $h(p)\le h(\alpha\theta)=\beta$ because $t\le\alpha\theta K$ and $h$ increases on $[0,1/2]$. So the support is $\le O(K^{-1/2})2^{\beta K}\le2^{\beta K}$ for large $K$. Checked.

**8. Hypotheses of S42163.** $K$ even and large (the proof takes $K$ even; no other parity is used, Lemma 1.2 is parity-free); $\langle x|\psi_K\rangle=f(|x|)=1\ne0$ for $|x|\le t_K$; at most $2^{\beta K}$ nonzero amplitudes (step 7). The constants $\theta,\alpha,t_K,\beta$ and $A=0.02298134$ in S42047 coincide with those of S42163. Conclusion $\log_2\chi(\psi_K)\ge AK-C\log_2K$. Checked.

**9. Upper bound on $\chi(\psi_K)$.** By Lemma 1.1, $\psi_K=\sum_{\lambda,k<d_\lambda}a_{\lambda,k}\sum_{|S|=k}|1\rangle^S\otimes P_\lambda^{\otimes S^c}$. Since $k<d_\lambda<K$, each $P_\lambda^{\otimes(K-k)}$ is a nonzero multiple of $\Phi(T^{\otimes m})$ with $m=m_{K-k}(\lambda)\le(r(\lambda)+\varepsilon)K+C_\varepsilon$ (step 3; $r(\lambda)<\infty$ is forced by $c>0$ and $h(\delta_\lambda)+c\,r(\lambda)<A$). By step 1 each term has $\chi\le\chi(T^{\otimes m})$. As $c_T=\lim_m\frac1m\log_2\chi(T^{\otimes m})<c$ (S0300), $\chi(T^{\otimes m})\le2^{cm}$ for $m\ge m_0$, so $\chi(T^{\otimes m})\le C'2^{cm}$ for all $m\ge0$ ($\chi(T^{\otimes0})=1$). The number of terms for $\lambda$ is $\sum_{k<d_\lambda}\binom Kk\le2^{h(d_\lambda/K)K}$, valid when $d_\lambda/K\le1/2$ (Defect 2). Subadditivity of $\chi$ then gives $\chi(\psi_K)\le|\Lambda|C''2^{(A-\varepsilon)K}$, contradicting step 8 once $\varepsilon K>C\log_2K+\log_2(|\Lambda|C'')$. Checked.

**10. Edge cases.** $\delta_\lambda=0$: $d_\lambda\le2$, at most $1+K$ terms, absorbed by $\varepsilon$. $r(\lambda)=0$ (for example $\lambda\in\{0,\pm1,\pm i\}$): $m$ is bounded, terms are stabilizer states, the bound reads $2^{h(\delta_\lambda+\varepsilon)K}$; fine. $\lambda=0$ is covered by Lemma 1.1 and 1.2 with $0^0=1$. $\lambda=\infty$ is not allowed in S42047 ($\Lambda\subset\mathbb C$), consistent with Lemma 1.2. $r(\lambda)=\infty$ is excluded by the hypothesis. Checked.

**11. S42051.** A yes to S42050 supplies finitely many $\lambda\in\mathbb Q(\zeta_8)\subset\mathbb C$ and $\delta_\lambda\in[0,1/2)$ with $\sum\delta_\lambda>1-\alpha\theta$ and $h(\delta_\lambda)+0.014\,r(\lambda)<A$, with $r$ and $A$ as in S42047. These are exactly the hypotheses of S42047 with $c=0.014>0$, so $c_T\ge0.014$. Since $c_T=\inf_n\frac1n\log_2\chi(T^{\otimes n})$ (S0300), this gives $\chi(T^{\otimes n})\ge2^{7n/500}$ for every $n\ge1$, which is S41810 in either of its stated forms. Checked.

### Defects and suggested fixes

**Defect 1 (proof gap; Statement of S42047 is true).** Location: `README.md#01-vandermonde-heights`, paragraph "Power states and rates", sentence "Tensoring maps gives $m_{l+l'}\le m_l+m_{l'}$, so (Fekete) the rate ... exists in $[0,\infty]$, and $m_l\le(r(\lambda)+\varepsilon)l+C_\varepsilon$ for all $l$". Subadditivity alone does not give a limit, or the bound at every $l$, for sequences that may take the value $\infty$. The parenthetical claim of the S42047 Statement ("the limit exists and equals $\inf_lm_l/l$") rests on this sentence. Fix: add "Contracting one qubit with $\langle0|$ maps $P_\lambda^{\otimes(l+1)}$ to $P_\lambda^{\otimes l}$, so $m_l\le m_{l+1}$; hence either every $m_l$ is infinite or every $m_l$ is finite, and in the second case Fekete applies."

**Defect 2 (minor, proof of Theorem 1.3).** Location: first sentence of the proof ("Pick $\varepsilon>0$ with ..."). The estimate $\sum_{k<d}\binom Kk\le2^{h(d/K)K}$ and the monotonicity of $h$ used to pass from $h(d_\lambda/K)$ to $h(\delta_\lambda+\varepsilon)$ both need $\delta_\lambda+\varepsilon\le1/2$. Fix: also require $\varepsilon\le\frac12-\max_\lambda\delta_\lambda$, possible because each $\delta_\lambda<1/2$ and $\Lambda$ is finite.

**Remarks (no change needed).** (a) The phrase "lower some $d_\lambda$" could say that lowering keeps $d_\lambda\ge0$ and $d_\lambda\le\delta_\lambda K+2$. (b) The preamble's remark about postselected Pauli measurements is not used by S42047, whose Statement defines stabilizer maps directly; step 1 above is all that is needed. (c) Nothing in Section 1 uses that $\lambda\in\mathbb Q(\zeta_8)$; that restriction in S42050 is harmless, since S42048 shows other $\lambda$ have $r=\infty$.

# 03-referee-s42047-b

## Referee report: S42047 and S42051 (referee b)

Verdict: Correct with minor fixes

Both Statements are correct as written; the minor fixes concern the proof file only (see the last section).

### Cards refereed

- S42047 (Statement only)
- S42051 (Statement only)

### Own proof attempt of S42047 (before reading the proof)

Written from the Statements of S0001, S0300, S42163 only.

1. *Stabilizer maps do not raise $\chi$.* Tensoring with $|0^b\rangle$, a Clifford $C$, and $\langle0^a|$ on a stabilizer state give a stabilizer state or $0$. So $\chi(\Phi v)\le\chi(v)$, hence $\chi(P_\lambda^{\otimes l})\le\chi(|T\rangle^{\otimes m_l(\lambda)})$ when $m_l<\infty$.
2. *Rates.* Tensor products of stabilizer maps are stabilizer maps, so $m_{l+l'}\le m_l+m_{l'}$; Fekete gives $r=\lim m_l/l=\inf m_l/l$. Also $m_l\le m_L$ for $l\le L$ (apply $\langle0|$ to $L-l$ factors, $\langle0|P_\lambda=1$). If $r(\lambda)<\infty$ then for each $\varepsilon>0$ there is $l_0$ with $m_l\le(r+\varepsilon)l$ for all $l\ge l_0$. By S0300, $c_T=\inf_m\frac1m\log_2\chi(T^{\otimes m})$ is a limit, so $\chi(T^{\otimes m})\le C_\varepsilon2^{(c_T+\varepsilon)m}$ for all $m\ge0$.
3. *Interpolation.* Let $t=t_K$, $N=K-t$. For distinct $\lambda$ and $d_\lambda\ge0$ with $\sum d_\lambda\ge N+1$, the sequences $g_{\lambda,k}(w)=\binom wk\lambda^{w-k}$ ($k<d_\lambda$, $0^0=1$) span all functions on $\{0,\dots,N\}$: they solve the recurrence with characteristic polynomial $\prod(z-\lambda)^{d_\lambda}$ of degree $D=\sum d_\lambda$, they are a basis of its $D$-dimensional solution space, and a solution is fixed freely by its values at $w=0,\dots,D-1\supseteq\{0,\dots,N\}$. Take $F=\sum a_{\lambda,k}g_{\lambda,k}$ with $F=1$ on $[0,t]$, $F=0$ on $(t,N]$, and $\psi=\sum_xF(|x|)|x\rangle$.
4. *Product terms.* $\sum_x\binom{|x|}k\lambda^{|x|-k}|x\rangle=\sum_{|S|=k}|1\rangle_S\otimes P_\lambda^{\otimes S^c}$. With $d_\lambda=\lfloor\delta_\lambda K\rfloor+1$, $k\le\delta_\lambda K$, so the number of terms for $\lambda$ is $\sum_{k\le\delta_\lambda K}\binom Kk\le2^{h(\delta_\lambda)K}$ (exact, $\delta_\lambda\le1/2$). And $\sum d_\lambda\ge K\sum\delta_\lambda\ge K(1-\alpha\theta)+\eta K\ge K-t+1$ for large $K$, since $t\ge\alpha\theta K-2$.
5. *Hypotheses of S42163.* $\psi=1$ on the ball of radius $t$. Its support lies in $\{|x|\le t\}\cup\{|x|\ge K-t+1\}$, of size $|B_t|+|B_{t-1}|\le2|B_t|$. With $p=t/K\le\alpha\theta<1/2$: $|B_t|\le\frac{1-p}{1-2p}\binom Kt\le\frac{1-p}{1-2p}\sqrt{\tfrac{1}{2\pi p(1-p)K}}\,2^{h(p)K}$, so $2|B_t|\le2^{\beta K}$ once $K$ is moderately large ($h(p)\le h(\alpha\theta)=\beta$). The exponent is exact; the $2$ is absorbed by the $K^{-1/2}$ factor.
6. *Comparison.* Each term has length $l=K-k\in[K/2,K]$, so for large $K$, $\chi(\text{term})\le C_\varepsilon2^{(c_T+\varepsilon)(r_\lambda+\varepsilon)K}$. Suppose $c_T<c$. Since $r_\lambda\ge0$, $h(\delta_\lambda)+c_Tr_\lambda<A$; pick $\varepsilon,\eta'>0$ with $h(\delta_\lambda)+(c_T+\varepsilon)(r_\lambda+\varepsilon)\le A-\eta'$ for all $\lambda\in\Lambda$ (finite). Then $\chi(\psi)\le|\Lambda|C_\varepsilon2^{(A-\eta')K}$, against $\chi(\psi)\ge2^{AK-C\log_2K}$ from S42163 for large even $K$. So $c_T\ge c$. (The strict hypothesis even gives $c_T>c$ by the same argument with $c$ raised slightly.)

So I can prove the Statement from the three cards, with the observation in step 5 being the only place where care is needed.

### Comparison with Section 1 of README.md#01-vandermonde-heights

The proof (Lemma 1.1, Lemma 1.2, Theorem 1.3) follows the same route as mine. Differences:

- Lemma 1.2 proves the confluent Vandermonde basis by generating functions: $\sum_w\varphi_{\lambda,k}(w)z^w=z^k/(1-\lambda z)^{k+1}$, a vanishing combination on $\{0..N\}$ gives $G=Q/\prod(1-\lambda z)^{d_\lambda}$ with $\deg Q\le N$ and $G=O(z^{N+1})$, so $Q=0$, then partial fractions. I checked the degree count ($k+(d_\lambda-1-k)+\sum_{\mu\ne\lambda}d_\mu=N$) and the $\lambda=0$ case ($z^k$, polynomial part). Correct; it is equivalent to my recurrence argument.
- Theorem 1.3 takes $d_\lambda=\lceil\delta_\lambda K\rceil+1$ and pays $h(\delta_\lambda+\varepsilon)$ instead of $h(\delta_\lambda)$; with $d_\lambda=\lfloor\delta_\lambda K\rfloor+1$ the count $\sum_{k\le\delta_\lambda K}\binom Kk\le2^{h(\delta_\lambda)K}$ is exact. Either works because the hypothesis is strict.
- The support bound is handled as in my step 5: $\le2|B(K,t)|$ and $|B(K,t)|\le\frac{1-p}{1-2p}\binom Kt=O(K^{-1/2})2^{h(t/K)K}$, with $h(t/K)\le h(\alpha\theta)=\beta$ since $t/K\le\alpha\theta<1/2$. So the support is at most $2^{\beta K}$ with no slack in the exponent: the factor $2$ and the constant $\frac{1-p}{1-2p}\approx1.33$ are absorbed by $K^{-1/2}$.
- The proof argues by contradiction from $c_T<c$ and uses $\chi(T^{\otimes m})\le C'2^{cm}$, valid because $c>c_T$ and $c_T$ is a limit. Same as mine.

### Checks

1. **Support exactly $\le2^{\beta K}$, $\beta=h(\alpha\theta)$.** $\psi_K$ is supported on $\{|x|\le t\}\cup\{|x|\ge K-t+1\}$ (weights $t<w\le N=K-t$ vanish by construction; weights above $N$ are uncontrolled and counted in full). Size $|B_t|+|B_{t-1}|\le2|B_t|$. With $p=t/K$, $\sum_{j\le t}\binom Kj\le\binom Kt\frac{K-t+1}{K-2t+1}$ (ratio of consecutive terms $\le t/(K-t+1)$), and $\binom Kt\le\sqrt{K/(2\pi t(K-t))}\,2^{h(p)K}$. As $p\to\alpha\theta\approx0.197$, $2|B_t|\le2\cdot1.33\cdot(2\pi\cdot0.158K)^{-1/2}2^{h(p)K}<2^{\beta K}$ already for $K\ge8$ or so. $h(p)\le\beta$ because $p\le\alpha\theta<1/2$ and $t\le\alpha\theta K$. No slack needed in the exponent. Correct.
2. **Nonzero on the ball.** $f=1$ on $\{0,\dots,t\}$ by Lemma 1.2, so every amplitude of weight $\le t$ is $1$. Correct.
3. **Interpolation size.** $N+1=K-t+1$ and $t\ge\alpha\theta K-\alpha-1\ge\alpha\theta K-2$, so $N+1\le(1-\alpha\theta)K+3<K\sum\delta_\lambda\le\sum d_\lambda$ for large $K$ (strict hypothesis $\sum\delta_\lambda>1-\alpha\theta$). Lowering $d_\lambda$ to reach exactly $N+1$ only reduces terms. Correct.
4. **Number of product terms.** By Lemma 1.1 (checked: the $S$-term has amplitude $[S\subseteq x]\lambda^{|x|-k}$ at $x$), the $\lambda$-part is a combination of $\sum_{k<d_\lambda}\binom Kk$ product states $|1\rangle^S\otimes P_\lambda^{\otimes S^c}$. With $d_\lambda\le(\delta_\lambda+\varepsilon)K$ and $\delta_\lambda+\varepsilon\le1/2$ this is $\le2^{h(\delta_\lambda+\varepsilon)K}$. Correct, subject to Defect 1.
5. **Rates at every length $K-k$.** Lengths are $l=K-k$ with $K\ge l\ge K-d_\lambda\ge K/2-1$. One needs $m_l(\lambda)\le(r(\lambda)+\varepsilon)K+C_\varepsilon$ for these $l$. Since $c>0$ and $h\ge0$, the hypothesis forces $r(\lambda)<A/c<\infty$; Fekete gives $m_l\le(r+\varepsilon)l\le(r+\varepsilon)K$ for $l\ge l_0(\varepsilon)$, and all relevant $l$ exceed $l_0$ for large $K$. Subadditivity $m_{l+l'}\le m_l+m_{l'}$ holds (tensor product of stabilizer maps is one). The Statement's claim "the limit exists and equals $\inf_lm_l/l$" is right; for a sequence in $\mathbb Z_{\ge0}\cup\{\infty\}$ it needs that $m_l<\infty$ for one $l$ implies it for all smaller $l$, which holds: $P_\lambda^{\otimes l'}=(I\otimes\langle0^{l-l'}|)P_\lambda^{\otimes l}$ since $\langle0|P_\lambda=1$, so $m_{l'}\le m_l$. The proof file does not say this (Defect 2), but the Statement is true.
6. **Each term's rank.** $|1\rangle^S\otimes\cdot$ followed by a qubit permutation is a stabilizer map; composition with $\Phi$ is a stabilizer map; stabilizer maps send stabilizer states to multiples of stabilizer states or $0$. So $\chi(\text{term})\le\chi(T^{\otimes m})\le C'2^{cm}$ when $c>c_T$. Correct.
7. **Conclusion $c_T\ge c$, not $c-\epsilon$.** The argument assumes $c_T<c$ and reaches $\chi(\psi_K)\le|\Lambda|C''2^{(A-\varepsilon)K}$, contradicting $\chi(\psi_K)\ge2^{AK-C\log_2K}$ from S42163. The $\varepsilon$ is internal and is paid by the strict hypothesis $h(\delta_\lambda)+c\,r(\lambda)<A$ over a finite $\Lambda$, so the conclusion is $c_T\ge c$ exactly. (In fact the strictness gives $c_T>c$.) Correct.
8. **Constants.** $A=0.02298134$ is the constant of S42163 verbatim; $\theta,\alpha$ agree with S42163. $c_T$ as defined is the limit of S0300.

### S42051

A yes to S42050 supplies a finite set of $\lambda\in\mathbb Q(\zeta_8)\subset\mathbb C$ and $\delta_\lambda\in[0,1/2)$ with $\sum\delta_\lambda>1-\alpha\theta$ and $h(\delta_\lambda)+0.014\,r(\lambda)<A$, with $r$ as in S42047 and the same $A$, $\alpha$, $\theta$. These are exactly the hypotheses of S42047 with $c=0.014>0$, so $c_T\ge0.014=7/500$. S41810 asks for $c_T\ge7/500$, equivalently $\chi(T^{\otimes n})\ge2^{7n/500}$ for all $n$; the equivalence is $c_T=\inf_n\frac1n\log_2\chi(T^{\otimes n})$ (S0300). So S42051 is correct, and it is properly a reduction card (`assumes: [S42050]`, `concludes: [S41810]`, proof pointer present).

### Defects and suggested fixes

None in either Statement. Two minor gaps in the proof file `attacks/auto-S42161-vandermonde-heights/README.md#01-vandermonde-heights`:

1. **Theorem 1.3, proof, first line.** $\varepsilon$ is chosen only so that $h(\delta_\lambda+\varepsilon)+c(r(\lambda)+\varepsilon)<A-\varepsilon$. The later bound $\sum_{k<d}\binom Kk\le2^{h(d/K)K}$ needs $d/K\le1/2$, i.e. $\delta_\lambda+\varepsilon\le1/2$; if $\delta_\lambda+\varepsilon>1/2$ the entropy decreases and the bound fails. Fix: also require $\varepsilon\le1/2-\max_\lambda\delta_\lambda$ (possible since $\delta_\lambda<1/2$ and $\Lambda$ is finite). Alternatively take $d_\lambda=\lfloor\delta_\lambda K\rfloor+1$, which gives $\sum_{k<d_\lambda}\binom Kk\le2^{h(\delta_\lambda)K}$ with no $\varepsilon$ in the entropy.
2. **Preamble "Power states and rates".** "$m_l\le(r(\lambda)+\varepsilon)l+C_\varepsilon$ for all $l$" and Fekete for a sequence that may take the value $\infty$ need $m_l<\infty$ for all $l$ once $r<\infty$. Fix: add the one line $m_{l'}\le m_l$ for $l'\le l$ (apply $\langle0|$ to $l-l'$ factors; $\langle0|P_\lambda=1$). In Theorem 1.3 only $l\ge K/2-1$ is used, so it is also enough to say "for $l\ge l_0(\varepsilon)$".

Optional: the card's Description could say that the strict hypothesis in fact gives $c_T>c$.

# 04-referee-s42048

## Referee report: S42048

Card: `ledger/cards/S42048-T-rate-of-power-states-at-least-max-one-and-log-height.md` (Statement only).
Definitions: Statement of S42047 (stabilizer map, $P_\lambda$, $m_l$, $r$).
Proof: `attacks/auto-S42161-vandermonde-heights/README.md#01-vandermonde-heights`, opening paragraphs and Section 2 (Props 2.1, 2.2).

Verdict: Correct with minor fixes

Summary. All four parts are true and the proof is sound. The one real defect is the height: the Statement defines $H(\lambda)$ by the archimedean product $\prod_j\max(1,|\sigma_j\lambda|)^{1/4}$ and calls it the absolute Weil height. The two agree only for $\lambda\in\mathbb Z[\omega]$. The Statement is true under either reading (the formula is $\le$ the Weil height, and the proof bounds the Weil height), but the literal formula is the weaker claim, and the Northcott remark in the Description and the enumeration of S42049 need the Weil height. See D1.

### Checks

(1) Clifford entries. Correct. For a basis vector, $C|x\rangle=CX^x|0\rangle=(CX^xC^\dagger)\,C|0\rangle=Q_xC|0\rangle$. $X^x$ is a Hermitian Pauli, and Clifford conjugation sends Hermitian Paulis to Hermitian Paulis, so $Q_x=\pm\bigotimes_iP_i$ with $P_i\in\{I,X,Y,Z\}$: a monomial matrix with entries in $\{0,\pm1,\pm i\}$, one nonzero entry per row. The stabilizer state $C|0\rangle$ has, up to a global phase, amplitudes $2^{-g/2}i^{\ell(z)}(-1)^{q(z)}$ on an affine subspace of size $2^g$ and $0$ elsewhere (Dehaene–De Moor form), so its amplitudes lie in $e^{i\phi}2^{-g/2}\{0,\pm1,\pm i\}$. Then $\langle u|C|x\rangle=(Q_x)_{u,w(u)}\langle w(u)|C|0\rangle$ is a single product, in $e^{i\phi}2^{-g/2}\{0,\pm1,\pm i\}$, with $\phi,g$ depending only on $C$, not on $u$ or $x$. Applied to the basis vectors $|x,0^b\rangle$ and the rows $\langle y,0^a|$, this gives Prop 2.1: $\langle y|v\rangle=e^{i\phi}2^{-(m+g)/2}a_y$ with $a_y=\sum_x\omega^{|x|}\epsilon_{x,y}$, $\epsilon_{x,y}\in\{0,\pm1,\pm i\}\subset\mathbb Z[\omega]$ (as $i=\omega^2$). Each $\sigma_j(a_y)$ is a sum of $2^m$ terms of modulus $\le1$, so $|\sigma_j(a_y)|\le2^m$. This is Part 1. The case $m=0$ (with $T^{\otimes0}=1$) is included.

(2) Ancillas and postselection. Correct, but the argument in the proof file is loose (D2). The clean version: a postselected Pauli outcome is the projector $D(|0\rangle\langle0|_q\otimes I)D^\dagger$ with $D$ Clifford (outcome $-1$ included, since $-P$ is also a Hermitian Pauli). Write $|0\rangle\langle0|_q$ as "postselect qubit $q$ on $\langle0|$, then prepare a fresh qubit $q'$ in $|0\rangle$, relabelled $q$". Fresh $|0\rangle$ preparations act on new wires and commute with everything before them, so they move to the input as $|0^b\rangle$. A postselected wire is never touched again, so $\langle0|$ moves to the output as $\langle0^a|$. Stabilizer ancillas are $|0\rangle$ followed by a Clifford. Postselection on $\langle1|$ is $\langle0|X$. Reordering qubits is a Clifford. The composite is exactly $(I_l\otimes\langle0^a|)C(v\otimes|0^b\rangle)$, with no scalar needed. In any case the Statement uses the map form of S42047 as a definition, so this check concerns only the motivation.

(3) Height facts. With the true absolute height $H([a])=\prod_v\max_i|a_i|_v^{d_v/4}$ over all places $v$ of $\mathbb K$:
- $H([1:\lambda^l])=\prod_v\max(1,|\lambda|_v^l)^{d_v/4}=H([1:\lambda])^l$. Correct.
- Deleting coordinates: for $S$ with $a_S\ne0$, the product formula lets you compute $H([a_S])$ with the same representative, and $\max_{i\in S}|a_i|_v\le\max_i|a_i|_v$ at every $v$. Correct.
- Integral coordinates: $|a_i|_v\le1$ at finite $v$, so the finite part is $\le1$. $\mathbb K$ has two complex places, $d_v=2$, each the pair $\sigma_j,\sigma_{-j}$ with $|\sigma_{-j}a|=|\sigma_ja|$, so the archimedean part is $\prod_{j\in\{1,3,5,7\}}\max_i|\sigma_ja_i|^{1/4}$. Hence $H([a])\le(2^m)^{4/4}=2^m$. Correct.
- The chain in Prop 2.2(c): $a\propto P_\lambda^{\otimes l}$, so $a_{0^l}=\kappa$ and $a_{1^l}=\kappa\lambda^l$ with $\kappa\in\mathbb Z[\omega]\setminus0$. Then $H(\lambda)^l=H([a_{0^l}:a_{1^l}])\le H([a])\le2^m$. Correct for the Weil height.
- But the proof file's line "for $\lambda\in\mathbb K$, $H(\lambda)=H([1:\lambda])=\prod_j\max(1,|\sigma_j\lambda|)^{1/4}$" is false unless $\lambda$ is integral. Example: $\lambda=1/2$, where the formula gives $1$ but $H([1:1/2])=2$ (the place above $2$ contributes $2$). Since the formula is always $\le H([1:\lambda])$, the Statement's inequality still follows. D1.

Part 2. Correct. If $r(\lambda)<\infty$, some $m_l<\infty$ with $l\ge1$. The coordinates of $a$ at $0^l$ and $10^{l-1}$ are $\kappa,\kappa\lambda$ with $\kappa\ne0$ in $\mathbb Z[\omega]$, so $\lambda\in\mathbb K$.

(4) Stabilizer nullity. Correct.

What the reference proves, as best I know. Beverland, Campbell, Howard, Kliuchnikov, "Lower bounds on the non-Clifford resources for quantum computations", arXiv:1904.01124, Quantum Sci. Technol. 5 (2020) 035009. It defines the stabilizer nullity $\nu(\psi)=n-\log_2|\mathrm{Stab}(\psi)|$ of a pure $n$-qubit state, and a dyadic monotone $\mu_2$. It proves that both are monotone under stabilizer operations, including Clifford unitaries, appending stabilizer states, and Pauli measurements with postselection on an outcome. It shows that $\nu$ is additive under tensor products and that $\nu(|T\rangle^{\otimes m})=m$. It uses these to give lower bounds on the number of $T$ gates or $T$ states needed for various unitaries and states, valid even with postselection. I cannot check theorem numbers from here, so the check below is self-contained and the citation is not load-bearing.

Direct proof of the monotonicity in the map form. Let $\psi\ne0$ and $S=\mathrm{Stab}(\psi)$.
- Clifford: conjugation is a bijection $\mathrm{Stab}(\psi)\to\mathrm{Stab}(C\psi)$.
- Appending $|0\rangle$: $\mathrm{Stab}(\psi\otimes|0\rangle)=\mathrm{Stab}(\psi)\otimes\{I,Z\}$. If $g\otimes Q$ fixes $\psi\otimes|0\rangle$, then $|0\rangle$ is an eigenvector of $Q$, so $Q\in\{I,Z\}$ up to phase, and the phase goes to $g$. So $n$ and $\log_2|\mathrm{Stab}|$ both rise by $1$, and $\nu$ is unchanged.
- Postselecting qubit $q$ on $\langle0|$, with $\psi'=\Pi\psi\ne0$, $\Pi=(I+Z_q)/2$: $S_c=\{g\in S:[g,Z_q]=0\}$ has index $\le2$ in $S$ and fixes $\psi'$, and so does $Z_q$. $-Z_q\notin S_c$, since otherwise $\psi'=-\psi'$. So $|\langle S_c,Z_q\rangle|\ge|S|$. Then $\psi'=\varphi\otimes|0\rangle$, and the previous item gives $\nu(\varphi)=\nu(\psi')\le\nu(\psi)$.
- Scaling: $P\psi=\psi$ is scale invariant.

Hence $\nu(\Phi(v))\le\nu(v)$ for every stabilizer map with $\Phi(v)\ne0$, and $\nu(T^{\otimes m}\otimes|0^b\rangle)=\nu(T^{\otimes m})$.

Convention. It does not matter whether "Pauli stabilizer group" means signed Hermitian Paulis or all of $\{\pm1,\pm i\}\cdot\{I,X,Y,Z\}^{\otimes n}$. An element $\pm iP$ with $P$ a Hermitian Pauli has eigenvalues $\pm i$, so it never satisfies $(\pm iP)\psi=\psi$, and $-I$ never does either. Stab is the same set under both conventions: an abelian group of signed Hermitian Paulis without $-I$, of order $2^k$ with $k\le n$.

Nullity of $P_\lambda^{\otimes l}$. Take any element $\epsilon\bigotimes_iP_i$ with $\epsilon\in\{\pm1,\pm i\}$ and $P_i\in\{I,X,Y,Z\}$ that fixes $P_\lambda^{\otimes l}$. Then $\bigotimes_i(P_iP_\lambda)=\epsilon^{-1}P_\lambda^{\otimes l}$. A tensor product of nonzero vectors is proportional to $P_\lambda^{\otimes l}$ only if every factor is proportional to $P_\lambda$, so each $P_i$ has $P_\lambda$ as an eigenvector. The eigenvectors of $X,Y,Z$ are the six single-qubit stabilizer states, $\lambda\in\{\pm1\},\{\pm i\},\{0,\infty\}$ respectively. For non-stabilizer $\lambda$ every $P_i=I$, and then $\epsilon=1$. So $\mathrm{Stab}=\{I\}$ and $\nu=l$. The same argument gives $\nu(T^{\otimes m})=m$. Hence $l\le m$ whenever $P_\lambda^{\otimes l}\propto\Phi(T^{\otimes m})$, i.e. $m_l\ge l$ and $r\ge1$.

(5) Part 4, twelve values. Correct.

The formula. The normalized $P_\lambda$ has Bloch vector $x+iy=2\lambda/(1+|\lambda|^2)$ and $z=(1-|\lambda|^2)/(1+|\lambda|^2)$, so $1+z=2/(1+|\lambda|^2)$ and $(x+iy)/(1+z)=\lambda$, the stereographic projection from $-\hat z$.

Spot checks:
- $(1,1,0)/\sqrt2$ gives $\lambda=(1+i)/\sqrt2=\omega$, which is $|T\rangle$.
- $(-1,1,0)/\sqrt2$ gives $\omega^3$, $(-1,-1,0)/\sqrt2$ gives $\omega^{-3}$, and $(1,-1,0)/\sqrt2$ gives $\omega^{-1}$.
- $(1,0,1)/\sqrt2$ gives $\frac{1/\sqrt2}{1+1/\sqrt2}=\sqrt2-1$, and $(1,0,-1)/\sqrt2$ gives $\sqrt2+1$. With $x\mapsto-x$ these become $-(\sqrt2\mp1)$.
- $(0,1,1)/\sqrt2$ gives $i(\sqrt2-1)$, and $(0,\pm1,\pm1)/\sqrt2$ gives $\pm i(\sqrt2\pm1)$.

That makes $4+4+4=12$ distinct values, matching the Statement.

Clifford images. The single-qubit Clifford group acts on the Bloch sphere as the rotation group of the octahedron (order 24). The twelve vectors $(\pm1,\pm1,0)/\sqrt2$ and permutations are the edge midpoints, on which this group acts transitively (the stabilizer of an edge has order 2). So these are exactly the Clifford images of $|T\rangle$. The proof file lists the vectors without saying why they form one orbit (D4).

The rate. $V^{\otimes l}$ is a stabilizer map with $a=b=0$, so $m_l\le l$. Every one of the twelve is non-stabilizer, so $m_l\ge l$ by (4). Hence $m_l=l$ for all $l$ and $r=1$. As a consistency check, $H(\sqrt2+1)=(1+\sqrt2)^{2/4}$ (the embeddings with $\sqrt2\mapsto-\sqrt2$ give $|1-\sqrt2|<1$), so $\log_2H=0.6358$, as the remark after Prop 2.2 says. The roots of unity have $H=1$.

(6) Part 3. Correct.
- $\lambda\in\{0,\pm1,\pm i\}$: $P_\lambda\propto|0\rangle,|+\rangle,|-\rangle,|{+i}\rangle,|{-i}\rangle$, so $P_\lambda^{\otimes l}=c\,V^{\otimes l}|0^l\rangle$ is the image of $T^{\otimes0}=1$ under the stabilizer map with $m=0$, $b=l$, $a=0$, $C=V^{\otimes l}$. So $m_l=0$ and $r=0$.
- These are exactly the finite stabilizer values. $P_\lambda$ is a stabilizer state iff its Bloch vector is $\pm\hat x,\pm\hat y,\pm\hat z$, i.e. $\lambda\in\{\pm1\},\{\pm i\},\{0,\infty\}$, and $\infty\notin\mathbb C$.
- Every other $\lambda\in\mathbb K$: $m_l\ge l$ by (4) and $m_l\ge l\log_2H(\lambda)$ by (3), for every $l$ (trivially when $m_l=\infty$). So $r=\inf_lm_l/l\ge\max(1,\log_2H(\lambda))$. This holds for the Weil height, and a fortiori for the archimedean formula written in the Statement.

### Defects

D1 (Statement, definition of $H$; proof file Section 2, first paragraph). The Statement defines $H(\lambda)=\prod_{j}\max(1,|\sigma_j\lambda|)^{1/4}$ and calls it the absolute multiplicative Weil height. The proof file asserts the same equality, $H([1:\lambda])=\prod_j\max(1,|\sigma_j\lambda|)^{1/4}$. That equality holds only for $\lambda\in\mathbb Z[\omega]$; for $\lambda=1/2$ the formula gives $1$ and the Weil height is $2$.
- Effect on this card: none on truth. The formula is $\le$ the Weil height, and the proof bounds the Weil height. Under the literal formula, Part 3 is the weaker statement.
- Effect downstream: the literal formula fails Northcott, since every $\lambda$ with all $|\sigma_j\lambda|\le1$ (for example $2^{-k}$) has value $1$. So the Description's Northcott remark and the finite enumeration in S42049 (Theorem 3.3(b),(c), `height_count.py`) need the true Weil height, which includes the finite places.
- Fix: since the Statement is immutable, supersede S42048 with a card that defines $H(\lambda)=\prod_v\max(1,|\lambda|_v)^{d_v/4}$ over all places, equivalently $H(\lambda)^4=N(\mathfrak d_\lambda)\prod_j\max(1,|\sigma_j\lambda|)$ with $\mathfrak d_\lambda$ the denominator ideal of $\lambda$. Same four parts, same proof pointer. In the proof file, replace the false equality with this formula.
- Ask S42049's referee to confirm which height `height_count.py` computes. If it uses the archimedean product over a box of integral $\lambda$ only, the enumeration misses non-integral $\lambda$.

D2 (proof file, "Stabilizer maps" paragraph). "projections commute past later Cliffords on other qubits" is imprecise. Replace it with the factorisation in check (2): postselect and re-prepare a fresh $|0\rangle$, move preparations to the input and postselections to the output. This affects the motivation only, since S42047 takes the map form as the definition.

D3 (Prop 2.2(c), nullity). The citation carries the step. Suggest adding the five-line direct argument of check (4) (Clifford, appending $|0\rangle$, postselecting $\langle0|$ with the $-Z_q\notin S_c$ observation). Also say explicitly that phased elements $\pm iP$ never fix a vector, so the convention for Stab is immaterial. The proof's phrase "$\pm\bigotimes_iP_i$" should allow the phases $\{\pm1,\pm i\}$; the argument is unchanged. Optional.

D4 (Prop 2.2(d)). Add one sentence: the twelve Bloch vectors are the edge midpoints of the octahedron, a single orbit of the single-qubit Clifford group, so each $P_\lambda\propto V|T\rangle$ with $V$ Clifford. Optional.

No other defects found. Parts 1, 2 and 4 are correct as stated. Part 3 is correct as stated, and also with $H$ read as the true Weil height.

### S42052

Card: `ledger/cards/S42052-T-rate-of-power-states-at-least-max-one-and-log-weil-height-corrected.md` (Statement only), which supersedes S42048. Proof: the updated Section 2 of `README.md#01-vandermonde-heights` (Props 2.1, 2.2), and the updated "Stabilizer maps" paragraph.

Verdict (S42052): Correct

Checks.

- The new height. $\mathbb Z[\omega]$ is the ring of integers of $\mathbb Q(\zeta_8)$, and it is a PID (class number 1), so every $\lambda\in\mathbb K^\times$ is $\alpha/\beta$ with $\alpha,\beta$ coprime, i.e. $(\alpha,\beta)=(1)$.
  - Finite places: coprimality gives $\min(v_{\mathfrak p}(\alpha),v_{\mathfrak p}(\beta))=0$ at each prime, so $\max(|\alpha|_{\mathfrak p},|\beta|_{\mathfrak p})=1$.
  - Archimedean places: the two complex places with $d_v=2$ give $\prod_j\max(|\sigma_j\alpha|,|\sigma_j\beta|)^{1/4}$.
  - Hence $H([\beta:\alpha])=H([1:\lambda])$, the absolute Weil height over all places, equals the Statement's formula.
  - Independence of the choice: another coprime pair is $(u\alpha,u\beta)$ with $u$ a unit, and $\prod_j|\sigma_ju|=|N_{\mathbb K/\mathbb Q}(u)|=1$.
  - Test: $\lambda=1/2$ gives $(\alpha,\beta)=(1,2)$ and $H^4=2^4$, so $H=2$, as stated in the Description.
  - $H(0)=1$ agrees with the formula at $(\alpha,\beta)=(0,1)$.
- Parts 1, 2 and 4 are word for word those of S42048, and my checks (1), (2), (5) above apply unchanged.
- Part 3 with the Weil height is exactly what check (3) verified: $H(\lambda)^l=H([a_{0^l}:a_{1^l}])\le H([a])\le\prod_j\max_y|\sigma_ja_y|^{1/4}\le2^m$, where the finite places contribute $\le1$ because $a$ is integral. Nullity gives $m_l\ge l$ for non-stabilizer $\lambda$ (check (4)).
- The updated proof file:
  - Section 2's first paragraph now defines $H$ over all places, gives the coprime-pair formula, and flags that the archimedean product alone is not the Weil height (D1 resolved).
  - The "Stabilizer maps" paragraph now has the postselect-and-re-prepare factorisation (D2 resolved).
  - Prop 2.2(c) has the phase remark ($\pm iP$ fixes no nonzero vector) and cites S42089 part 1 (D3 resolved). S42089 is refereed, and its part 1 ("every output on $n$ copies has $\nu\le n$", Pauli group with phases $\{\pm1,\pm i\}$, outputs of Clifford gates, stabilizer ancillas and Pauli postselections) covers the stabilizer maps of S42047.
  - Prop 2.2(d) has the octahedral-orbit sentence (D4 resolved).
- The new monotonicity remark in "Power states and rates" ($m_l\le m_{l+1}$, by postselecting the last qubit on $\langle0|$, whose amplitude in $P_\lambda$ is $1$) is correct. It is not needed for S42052.

Defects. None that affect the Statement. A cosmetic one: Prop 2.1 calls $Q_x$ a "signed permutation matrix", although $Y$ factors give entries $\pm i$. The text already says "entries in $\{0,\pm1,\pm i\}$", so "monomial matrix" would be the exact term. Optional.

# 05-referee-s42049

## Referee report: S42049

Verdict: Correct with minor fixes

### Scope

Refereed: the `## Statement` of S42049. Read: the Statements of S42047, S42048, S42163; Sections 2 and 3 of `README.md#01-vandermonde-heights`; `height_count.py`; the census output quoted in `README.md`. I did not run code. Taken as given: S42163 and the rate bounds of S42048. I did use the proof of S42048 (Prop. 2.2) to fix which height is meant (Defect 2).

Summary. Lemmas 3.1 and 3.2 and item 1 are correct as written. Items 2 and 3 are true, but the proof of item 2 has a small numerical gap: $A/0.014=1.6415243>1.6415$, so "$A/c\le1.6415$" is false for $c\in[0.014,\,0.0140002)$. I close the gap below using a rigorous hand count. The census uses the true Weil height (finite places included). That is what Prop. 2.2's proof gives, but S42048's Statement writes a formula with only the archimedean places, which is a different and weaker quantity. I verified by hand the census numbers that item 2 needs: 9 values of height 1, 57 with $\log_2H\le1/2$, and 329 with $H\le2$.

### Check 1: Lemma 3.1

- The $0$-part: $\varphi_{0,k}(w)=[w=k]$ with $k<d_0\le u$, so it is supported on $w\le u-1$. It vanishes at $u$ and on $W=\{a..b\}$ because $a>u$. The $\infty$-part: $\varphi_{\infty,k}(w)=[w=K-k]$ with $k<d_\infty\le K-b$, so it is supported on $w\ge K-d_\infty+1\ge b+1$. It vanishes on $W$ and at $u<a$. Hence $E=f$ on $W\cup\{u\}$. Correct.
- $E$ extends to all of $\mathbb Z$. The polynomial $\binom wk$ agrees with the combinatorial binomial for $w\ge0$, including the value $0$ for $w<k$. And $\lambda^{w-k}$ is defined for $w<k$ because $\lambda\ne0$. Each $\binom wk\lambda^{w-k}$ is killed by $(S-\lambda)^{k+1}$, where $S$ is the shift. So $E$ satisfies the recurrence with characteristic polynomial $\prod(x-\lambda)^{d_\lambda}$, of order $D'$. Its constant term is nonzero, so the recurrence can be run backwards. A solution that vanishes on $D'$ consecutive integers is therefore identically $0$.
- Off-by-one: if $D'\le|W|=b-a+1$, then $E$ vanishes on $D'$ consecutive points of $W$, so $E\equiv0$ and $f(u)=E(u)=0$, a contradiction. So $D'\ge b-a+2$. The case $D'=0$ is included because $W\ne\emptyset$. The bound is sharp: with $\Lambda=\{1\}$ and $d_1=|W|+1$, a polynomial of degree $|W|$ vanishing on $W$ is nonzero at $u$. Correct.

### Check 2: Lemma 3.2

- $t=\lfloor\alpha\lfloor\theta K\rfloor\rfloor\ge\alpha(\theta K-1)-1>\alpha\theta K-2$ and $t\le\alpha\theta K$, so $t/K\in(\alpha\theta-2/K,\alpha\theta]$. $h'(p)=\log_2\frac{1-p}p$ is decreasing, and $h'(\alpha\theta)=\log_2(0.80264/0.19736)=\log_2 4.067=2.024$. So $h'\le2.1$ on that interval for large $K$, and $h(t/K)K\ge\beta K-4.2$. Since $2^{4.2}=18.4\le32$ and $\binom Kt\ge2^{h(t/K)K}/(K+1)$, the bound $\binom Kt\ge2^{\beta K}/(32(K+1))$ holds. The constant $32$ is fine; it would cover $h'\le2.5$.
- For $i<j\le K/10$, each factor satisfies $\frac{K-t-i}{t+i+1}\ge\frac{(1-0.1974-0.1)K}{(0.1974+0.1)K+1}\to2.36>2$. So $\binom K{t+j}\ge2^j\binom Kt$ for $0\le j\le K/10$.
- At $j=s_K$: $2^{s_K}\ge2\cdot32(K+1)$, so $\binom K{t+s_K}\ge2\cdot2^{\beta K}>2^{\beta K}$. For $t+K/10\le w\le K/2$, unimodality gives $\binom Kw\ge\binom K{t+\lfloor K/10\rfloor}$. Symmetric bounds hold near $K-t$. A nonzero layer anywhere in $[t+s_K,K-t-s_K]$ would give more than $2^{\beta K}$ nonzero amplitudes. This uses $s_K\le K/10$ and $t+K/10<K/2$, both true for large $K$. Correct.

### Check 3: item 1

- $r(0)=0$ ($P_0=|0\rangle$), and $r(\infty)=0$ by the card's convention. So $h(\delta_0),h(\delta_\infty)\le A$, and together with $\delta\le1/2$ this gives $\delta_0,\delta_\infty\le h^{-1}(A)=0.0022441<\alpha\theta=0.19736$. Hence along the sequence, for large $K$: $d_0(K)\le(\delta_0+\varepsilon)K\le t=u$ and $d_\infty(K)\le t+s_K=K-b$. These are the hypotheses of Lemma 3.1. Correct.
- $f_K(t)\ne0$ because $\psi_K$ is nonzero on the ball. Lemma 3.2 gives vanishing on $[a,b]=[t+s_K,K-t-s_K]$, and $u=t<a\le b$ for large $K$. Lemma 3.1 then gives $\sum_{\lambda\notin\{0,\infty\}}d_\lambda(K)\ge K-2t-2s_K+2$.
- Limsup step. For each $K$ in the sequence, $\sum_\lambda d_\lambda(K)/K\ge1-2t/K-2s_K/K$, and the right side tends to $1-2\alpha\theta$. So the limsup of the left side is at least $1-2\alpha\theta$. The sum is finite, so the limsup of the sum is at most the sum of the limsups, which gives $\sum\delta_\lambda\ge1-2\alpha\theta=0.60528021$. Correct.
- Second form: $h$ is increasing on $[0,1/2]$ and $\delta_\lambda\le1/2$, so $\delta_\lambda\le h^{-1}((A-cr(\lambda))_+)$. Every $\lambda\in\Lambda$ has $cr(\lambda)\le A$, so in particular $r(\lambda)<\infty$. Correct. Item 1 does not use $c\ge0.014$.

### Check 4: items 2 and 3

Hand values. $h(0.000761)=0.0078838+0.0010975=0.0089813$, against $A-0.014=0.00898134$, with $h'=10.36$ there. So $h^{-1}(A-0.014)=0.000761005$. Likewise $h(0.0022441)=0.0229812$, so $h^{-1}(A)=0.00224412$. Both quoted values are confirmed. Also $1-2\alpha\theta=1-0.9202\cdot0.42895=0.60528021$.

Arithmetic. $0.60528-0.01122-0.24657=0.34749$ is correct. With unrounded values: $5h^{-1}(A)=0.0112206$, $324\cdot0.000761005=0.2465656$, and the remainder is $0.347494$. Since $456\cdot0.000761005=0.347018<0.347494<457\cdot0.000761005=0.347779$, at least $457$ values are needed: $0.347494/0.000761005=456.6$. The rounding of $0.000761$ downward is harmless.

Logic of item 2. Every $\lambda\in\Lambda\setminus\{0,\infty\}$ has finite rate, so it lies in $\mathbb K$. Non-stabilizer values with $r\le1$ have $r=1$ and $\log_2H\le1$; there are $324$ of them (verified by hand below), and each has $\delta\le h^{-1}(A-c)\le0.000761005$. Every other $\lambda$ has $r>1$, so $\delta_\lambda<h^{-1}(A-c)$, and $\delta_\lambda>0$ forces $r<A/c$. All of this is correct, with two caveats:
- (a) The step "$A/c\le1.6415$" is false at $c=0.014$, where $A/c=1.6415243$. Defect 1 repairs it, and item 2 holds as stated.
- (b) The stabilizer budget counts $5$ values, which includes $\infty$, although the sum in (a) excludes $\infty$. This is conservative, and only $4h^{-1}(A)=0.0089765$ is needed.

Repair of (a). Split off the $\lambda$ with $1.6415\le r<A/c$. For these, $A-cr\le A-0.014\cdot1.6415=3.4\times10^{-7}$. Since $h(1.25\times10^{-8})=1.25\times10^{-8}(26.25+1.44)=3.46\times10^{-7}$, each such $\lambda$ has $\delta_\lambda\le1.25\times10^{-8}$.

How many such $\lambda$ can there be? They satisfy $\log_2H\le r<1.64153$. A rigorous hand bound on $\#\{\lambda\in\mathbb K^\times:H(\lambda)\le Y\}$ for $Y^4=2^{6.5664}=94.8$ goes as follows. Write $\lambda=\alpha/\beta$ coprime, with ideals $I=(\alpha)$ and $J=(\beta)$. Then $N(I),N(J)\le H^4\le94.8$.

The ideals of norm at most $94$ in $\mathbb Z[\zeta_8]$ come from:
- $P^k$ with $N(P)=2$, for $k\le6$;
- two primes of norm $9$, four each of norm $17,41,73,89$, two each of norm $25,49$;
- their products within the bound.

I count $7+8+12+4+8+2+4+3+4=52$ of them. For a fixed pair $(I,J)$ the admissible $\lambda$ are $\zeta\rho^n\gamma$ with $\zeta\in\mu_8$. Here $n$ ranges over an interval of length $\ln(Y^4/\sqrt{N(I)N(J)})/\ln\rho\le5.17$ (see the formula under "Hand spot-checks"), so there are at most $6$ values of $n$. Hence there are at most $52^2\cdot8\cdot6=129{,}792$ such $\lambda$, contributing at most $0.00162$ in total.

The values with $1<r<1.6415$ must then carry at least $0.605280-0.008977-0.246566-0.001622=0.348115>457\cdot0.000761005$. So item 2 holds with "$1<r<1.6415$" exactly as stated; the count even gives at least $458$. Heuristically the true number of $\lambda$ is about $18{,}000$, from the census growth $H^{8}$.

Item 3. $r\ge\rho$ (rate bound), $h^{-1}$ is increasing, and every $\lambda\in\Lambda\setminus\{0,\infty\}$ lies in $\mathbb K^\times$. So $\sum\delta_\lambda\le B(c)$, where $B$ also counts $\infty$, which is conservative. $B$ is nonincreasing in $c$, so $B(c)<0.60528$ for every $c$ above the bisection's upper endpoint ($\approx0.017359$) contradicts item 1. Since $0.01736>0.0173595$, $c<0.01736$ follows. Near $c^*$, $A/c=1.324<\tau=1.6415$, so the enumeration is complete for every term that matters. The ceiling value itself I accept from the script; a rough hand estimate of $B(0.01736)$ (about $0.0112+0.145+$ roughly $0.3$ to $0.35$) is consistent with it.

### Check 5: census script (read, not run)

- Height formula. For coprime $\alpha,\beta\in\mathbb Z[\omega]$, a PID, the finite places contribute $1$. Since $\sigma_7=\bar\sigma_1$ and $\sigma_5=\bar\sigma_3$, $H^4=\prod_j\max(|\sigma_j\alpha|,|\sigma_j\beta|)=(M_1M_2)^2$. So `log2H = log2(P)/2` with `P` $=M_1M_2$ is right. This is the true Weil height $H([1:\lambda])$, finite places included; see Defect 2.
- Non-coprime pairs. For $(\gamma\alpha_0,\gamma\beta_0)$ the product is multiplied by $|\sigma_1\gamma||\sigma_3\gamma|=\sqrt{|N\gamma|}\ge1$. Taking the minimum of `P` over all pairs with the same key therefore gives the coprime value, provided some unit multiple of the coprime pair lies in the box (next item). Unit multiples leave `P` unchanged.
- Unit balancing. $\sigma_3(1+\sqrt2)=1-\sqrt2$, so multiplying by $(1+\sqrt2)^n$ sends $(M_1,M_2)$ to $(\rho^nM_1,\rho^{-n}M_2)$. Choose $n$ with $M_1'/M_2'\in[\rho^{-1},\rho]$. Then $M_i'^2\le\rho M_1'M_2'\le\rho X^2$, so $M_i'\le X\sqrt\rho=$ `Mmax`. Correct.
- Coordinate bound. For $\gamma=\sum_{k<4}c_k\omega^k$, $\mathrm{Tr}(\omega^m)=0$ for $0<|m|\le3$, so $c_k=\frac14\mathrm{Tr}(\gamma\omega^{-k})$. Hence $|c_k|\le\frac14(2|\sigma_1\gamma|+2|\sigma_3\gamma|)\le$ `Mmax`, and the box $[-B,B]^4$ with $B=\lfloor$`Mmax`$\rfloor$ contains both balanced $\alpha$ and $\beta$. The `ok` filter checks $|\sigma_1|,|\sigma_3|\le$ `Mmax` and nonzero. At $\tau=1.6415$: `Mmax` $=3.1199\cdot1.5538=4.848$, $B=4$. The box is complete.
- Conversely, a pair with $P\le X^2$ can only come from $\lambda$ with $H\le X$, up to the $10^{-9}$ tolerance. The key set is exactly $\{\lambda\in\mathbb K^\times:H\le X\}$, plus possibly boundary values, which is conservative.
- Rounding of keys. Distinct $\lambda,\lambda'$ in the census satisfy $|\lambda-\lambda'|=|\alpha\beta'-\alpha'\beta|/|\beta\beta'|$. The numerator is a nonzero integer of norm $\ge1$ with $|\sigma_3|\le2M^2$, so $|\sigma_1|\ge1/(2M^2)$. This gives $|\lambda-\lambda'|\ge1/(2M^4)\approx9\times10^{-4}\gg10^{-8}$, so no two values merge. A value split across a rounding boundary by float error would only overcount, which is conservative for both the $324$ and $B(c)$. The `+0.0` removes $-0.0$, and the stabilizer keys $(\pm1,0),(0,\pm1)$ are found exactly after rounding.
- `0` is excluded (both coordinates nonzero) and `infinity` is appended with $\log_2H=0$ and rate $0$. Consistent.
- `budget` uses `np.interp` of $h^{-1}$ on a grid. $h^{-1}$ is convex, so the chords overestimate it. That is conservative for every upper bound used (the $0.24657$, the $0.01122$, and $B(c)$ in the bisection). The grid spacing $2.5\times10^{-8}$ makes the error negligible.
- Bisection. Initially `hi` $=A$: the budget there is $5h^{-1}(A)=0.0112<v$. `lo` $=10^{-4}$: the budget is huge. The invariants budget(`lo`) $\ge v>$ budget(`hi`) are maintained. For `mid` with $A/$`mid` $>\tau$ the budget is a truncated underestimate, but in that range it stays far above $v$ (for example at the first `mid` $=0.0115$ the $\lambda$ with $\log_2H\le1.25$ alone give well over $0.6$), so `hi` is never set wrongly. After $40$ steps the width is $2\times10^{-14}$. The printed guard "valid if $A/c^*\le\tau$" ($1.3239\le1.6415$) holds.

### Hand spot-checks

Formula used. Write $\lambda=\alpha/\beta$ coprime, with $I=(\alpha)$ and $J=(\beta)$. Then $H^4=N(J)\,\max(1,|\sigma_1\lambda|)^2\max(1,|\sigma_3\lambda|)^2$. Every $\lambda$ with ideal factorisation $IJ^{-1}$ is $\zeta\rho^n\gamma$ for a fixed generator $\gamma$. With $q=\sqrt{N(I)/N(J)}\ge1$, $L=X^2/\sqrt{N(J)}$ and $a=|\sigma_1\lambda|=\rho^n|\sigma_1\gamma|$, the condition $H\le X$ reads $a\in[q/L,L]$. Norms available: $2$ for $P=(1-\omega)$; two primes $Q,Q'=(1\pm\sqrt{-2})$ of norm $9$, with $|\sigma_1|=|\sigma_3|=\sqrt3$ since $\sigma_3$ fixes $\sqrt{-2}$; the next norm is $17$. The pairs $(|\sigma_1|,|\sigma_3|)$ are $(0.7654,1.8478)$ for $1-\omega$ and $(\rho,\rho^{-1})$ for $\rho=1+\sqrt2$.

Height $1$: $9$ (verified). By Kronecker the nonzero $\lambda$ of height $1$ are the $8$ roots of unity in $\mathbb K$; adding $\infty$ gives $9$.

$0<\log_2H\le1/2$: $48$ (verified), so $N=57$. Here $N(I),N(J)\le4$, so $\lambda=u(1-\omega)^{\pm e}$ with $e\le2$ and $u$ a unit.
- $e=0$: units $\zeta\rho^n$ have $H^4=\rho^{2|n|}$, and $\rho^2=5.83>4$, so only roots of unity.
- $e=1$: $u\in\mu_8\{1,\rho\}$ gives $H^4=2+\sqrt2$, that is $\log_2H=0.4429$. This is $16$ values, and $32$ with inverses.
- $e=2$: only $u\in\mu_8\rho$, giving $\zeta\sqrt2$ with $H^4=4$. This is $16$ values with inverses.

So $48=32+16$. Note: only $16$ of the $48$ have height exactly $\sqrt2$. The other $32$ have $H=(2+\sqrt2)^{1/4}$. The brief's description "48 values of height $\sqrt2$" is inaccurate; the census is right. As a check, `S_rate` at $\log_2H\le1/2$ is $5\cdot0.0022441+52\cdot0.000761005=0.05079$, matching the output. `S_height` $=0.0202+32h^{-1}(0.01678)+16h^{-1}(0.01598)\approx0.0202+0.0498+0.0236=0.0936$, matching $0.09364$ and confirming the $32/16$ split.

$H\le2$: $329$ (verified), the number item 2 needs. Ordered coprime pairs $(I,J)$ with $N(I)\ge N(J)$ and $X=2$, with the number of admissible $n$ times $8$:
- $J=(1)$:
  - $I=(1)$: $n\in\{-1,0,1\}$, giving $24$ ($8$ of height $1$ and $16$ of the form $\zeta\rho^{\pm1}$);
  - $P$: $2$ values, $16$;
  - $P^2$: $3$ values, $24$;
  - $P^3$: $2$ values, $16$;
  - $P^4=(2)$: $1$ value, $8$;
  - $Q$, $Q'$: $1$ value each, $8+8$.
- $J=P$, $I\in\{Q,Q'\}$: $2$ values each, $32$.
- $J=P^2$: $1$ value each, $16$.
- $J=P^3$: none. $|\sigma_1\gamma|=3.863$, but $3.863\rho^n\notin[0.75,1.414]$ for every $n$.
- $J\in\{Q,Q'\}$, $I=P^4$: $\gamma=2/(1\pm\sqrt{-2})$ has $|\sigma_1|=1.155\in[1,4/3]$, giving $16$.
- $(I,J)=(Q',Q)$ and $(Q,Q')$: $a=1\in[3/4,4/3]$, giving $16$.

The pairs with $N(I)>N(J)$ give $80+32+16+0+16=144$, doubled by inversion to $288$. The pairs with $N(I)=N(J)$ give $24+16=40$. Total: $328$ nonzero values, plus $\infty$, is $329$. Removing $\pm1,\pm i,\infty$ leaves $324$. Consistent with this, `S_rate` at $\log_2H\le1$ is $0.01122+324\cdot0.000761005=0.25779$, matching.

Accepted from the script, not verified by hand: $1913$ at $\log_2H\le1.25$, $16377$ at $\le1.625$, and the ceiling $c^*=0.017359$, which depends on all values with $\log_2H<1.324$.

### Defects and suggested fixes

1. Proof of (b), the inequality $A/c\le1.6415$ (`README.md#01-vandermonde-heights`, Theorem 3.3(b) and proof). This inequality is false for $c\in[0.014,A/1.6415)=[0.014,0.01400021)$, because $A/0.014=1.6415243$. The statement survives, but the proof needs a tail step. Fix: add the repair from Check 4. Use $4h^{-1}(A)$ for the stabilizer values: $\infty$ is not in the sum of (a). Bound the $\lambda$ with $1.6415\le r<A/c$ by $129{,}792\times1.25\times10^{-8}\le0.00163$, using the ideal count of norm $\le94$. The remaining $0.348115$ still forces at least $457$ (in fact $458$) values. Alternatively, rerun `height_count.py` with $\tau=1.6416$ and print the count at $1.64153$. The card's Statement need not change.

2. Height used versus the height stated in S42048 (a defect of S42048 that S42049 relies on). S42048's Statement defines $H(\lambda)=\prod_j\max(1,|\sigma_j\lambda|)^{1/4}$ and calls it the Weil height. It is not: it omits the finite places. For example, it gives $H(1/2)=1$ and $H(1/n)=1$ for all $n$, so Northcott fails for it. The census, and the counts $329$ and $324$ used in item 2, use the true Weil height, namely $\prod_j\max(|\sigma_j\alpha|,|\sigma_j\beta|)^{1/4}$ for coprime $\lambda=\alpha/\beta$. That is also what the proof of Prop. 2.2(c) establishes: it works with the projective height $H([1:\lambda^l])\le H([v])$. With S42048 read literally, its rate bound is weaker and items 2 and 3 of S42049 do not follow from it. Fix:
   - supersede S42048 with the correct formula (finite places included, or the coprime-pair formula), and change S42049's `uses` to the new card;
   - correct the line "$H(\lambda)=H([1:\lambda])=\prod_j\max(1,|\sigma_j\lambda|)^{1/4}$" in Section 2 of `README.md#01-vandermonde-heights`.

   No mathematics in S42049 changes.

3. Minor (proof of (c)). "The script finds $B(c)<0.60528$ for $c\ge0.017359$" should read "for every $c$ above the bisection endpoint $c^*\approx0.017359$". Only $c\ge0.01736$ is used, so nothing changes.

4. Minor (script docstring). The coordinate bound "every coordinate ... is at most that" deserves its one-line reason: $c_k=\frac14\mathrm{Tr}(\gamma\omega^{-k})$ and $\mathrm{Tr}(\omega^m)=0$ for $0<|m|\le3$. The docstring should also state that the computed $H$ is the full Weil height, because of coprimality (Defect 2).

5. Remark, not a defect. Item 1 holds for every $c\ge0$; the hypothesis $c\ge0.014$ is used only in items 2 and 3.
