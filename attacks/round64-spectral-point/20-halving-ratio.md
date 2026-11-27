# Line 20: the halving ratio (thinning) for stabilizer spans capturing $T^{\otimes n}$

2026-11-26. Round 64, wave 3, line 20. Card block S41700 to S41719. Nothing here is refereed. Pure reasoning, no computation.

## 0. Summary

**HR is not proved, and no collective family is constructed.** What the line found, in order of weight:

1. **HR at fixed $n$ is the goal in another form, not a reduction (Propositions 3.4, 3.5, 5.1).** Padding gives $f_n(R)\ge\frac12F^{n-m}$ whenever $R\ge R_1(m)$, so the top halving ratio is at most $2\xi^{D(n)}$, $D(n)$ the number of qubits over which $R_1$ doubles. The padded model profile $\Phi_n(R)=F^{(n-\mu(R))_+}$ with $\mu(R)\approx R^{1/\beta}$ satisfies every known property of the capture profile ((P1)–(P4), symmetrisation in the exact form of line 13, sparsification, boost) with polynomial rank $n^\beta$ and halving ratio $2^{0.067n}$. So HR does not follow from the known operations, the "collective family" of Corollary 3.3 is simply any polynomial constant-capture approximant, and (given the open Question Boost) the top halving ratio is $\exp(\Theta(D(n)))$. The little-$o$ form of HR is equivalent in strength to superpolynomial rank, far beyond $n^{2+\epsilon}$.
2. **A measurement lemma (Lemma 3.1) and what it proves.** Capture is at most the average capture over the branches of any measurement, and some branch has capture at least $p/B^2$, with $B$ the Bhattacharyya overlap of the outcome statistics of $t$ and of the projection. Consequences: capture $\le R\cdot0.936^n$ for spans of **product stabilizer states** (all six one-qubit states, arbitrary coefficients; Theorem 4.1), capture $\le R\prod_l(1-0.146\cdot3^{-B_l})$ for block-product families (Theorem 4.2), and a one-qubit boost $f_{n-1}(R)\ge(1+\frac16\max_j\omega_j^2)f_n(R)$ which is a constant unless the optimal projection is $T^{\otimes n}$ with $o(n)$ $Z$-errors on average (Corollary 3.2).
3. **Abstract collective capture (Section 1).** The capture of a sub-family is $\|P_{W_I}v\|^2$; a half with capture $p^2/(p+2\|c\|_2^2)$ always exists, so collectivity is exactly large coefficients, and for $T^{\otimes n}$ random halves work only in the sparsification regime $R\gtrsim p\,\xi^n$. Alignment alone does not give subadditivity (three vectors, Remark 1.3).
4. **Symmetry and exchange (Section 2).** For a family closed under a group $H$ of the $C^h$, thinning by $|H|$ loses exactly the non-invariant mass of the optimal vector, and choosing a transversal is a vector-balancing problem with exponentially long vectors: the sparsification barrier again. Optimality gives only lower bounds on losses ($\ell_i\ge(1-p)^2F^n$).
5. **Thinning may lose $O(n/\log n)$ qubits per halving (Proposition 3.3)**, but single-qubit measurements kill no generic stabilizer state, and at the top the statement is the growth statement itself.

Main obstruction: every tool available acts on the profile in a way the padded model respects. A proof has to show directly that a constant-capture family of size $R$ for $T^{\otimes n}$ yields constant capture with $R/2$ states on $n-o(n/\log n)$ qubits, and for generic (entangled, full-support) members no instrument kills or merges anything.

Inputs quoted and not re-proved: (P1) [[S2305]], the stabilizer fidelity $F^n$, Theorem 6.1 and N1 of line 13, Theorem 3.2 and Corollary 3.3 of note `04`, line 10's gadget. Novelty checked only against the notes of this round.

## 1. Collective capture in a Hilbert space

Unit vectors $s_1,\dots,s_R$, linearly independent, Gram matrix $G$, span $W$; unit target $t$; $a_i=\langle s_i,t\rangle$, $c=G^{-1}a$, $v=P_Wt=\sum_ic_is_i$, $p=\mathrm{cap}_W(t)=\|v\|^2=a^*G^{-1}a=c^*Gc$. For $I\subseteq[R]$, $J=I^c$: $W_I=\mathrm{span}\{s_i:i\in I\}$, $v_I=\sum_{i\in I}c_is_i$.

**Proposition 1.1 (loss formula; PROVED).** $\mathrm{cap}_{W_I}(t)=\|P_{W_I}v\|^2=p-\mathrm{dist}(v_J,W_I)^2=p-c_J^*S_Jc_J$, where $S_J=\big((G^{-1})_{JJ}\big)^{-1}$ is the Schur complement of $G_{II}$. For $J=\{i\}$ the loss is $\ell_i=|c_i|^2/(G^{-1})_{ii}=|c_i|^2\,\mathrm{dist}(s_i,W_{[R]\setminus i})^2$.

*Proof.* $P_{W_I}t=P_{W_I}P_Wt=P_{W_I}v$ because $W_I\subseteq W$. Since $v_I\in W_I$, $(1-P_{W_I})v=(1-P_{W_I})v_J=\sum_{j\in J}c_js_j^\perp$ with $s_j^\perp=(1-P_{W_I})s_j$. The Gram matrix of the $s_j^\perp$ is $G_{JJ}-G_{JI}G_{II}^{-1}G_{IJ}=S_J$ (block inversion). $\square$

So a half $I$ is bad exactly when the unit vector $\hat v=v/\sqrt p$ is almost orthogonal to $W_I$. The target enters only through $\hat v$: collective capture is a property of one direction of $W$ and the family.

**Proposition 1.2 (what a collective direction costs; PROVED).** Let $R$ be even.
(a) (conditioning) For every $I$: $\mathrm{cap}_{W_I}(t)\ge\dfrac{\lambda_{\min}(G)}{\lambda_{\max}(G_{II})}\cdot\dfrac{\|a_I\|^2}{\|a\|^2}\,p$. Hence some half has capture at least $\frac{\lambda_{\min}(G)}{2\lambda_{\max}(G)}p\ge\frac{\lambda_{\min}(G)}{2R}p$.
(b) (coefficients) Some sub-family of $R/2$ states has capture at least $\dfrac{p^2}{p+2\|c\|_2^2}$.
(c) (partial sums) If both halves $I,J$ of a split capture at most $p/K$, then $\|v_I\|,\|v_J\|\ge(\frac12\sqrt K-1)\sqrt p$.

*Proof.* (a) $\mathrm{cap}_{W_I}=a_I^*G_{II}^{-1}a_I\ge\|a_I\|^2/\lambda_{\max}(G_{II})$ and $p\le\|a\|^2/\lambda_{\min}(G)$; take the half with the larger $\|a_I\|$, and $\lambda_{\max}(G_{II})\le\lambda_{\max}(G)\le R$.
(b) Let $I$ be a uniformly random subset of size $R/2$. $\langle v_I,t\rangle=\sum_{i\in I}c_i\bar a_i$ has mean $\frac12\sum_ic_i\bar a_i=\frac p2$. With $\theta'=\Pr[i,j\in I]\le\frac14$ for $i\ne j$: $\mathbb E\|v_I\|^2=\theta'\|v\|^2+(\frac12-\theta')\|c\|_2^2\le\frac14p+\frac12\|c\|_2^2$. By Cauchy–Schwarz $\mathbb E|X|\le(\mathbb E[|X|^2/Y]\,\mathbb EY)^{1/2}$ with $X=\langle v_I,t\rangle$, $Y=\|v_I\|^2$, so $\mathbb E\,\mathrm{cap}_{W_I}\ge\mathbb E[|X|^2/Y]\ge\frac{p^2/4}{p/4+\|c\|_2^2/2}$.
(c) One of $|\langle v_I,t\rangle|,|\langle v_J,t\rangle|$ is at least $p/2$, say the first; $|\langle v_I,t\rangle|\le\|v_I\|\sqrt{p/K}$ gives $\|v_I\|\ge\frac12\sqrt{pK}$, and $\|v_J\|\ge\|v_I\|-\|v\|$. $\square$

Remarks.
- (b) is thinning for families that are well conditioned *in the direction $v$*: $\|c\|_2^2\le Ap$ gives a half with capture $p/(1+2A)$. For $T^{\otimes n}$ this is the sparsification regime only: N1 of line 13 gives $\|c\|_1\ge pF^{-n/2}$, so $\|c\|_2^2\ge p^2\xi^n/R$ and (b) is useful only for $R\gtrsim p\,\xi^n$. Below that every best approximant has $\|c\|_2^2\gg p$ and random halves fail; a good half, if it exists, is structured.
- (a) and line 10's gadgets: $\lambda_{\min}$ can be $3^{-\Omega(R)}$ for stabilizer families, so (a) bounds nothing in general. For two stabilizer states $|G_{12}|\le2^{-1/2}$, so $\mathrm{cap}\le\frac{|a_1|^2+|a_2|^2}{1-|G_{12}|}$ and $f_n(2)\le(4+2\sqrt2)F^n$: a pair is never collective by more than the factor $6.83$.
- Abstractly up to half of the directions of $W$ can be collective (pairs of nearly parallel vectors), so no counting of directions helps.

**Remark 1.3 (alignment alone does not give subadditivity; small case by hand).** Take three unit vectors with real Gram matrix $\mathrm{tridiag}(\gamma,1,\gamma)$ and a target with equal positive overlaps $a$. Solving $Gx=\mathbf 1$: $x_1=x_3=1-\gamma x_2$, $x_2=\frac{1-2\gamma}{1-2\gamma^2}$, so $\mathrm{cap}=a^2\big(2+\frac{(1-2\gamma)^2}{1-2\gamma^2}\big)$, which exceeds $3a^2$ for $\gamma>\frac23$ and is $10a^2$ at $\gamma=0.7$. All overlaps are positive ("aligned") and capture is superadditive. For stabilizer states this configuration is excluded by discreteness: $\gamma=2^{-1/2}$ forces $s_2=(s_1+s_3)/\sqrt2$, a dependent family. So an alignment proof of SA$_T$ (line 13) must use the values $2^{-j/2}$ of the Gram moduli, not positivity alone.

## 2. What is special for stabilizer families and $T^{\otimes n}$

From here $t=T^{\otimes n}$, the $s_i$ are stabilizer states, $C^h$ ($h\in\mathbb F_2^n$) are the Clifford symmetries (Hermitian involutions, $C^hT_S=(-1)^{\langle h,S\rangle}T_S$), and $2^{-n}\sum_hC^h=|t\rangle\langle t|$.

**Proposition 2.1 (exchange inequalities; PROVED).** Let $W$ be spanned by $R$ stabilizer states, $p=\mathrm{cap}_W(t)$.
(a) (adding) For every stabilizer state $\sigma$ there is $h$ with $\mathrm{cap}_{W+\mathbb CC^h\sigma}(t)\ge p+(1-p)^2|\langle\sigma,t\rangle|^2$. Hence $f_n(R+1)\ge f_n(R)+(1-f_n(R))^2F^n$.
(b) (swapping) If $W$ is optimal for its size ($p=f_n(R)$), every single-state loss satisfies $\ell_i\ge(1-p+\ell_i)^2F^n\ge(1-p)^2F^n$, and $\max_j|a_j|^2\le\min_i\ell_i/(1-p)^2$.

*Proof.* (a) Let $r=t-v\perp W$. Adding a state $\sigma'\notin W$ raises the capture by $|\langle\sigma',r\rangle|^2/\mathrm{dist}(\sigma',W)^2\ge|\langle\sigma',r\rangle|^2$. For $\sigma'=C^h\sigma$: $\langle C^h\sigma,r\rangle=\langle\sigma,t\rangle-\langle\sigma,C^hv\rangle$, and the average of $C^hv$ over $h$ is $\langle t,v\rangle t=pt$. So the average of $\langle C^h\sigma,r\rangle$ is $(1-p)\langle\sigma,t\rangle$ and some $h$ has modulus at least that. (If $C^h\sigma\in W$ then $\langle C^h\sigma,r\rangle=0$, so such $h$ do not attain the average unless it is $0$.) Take $\sigma=|+\rangle^{\otimes n}$ for the second statement.
(b) Remove $s_i$: capture $p-\ell_i$, residual $r_i=t-P_{W_{-i}}t$. By (a) applied to $W_{-i}$ some $C^h\sigma$ brings the capture to at least $p-\ell_i+(1-p+\ell_i)^2|\langle\sigma,t\rangle|^2$ with $R$ states, which is at most $p$. Take $\sigma=|+\rangle^{\otimes n}$, or $\sigma=s_j$. $\square$

(a) is sparsification in differential form (it integrates to $f_n(R)\ge\min(\frac12,RF^n/4)$) and (b) says that in an optimal family **every** member is worth at least $(1-p)^2F^n$. Both go the wrong way for thinning: optimality bounds overlaps from above by losses. I found no exchange argument that bounds a loss from above.

**Proposition 2.2 (families closed under symmetries; PROVED).** Let $H\le\mathbb F_2^n$, $|H|=2^d$, $P_H=2^{-d}\sum_{h\in H}C^h$, let $s_1,\dots,s_{R'}$ be stabilizer states, $W'=\mathrm{span}\{s_k\}$ and $W=\sum_{h\in H}C^hW'$ (the $H$-closed family, at most $2^dR'$ states). Then
$$\mathrm{cap}_W(t)=\max_{w\in W'}\frac{|\langle w,t\rangle|^2}{\|P_Hw\|^2},\qquad\mathrm{cap}_{W'}(t)=\max_{w\in W'}\frac{|\langle w,t\rangle|^2}{\|w\|^2}.$$
Moreover, if $P_Wt=\sum_k\gamma_k\sum_{h\in H}C^hs_k$ and $p=\mathrm{cap}_W(t)$, there is a transversal $W''=\mathrm{span}\{C^{h_k}s_k\}$ (one state per orbit) with
$$\mathrm{cap}_{W''}(t)\ \ge\ \frac{p}{1+2^{2d}\|\gamma\|_2^2/p}.$$

*Proof.* $W$ is $H$-invariant, so $P_W$ commutes with every $C^h$, $h\in H$, and $P_Wt$ lies in $W^H=P_HW=P_HW'$ (as $P_HC^h=P_H$). So $\mathrm{cap}_W(t)=\mathrm{cap}_{P_HW'}(t)$, and $\langle P_Hw,t\rangle=\langle w,t\rangle$. For the transversal draw $h_k\in H$ independently and uniformly and put $w=\sum_k\gamma_kC^{h_k}s_k$. Then $\langle w,t\rangle=\sum_k\gamma_k\langle s_k,t\rangle=2^{-d}p$ for every choice, $\mathbb Ew=2^{-d}P_Wt$, and by independence $\mathbb E\|w\|^2=2^{-2d}p+\sum_k|\gamma_k|^2(1-\|P_Hs_k\|^2)\le2^{-2d}p+\|\gamma\|_2^2$. $\square$

So thinning an $H$-closed family by the factor $2^d$ costs exactly the mass that the optimal $w\in W'$ has outside the $H$-invariant sector $\mathrm{span}\{T_S:S\in H^\perp\}$. The ideal value $\|P_Hw\|^2=2^{-d}\|w\|^2$ holds for a random $H$; a collective family is one in which $w$ is almost anti-invariant and its small invariant part is the one aligned with $t$. Choosing the transversal is a vector-balancing problem for the vectors $\gamma_k(1-P_H)s_k$, whose norms are exponentially large: by N1, $\|\gamma\|_2^2\ge p^2\xi^n2^{-2d}/R'$, so the random transversal gives a constant loss only for $R'\gtrsim p\,\xi^n$. **This is the sparsification barrier again: closure under symmetries does not make thinning easier**, because the invariant sector of $W$ is spanned by the non-stabilizer vectors $P_Hs_k$, and the question for them is the original question.

**Two optimal spans.** For an optimal $W$ and any $h$, $W+C^hW$ contains $v_\pm=\frac12(v\pm C^hv)$ with $v_-\perp t$, $\|v_+\|^2+\|v_-\|^2=p$, so $f_n(2R)\ge p^2/(p-\|v_-\|^2)$, that is $\sum_{S:\langle h,S\rangle=1}|e_S|^2\le p-p^2/f_n(2R)$ for every $h$ (PROVED; for a profile that is linear at $R$ the bound is $p/2$, the value for a spread error). This is N5 of line 13 for $d=1$ and constrains the magic profile of $v$, not the halves of the family. The intersection $W\cap C^hW$ is generically $0$ and I could extract nothing from it. **stalled.**

## 3. Thinning without sub-families

### 3.1 Measuring qubits

**Lemma 3.1 (capture under a measurement; PROVED).** Let $\{L_b\}$ be operators with $\sum_bL_b^\dagger L_b=1$, $W$ any subspace, $t$ a unit vector, $v=P_Wt$, $p=\|v\|^2>0$, $\pi_b=\|L_bt\|^2$, $y_b=\|L_bv\|^2/p$ (two probability distributions) and $\mathrm{cap}_b$ the capture of $L_bt/\|L_bt\|$ by $L_bW$. Then
$$p\ \le\ \sum_b\pi_b\,\mathrm{cap}_b\qquad\text{and}\qquad\max_b\mathrm{cap}_b\ \ge\ \frac p{B(\pi,y)^2},\quad B(\pi,y)=\sum_b\sqrt{\pi_by_b}\le1 .$$

*Proof.* $p=\langle t,v\rangle=\sum_b\langle L_bt,L_bv\rangle$ and $L_bv\in L_bW$, so $|\langle L_bt,L_bv\rangle|\le\sqrt{\pi_b\,\mathrm{cap}_b}\,\|L_bv\|$. Cauchy–Schwarz over $b$ with $\sum_b\|L_bv\|^2=p$ gives $p\le(\sum_b\pi_b\mathrm{cap}_b)^{1/2}p^{1/2}$. For the second: with $x_b=\langle L_bt,L_bv\rangle/p$ we have $\sum_bx_b=1$ and $\mathrm{cap}_b\ge p|x_b|^2/(\pi_by_b)$, so $1\le\sum_b|x_b|\le\max_b\frac{|x_b|}{\sqrt{\pi_by_b}}\cdot B$. $\square$

The first inequality is the upper-bound tool of Section 4. The second sharpens (P3): measuring is free, and it *boosts* capture unless the outcome statistics of the projection $\hat v=v/\sqrt p$ agree with those of $t$.

**Corollary 3.2 (one-qubit boost; PROVED).** Let $W$ be optimal for $(n,R)$, $p=f_n(R)$, $\hat v=\sum_S\hat e_ST_S$ and $\omega_j=\sum_{S\ni j}|\hat e_S|^2$ (the probability that qubit $j$ of $\hat v$ is not in the state $T$). Then
$$f_{n-1}(R)\ \ge\ \Big(1+\tfrac16\max_j\omega_j^2\Big)f_n(R),\qquad\sum_j\omega_j=\mathbb E_{S\sim|\hat e|^2}|S|\ \ge1-p .$$
There is no boost at qubit $j$ in any of the three Pauli bases if and only if $\hat v=T\otimes v'$ with $T$ on qubit $j$.

*Proof.* Measure qubit $j$ in the eigenbasis of $P\in\{X,Y,Z\}$; the branches are stabilizer spans with at most $R$ states and target $T^{\otimes(n-1)}$. Let $\vec r$ be the Bloch vector of the reduced state $\rho_j$ of $\hat v$ and $\vec\tau=(2^{-1/2},2^{-1/2},0)$ that of $T$. The outcome distributions have means $r_P$ and $\tau_P$, total variation $|r_P-\tau_P|/2$, and $1-B\ge\frac12\mathrm{TV}^2$ (Hellinger), so $B^2\le1-(r_P-\tau_P)^2/8$. Since $\langle T|\rho_j|T\rangle=1-\omega_j=\frac12(1+\vec r\cdot\vec\tau)$, $|\vec r-\vec\tau|\ge(\vec\tau-\vec r)\cdot\vec\tau=2\omega_j$ and some $P$ has $|r_P-\tau_P|\ge2\omega_j/\sqrt3$. So $\max_b\mathrm{cap}_b\ge p/(1-\omega_j^2/6)$. No boost in all three bases means $\vec r=\vec\tau$, a pure marginal, hence a product. $\sum_j\omega_j=\sum_S|S||\hat e_S|^2$ and $|\hat e_\emptyset|^2=p$. $\square$

Check ($n=1$, $W=\mathbb C|+\rangle$): $\hat v=|+\rangle$, $\omega_1=1-F$; in the $X$ basis $y=(1,0)$, $\pi=(F,1-F)$, $B^2=F$, and indeed $f_0(1)=1=F/F$.

**Dichotomy (PROVED).** For every $\eta>0$ and every optimal span at $(n,R)$: either $f_{n-1}(R)\ge(1+\eta^2/6)f_n(R)$, or the projection $\hat v$ has mean magic weight $\mathbb E|S|<\eta n$. Unconditionally $f_{n-1}(R)\ge\big(1+\frac{(1-p)^2}{6n^2}\big)f_n(R)$.

**Question Boost (OPEN).** Is there $c>0$ with $f_{n-1}(R)\ge(1+c)f_n(R)$ whenever $f_n(R)\le\frac12$? It implies $f_n(R)\le\frac12(1+c)^{-(n-m)}$ whenever $R<R_1(m)$, $m\le n$ (iterate from $n$ down to $m$). It holds for $R=1$ ($c=\xi-1$), and by the dichotomy it can fail only where optimal projections have mean magic weight $o(n)$: $\hat v$ is $t$ with few $Z$ errors. Boost would give the converse of Proposition 3.4 below, but **not** the goal (the model of Proposition 3.5 satisfies it).

**Why counting survivors fails in general.** After measuring a set $M$ of qubits in Pauli bases, $s_i$ dies in a branch only if its stabilizer group contains a Pauli of the measured type supported in $M$. For a state with full support on $M$ in that basis, the $2^{|M|}$ branches are $\epsilon_i(b)Z^{B_ib}\sigma_i$ for one state $\sigma_i$ on the other qubits ($B_i$ the cross block of its quadratic phase): Pauli twists of one family, none dead, none merged for generic $B_i$. A generic stabilizer state has no stabilizer supported on fewer than about $n/2$ qubits, so no instrument of this kind halves a generic family with fewer than about $n/2$ measured qubits, while the chain of Proposition 3.3 can afford only $O(n/\log n)$ per halving. This is line 11's finding, and the reason the positive results of Section 4 need product structure.

### 3.2 Thinning with loss of qubits

**Proposition 3.3 (a halving step may lose qubits; PROVED).** Let $n$ be large, $K\ge2$, $k\ge0$, $J=\lfloor(n/20-2)/\log_2K\rfloor$ and $Jk\le n/2$. If $f_{n'-k}(\lceil R/2\rceil)\ge f_{n'}(R)/K$ for all $n/2\le n'\le n$ and all $R\le R_1(n)$, then $R_1(n)\ge2^JR_0(n/2)$. With $K=2^{n/(40\epsilon\log_2n)}$ and $k\le n/(4\epsilon\log_2n)$ this is $R_1(n)\ge n^{2+\epsilon}$ for large $n$.

*Proof.* Put $R^{(0)}=R_1(n)$, $n^{(j)}=n-jk$, $R^{(j+1)}=\lceil R^{(j)}/2\rceil$. By the hypothesis and monotonicity in $R$, $f_{n^{(j)}}(R^{(j)})\ge\frac12K^{-j}$ for $j\le J$, and $\frac12K^{-J}>2^{-n/20}\ge2^{-n^{(J)}/10}$. By (P1) $R^{(J)}>R_0(n^{(J)})\ge R_0(n/2)$, and $R^{(J)}\le2^{-J}R_1(n)+1$. For the last claim $J\ge2\epsilon\log_2n-1$ and $R_0(n/2)\ge n^2/(70400\log_2n)$. $\square$

So a proof may measure $O(n/\log n)$ qubits per halving, in any single-qubit Pauli bases (the target stays a $T$ power and, by Lemma 3.1, some branch keeps the capture). I could not use this freedom: see the paragraph on survivors above. At the top of the profile it is no freedom at all:

**Proposition 3.4 (padding profile and doubling length; PROVED).**
(a) $f_n(R)\ge\frac12F^{\,n-m}$ whenever $m\le n$ and $R\ge R_1(m)$.
(b) Let $D(n)=\min\{k\ge0:R_1(n-k)\le R_1(n)/2\}$ (the doubling length). Then $f_n(\lfloor R_1(n)/2\rfloor)\ge\frac12F^{D(n)}$, while $f_{n-k}(\lfloor R_1(n)/2\rfloor)<\frac12$ for $k<D(n)$.
(c) If $R_1(n)\le n^\beta$ for all large $n$, then $D(n)>n/(4\beta)$ for infinitely many $n$. If $D(n)\le n/(C\log_2n)$ for all large $n$, then $R_1(n)\ge n^{C/2}$ for large $n$.

*Proof.* (a) Tensor a span of $R_1(m)$ stabilizer states with capture at least $\frac12$ of $T^{\otimes m}$ with $|+\rangle^{\otimes(n-m)}$. (b) is (a) with $m=n-D(n)$, and the definition of $R_1$. (c) If $D(n')\le n'/(4\beta)$ for all $n'\in[n/2,n]$, then going down from $n$ each step divides $R_1$ by $2$ and the argument by at most $(1-\frac1{4\beta})^{-1}$, so there are at least $\ln2/\ln(1-\frac1{4\beta})^{-1}\ge2\beta\ln2$ steps before $n/2$ and $R_1(n)\ge2^{1.38\beta}R_1(n/2)$; iterating gives $R_1(n)\ge n^{1.38\beta-o(1)}$, a contradiction. For the second statement each step from $n'\in[n/2,n]$ goes down by at most $n/(C\log_2(n/2))$, so there are at least $\frac C2\log_2(n/2)$ steps before $n/2$ and $R_1(n)\ge(n/2)^{C/2}R_1(n/2)$; two rounds give $R_1(n)\ge(n^2/8)^{C/2}\ge n^{C/2}$. $\square$

So at the top **thinning with qubit loss is the growth statement itself**: "$\lceil R_1(n)/2\rceil$ states capture $\frac1{2K}$ on $n-k$ qubits" follows from $D(n)\le k+\log_\xi K$ and is, up to the open Question Boost, equivalent to it. Only thinning at fixed $n$, or below the top, has independent content.

### 3.3 The padded profile: what the known operations allow

**Proposition 3.5 (a model profile with polynomial rank and exponential halving ratio; PROVED as a statement about a function, not about stabilizer states).** Fix $\beta\ge2$, $m_0=\lceil\beta/\ln\xi\rceil$, and for real $m\ge0$ put $\rho(m)=\xi^m$ ($m\le m_0$), $\rho(m)=\xi^{m_0}(m/m_0)^\beta$ ($m\ge m_0$); let $\mu=\rho^{-1}$ and
$$\Phi_n(R)=F^{\,(n-\mu(R))_+}\qquad(R\ge1).$$
Then $\Phi$ satisfies every property of the capture profile used in this round:
1. $\Phi_n$ is nondecreasing in $R$, $\Phi_n(1)=F^n$, $\Phi_n(R)\ge\min(1,RF^n)$ (sparsification);
2. (P1) $\Phi_n(R)\le2^{12\sqrt{R\log_2(2R)}}F^n$;
3. (P2, in the exact form of line 13's Theorem 6.1) $\Phi_n(2^dR)\ge\dfrac{2^dc}{2^dc+1-c}$ with $c=\Phi_n(R)$, for all $d\ge0$;
4. (P3) $F\,\Phi_n(R)\le\Phi_{n+1}(R)\le\Phi_n(R)$;
5. (P4) $\Phi_k(R)\ge\Phi_n(R)/(2\Phi_n(R)+56/n^2)$ for $n=15k$;
6. Question Boost with $c=\xi-1$ below the top, and Proposition 3.4(a).

Its rank function is $R_1^\Phi(n)\le\lceil\rho(n)\rceil=O_\beta(n^\beta)$, and for $m_02^{1/\beta}\le m\le n$
$$\frac{\Phi_n(\rho(m))}{\Phi_n(\rho(m)/2)}=\xi^{(1-2^{-1/\beta})m},$$
which is $2^{0.067n}$ at the top for $\beta$ near $2$ and exceeds the threshold $2^{n/(20\epsilon\log_2n)}$ of Theorem 3.2 as soon as $m\gg n/\log n$.

*Proof.* $\rho$ is continuous and increasing with $\rho(0)=1$, and $\frac d{dm}\ln\rho\le\ln\xi$ (for $m\ge m_0$ it is $\beta/m\le\beta/m_0$), so (i) $\rho(m+s)\le\xi^s\rho(m)$ for $s\ge0$ and (ii) $\rho(m)\le\xi^m$.
(1) Monotone because $\mu$ is; $\mu(1)=0$; $R=\rho(\mu(R))\le\xi^{\mu(R)}$ by (ii).
(2) It suffices that $\mu\log_2\xi\le12\sqrt{\rho(\mu)}$, i.e. $\mu\le52.5\sqrt{\rho(\mu)}$. For $\mu\le m_0$: $\mu\xi^{-\mu/2}\le2/(e\ln\xi)<5$. For $\mu\ge m_0$: $\sqrt{\rho(\mu)}\ge\xi^{m_0/2}\mu/m_0$ and $m_0\xi^{-m_0/2}<5$.
(3) Let $j=(n-\mu(R))_+$, $j'=(n-\mu(2^dR))_+$; the claim is $\xi^{j'}-1\le2^{-d}(\xi^j-1)$. If $j'=0$ it is trivial. If $j'>0$ then by (i) $2^dR\le\xi^{j-j'}R$, so $2^{-d}(\xi^j-1)\ge\xi^{j'}-\xi^{j'-j}\ge\xi^{j'}-1$.
(4) $(n+1-\mu)_+-(n-\mu)_+\in[0,1]$.
(5) If $\mu(R)\ge k$ the left side is $1$ and the right side is below $\frac12$. Otherwise the right side is at most $\Phi_n(R)n^2/56=F^{k-\mu}\cdot F^{14k}\cdot225k^2/56$, and $F^{14k}\cdot4.02k^2\le0.44$ for all $k\ge1$ ($F^{14}<0.11$).
(6) $\Phi_{n-1}(R)=\xi\Phi_n(R)$ when $\mu(R)\le n-1$; 3.4(a) holds with equality.
The ratio: $\rho(m')=\rho(m)/2$ gives $m'=2^{-1/\beta}m$ when $m'\ge m_0$. $\square$

**What this says.** The model is "the best span of $R$ states on $n$ qubits is the best span for $T^{\otimes\mu(R)}$ tensored with $|+\rangle$'s". It has polynomial rank, obeys rank–fidelity, symmetrisation, padding, measuring, error reduction and boost, and its halving ratio is exponential in $\mu(R)$ on the whole upper part of the window. Consequences:
- **HR cannot be derived from (P1)–(P4), Theorem 6.1 of line 13 and Lemma 3.1.** (BARRIER.) A proof must use a property of stabilizer spans that the padded model violates.
- In the model nothing is mysterious about the "collective" family of Corollary 3.3: it is any constant-capture approximant of $T^{\otimes n}$ of size $n^\beta$, and its halves are bad because the best they can do is approximate $T^{\otimes0.7n}$. Under Question Boost this is the only possibility: then $f_n(\lfloor R_1(n)/2\rfloor)\le(1+c)^{-D(n)+1}$, and with 3.4(b) **the top halving ratio is $\exp(\Theta(D(n)))$: HR at the top is the statement that $R_1$ doubles on short intervals, which is the goal.** So HR at fixed $n$ is a reformulation of the goal (given Boost), not a reduction to an easier statement.
- The little-$o$ form of HR is much stronger than the goal: by Theorem 3.2 with $K=2^{o(n/\log n)}$ it gives $R_1(n)=n^{\omega(1)}$. The goal needs only $K=2^{Cn/\log_2n}$ with the large constant $C=1/(20\epsilon)$, and in the model with $\beta=2+\epsilon$ exactly this fails (ratio $2^{0.067n}$).

## 4. Restricted classes: capture bounds from Lemma 3.1

Here the instrument does halve the family, because a positive fraction of the states die in a branch. The result is stronger than HR for these classes: a subadditive capture bound $\mathrm{cap}_W\le\dim W\cdot\theta^n$, as in line 13's Theorem 5.5′ but for the full product dictionary.

**Theorem 4.1 (product stabilizer states; PROVED).** Let $W$ be spanned by $R$ product stabilizer states on $n$ qubits (each factor one of $|0\rangle,|1\rangle,|\pm\rangle,|{\pm i}\rangle$). Then
$$\mathrm{cap}_W(T^{\otimes n})\le R\,F_1^{\,n},\qquad F_1=1-\frac{1-F}{2(2-F)}\approx0.9361=2^{-0.0952}.$$
Hence every $\delta$-approximation of $T^{\otimes n}$ by a combination of product stabilizer states has at least $(1-\delta^2)\,2^{0.0952n}$ terms, with arbitrary coefficients.

*Proof.* Induction on $n$; for $n=0$ the capture is at most $1\le R$ (and $0$ for $R=0$). Let $n\ge1$ and let $R_Z,R_X,R_Y$ count the states whose first factor is an eigenstate of $Z,X,Y$. Measure the first qubit in the eigenbasis $\{|P,b\rangle\}$ of $P\in\{X,Y,Z\}$: $L_b=\langle P,b|\otimes1$. A state with first factor $u$ is mapped to $\langle P,b|u\rangle$ times its remaining $n-1$ factors, so $L_bW$ is spanned by at most $R-N_{P,b}$ product stabilizer states, where $N_{P,b}$ counts the states with first factor orthogonal to $|P,b\rangle$; the branch target is $T^{\otimes(n-1)}$ and $\pi_b=|\langle P,b|T\rangle|^2$, which is $(\frac12,\frac12)$ for $Z$ and $(F,1-F)$ for $X$ and $Y$. By Lemma 3.1 and induction
$$\mathrm{cap}_W\le\sum_b\pi_b(R-N_{P,b})F_1^{\,n-1}\le\big(R-\min_b\pi_b\cdot R_P\big)F_1^{\,n-1}.$$
With $\mu=\frac{1-F}{2(2-F)}$ we have $2\mu+\frac{2\mu}{1-F}=1$, so one of $\frac12R_Z\ge\mu R$, $(1-F)R_X\ge\mu R$, $(1-F)R_Y\ge\mu R$ holds (otherwise $R_Z+R_X+R_Y<R$). Choose that $P$. $\square$

Checks by hand: $n=1$, $R=1$: $F=0.854\le0.936$; $n=2$, $R=1$: $F^2=0.729\le0.876$; the family $\{|+\rangle,|{+i}\rangle\}$, $n=1$: capture $1\le2F_1$. The constant is not sharp: for sub-families of $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$ the proof gives $1-\frac{1-F}2=0.927$ per qubit against the true $F=0.854$ of line 13. Lemma 3.1 with a fixed measurement loses because it lets every surviving state survive with weight one.

**Theorem 4.2 (block products; PROVED).** Fix a partition of the qubits into blocks of sizes $B_1,\dots,B_L$. Let $W$ be spanned by $R$ stabilizer states each of which is a tensor product over the blocks (arbitrary stabilizer states inside the blocks). Then
$$\mathrm{cap}_W(T^{\otimes n})\le R\prod_{l=1}^L\big(1-(1-F)\,3^{-B_l}\big).$$
For blocks of size $B$ this is $R\exp(-0.146\,n/(B3^B))$: exponential for bounded $B$, and still superpolynomial rank for $B\le0.6\log_2n$.

*Proof.* Induction on $L$ as before. For the first block choose a pattern $Q\in\{X,Y,Z\}^{B_1}$ and measure qubit $j$ of the block in the eigenbasis of $Q_j$. A block state $\phi$ has a stabilizer $\epsilon\prod_{j\in J}P_j$ with $J\ne\emptyset$; call $Q$ *compatible* with $\phi$ if $Q_j=P_j$ on $J$ for one such stabilizer. Every $\phi$ has a compatible pattern, so some $Q$ is compatible with at least $3^{-B_1}R$ of the states. For those, $\langle b|\phi\rangle=0$ unless $\prod_{j\in J}b_j=\epsilon$. Under the outcome distribution of $T^{\otimes B_1}$ the $b_j$ are independent with means $\langle T|Q_j|T\rangle\in\{2^{-1/2},0\}$, so the killing outcomes have probability $\frac12(1-\epsilon\prod_{j\in J}\mathbb Eb_j)\ge\frac12(1-2^{-1/2})=1-F$. The survivors are block products on the other blocks and the branch target is a $T$ power, so by Lemma 3.1 and induction $\mathrm{cap}_W\le\theta'\sum_b\pi_bR_b\le\theta'R\,(1-3^{-B_1}(1-F))$, with $\theta'$ the product over the other blocks and $R_b$ the number of survivors. $\square$

Remarks.
- The partition must be common to the family; after a measurement the survivors must still be products over the remaining blocks. For states with different entanglement patterns (bounded-degree graph states, say) one would have to measure neighbourhoods adaptively; I did not find a version that keeps a constant death rate. **OPEN.**
- These are constant-error (capture) statements, the regime of line 13's Theorem 6.1. Line 10's Theorem 3.1 treats tensor-product families at error $2^{-Bm}$ by product bras; the two are independent. Novelty unchecked: lower bounds for decompositions into product stabilizer states may be in the literature for exact rank; I checked only against notes `00`, `03`, `04`, `10` (Sections 0, 4–6) and `13`.
- For these classes the goal holds outright (the class-restricted profile is at most $R\theta^n$, so the class-restricted approximate rank is exponential, respectively superpolynomial); HR is not needed and is not what is proved.

## 5. Collective families: constructions and limits

**Proposition 5.1 (a collective family at the top certifies slow growth; PROVED).** Let $W$ be spanned by $R$ stabilizer states with $\mathrm{cap}_W(T^{\otimes n})\ge\frac12$, and suppose $f_n(\lceil R/2\rceil)<\frac12F^k$ for some $k\ge0$ (in particular if every half of every such family is that bad). Then $R_1(m)>R/2$ for all $m\ge n-k$, hence $R_1(n)<2R_1(n-k)$. Conversely, since $R_1(n)\ge n^{2-o(1)}$ (the published bound; (P1) gives it), for every $\lambda>1-2^{-1/2}$ there are infinitely many $n$ with $D(n)\le\lambda n$, and for those
$$f_n(\lfloor R_1(n)/2\rfloor)\ \ge\ \tfrac12F^{\lambda n}\qquad(\lambda\to0.2929:\ 2^{-0.0670\,n}).$$

*Proof.* The first part is the contrapositive of Proposition 3.4(a) with $\lceil R/2\rceil$ in place of $R$, and $R\ge R_1(n)$. For the second, if $D(n)>\lambda n$ for all $n\ge n_0$ then $R_1(n)<2R_1(\lceil(1-\lambda)n\rceil)$ for all such $n$, and iterating gives $R_1(n)=O(n^{1/\log_2(1/(1-\lambda))})$ with exponent below $2$, against $R_1(n)\ge n^2/(17600\log_2n)$. Then use 3.4(b). $\square$

This improves the trivial halving bound $2^{-0.228n}$ at the top to $2^{-0.067n}$ for infinitely many $n$. It is a constant in the exponent, obtained from the known quadratic bound, and nothing more: I record it only because it shows the mechanism. In general a lower bound $R_1(n)\ge n^{\beta_0}$ gives top halving $\frac12F^{(1-2^{-1/\beta_0}+o(1))n}$ infinitely often, and HR at the top with $2^{-o(n/\log n)}$ needs $\beta_0=\omega(1)$. **The halving ratio at the top is as good as the growth one already knows.**

**What an explicit collective family would be.** By 5.1 and 3.5, a family as in Corollary 3.3 for $T^{\otimes n}$ (or for powers of any fixed non-stabilizer qubit state: nothing above used $T$ except through $F$, the symmetries and (P1)) at the top of the profile is the same thing as a polynomial-size constant-capture approximant whose size less than doubles over $\Omega(n/\log n)$ qubits. No such approximant is known for any product magic state, so I have no construction, and by Section 4 none exists among product or block-product stabilizer states. **OPEN.**

**Sub-family collectivity without optimality is cheap and says nothing.** Two examples, both elementary (PROVED by the computations indicated).
- *Path.* $x_i=1^i0^{n-i}$, $w_i=(|x_{i-1}\rangle+|x_i\rangle)/\sqrt2$, $i\le n$, target $\psi^{\otimes n}$ with $\psi=(\cos\theta,-\sin\theta)$, $\tan\theta=1-\epsilon$, $\epsilon n\ll1$. On the path the target is $\cos^n\theta\,(-1)^i(1-\epsilon)^i$; the span of the $w_i$ is the set of functions $g$ on the path with $\sum_i(-1)^ig(x_i)=0$, so capture is $\cos^{2n}\theta$ times the sum of squared deviations of $(1-\epsilon)^i\approx1-\epsilon i$ from its mean over each connected piece. All $n$ states: $\approx\epsilon^2n^3/12$. Every second state (an orthonormal family): $\approx\epsilon^2n/4$, ratio $n^2/3$. The first $n/2$ states: $\approx\epsilon^2n^3/96$, ratio $8$. So random or alternating halves are bad by a polynomial factor, and a structured half is good, as Proposition 1.2 suggests. The absolute capture is exponentially below $f_n(1)$, so the family is irrelevant to $f_n$.
- *Anti-aligned pair.* $\psi\propto|0\rangle-|+\rangle$ has overlap squared $\frac{1-\rho}2=0.146$ with $|0\rangle$ and with $|+\rangle$, and the pair captures $1$: ratio $6.83$, the extreme case of Proposition 1.2's remark. But $f_1(1)=0.854$ for this $\psi$ (it is a Clifford image of $T$ up to phase), attained by $|1\rangle$ and $|-\rangle$.

In both the collective direction exists because the family was chosen badly for the target. HR is about families optimal for their size, and the only handle on optimality I found is Proposition 2.1.

**Conditioning with few states is not the issue.** Line 10's gadget gives $\lambda_{\min}\le3^{-\Omega(R)}$, but its ill-conditioned direction is a point mass at the small end of a chain, and the first half of the chain is the same gadget with $n/2$ flats: it captures that direction up to $3^{-n/2}$. So the gadget is exponentially ill conditioned and not collective at all. A collective family needs a direction that is ill conditioned with respect to **every** half; in the three families I examined (the path above, the chain of gadgets, tensor products of a fixed pair) some structured half keeps a constant fraction (HEURISTIC beyond these cases: I have no general statement for two-point or small-support families). Whether stabilizer families can be collective for *any* unit vector with superpolynomial ratio at polynomial size, when $f(R/2)$ is replaced by the best sub-family, is **OPEN** and would be the natural abstract question (it is independent of $T$).

## Hand-back

### PROVED (complete proofs above)

1. Proposition 1.1, 1.2: loss formula $\mathrm{cap}_{W_I}(t)=\|P_{W_I}v\|^2=p-c_J^*S_Jc_J$; a half with capture $\ge\frac{\lambda_{\min}}{2\lambda_{\max}}p$; a half with capture $\ge p^2/(p+2\|c\|_2^2)$; partial sums of a collective split are $\ge(\frac12\sqrt K-1)\sqrt p$; $f_n(2)\le(4+2\sqrt2)F^n$. Remark 1.3 (aligned three-vector example with superadditive capture).
2. Proposition 2.1: $f_n(R+1)\ge f_n(R)+(1-f_n(R))^2F^n$; in an optimal family every loss is $\ge(1-p)^2F^n$ and $\max_j|a_j|^2\le\min_i\ell_i/(1-p)^2$.
3. Proposition 2.2: capture formulas for $H$-closed families and the transversal bound $p/(1+2^{2d}\|\gamma\|_2^2/p)$.
4. Lemma 3.1 (capture under a measurement, both inequalities), Corollary 3.2 (one-qubit boost, equality case, dichotomy).
5. Proposition 3.3 (halving chain with qubit loss gives $n^{2+\epsilon}$).
6. Proposition 3.4 (padding profile, doubling length $D(n)$, growth from short doubling) and Proposition 5.1 (collective top family certifies $R_1(n)<2R_1(n-k)$; $f_n(\lfloor R_1(n)/2\rfloor)\ge\frac12F^{\lambda n}$ infinitely often for every $\lambda>1-2^{-1/2}$; a constant in the exponent only).
7. Proposition 3.5: the padded model profile satisfies (P1)–(P4), exact symmetrisation, sparsification and boost, with rank $O(n^\beta)$ and halving ratio $\xi^{(1-2^{-1/\beta})m}$. Barrier: HR is not a consequence of these properties.
8. Theorem 4.1: $\mathrm{cap}_W(T^{\otimes n})\le R\,F_1^n$, $F_1=1-\frac{1-F}{2(2-F)}\approx0.936$, for spans of product stabilizer states. Theorem 4.2: block products, factor $1-(1-F)3^{-B_l}$ per block.
9. The two examples of Section 5 (path, anti-aligned pair).

### HEURISTIC
- That structured halves keep a constant fraction in small-support families beyond the three cases computed.

### OPEN
- HR itself, in the form needed: $f_n(\lceil R/2\rceil)\ge f_n(R)\,2^{-n/(40\epsilon\log_2n)}$ on $(R_0(n),R_1(n)]$, or its qubit-loss form (Proposition 3.3).
- Question Boost: $f_{n-1}(R)\ge(1+c)f_n(R)$ for $f_n(R)\le\frac12$. Reduced to: can an optimal projection $\hat v$ have mean magic weight $o(n)$?
- A death-rate argument (Section 4) for families without a common block structure (bounded-degree graph states, bounded entanglement across every cut).
- Abstract question: can a polynomial-size stabilizer family be collective, with superpolynomial ratio against its best half, for any unit vector?
- Sharp constant in Theorem 4.1 (the truth may be $F$, i.e. SA$_T$ for product states).

### Proposed cards (one claim each; none added to the ledger)

- **S41700** (theorem) Loss formula and coefficient thinning: $\mathrm{cap}_{W_I}(t)=\|P_{W_I}P_Wt\|^2$, and for even $R$ some $R/2$-sub-family has capture $\ge p^2/(p+2\|c\|_2^2)$.
- **S41701** (theorem) Capture under a measurement: $p\le\sum_b\pi_b\mathrm{cap}_b$ and $\max_b\mathrm{cap}_b\ge p/B(\pi,y)^2$.
- **S41702** (theorem) One-qubit boost: $f_{n-1}(R)\ge(1+\frac16\max_j\omega_j^2)f_n(R)$; no boost iff $\hat v=T\otimes v'$. uses: S41701.
- **S41703** (theorem) Product stabilizer dictionary: $\mathrm{cap}_W(T^{\otimes n})\le RF_1^n$, $F_1=1-\frac{1-F}{2(2-F)}$. uses: S41701. Related: S41670.
- **S41704** (theorem) Block-product families: $\mathrm{cap}_W(T^{\otimes n})\le R\prod_l(1-(1-F)3^{-B_l})$. uses: S41701.
- **S41705** (theorem) Padding profile: $f_n(R)\ge\frac12F^{n-m}$ for $R\ge R_1(m)$; $f_n(\lfloor R_1(n)/2\rfloor)\ge\frac12F^{D(n)}$; $D(n)\le n/(C\log_2n)$ eventually implies $R_1(n)\ge n^{C/2}$.
- **S41706** (theorem, barrier) The model profile $\Phi_n(R)=F^{(n-\mu(R))_+}$ satisfies (P1)–(P4), exact symmetrisation and boost with $R_1^\Phi=O(n^\beta)$ and halving ratio $\xi^{(1-2^{-1/\beta})m}$. uses: S2305, S41671, S41580.
- **S41707** (reduction) assumes: $f_{n'-k}(\lceil R/2\rceil)\ge f_{n'}(R)\,2^{-n/(40\epsilon\log_2n)}$ for $n/2\le n'\le n$, $k\le n/(4\epsilon\log_2n)$; concludes: $\chi_{1/\sqrt2}(T^{\otimes n})\ge n^{2+\epsilon}$. Proof: Proposition 3.3. uses: S2305.
- **S41708** (theorem) Exchange inequalities: $f_n(R+1)\ge f_n(R)+(1-f_n(R))^2F^n$; losses in an optimal family are $\ge(1-p)^2F^n$.
- **S41709** (theorem) $H$-closed families: $\mathrm{cap}_W(t)=\max_{w\in W'}|\langle w,t\rangle|^2/\|P_Hw\|^2$ and a transversal with capture $\ge p/(1+2^{2d}\|\gamma\|_2^2/p)$.
- **S41710** (stated, open) Question Boost.
- **S41711** (theorem) $f_n(\lfloor R_1(n)/2\rfloor)\ge\frac12F^{\lambda n}$ for infinitely many $n$, every $\lambda>1-2^{-1/2}$. uses: S2305, S41705. (Constant improvement over the trivial $F^n$; not goal strength.)

### Attempts

- 2026-11-26 `attacks/round64-spectral-point/20-halving-ratio.md` **barrier**: HR from the profile properties (rank–fidelity, symmetrisation, padding, measuring, error reduction, boost): the padded model $F^{(n-\mu(R))_+}$, $\mu\approx R^{1/\beta}$, satisfies all of them with rank $n^\beta$ and halving ratio $2^{0.067n}$; at the top HR is the doubling length of $R_1$, i.e. the goal.
- 2026-11-26 `attacks/round64-spectral-point/20-halving-ratio.md` **barrier**: thinning to a random half or random transversal: works iff $\|c\|_2^2\lesssim p$, which by N1 is the sparsification regime $R\gtrsim p\,\xi^n$.
- 2026-11-26 `attacks/round64-spectral-point/20-halving-ratio.md` **reduced**: thinning families closed under a subgroup of the $C^h$: equals the capture problem for the non-stabilizer vectors $P_Hs_k$; choosing a transversal is vector balancing with exponentially long vectors.
- 2026-11-26 `attacks/round64-spectral-point/20-halving-ratio.md` **stalled**: two optimal spans $W$, $C^hW$ (sums, differences, intersections): gives only the magic-profile constraint $\sum_{\langle h,S\rangle=1}|e_S|^2\le p-p^2/f_n(2R)$; exchange arguments bound losses from below, never from above.
- 2026-11-26 `attacks/round64-spectral-point/20-halving-ratio.md` **partial**: single-qubit measurement instruments with survivor counting: capture $\le R\cdot0.936^n$ for product stabilizer states and $\le R\prod_l(1-0.146\cdot3^{-B_l})$ for block products; no generic entangled state dies, so nothing for unrestricted families.
- 2026-11-26 `attacks/round64-spectral-point/20-halving-ratio.md` **partial**: capture boost by measuring one qubit: factor $1+\frac16\max_j\omega_j^2$, constant unless the optimal projection has mean magic weight $o(n)$; the low-weight case is open, and boost alone does not give the goal.
- 2026-11-26 `attacks/round64-spectral-point/20-halving-ratio.md` **stalled**: explicit collective family for a product target: at the top it is the same as a polynomial constant-capture approximant; small-support and gadget families are ill conditioned but have a good structured half.

### What I would try next

1. **The low-magic-weight case of Boost.** If an optimal projection $\hat v$ has $\mathbb E|S|=o(n)$, then $\hat v=g(Z)\,T^{\otimes n}$ with $g$ concentrated on low degree. Show that a stabilizer span of $R$ states containing such a vector yields, after measuring the $(1-o(1))n$ qubits untouched by a typical monomial, constant capture; or show that this case forces $R\ge\chi_\delta(T^{\otimes(1-o(1))n})$ directly. Either closes Boost, which makes the profile rigid: $f_n(R)=2^{-\Theta(n-m^*(R))}$.
2. **A fixed-$n$ statement that the padded model violates.** The model's optimal spans are products $W_m\otimes|+\rangle^{\otimes(n-m)}$; their projections have $\omega_j=1-F$ on the padded qubits and their magic profile is a product. A dichotomy "either $\hat v$ factorises on a set of $n-m$ qubits (then recurse on $m$) or one measured qubit gains more than $\xi$" would break the self-similarity that makes HR circular. Corollary 3.2 is the first step (gain $1/B^2$, equality iff a $T$ factor); the next is a two-qubit version detecting entanglement between $\hat v$'s qubits.
3. **Death rate without common blocks.** Extend Theorem 4.2 to families of bounded-degree graph states by an adaptive instrument (measure a vertex and its neighbourhood in the pattern compatible with the largest sub-family). This would give a constant-error analogue of line 10's Theorem 3.1.
4. Sharpen Theorem 4.1 to $F$ per qubit by weighting survivors with their restricted overlaps instead of counting them (a weighted form of Lemma 3.1); that is SA$_T$ for the product dictionary.
