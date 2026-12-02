# Second referee report on S42002 (linear rank methods certify at most stabilizer rank two)

Date: 2026-12-02. Referee: fresh-context subagent, independent of `06-referee-S42002.md` (not opened).

## What I read

- `ledger/README.md`, first 100 lines.
- `ledger/cards/S42002-linear-rank-methods-certify-at-most-stabilizer-rank-two.md`. **Disclosure:** the brief told me not to read the `## History` section. The file is 51 lines and my single read call returned all of it, so I saw the History entry of the first referee: its verdict, that it corrected three side claims (the ratio $3N/(2N+1)$, the minors argument, the scope caveats), and its suggested refinement $1+1/\min(N,R^2)$. I did not open `06-referee-S42002.md`. My independence from the first report is therefore partial on the verdict and on those four items, and full on the mathematics below, which I derived myself.
- `attacks/auto-S41800-literature-watch/05-linear-rank-barrier.md`, once before Task 1 and once for Task 2.
- arXiv:1511.03730 through a fetch tool (ar5iv rendering, summarised by the tool), for Task 2 only.

**Verdict: Correct.**

The Statement is true and the written proof is correct in all five steps. I have an independent, self-contained proof (1.1) that does not cite the operator scaling literature, proves the stronger average form, and I found no counterexample in any of the families the brief names.

## Task 1. Independent proof or refutation

Notation. $\Phi(\psi)=\sum_k\psi_kA_k$, $R$ the generic (largest) rank, $C=\max_s\mathrm{rank}\,\Phi(s)$, $\mathbb E_s$ the uniform average over the $n$-qubit stabilizer states.

### 1.0 Two reformulations (mine, not in the proof file)

**(A) The Statement is equivalent to an average statement.** Let $c>0$. "Every linear $\Phi$ has $C\ge cR$" holds if and only if "every linear $\Phi$ has $\mathbb E_s\,\mathrm{rank}\,\Phi(s)\ge cR$". One direction is trivial. For the other, put $\Phi^{\mathrm{orb}}(\psi)=\bigoplus_U\Phi(U\psi)$, the block sum over the Clifford group modulo phases. It is linear, its generic rank is $|\mathrm{Cl}|\,R$ (a generic $\psi$ is generic for all finitely many $U$ at once), and because the Clifford group is transitive on stabilizer states its rank at every stabilizer state is $|\mathrm{Cl}|\,\mathbb E_s\mathrm{rank}\,\Phi(s)$. So $C(\Phi^{\mathrm{orb}})/R(\Phi^{\mathrm{orb}})=\mathbb E_s\mathrm{rank}\,\Phi(s)/R$. Consequence: any correct proof must in effect bound the average rank, and block-diagonal sums cannot refute a statement whose average form holds for each block.

**(B) The diagonal case is a statement about hyperplanes.** For $\Phi(\psi)=\mathrm{diag}(\langle v_j|\psi\rangle)_{j\le m}$ with all $v_j\ne0$: $R=m$ and $\mathrm{rank}\,\Phi(s)=m-\#\{j:\langle v_j|s\rangle=0\}$. By (A) applied to one form, the Statement restricted to diagonal maps is equivalent to:

> **Hyperplane claim.** Every hyperplane $v^\perp\subset\mathbb C^N$ contains at most the fraction $\frac{N-1}{2N}$ of the $n$-qubit stabilizer states.

And the best ratio for diagonal maps is exactly $\sup R/C=1/\min_v p(v)$, $p(v)=\Pr_s[\langle v|s\rangle\ne0]$.

### 1.1 My proof of the full Statement (scaling replaced by a minimisation, written out)

I could not avoid a normalisation of $\Phi$ by invertible $L,K$; see 1.2 for why the second-moment method needs one. What I can do is make the step self-contained, with no citation, and prove slightly more (the average form).

*Compression.* Take $\psi_0$ with $\mathrm{rank}\,\Phi(\psi_0)=R$ and $P,J$ with $M=P\Phi(\psi_0)J$ invertible $R\times R$; replace $A_k$ by $PA_kJ$. Ranks at stabilizer states do not go up, the generic rank is still $R$. Write $M=\sum_kc_kA_k$.

*Lemma N (normal position).* For every $\epsilon>0$ there are invertible $L,K$ such that $B_k=LA_kK$ has $\|\sum_kB_kB_k^\dagger-I\|\le\epsilon$ and $\|\sum_kB_k^\dagger B_k-I\|\le\epsilon$.

Proof. On $SL_R\times SL_R$ put $f(L,K)=\sum_k\|LA_kK\|_F^2$.
(i) $f$ is bounded below by a positive constant. $LMK=\sum_kc_kLA_kK$, so $\|LMK\|_F^2\le\|c\|^2f$. For any $R\times R$ matrix $B$, $|\det B|^{2/R}\le\|B\|_F^2/R$ (AM-GM on squared singular values). Since $\det(LMK)=\det M$: $f\ge R|\det M|^{2/R}/\|c\|^2=:\mu_0>0$. Let $\mu=\inf f\ge\mu_0$.
(ii) Fix $\delta>0$ and $(L,K)$ with $f(L,K)\le(1+\delta)\mu$. Put $Q_a=\sum B_kB_k^\dagger$, $Q_b=\sum B_k^\dagger B_k$; both have trace $f$, and both are positive definite (if $Q_au=0$ then $B_k^\dagger u=0$ for all $k$, so $(LMK)^\dagger u=0$, so $u=0$; same for $Q_b$).
(iii) Replace $L$ by $L'=\det(Q_a)^{1/(2R)}Q_a^{-1/2}L$. Then $\det L'=1$ and the new left marginal is $\det(Q_a)^{1/R}I$, so $f(L',K)=R\det(Q_a)^{1/R}\ge\mu\ge\mathrm{tr}\,Q_a/(1+\delta)$. So the eigenvalues of $Q_a$ have arithmetic mean at most $(1+\delta)$ times their geometric mean. The same argument with $K'=\det(Q_b)^{1/(2R)}KQ_b^{-1/2}$ gives this for $Q_b$, at the same point $(L,K)$.
(iv) Rescale $L$ by a scalar so that $f=R$. Let $x_1,\dots,x_R$ be the eigenvalues of $Q_a$: mean $1$, each in $(0,R]$, and $-\sum\ln x_i\le R\ln(1+\delta)\le R\delta$. With $g(x)=x-1-\ln x$, Taylor's formula gives $g(x)\ge(x-1)^2/(2R^2)$ on $(0,R]$, and $\sum_ig(x_i)=-\sum\ln x_i$. So $|x_i-1|\le R\sqrt{2R\delta}$ for all $i$; same for $Q_b$. Take $\delta=\epsilon^2/(2R^3)$. $\square$

This is the Kempf-Ness form of operator scaling: the tuple $(A_k)$ is not in the null cone of the $SL_R\times SL_R$ action because $\det$ of a linear combination is an invariant that does not vanish, and near-minimal vectors of the orbit have nearly scalar marginals. It uses exactly the hypothesis the compression produces (an invertible matrix in the span) and nothing from the literature.

*Moments.* In normal position write $\Phi(\varphi)=\sum\varphi_kB_k$, $G=\Phi^\dagger\Phi$, $X=\mathrm{tr}\,G$, $Y=\mathrm{tr}\,G^2$. I re-derived, with indices, from $\mathbb E[\bar\varphi_i\varphi_j\bar\varphi_k\varphi_l]=(\delta_{ij}\delta_{kl}+\delta_{il}\delta_{jk})/(N(N+1))$:
$$\mathbb EX=\frac{\tau}{N},\qquad\mathbb EX^2=\frac{\tau^2+\mathrm{tr}\,Q_N^2}{N(N+1)},\qquad\mathbb EY=\frac{\mathrm{tr}\,Q_a^2+\mathrm{tr}\,Q_b^2}{N(N+1)},$$
with $\tau=\sum\|B_k\|_F^2$ and $(Q_N)_{ij}=\mathrm{tr}(B_i^\dagger B_j)$. (The cross term of $\mathbb EY$ is $\sum_{i,j}\mathrm{tr}(B_i^\dagger B_jB_j^\dagger B_i)=\mathrm{tr}\,Q_a^2$.)

*Average rank.* For $\Phi(s)\ne0$, $\mathrm{rank}\,\Phi(s)\ge X^2/Y$; with the convention $X^2/Y=0$ when $\Phi(s)=0$, Cauchy-Schwarz gives $\mathbb EX=\mathbb E[(X/\sqrt Y)\sqrt Y]\le(\mathbb E[X^2/Y])^{1/2}(\mathbb EY)^{1/2}$. Hence
$$\mathbb E_s\,\mathrm{rank}\,\Phi(s)\ \ge\ \frac{(\mathbb EX)^2}{\mathbb EY}=\frac{(N+1)\,\tau^2}{N(\mathrm{tr}\,Q_a^2+\mathrm{tr}\,Q_b^2)}\ \ge\ \Big(1+\frac1N\Big)\frac R2\cdot\frac{(1-\epsilon)^2}{(1+\epsilon)^2}.$$
The left side does not depend on $\epsilon$. So $\mathbb E_s\mathrm{rank}\,\Phi(s)\ge(1+\frac1N)\frac R2$, which implies the Statement. $\square$

**What this proves.** The Statement, and the stronger average form: *the mean rank of $\Phi$ over stabilizer states is at least $(1+1/N)R/2$*. By (A) the two are equivalent as statements about all $\Phi$, but for a single $\Phi$ the average form is stronger. This route does not use $\mathrm{tr}\,Q_N^2\ge\tau^2/N$. Keeping $\mathbb EX^2$ instead (the written proof's route) gives the max form with $1+\mathrm{tr}\,Q_N^2/\tau^2\ge1+1/d$, $d=\dim\Phi(\mathbb C^N)\le\min(N,R^2)$ after compression.


### 1.2 Task 1(a): can the normalisation be avoided?

**Not for the second-moment method in general.** The conclusion is invariant under $\Phi\mapsto L\Phi K$; the ratio $(\mathbb EX)^2/\mathbb EY$ is not. Two examples.
- $A_1=I_R$, $A_2=tE_{12}$. The true value is $C=R$. Unscaled, $\tau=R+t^2$, $\mathrm{tr}\,Q_a^2=\mathrm{tr}\,Q_b^2=R+2t^2+t^4$, $\mathrm{tr}\,Q_N^2=R^2+t^4$, and $\mathbb EX^2/\mathbb EY\to1$ as $t\to\infty$. Here no exact scaling exists (the infimum in Lemma N is not attained), so a limit is unavoidable.
- One-sided normalisation is exact and free ($L=Q_a^{-1/2}$) but not enough: $A_0=\eta I_R$, $A_k=e_ke_1^\dagger$ ($1\le k\le R$) has $Q_a=(1+\eta^2)I$ and $\mathrm{tr}\,Q_b^2\approx R^2$, so the ratio is about $1$ while $C=R$.

**A first-moment (1-design) argument cannot work at all**: for the free set $\{e_x\}$, an orthonormal basis, $\Phi=\mathrm{diag}(\psi)$ has $C=1$, $R=N$. Likewise "the vectors $s\otimes s$ span $\mathrm{Sym}^2$" is not enough: for the free set of vectors with at most two nonzero coordinates, $\mathrm{diag}(\psi)$ has $C=2$, $R=N$. The uniformity of the second moment is what is used, and the trivial counting bound (a stabilizer basis $b_1,\dots,b_N$ gives $R\le\sum_k\mathrm{rank}\,\Phi(b_k)\le NC$) is all one gets without it.

**What I can prove with no scaling and no limit:**

1. *$C\ge\min(R,3)$.* An $r\times r$ minor of $\Phi(\psi)$ is a homogeneous polynomial $p$ of degree $r$ in $\psi$. For a projective $t$-design and $r\le t$, $\mathbb E_s|p(s)|^2$ equals the Haar average of $|p|^2$, which is positive unless $p\equiv0$. Stabilizer states are a 3-design. So $C\le2$ forces $R=C$.
2. *Diagonal maps, all $n$:* $\mathbb E_s\mathrm{rank}\ge\frac{N+3}{2(N+1)}R$, which is stronger than the Statement. See 1.3.
3. *Triangularisable maps, all $n$.* If after compression and multiplication by $\Phi(\psi_0)^{-1}$ the $A_k$ are simultaneously triangularisable (for example if they commute), the diagonal entries are nonzero linear forms $\ell_1,\dots,\ell_R$ and $\mathrm{rank}\,\Phi(s)\ge\#\{j:\ell_j(s)\ne0\}$, so item 2 applies.
4. *$n=1$, every linear map, with the sharp constant:* $C\ge\lceil5R/6\rceil$. See 1.4.

So scaling can be avoided on these classes. For a general $\Phi$ I found no substitute; Lemma N is the cheapest form I know (twelve lines, no citation).

### 1.3 Task 1(b): refutation attempts

**Diagonal maps $\psi\mapsto\mathrm{diag}(L\psi)$ and the hyperplane claim.** Decided, true, by a direct argument. Let $v$ be a unit vector and $Z=|\langle v|s\rangle|^2\in[0,1]$. The 2-design moments are $\mathbb EZ=\frac1N$, $\mathbb EZ^2=\frac{2}{N(N+1)}$, so by Cauchy-Schwarz $\Pr[Z\ne0]\ge(\mathbb EZ)^2/\mathbb EZ^2=\frac{N+1}{2N}$. This is the hyperplane claim, hence the Statement for all diagonal maps, with no scaling.

With the third moment $\mathbb EZ^3=\frac{6}{N(N+1)(N+2)}$ (3-design) one gets more. Put $t=\frac{2}{N+2}$ and $q(z)=t^{-2}(z-t)^2(1-z)$. Then $q(0)=1$ and $q\ge0$ on $[0,1]$, so $\Pr[Z=0]\le\mathbb Eq(Z)$, and the computation gives
$$\Pr_s[\langle v|s\rangle=0]\ \le\ \frac{N-1}{2(N+1)}\qquad\text{for every }v\ne0 .$$
(Check: $N=2$ gives $\frac16$, which is exact; $N=4$ gives $\frac3{10}$, that is at most 18 of 60.) So diagonal maps satisfy $C/R\ge\frac{N+3}{2(N+1)}$. For large $N$ this still tends to $\frac12$; I did not determine $\max_v\Pr[Z=0]$ for $n\ge3$ (a stabilizer $v$ gives $\frac{N-1}{3N}$, see Task 3).

**Rank-one coefficient matrices.** $\Phi(\psi)=\sum_x\psi_xu_xw_x^\dagger=U\,\mathrm{diag}(\psi)\,W^\dagger$. The generic rank is the largest $|S|$ with $\{u_x\}_{x\in S}$ and $\{w_x\}_{x\in S}$ both independent (Cauchy-Binet: the monomials $\prod_{x\in S}\psi_x$ are distinct). Matrix units at distinct positions give a pattern matrix; the cut matrix and $\mathrm{diag}(\psi)$ are special cases with $C=R$. I found no pattern with $C<R$ beyond what diagonal maps give, and by 1.1 none can violate the bound.

**Maps supported on few coordinates.** $\Phi(\psi)=\Phi'(\Pi\psi)$ with $\Pi$ a coordinate projection onto $m$ coordinates. If the $m$ coordinates form an affine subspace this is the same problem on fewer qubits (the restricted stabilizer states are stabilizer states or zero, and all occur). If $m=1$, $\Phi(\psi)=\psi_0A$ and $C=R$. No gain.

**Fourier maps.** $\mathrm{diag}(\psi)\oplus\mathrm{diag}(H^{\otimes n}\psi)$ is diagonal with stabilizer forms: $C/R=\frac{2N+1}{3N}$ by the count in Task 3. The group matrix $[\psi_{x+y}]_{x,y\in\mathbb F_2^n}$ is conjugate to $\mathrm{diag}(\sqrt N\,H^{\otimes n}\psi)$, so $C=R=N$. The $\mathbb Z_N$-circulant $[\psi_{x-y\bmod N}]$ is conjugate to $\mathrm{diag}$ of the cyclic Fourier transform, a diagonal map with non-stabilizer forms for $N\ge8$; the hyperplane bound applies.

**Block sums.** By reformulation (A) a block sum is a counterexample only if some block violates the average form, which 1.1 excludes. This is the reason I proved the average form: the max form alone is not obviously stable under block sums, the average form is.

**Nilpotent and pencil-type maps.** $\Phi(\psi)=\psi_0I+\psi_1E_{12}$ and its Jordan-block generalisations lose rank only at one projective point; covered by 1.4.

Outcome: no counterexample. Every family tried is either covered by an unconditional scaling-free argument above or has $C=R$.

### 1.4 Task 1(c), $n=1$: complete, for all linear maps

$N=2$, six stabilizer states, three antipodal pairs on the Bloch sphere. The Statement asks for $C\ge\frac34R$.

*Diagonal maps.* A nonzero form $\ell_j=\langle v_j|\cdot\rangle$ on $\mathbb C^2$ vanishes on exactly one projective point, so on at most one stabilizer state. With $m_s=\#\{j:\ell_j(s)=0\}$ we have $\sum_sm_s\le R$, so $\min_sm_s\le R/6$ and
$$C=R-\min_sm_s\ \ge\ \tfrac56R,$$
with equality exactly when $6\mid R$ and each stabilizer state is the zero of exactly $R/6$ of the forms. The smallest example is $R=6$, $C=5$: the forms are the six stabilizer states themselves. So the smallest possible $C/R$ for diagonal maps at $n=1$ is $\frac56$, above the Statement's $\frac34$.

*All linear maps.* After compression, $\psi_0A_0+\psi_1A_1$ is a regular $R\times R$ pencil. By the Weierstrass canonical form it is equivalent to a direct sum of Jordan blocks with eigenvalues in $\mathbb P^1$, and its rank at a point of $\mathbb P^1$ is $R$ minus the number of blocks with that eigenvalue. There are at most $R$ blocks. Hence $\sum_s(R-\mathrm{rank}\,\Phi(s))\le R$ over the six stabilizer points, and
$$\mathbb E_s\mathrm{rank}\,\Phi(s)\ge\tfrac56R,\qquad C\ge\lceil\tfrac56R\rceil .$$
So at $n=1$ the exact answer is $\sup_\Phi R/C=\frac65$, attained by the diagonal map of the six stabilizer states, and the Statement ($R/C\le\frac43$) is true with room. No scaling is used.

### 1.5 Task 1(c), $n=2$

$N=4$, 60 stabilizer states. The Statement asks for $C\ge\frac58R$.

*How many of the 60 can a hyperplane contain?* **Exactly 15 at most.**
- The 60 states are the union of 15 orthonormal bases, one for each maximal isotropic subgroup $\{I,P,Q,PQ\}$; each state lies in exactly one.
- Let $v\ne0$ and let $z_b\le3$ be the number of members of basis $b$ orthogonal to $v$. If $z_b=3$, $v$ is the fourth member, a stabilizer state.
- If $z_b=2$, $v$ lies in the span of two members of $b$. Two members of a stabilizer basis have the same eigenvalue for exactly one non-identity element $P'$ of the subgroup, so $v$ is an eigenvector of the Pauli $P'$. All signed non-identity Paulis are Clifford-conjugate to $Z\otimes I$, so up to a Clifford $v=|0\rangle\otimes t$. If $t$ is not a stabilizer state, the stabilizer states orthogonal to $v$ are exactly the six $|1\rangle\otimes b$: a product $a\otimes b$ with $a\ne|1\rangle$ would need $b\perp t$, and an entangled stabilizer state has $(\langle0|\otimes I)s$ proportional to a stabilizer state, not orthogonal to $t$. Total 6.
- Otherwise $z_b\le1$ for all 15 bases: at most 15.
- A stabilizer $v$, say $|00\rangle$: orthogonal are 11 product states ($a=|1\rangle$ or $b=|1\rangle$: $6+6-1$) and the 4 states $(|01\rangle+i^c|10\rangle)/\sqrt2$; none of the 4 states $(|00\rangle+i^c|11\rangle)/\sqrt2$ and none of the 16 entangled full-support states. Total 15.

So every nonzero linear form vanishes on at most 15 of the 60 states, the nonzero fraction is at least $\frac34$, and for diagonal maps at $n=2$ the smallest $C/R$ is exactly $\frac34$ (attained by the 60 stabilizer forms: $R=60$, $C=45$). The Statement's $\frac58$ and my 3-design bound $\frac7{10}$ are both below the truth.

As a check of the design moments I computed the overlap distribution of $|00\rangle$ with the 60 states: $|\langle00|s\rangle|^2=1,\frac12,\frac14,0$ for $1,12,32,15$ states. This gives $\mathbb EZ=\frac14$, $\mathbb EZ^2=\frac1{10}$, $\mathbb EZ^3=\frac1{20}$, equal to $\frac1N$, $\frac2{N(N+1)}$, $\frac6{N(N+1)(N+2)}$ at $N=4$.

*General maps at $n=2$.* By item 1 of 1.2, $C\ge\min(R,3)$, so a counterexample would need $R\ge5$ with $C=3$, or $R\ge7$ with $C=4$, and so on: a 4-dimensional space of matrices of generic rank at least 5 all of whose $4\times4$ minors (quartic forms) vanish on the 60 states. I did not enumerate such spaces by hand; 1.1 excludes them. (If the fourth powers $s^{\otimes4}$ of the 60 states span $\mathrm{Sym}^4(\mathbb C^4)$, which has dimension 35, then $C\ge\min(R,4)$ at $n=2$ by the minors argument; I did not check this spanning.)

## Task 2. The written proof, step by step

Read once before Task 1, then again after it.

**Step 1 (compression). Correct.** $P\in\mathbb C^{R\times a}$, $J\in\mathbb C^{b\times R}$ with $P\Phi(\psi_0)J$ invertible exist because the rank is $R$; $\mathrm{rank}(PMJ)\le\mathrm{rank}\,M$. Same as my compression.

**Step 2 (scaling). Correct; the citation is heavier than needed.**
- *What is used.* Hypothesis: $A_1,\dots,A_N\in\mathbb C^{R\times R}$ and some linear combination $M=\sum c_kA_k$ is invertible. Conclusion: for every $\epsilon>0$ there are invertible $L,K$ such that $B_k=LA_kK$ satisfies $\|\sum_kB_kB_k^\dagger-I\|\le\epsilon$ and $\|\sum_kB_k^\dagger B_k-I\|\le\epsilon$.
- *Is it true.* Yes. Lemma N in 1.1 is a complete proof that I wrote and checked line by line.
- *The standard route, checked.* With $T(X)=\sum A_kXA_k^\dagger$ and $\mathrm{cap}(T)=\inf\{\det T(X):X\succ0,\det X=1\}$: (a) $T(X)\succeq MXM^\dagger/\|c\|^2$, because $u^\dagger MXM^\dagger u=\|\sum_k\bar c_kX^{1/2}A_k^\dagger u\|^2\le\|c\|^2u^\dagger T(X)u$; hence $\mathrm{cap}(T)\ge|\det M|^2/\|c\|^{2R}>0$. (b) $\mathrm{cap}(T_{B,C})=|\det B|^2|\det C|^2\mathrm{cap}(T)$. (c) If one marginal is $I$ then $\mathrm{cap}\le1$. (d) Alternately normalise the two marginals; each step multiplies the capacity by $1/\det(\text{the marginal being normalised})\ge1$, since that marginal has trace $R$, and by more than a fixed factor while it is $\epsilon$-far from $I$ (robust AM-GM). The capacity is bounded by $1$, so the marginals converge to $I$. This is the same argument as Lemma N, with the capacity in place of $\inf f$.
- *Remark on the hypothesis.* The proof file first shows "rank non-decreasing" and then calls Gurvits's theorem (rank non-decreasing implies scalable), which is the hard direction. It is not needed: (a) gives positive capacity directly from the invertible element, and (b)-(d) are elementary. The step is correct as written; it could cite less.
- *Source check.* I fetched the ar5iv rendering of arXiv:1511.03730 through a summarising fetch tool and confirmed the content of Definition 2.6 (capacity, as above), Proposition 2.7 (item (b)), Proposition 2.8 (item (c)) and Definition 2.9 ($\mathrm{ds}(T)=\mathrm{tr}(T(I)-I)^2+\mathrm{tr}(T^*(I)-I)^2$). I could **not** confirm the pointer "Lemma 5.2": the tool did not show Section 5, and the one place it reported the label was a cross-reference to "Lemma 5.2 in [LSW98]" for the robust AM-GM inequality. So that pointer may be to Linial-Samorodnitsky-Wigderson and not to a lemma of Garg et al.; someone should look at the PDF. Gurvits (2004) I did not open; I rely on memory for what it contains. None of this affects correctness, because Lemma N stands alone.

**Step 3 (moments). Correct.** I re-derived $\mathbb EX^2$ and $\mathbb EY$ with indices before the second reading (1.1); the formulas agree, including which contraction gives $\mathrm{tr}\,Q_a^2$ and which gives $\mathrm{tr}\,Q_b^2$. $\mathrm{tr}\,Q_N^2\ge\tau^2/N$ holds because $Q_N$ is $N\times N$ positive semidefinite with trace $\tau$.

**Step 4 (a good state). Correct.** $\mathbb E[X^2-\lambda Y]=0$. Either some $s$ has $X^2-\lambda Y>0$, and then $\Phi_2(s)\ne0$; or all terms vanish, and then any $s$ with $\Phi_2(s)\ne0$ works, and one exists because stabilizer states span and $\Phi_2\ne0$. $\mathrm{rank}\,G\ge(\mathrm{tr}\,G)^2/\mathrm{tr}\,G^2$ is Cauchy-Schwarz on the nonzero eigenvalues. My version in 1.1 replaces this step by Cauchy-Schwarz over $s$ and gets the average rank; the two agree.

**Step 5 (limit). Correct.** Eigenvalues of $Q_a,Q_b$ in $[1-\epsilon,1+\epsilon]$ give $\tau\ge R(1-\epsilon)$ and $\mathrm{tr}\,Q^2\le R(1+\epsilon)^2$. $C$ does not depend on $\epsilon$, so the limit is legitimate. The final "consequently" of the Statement: $R\le2C/(1+1/N)<2C$.

**The 2-design input.** The uniform distribution on $n$-qubit stabilizer states is a projective 2-design (it is an orbit of the Clifford group, a unitary 2-design; in fact a 3-design: Kueng-Gross, Webb, Zhu, 2015). I rely on memory for the references. I confirmed the first three moments by direct count for $v=|00\rangle$ at $n=2$ (1.5); the case $n=1$ is the octahedron.

**Agreement with Task 1.** Full. My route differs in three places: Lemma N instead of a citation; the average form instead of Step 4; and unconditional, scaling-free proofs for $n=1$, for diagonal and triangularisable maps, and for $C\le2$. All are consistent with the Statement.

## Task 3. Description and Evidence of the card

Sentence by sentence, for what I could check.

1. *"The right side is always below 2, so by integrality such a method proves at most $\chi(\psi)\ge2$."* Correct: $\mathrm{rank}\,\Phi(\psi)/C\le R/C<2$.

2. *"The same holds for fixed-error versions such as S42000."* Correct for every fixed-error bound of the following shape, which is the only shape a linear rank method has: if $\|\psi-\varphi\|\le\delta$ and $\chi(\varphi)\le r$ then $\Phi(\varphi)$ has rank at most $rC$ and is within $\delta\|\Phi\|$ of $\Phi(\psi)$, so the certificate is "the $(rC+1)$-th singular value of $\Phi(\psi)$ exceeds $\delta\|\Phi\|$". $\Phi(\psi)$ has at most $R<2C$ nonzero singular values, so the certificate is empty for $r\ge2$. I did not read the card S42000 itself (I could not locate its file without a directory listing), so I confirm the claim for this shape and not against the text of S42000.

3. *"Only the 2-design property is used, so the statement holds for any set of free states that is a projective 2-design."* Correct, weighted designs included. The proof gives the average form with respect to the design measure. (Reformulation (A) needs a transitive group and is special to stabilizer states; it is not needed for this sentence.)

4. *Scope: antilinear maps follow by conjugation.* Correct: $\psi\mapsto\Phi(\bar\psi)$ is linear and the complex conjugate of a stabilizer state is a stabilizer state.

5. *Scope: real-linear maps are not covered.* Correct as a caveat. A sketch, not checked in detail: if the phase of $s$ is free, the set $\{e^{i\theta}s\}$ matches all real quartic moments of the sphere $S^{2N-1}$ (phase averaging keeps only bidegree $(2,2)$), Lemma N applies to the $2N$ real coordinates, and the same computation has one extra pairing in $\mathbb EY$, bounded by $\mathrm{tr}\,Q_a^2$. That would give a barrier with constant about $3$ in place of $2$ for real-linear maps. I do not claim this.

6. *Scope: subfamilies that are not 2-designs; product stabilizer states and the cut matrix have $C=1$, $R=2^{\lfloor n/2\rfloor}$.* Verified. The matrix of $\psi$ across a cut with $\lfloor n/2\rfloor$ qubits on one side is linear in $\psi$, has rank $1$ on every product state, and generic rank $\min(2^{\lfloor n/2\rfloor},2^{\lceil n/2\rceil})=2^{\lfloor n/2\rfloor}$. Product stabilizer states are not a 2-design for $n\ge2$ (their second moment is the tensor product of the one-qubit symmetric projectors, not the global one). Over all stabilizer states the same map has $C=R$.

7. *"$\Phi(\psi)=\mathrm{diag}(\langle s|\psi\rangle)_s$ has $R/C=3N/(2N+1)$."* **Verified for all $n$.** $R$ is the number of stabilizer states, $|\mathrm{Stab}_n|=2^n\prod_{k=1}^n(2^k+1)$ (count by support: an affine subspace of dimension $k$, $2^{n-k}\binom nk_2$ choices, times $2^{k(k+3)/2}$ phase functions; sum by the $q$-binomial theorem). $C$ is the number of stabilizer states not orthogonal to a fixed one, the same for all by Clifford transitivity; for $|0^n\rangle$ these are the states whose support contains $0$, one coset in $2^{n-k}$:
$$\sum_k\binom nk_2\,2^{k(k+3)/2}=\prod_{k=2}^{n+1}(2^k+1).$$
So $C/R=\frac{2^{n+1}+1}{3\cdot2^n}=\frac{2N+1}{3N}$. Direct counts: $n=1$: $5$ of $6$; $n=2$: $45$ of $60$ (1.5). Values $\frac65,\frac43,\frac{24}{17}$, limit $\frac32$: correct.

8. *"So the supremum of $R/C$ over all linear maps and all $n$ lies in $[\frac32,2]$; where is open."* Correct. Additions from Task 1: at $n=1$ the supremum over all linear maps is exactly $\frac65=3N/(2N+1)$; at $n=2$ the supremum over diagonal maps is exactly $\frac43=3N/(2N+1)$; for diagonal maps and any $n$ it is at most $\frac{2(N+1)}{N+3}$. So in the two cases that are settled the stabilizer-form example is optimal. Whether it is optimal in general (which would put the supremum at $\frac32$) is open.

9. *"For general 2-designs the constant is sharp at $N=2$: the tetrahedral design attains $R/C=\frac43$."* Verified, with the map made explicit: for the tetrahedral states $s_1,\dots,s_4$ take $\Phi(\psi)=\mathrm{diag}(\langle s_j^\perp|\psi\rangle)_{j\le4}$. Then $R=4$, each $s_i$ kills exactly one entry, $C=3$, and $(1+\frac12)\frac42=3$. (With the forms $s_j$ themselves one gets $C=R=4$, since tetrahedral states are pairwise non-orthogonal; the card does not say which map is meant and should.)

10. *Evidence: "$C=1$ forces $R=1$ and $C=2$ forces $R\le3$", weaker than the minors argument, which gives $R=C$ whenever $C\le2$.* Both correct (item 1 of 1.2).

11. *Evidence: "The Schmidt flattening and the diagonal embedding have $R=C$."* Correct: a stabilizer state maximally entangled across the cut, and $|+\rangle^{\otimes n}$.

12. *Proofs line, "Garg, Gurvits, Oliveira, Wigderson, Propositions 2.7 and 2.8 and Lemma 5.2".* Propositions 2.7 and 2.8 confirmed; "Lemma 5.2" not confirmed (Task 2).

Not checked: the relation to S42001, S4512, S39690 (cards not read); the arXiv numbers of Efremenko et al. and of Wei, Wu, Liu, Liu; the novelty statement.

**No side claim is wrong.** Two should be made more precise: item 9 (name the map) and item 12 (the Lemma 5.2 pointer).

## Remarks

1. **Average form.** $\mathbb E_s\,\mathrm{rank}\,\Phi(s)\ge(1+\frac1N)\frac R2$ for every linear $\Phi$ (1.1). It is equivalent to the Statement as a statement about all maps (1.0 (A)) and is the form that is additive under block sums. Worth recording next to the card; it is not a change of the Statement.

2. **Refinement.** In the max form the factor $1+\frac1N$ can be replaced by $1+\frac1d$ with $d=\dim\Phi(\mathbb C^N)$, the dimension of the image, which is at most $\min(N,ab)$ and at most $\min(N,R^2)$ after compression. This is the refinement the first referee noted (seen in History); I confirm it. The average form as I proved it gives only $1+\frac1N$.

3. **Exact constants in small cases.** $n=1$: $\sup R/C=\frac65$ over all linear maps (Weierstrass form). $n=2$, diagonal maps: $\sup R/C=\frac43$ (no hyperplane contains more than 15 of the 60 states). Both equal $3N/(2N+1)$. The Statement's constants there are $\frac43$ and $\frac85$. So the theorem is not tight for stabilizer states in the settled cases; the slack comes from Cauchy-Schwarz in "rank $\ge X^2/Y$", which is tight only when the nonzero singular values are equal, and from stabilizer states being more than a 2-design.

4. **A 3-design improvement for diagonal maps.** Every hyperplane contains at most the fraction $\frac{N-1}{2(N+1)}$ of the stabilizer states (1.3). Whether the third moment improves the constant for general $\Phi$ I did not try.

5. **The scaling step can cite less.** The invertible element gives positive capacity in one line; Gurvits's theorem on rank non-decreasing maps is not needed. Lemma N of 1.1 could replace the citation in the proof file.

6. **Open, and the natural next question.** Is $\max_v\Pr_s[\langle v|s\rangle=0]=\frac{N-1}{3N}$ for all $n$, attained only at stabilizer $v$? It is for $n=1,2$. If yes, diagonal maps stop at $\frac32$ and the question for the card's interval $[\frac32,2]$ moves to genuinely non-commutative maps.

## Not done

- No computer check of anything (no shell). The counts at $n=1,2$ and the moment identities are by hand.
- I did not enumerate non-diagonal maps at $n=2$ looking for a counterexample; I rely on the proof in 1.1 there. I did not check whether the $s^{\otimes4}$ span $\mathrm{Sym}^4(\mathbb C^4)$.
- $\max_v\Pr_s[\langle v|s\rangle=0]$ for $n\ge3$: not determined (between $\frac{N-1}{3N}$ and $\frac{N-1}{2(N+1)}$).
- The 2-design and 3-design properties of stabilizer states for general $n$: from memory of the literature, checked by hand only at $n=1$ and for one vector at $n=2$.
- arXiv:1511.03730: Definitions 2.6, 2.9 and Propositions 2.7, 2.8 confirmed through a summarising tool, not by reading the PDF; "Lemma 5.2" not confirmed. Gurvits (2004) not opened.
- Cards S42000, S42001, S4512, S39690 not read; the fixed-error claim is confirmed for the general shape of a linear rank certificate only.
- Novelty not examined.
- The real-linear sketch in Task 3 item 5 is not verified.
- I did not edit the ledger. No new cards proposed; if the coordinator wants them, the candidates are Remark 1 (average form), Remark 3 ($n=1$ exact constant) and the hyperplane count at $n=2$.
