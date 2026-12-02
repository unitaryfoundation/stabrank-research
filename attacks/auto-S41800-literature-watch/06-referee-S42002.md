# Referee report on S42002 (barrier for linear rank methods)

Date: 2026-12-02. Referee: independent agent, not the prover.

Card: `ledger/cards/S42002-linear-rank-methods-certify-at-most-stabilizer-rank-two.md`
Proof: `attacks/auto-S41800-literature-watch/05-linear-rank-barrier.md`

**Verdict: Correct.**

The Statement is true as written and the proof proves exactly it. I found no gap and no counterexample. Step 2, the step most likely to hide an error, is right: the hypothesis after Step 1 (an invertible matrix in the span) is the case of operator scaling that Gurvits proved in 2004, and I give a short direct proof of it below, checked against arXiv:1511.03730. One sentence of the Description is out of date (the record ratio is not $7/6$; a diagonal map gives $3N/(2N+1)$, which tends to $3/2$). At $N=2$ the theorem's constant is attained by a 2-design that is not the stabilizer states, and the proof runs with equality there.

## What I read

- The card S42002 and the proof file `05-linear-rank-barrier.md`, in full.
- `ledger/README.md`, first 100 lines ("A card", "Statuses").
- For context: the card S42001, its referee report `04-referee-S42001.md` (including the direct proof that uniform stabilizer states are a projective 2-design, which I accept and use), and `02-flattening-note.md` (the source of S42000 and S42001).
- From the web, during this review: arXiv:1511.03730v4, pages 1–8, 12–14, 16–17, 19–24, 45–47, 52–53; arXiv:1710.09502, pages 2–7; the abstract of arXiv:1904.04299 through a search result.

Not read: the card S42000 itself, S4512, S39690, Gurvits's 2004 paper, arXiv:1510.02767, arXiv:2610.02172.

## The proof, step by step

Notation as in the proof file: $\Phi_1=P\Phi(\cdot)J$, $A_k=\Phi_1(e_k)$, $T(X)=\sum_kA_kXA_k^\dagger$, $T^*(X)=\sum_kA_k^\dagger XA_k$, $\Phi_2=L\Phi_1(\cdot)K$.

**Step 1 (compression). Correct.** $\Phi(\psi_0)$ has rank $R$, so it has $R$ independent rows and $R$ independent columns whose $R\times R$ submatrix is invertible; take $P$ and $J$ to be the corresponding coordinate selections. For every matrix $M$, $\mathrm{rank}(PMJ)\le\mathrm{rank}\,M$, so $C_1\le C$. The maximal rank of $\Phi_1$ is still $R$ (it is at most $R$ by size and equals $R$ at $\psi_0$). Injectivity of $\Phi$ is never used: $\Phi_1$ may have a large kernel and may lose most of the information in $\Phi$, and that only weakens the lower bound on $C$, it does not invalidate it. The compression is also what removes the classical trap for Step 2: a space of matrices can have maximal rank below the "non-commutative rank" (the $3\times3$ skew-symmetric matrices have maximal rank $2$ and no shrunk subspace). The proof never scales the original space; it scales an $R\times R$ space that contains an invertible matrix, where the two ranks agree.

**Step 2 (operator scaling). Correct. Checked in three ways.**

(i) The two definitions of rank non-decreasing agree. For positive semidefinite $X$ with range $U$: $AXA^\dagger=(AX^{1/2})(AX^{1/2})^\dagger$ has range $A\,U$, and the range of a sum of positive semidefinite matrices is the sum of the ranges. So $\mathrm{range}\,T(X)=\sum_kA_kU$ and $\mathrm{rank}\,T(X)=\dim\sum_kA_kU$. Hence "$\mathrm{rank}\,T(X)\ge\mathrm{rank}\,X$ for all $X\succeq0$" is the same as "no subspace $U$ with $\dim\sum_kA_kU<\dim U$".

(ii) An invertible element in the span gives rank non-decreasing. If $A_0=\sum_kc_kA_k$ is invertible then $A_0U\subseteq\sum_kA_kU$ and $\dim A_0U=\dim U$. Here $A_0=\Phi_1(\psi_0)$. Correct. (The converse is false in general, which is why Step 1 is needed.)

(iii) The theorem cited. The statement needed is: for a completely positive map $T$ on $R\times R$ matrices, $T$ is rank non-decreasing if and only if for every $\epsilon>0$ there are invertible $L,K$ such that the map $T'$ with Kraus operators $LA_kK$ has $\mathrm{ds}(T')=\mathrm{tr}\big[(T'(I)-I)^2\big]+\mathrm{tr}\big[(T'^*(I)-I)^2\big]\le\epsilon$. Only the direction "rank non-decreasing implies approximately scalable" is used. This is the statement I know as Gurvits's theorem (Gurvits 2004, restated in Garg, Gurvits, Oliveira, Wigderson, arXiv:1511.03730, together with the third equivalent condition $\mathrm{cap}(T)>0$, where $\mathrm{cap}(T)=\inf\{\det T(X):X\succ0,\det X=1\}$). Source status is recorded under "Source check for Step 2" below.

Because the proof rests on this one citation, I also checked that the direction used has a short self-contained proof in the present situation, so that the card does not depend on the exact wording of the citation.

*Self-contained proof of the scaling in Step 2.* Let the span of the $A_k$ contain an invertible $A_0=\sum_kc_kA_k$, $\sum_k|c_k|^2=1$ after rescaling $A_0$.

(a) $\mathrm{cap}(T)>0$. A unitary change of the Kraus operators, $B_j=\sum_ku_{jk}A_k$ with $u$ unitary and first row $c$, does not change $T$ and has $B_1=A_0$. So $T(X)\succeq A_0XA_0^\dagger$ and $\det T(X)\ge|\det A_0|^2\det X$. Hence $\mathrm{cap}(T)\ge|\det A_0|^2>0$.

(b) Scaling multiplies the capacity: for $A_k'=LA_kK$, $T'(X)=L\,T(KXK^\dagger)L^\dagger$, so $\mathrm{cap}(T')=|\det L|^2|\det K|^2\,\mathrm{cap}(T)$. The span of the $A_k'$ still contains an invertible matrix, and $T'(I)$, $T'^*(I)$ are positive definite (the range of $\sum_kA_kA_k^\dagger$ is $\sum_kA_k\mathbb C^R\supseteq A_0\mathbb C^R$).

(c) Alternate the two normalisations: $A_k\mapsto T(I)^{-1/2}A_k$ (then $T(I)=I$) and $A_k\mapsto A_kT^*(I)^{-1/2}$ (then $T^*(I)=I$). If $T(I)=I$ then $\mathrm{tr}\,T^*(I)=\mathrm{tr}\,T(I)=R$, so the eigenvalues $\mu_i>0$ of $T^*(I)$ have sum $R$, and the next normalisation multiplies the capacity by $\det T^*(I)^{-1}=\prod_i\mu_i^{-1}\ge1$. From $\ln(1+x)\le x-\min(x^2,|x|)/6$ for $x>-1$, $\prod_i\mu_i\le\exp(-\min(\eta,1)/6)$ when $\sum_i(\mu_i-1)^2=\eta$. The same holds with the roles exchanged.

(d) A map with $T(I)=I$ has $\mathrm{cap}(T)\le\det T(I)=1$, and a map with $T^*(I)=I$ has $\mathrm{tr}\,T(I)=R$, so $\mathrm{cap}(T)\le\det T(I)\le1$. After the first normalisation the capacity is positive, it never exceeds $1$, and every step taken while $\mathrm{ds}\ge\epsilon$ multiplies it by at least $e^{\min(\epsilon,1)/6}$. So after finitely many steps $\mathrm{ds}<\epsilon$. One of the two marginals is then exactly $I$ and the other is within $\sqrt\epsilon$ of $I$ in Frobenius norm, hence in operator norm. The accumulated $L,K$ are products of invertible matrices.

This is the standard analysis of the operator Sinkhorn iteration; I wrote it from memory and checked each line. It gives exactly what Step 2 claims, with $\sqrt\epsilon$ in place of $\epsilon$, which is immaterial.

"Scaling does not change any rank": $\mathrm{rank}(LMK)=\mathrm{rank}\,M$ for invertible $L,K$, and $\Phi_2(\varphi)=L\Phi_1(\varphi)K$ is linear in $\varphi$ with $\Phi_2(e_k)=A_k'$. Correct. $L,K$ are chosen once, before any averaging, and do not depend on $\varphi$.

Only approximate scaling is claimed and only approximate scaling exists in general. Example: $\Phi_1(\psi)=\begin{pmatrix}\psi_1&\psi_3\\0&\psi_2\end{pmatrix}$. The span contains $I$, but no scaling is exactly doubly stochastic; $L=\mathrm{diag}(t,1)$, $K=\mathrm{diag}(1/t,1)$ with $t\to0$ sends the corner entry to $0$ and the two sums to $I$ in the limit. The proof handles this correctly because it never passes to a limit map.

*Source check for Step 2.* I opened arXiv:1511.03730v4 (Garg, Gurvits, Oliveira, Wigderson, "Operator scaling: theory and applications") during this review and read pages 1 to 8, 12 to 14, 19 to 24 and 45 to 47. What is there:

- Theorem 1.4, items 5 and 7: "has a shrunk subspace" ($U,W$ with $\dim W<\dim U$ and $A_iU\subseteq W$ for all $i$) is equivalent to "the completely positive operator is rank-decreasing" (some $P\succeq0$ with $\mathrm{rank}\sum_iA_iPA_i^\dagger<\mathrm{rank}\,P$). This is (i) above.
- Definition 2.5 (rank-decreasing), Definition 2.6 (capacity), Proposition 2.7 ($\mathrm{cap}(T_{B,C})=|\det B|^2|\det C|^2\mathrm{cap}(T)$), Proposition 2.8 ($\mathrm{cap}\le1$ if either marginal is $I$), Definition 2.9 ($\mathrm{ds}$), Definitions 2.10 and 2.11 (the two normalisations). These are (b) and (d) above, word for word.
- Lemma 5.1 and Lemma 5.2: positive $x_i$ with $\sum x_i=n$ and $\sum(x_i-1)^2=\alpha$ have $\prod x_i\le e^{-\alpha/6}$ if $\alpha\le1$ and $\le e^{-1/6}$ otherwise; so one normalisation step multiplies the capacity by at least $e^{\min(\alpha,1)/6}$. This is (c) above.
- Theorem 2.14 (attributed to Gurvits 2004) is the convergence statement, written there for the threshold $\mathrm{ds}\le1/(6n)$ and integer matrices; its proof is the capacity argument, and with Lemma 5.2 in place of the fixed threshold it gives $\mathrm{ds}\le\epsilon$ for every $\epsilon>0$ after finitely many steps whenever $\mathrm{cap}>0$. Section 1.5 says this in words: positive capacity guarantees that the algorithm converges in a finite number of steps.
- Section 1.5 also says that Gurvits 2004 itself proved convergence exactly under the assumption that the symbolic matrix is nonsingular with commuting variables, that is, that the span of the $A_k$ contains an invertible matrix. That is precisely the hypothesis available after Step 1. So the citation of Gurvits 2004 is to the case he proved, and the later extension to all rank non-decreasing operators is not even needed.

I did not open Gurvits's 2004 paper itself. I did not find in the pages I read a single displayed theorem with the literal wording "rank non-decreasing if and only if for every $\epsilon$ there is a scaling with $\mathrm{ds}\le\epsilon$"; the direction used here is Proposition 2.7, Proposition 2.8, Lemma 5.2 and (a) put together, as written out above. The converse direction (not used) is Theorem 2.12 there.

**Step 3 (moments). Correct.** Write $A_k$ for the scaled $A_k'$. $\Phi_2(\varphi)=\sum_k\varphi_kA_k$, so
$$G=\sum_{i,j}\bar\varphi_i\varphi_jA_i^\dagger A_j,\qquad X=\sum_{i,j}\bar\varphi_i\varphi_j\,\mathrm{tr}(A_i^\dagger A_j)=\langle\varphi|Q_N|\varphi\rangle,\qquad Y=\sum_{i,j,k,l}\bar\varphi_i\varphi_j\bar\varphi_k\varphi_l\,\mathrm{tr}(A_i^\dagger A_jA_k^\dagger A_l).$$
$Q_N$ is the Gram matrix of the $A_k$ in the Hilbert–Schmidt inner product, so it is Hermitian and positive semidefinite, and $\mathrm{tr}\,Q_N=\sum_k\mathrm{tr}(A_k^\dagger A_k)=\mathrm{tr}\,Q_b=\mathrm{tr}\,Q_a=\tau$.

The moment formula. The entry $\langle j,l|\,(|\varphi\rangle\langle\varphi|)^{\otimes2}\,|i,k\rangle$ is $\varphi_j\varphi_l\bar\varphi_i\bar\varphi_k$, and $\langle j,l|(I+\mathrm{SWAP})|i,k\rangle=\delta_{ji}\delta_{lk}+\delta_{jk}\delta_{li}$. So $\mathbb E[\bar\varphi_i\varphi_j\bar\varphi_k\varphi_l]=(\delta_{ij}\delta_{kl}+\delta_{il}\delta_{jk})/(N(N+1))$, as in the proof file.

$\mathbb EX^2$: $X^2=\mathrm{tr}\big[(Q_N\otimes Q_N)(|\varphi\rangle\langle\varphi|)^{\otimes2}\big]$, so $\mathbb EX^2=\big((\mathrm{tr}\,Q_N)^2+\mathrm{tr}\,Q_N^2\big)/(N(N+1))$. $Q_N$ is Hermitian of size $N$, so $\mathrm{tr}\,Q_N^2\ge(\mathrm{tr}\,Q_N)^2/N$ by Cauchy–Schwarz on its eigenvalues. Correct.

$\mathbb EY$: the pairing $i=j$, $k=l$ gives $\sum_{i,k}\mathrm{tr}(A_i^\dagger A_iA_k^\dagger A_k)=\mathrm{tr}\,Q_b^2$ with $Q_b=\sum_kA_k^\dagger A_k$. The pairing $i=l$, $j=k$ gives $\sum_{i,j}\mathrm{tr}(A_i^\dagger A_jA_j^\dagger A_i)=\sum_i\mathrm{tr}(A_i^\dagger Q_aA_i)=\mathrm{tr}\,Q_a^2$ with $Q_a=\sum_kA_kA_k^\dagger$. So $\mathbb EY=(\mathrm{tr}\,Q_b^2+\mathrm{tr}\,Q_a^2)/(N(N+1))$, as stated, and the assignment of $Q_a,Q_b$ to the pairings is the one in the proof file.

Both $X^2$ and $Y$ are polynomials of bidegree $(2,2)$ in $(\varphi,\bar\varphi)$, so their averages over any projective 2-design equal the Haar averages; the uniform stabilizer state is one (re-derived for all $n$ in `04-referee-S42001.md`, Step 3, which I read and agree with). The scaling does not interfere: $\Phi_2$ is a fixed linear map, and the design average is over the argument $\varphi$ expanded in the fixed basis $e_k$.

Numerical sanity check of both formulas: $\Phi_2(\varphi)=\mathrm{diag}(\varphi)$, $A_k=E_{kk}$, $Q_a=Q_b=I_N$, $Q_N=I_N$, $\tau=N$. Then $X=1$ and the formula gives $(N^2+N)/(N(N+1))=1$; $Y=\sum_k|\varphi_k|^4$ and the formula gives $2N/(N(N+1))=2/(N+1)$, the known value.

**Step 4 (a good state). Correct.** $\mathbb EY>0$ because $Q_a\ne0$, so $\lambda$ is defined and $\mathbb E[X^2-\lambda Y]=0$ over the uniform stabilizer state. States with $\Phi_2(s)=0$ contribute $0$. The stabilizer states span $\mathbb C^N$ and $\Phi_2\ne0$, so the set $S'$ of states with $\Phi_2(s)\ne0$ is not empty, and $\sum_{s\in S'}(X(s)^2-\lambda Y(s))=0$; so some $s\in S'$ has $X(s)^2\ge\lambda Y(s)$, with $Y(s)>0$. For a nonzero positive semidefinite $G$ with $r$ nonzero eigenvalues, $(\mathrm{tr}\,G)^2\le r\,\mathrm{tr}\,G^2$, and $\mathrm{rank}\,G=\mathrm{rank}\,\Phi_2(s)$. So $\mathrm{rank}\,\Phi_2(s)\ge X(s)^2/Y(s)\ge\lambda$. The ratio trick (instead of bounding $X$ from below and $Y$ from above separately) is what makes the argument work when $X$ is not constant; it is sound.

**Step 5 (value of $\lambda$). Correct.** $\lambda=(\tau^2+\mathrm{tr}\,Q_N^2)/(\mathrm{tr}\,Q_a^2+\mathrm{tr}\,Q_b^2)\ge(1+1/N)\tau^2/(\mathrm{tr}\,Q_a^2+\mathrm{tr}\,Q_b^2)$. With all eigenvalues of $Q_a,Q_b$ in $[1-\epsilon,1+\epsilon]$, $0<\epsilon<1$: $\tau\ge R(1-\epsilon)$ and each $\mathrm{tr}\,Q^2\le R(1+\epsilon)^2$. So $\lambda\ge(1+1/N)\frac R2\frac{(1-\epsilon)^2}{(1+\epsilon)^2}$. The left side $C_1=\max_s\mathrm{rank}\,\Phi_1(s)$ does not depend on $\epsilon$ (ranks of $\Phi_2$ and $\Phi_1$ agree for every $\epsilon$), so $\epsilon\to0$ gives $C\ge C_1\ge(1+1/N)R/2$. No limit of maps is taken.

## Counterexample search

No counterexample was found. Everything below is by hand. Notation: $R$ the maximal rank, $C$ the maximal rank on stabilizer states.

**(a) $n=1$, all linear maps, settled exactly.** A linear map $\Phi:\mathbb C^2\to\mathbb C^{a\times b}$ is a matrix pencil $xA+yB$. By the Kronecker canonical form it is equivalent (left and right multiplication by invertible matrices, which preserve all ranks) to a direct sum of singular blocks, whose rank is the same at every point of $\mathbb P^1$, and Jordan blocks $J_k(p)$ attached to points $p\in\mathbb P^1$, each of which loses rank $1$ at $p$ and nowhere else. So $\mathrm{rank}\,\Phi(p)=R-g(p)$, with $g(p)$ the number of Jordan blocks at $p$, and $\sum_pg(p)\le R$. For a set of $M$ points, $\min_pg(p)\le R/M$, so
$$\max_{p\in\text{set}}\mathrm{rank}\,\Phi(p)\ \ge\ R\,(1-1/M),$$
with equality for $\Phi(\psi)=\mathrm{diag}(\ell_1(\psi),\dots,\ell_M(\psi))$, $\ell_i$ a linear form vanishing at the $i$-th point.

- Six stabilizer states: $C\ge5R/6$ always, and $\Phi(\psi)=\mathrm{diag}(\langle s|\psi\rangle)_{s}$ over the six states has $R=6$, $C=5$. The theorem asks for $C\ge3R/4$. Consistent.
- The brief for this review says the ratio is $1$ at $n=1$. That is true for maps with two rows (the case in `04-referee-S42001.md`) and for all maps with $C\le4$ (a minor of size at most $5$ is a binary form of degree at most $5$ with six zeros). It is not true for all linear maps: the diagonal example has $R/C=6/5$.
- A general 2-design at $N=2$: the four vertices of a regular tetrahedron on the Bloch sphere (a SIC) form a projective 2-design. The formula gives $\max\ge3R/4$, attained by the diagonal map of the four forms ($R=4$, rank $3$ at each design point). The theorem's bound at $N=2$ is $(1+\frac12)\frac R2=\frac{3R}4$. So for 2-designs in general the constant $(1+1/N)/2$ is attained at $N=2$. I ran the proof on this example: $Q_a=Q_b=I_4$, $\tau=4$, $Q_N=2I_2$, $\lambda=(16+8)/(4+4)=3$. Every inequality in the proof is an equality there. This is the strongest evidence I have that the constant and the proof are right as written and not off by a factor.

**(b) $n=2$, $N=4$, 60 stabilizer states.** The theorem forbids $(R,C)=(3,1)$ and $(4,2)$. Both are indeed impossible, by an independent argument: if $C\le2$, every minor of size $C+1\le3$ is a form $f$ of degree at most $3$ vanishing on all stabilizer states; $|f|^2$ has bidegree at most $(3,3)$, the stabilizer states are a 3-design, so the Haar average of $|f|^2$ is $0$ and $f=0$. Hence $C\le2$ forces $R=C$, for every $n$. This is stronger than what the theorem gives ($C=2$ forces $R\le3$).

For $C=3$ the minors are quartics. From memory of Zhu, Kueng, Grassl and Gross (the Clifford group and 4-designs): $\mathrm{Sym}^4(\mathbb C^N)$ splits into exactly two irreducible Clifford modules, and $s^{\otimes4}$ has a nonzero component in each, so the vectors $s^{\otimes4}$ span $\mathrm{Sym}^4$ and no quartic vanishes on all stabilizer states. If that is right, $C=3$ forces $R=3$ as well, for every $n$. I did not verify this against the paper (for $n=1$ it is clear: a binary quartic has at most four zeros). The first place where $R>C$ can happen at $n=2$ is then $C\ge4$; sextics vanishing on the 60 states exist for dimension reasons ($\dim\mathrm{Sym}^6(\mathbb C^4)=84>60$).

An explicit map with $R>C$ at $n=2$: $\Phi(\psi)=\mathrm{diag}(\langle s|\psi\rangle)_s$ over the 60 states. $R=60$ (a generic $\psi$ is orthogonal to none). A stabilizer state is orthogonal to exactly $15$ of the $60$: taking $|00\rangle$, the states with zero amplitude at $00$ are $11$ product states (first or second factor $|1\rangle$: $6+6-1$) and the $4$ entangled states supported on $\{01,10\}$. So $C=45$ and $R/C=4/3$. The theorem asks for $C\ge(5/4)\cdot30=37.5$. Consistent. Check of the proof's quantities on this map: it is balanced ($Q_a=Q_b=I_{60}$), $X=60/4=15$, and at a stabilizer state the overlaps are $1$ (once), $1/2$ ($12$ times), $1/4$ ($32$ times), $0$ ($15$ times), so $Y=1+3+2=6$ and $X^2/Y=37.5=(1+1/N)R/2$ exactly, while the true rank is $45$. The loss is in $\mathrm{rank}\ge(\mathrm{tr})^2/\mathrm{tr}(\cdot^2)$ only.

**(c) Structured candidates, any $n$.**

- Matrix of $\psi$ across a qubit cut $k\,|\,n-k$: $R=\min(2^k,2^{n-k})$, and a stabilizer state made of Bell pairs across the cut has the same rank. $R=C$.
- $\mathrm{diag}(\psi)$: $R=N$, $C=N$ at $|+\rangle^{\otimes n}$. $R=C$.
- Full Cayley matrix $[\psi(x\oplus y)]_{x,y}$: it is diagonalised by the Hadamard transform, rank $=$ size of the Fourier support, $R=N$, and $\psi=\delta_0$ gives the identity matrix. $R=C$. Restricted to rows $A$ and columns $B$: $\delta_z$ gives rank $|A\cap(B\oplus z)|$, so $C=R=|A|$ when $A=B$. For $A\ne B$ with all sums $x\oplus y$ distinct the matrix is a generic $|A|\times|B|$ matrix, $R=\min(|A|,|B|)$; I did not compute $C$ for a general such pair (for complementary subspaces it is the cut matrix above). No violation found, none expected; this family is the subject of S4512.
- Diagonal maps $\mathrm{diag}(\langle v_i|\psi\rangle)_{i\le m}$, which include $[A_i\psi]$ for rank-one $A_i=|u_i\rangle\langle v_i|$ with independent $u_i$, and projectors onto basis states. Here $R=m$ for nonzero $v_i$ and $C=\max_s\#\{i:\langle v_i|s\rangle\ne0\}$. The theorem has an elementary proof in this case with the same constant: for a unit vector $v$, by Cauchy–Schwarz and the 2-design moments,
$$\Pr_s[\langle v|s\rangle\ne0]\ \ge\ \frac{(\mathbb E|\langle v|s\rangle|^2)^2}{\mathbb E|\langle v|s\rangle|^4}=\frac{N^{-2}}{2/(N(N+1))}=\frac{N+1}{2N},$$
and averaging over $i$ gives a state non-orthogonal to at least $\frac{N+1}{2N}m$ of the $v_i$. This agrees with $(1+1/N)R/2$ exactly.
- The diagonal map over all stabilizer states, any $n$. The number of stabilizer states with nonzero amplitude at $0^n$ is $\sum_k\binom nk_2\,2^{k(k+3)/2}$ ($k$ the dimension of the support, which must be a linear subspace; $2^{k(k+3)/2}$ phase functions), and the total is $\sum_k\binom nk_2\,2^{n-k}2^{k(k+3)/2}=2^n\prod_{i=1}^n(2^i+1)$. By the $q$-binomial theorem $\sum_k\binom nk_2\,2^{k(k-1)/2}4^k=\prod_{i=0}^{n-1}(1+2^{i+2})=\frac{2^{n+1}+1}3\prod_{i=1}^n(2^i+1)$. So the fraction of stabilizer states not orthogonal to a given one is $(2N+1)/(3N)$ (values $5/6$, $3/4$, $17/24$ at $n=1,2,3$, each checked by direct count), and
$$\frac RC=\frac{3N}{2N+1}\ \longrightarrow\ \frac32 .$$
The theorem asks for $C/R\ge(N+1)/(2N)$, and $(2N+1)/(3N)\ge(N+1)/(2N)$ for $N\ge1$. Consistent for every $n$. This also shows that the ratio $R/C$ reaches $4/3$ at two qubits and tends to $3/2$; see Side claims, item 4.

**(d) Unbalanced maps.** Maps whose images share a small column space ($\Phi(\psi)=u\,\psi^T$ has $R=C=1$), triangular maps such as $\begin{pmatrix}\psi_1&\psi_3\\0&\psi_2\end{pmatrix}$ (exact scaling impossible, approximate scaling exists; $R=C=2$), and the $3\times3$ skew-symmetric map (maximal rank $2$ in a space with no shrunk subspace; every nonzero value has rank $2$, so $R=C=2$). None escapes: Step 1 puts an invertible matrix into the compressed span, and that is the only hypothesis Step 2 needs. I found no way to make the scaling fail after compression; (a) of the self-contained proof shows it cannot.

## Statement versus proof

- First claim, "some stabilizer state $s$ has $\mathrm{rank}\,\Phi(s)\ge(1+1/N)R/2$": this is Steps 1 to 5, for every linear $\Phi$ and every size $a\times b$. Exactly what is proved. By integrality it is $C\ge\lceil(1+1/N)R/2\rceil$.
- Second claim, "$\mathrm{rank}\,\Phi(\psi)<2\max_s\mathrm{rank}\,\Phi(s)$ for every vector $\psi$": $\Phi\ne0$ gives $R\ge1$, so $C\ge(1+1/N)R/2>R/2$ and $\mathrm{rank}\,\Phi(\psi)\le R<2C$. Strict, as stated.
- "Nonzero" is needed for the second claim (for $\Phi=0$ it reads $0<0$) and in Step 4 ($\mathbb EY>0$, and a state with $\Phi_2(s)\ne0$). The first claim is trivially true for $\Phi=0$.
- $R$ is a maximum over all vectors; it exists because ranks are bounded integers. The maximum over $s$ is over a finite set. Normalisation of $s$ and $\psi$ does not affect ranks; the proof uses unit vectors only for the design average.
- Quantifiers: $P$, $J$, $L$, $K$ depend on $\Phi$ (and on $\epsilon$) but not on the state; the state $s$ found in Step 4 depends on $\epsilon$, and that is harmless because only its rank is used and there are finitely many states. In fact one may fix a state that works for a sequence $\epsilon\to0$.
- Scalars. The Statement says "linear", and the proof needs complex-linear: the two functions must have bidegree $(2,2)$. An antilinear $\Phi$ is covered after replacing $\psi$ by $\bar\psi$ (the set of stabilizer states is closed under complex conjugation). A map that is only real-linear (depending on both $\psi$ and $\bar\psi$) is not covered by the Statement; see Remark 4. The card should not be read as covering it.
- No hypothesis is hidden: no norm bound on $\Phi$, no injectivity, no restriction on $a,b$ (they may exceed $N$).

## Side claims in the Description

None of these is part of the Statement.

**1. "A linear rank method ... proves at most $\chi(\psi)\ge2$." Correct.** Subadditivity gives $\chi(\psi)\ge\mathrm{rank}\,\Phi(\psi)/C$, the Statement gives a right side below $2$, and $\chi$ is an integer. The wording "at most rank $2$" is the right one (the earlier card first had "rank below 2").

**2. "The same holds for fixed-error versions such as S42000." Correct for S42000.** I could not open the card S42000 (I had no file listing and guessed the file name wrongly); I read its source, Proposition 1 of `02-flattening-note.md`: $\chi_\delta(\psi)\ge(1-\delta^2)D/C$ with $D$ orthonormal images, so $D\le\mathrm{rank}\,M(\psi)\le R<2C$ and the bound is below $2$. In general the claim holds for any fixed-error bound whose certified number is at most $\mathrm{rank}\,\Phi(\psi)/C$ with $C$ the exact maximal rank on stabilizer states. It says nothing about bounds that replace $C$ by a thresholded or norm-weighted quantity; those are not rank methods in the sense of the card.

**3. "Only the 2-design property is used, so the statement holds for any set of free states that is a projective 2-design." Correct.** Weighted designs included. Step 4 needs a design point with $\Phi_2\ne0$; a 2-design spans $\mathbb C^N$ (if all points were orthogonal to $v$, the average of $|\langle v|\varphi\rangle|^2$ would be $0$, not $1/N$). At $N=2$ the constant is attained by a 2-design (the tetrahedron, section (a)).

**4. Scope, "the largest ratio on record is $7/6$". Out of date after this review.** The diagonal map $\Phi(\psi)=\mathrm{diag}(\langle s|\psi\rangle)_s$ over all stabilizer states has $R/C=3N/(2N+1)$: $6/5$ at one qubit, $4/3$ at two, $24/17$ at three, tending to $3/2$ (section (c)). As a rank method it reads: $\chi(\psi)\ge\#\{s:\langle s|\psi\rangle\ne0\}\big/\big(\tfrac{2N+1}{3N}\#\mathrm{Stab}_n\big)$, which certifies $\chi\ge2$ for every $\psi$ orthogonal to fewer than a fraction $(N-1)/(3N)$ of the stabilizer states. "Whether the ratio can approach $2$ is open" stands, with $3/2$ in place of $7/6$ as the record. The Description is not sealed; I recommend updating this sentence.

**5. Evidence, "$C=1$ forces $R=1$ and $C=2$ forces $R\le3$, in agreement with the direct argument from vanishing minors on a 3-design". Correct, and the direct argument gives more:** $C=2$ forces $R=2$ (section (b)). "In agreement" is true in the sense of "not contradicted".

**6. Evidence, "the Schmidt flattening and the diagonal embedding have $R=C$". Correct** (section (c)).

**7. "It is the analogue for stabilizer rank of the barriers for rank methods in arithmetic complexity (Efremenko, Garg, Oliveira, Wigderson, arXiv:1710.09502)." Fair.** I opened that paper and read pages 2 to 7. Its framework is the one of this card: for a set $S$ of simple objects with span $\hat S$ and a linear map $L$ into matrices of any size, $\mu_L=\mathrm{rank}\,L(\cdot)$, and the barrier is a bound on $c=\mu_L(\hat S)/\mu_L(S)$ over all $L$ (their Theorems 1.1 and 1.2: $c\le2^dn^{\lfloor d/2\rfloor}$ for tensor rank, $c\le(d+1)\binom{n+\lfloor d/2\rfloor}{n}$ for Waring rank). S42002 is the statement $c<2$ for $S$ the stabilizer states. Their proof is different: $S$ is a parametrised family, $L(S)$ is a symbolic matrix whose symbolic rank is bounded by the maximal rank of its evaluations over a large field, and the target is then expressed through coefficients of that symbolic matrix. That argument needs a continuous family of simple objects; the stabilizer states are a finite set, and the present proof uses their second moments and operator scaling instead. So S42002 is not a consequence of their theorems, and their theorems are not a consequence of it. I know of no result in that line (including Garg, Makam, Oliveira, Wigderson, arXiv:1904.04299, whose abstract I looked up: a "numeric to symbolic" transfer for ranks of symbolic tensors) that implies S42002. I did not search further, and I cannot say the statement is new.

**8. "It explains why none of the known lower bounds on stabilizer rank is a rank argument", "closes the whole family of flattening certificates for S41800, including any port of the Majorana-matrix certificate". Reasonable as interpretation, with one caveat** (Remark 3): the barrier is for bounds of the form $\mathrm{rank}\,\Phi(\psi)/\max_s\mathrm{rank}\,\Phi(s)$ with the maximum over all stabilizer states. I did not read arXiv:2610.02172.

**9. "Connections" (S4512, S39690). Not checked;** I did not read those cards.

## Frontmatter

- `uses: [S0001]`. The proof uses only the notion of $n$-qubit stabilizer state and the 2-design property, which is proved in the proof chain (`04-referee-S42001.md`, Step 3) and cited from the literature. $\chi$ does not occur in the Statement. Correct. One could add S42001 to `uses` only if the 2-design derivation is meant to be taken from its referee file; as the card stands, with the Kueng–Gross pointer, `related` is enough.
- `proofs`: the proof file exists and contains the proof of exactly the Statement. Two `literature:` pointers in the format `ledger/README.md` allows. Gurvits, "Classical complexity and quantum entanglement", J. Comput. System Sci. 69 (2004) 448–484: the bibliographic data agree with my memory; I did not open that paper. What the card takes from it is verified above from arXiv:1511.03730 and by a direct proof. I suggest adding arXiv:1511.03730 (Propositions 2.7, 2.8, Lemma 5.2) to the pointer, since that is where the capacity argument is written out for every $\epsilon$. Kueng and Gross, arXiv:1510.02767: as in the earlier report, right as far as I know, not opened.
- `kind: theorem`, `status: proved`, `referees: []`: consistent until the coordinator attaches this report. `assumes`, `concludes` empty: right, this is not a reduction.
- `tags`: `flattening`, `barrier`, `certificate`, `2-design`, `operator-scaling`, `NORM-BASED` fit.
- `title`: accurate ("certifies stabilizer rank 3" is what is excluded).
- Proof file header: it still says "Unrefereed, not carded" and "run 7", and its To-do list asks for the carding that has happened; the card's History says run 8. Cosmetic.

## Remarks

1. **A small strengthening.** In Step 3, $\mathrm{tr}\,Q_N^2\ge\tau^2/\mathrm{rank}\,Q_N$, and $\mathrm{rank}\,Q_N=\dim\mathrm{span}\{A_k'\}=\dim\Phi_1(\mathbb C^N)\le\min(N,R^2)$. So the factor $1+1/N$ can be replaced by $1+1/\min(N,R^2)$. With integrality: $C\ge\lceil(1+1/\min(N,R^2))R/2\rceil$. Not needed for the card.

2. **Where the bound is sharp and where it is not.** For general 2-designs the constant is attained at $N=2$ (tetrahedron). For stabilizer states it is not attained at $n=1$ (the exact answer there is $C\ge5R/6$), and for $C\le2$ (and $C\le3$, if my memory of the fourth-moment structure is right) the truth is $R=C$. The best ratio I know for stabilizer states is $3N/(2N+1)<3/2$. The gap between $3/2$ and $2$ is open.

3. **What the barrier does not cover, beyond the card's Scope paragraph.** The maximum $C$ is over all $n$-qubit stabilizer states, and the proof uses that this whole set is a 2-design. If an argument first shows that a decomposition can be taken from a subfamily of stabilizer states (a normal form, product states, states with restricted support), then $C$ is a maximum over the subfamily, which need not be a 2-design, and the barrier says nothing. Example: for product stabilizer states the cut matrix has $C=1$ and $R=2^{\lfloor n/2\rfloor}$. So "no flattening certifies stabilizer rank $3$" is true for the plain method and should not be quoted against a flattening that is applied after a structural reduction. The same applies to maps on $\psi\otimes\psi'$ or on several copies (the card says this).

4. **Real-linear maps (sketch, not refereed by anyone).** If $\Phi$ is only real-linear, the natural free set is $\{cs\}$ with $|c|=1$, and $C''=\max_{c,s}\mathrm{rank}\,\Phi(cs)$. The uniform phase times the uniform stabilizer state matches the uniform measure on the real sphere $S^{2N-1}$ on all real polynomials of degree $4$ (terms of bidegree other than $(2,2)$ average to $0$ on both sides). Running Steps 1 to 5 with $d=2N$ real coordinates and $\mathbb E[x_ix_jx_kx_l]=(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/(d(d+2))$ gives a third pairing in $\mathbb EY$, $\sum_{i,j}\mathrm{tr}\big((A_i^\dagger A_j)^2\big)$, whose modulus is at most $\mathrm{tr}\,Q_a^2$. The outcome is $C''\ge(1+1/N)R/3$: the certified number is below $3$, not below $2$. I did this once and did not look for examples between $2$ and $3$. It is recorded only to make precise that the Statement is about complex-linear maps.

5. **On the brief's suspicion.** The statement is strong and the proof is one page, but the proof is the right length: after compression and scaling the map is "balanced", and for a balanced map the claim is the same second-moment computation as in S42001. The one deep input is the existence of the scaling, and in the case needed (an invertible matrix in the span) that is the original, easier case of Gurvits's theorem, with a ten-line capacity proof. I tried to break each step and the examples in (a) to (d) and could not.

## Not done

- No computation was run; everything is by hand. The counts $15$ of $60$, $765$ of $1080$ and the closed form $(2N+1)/(3N)$ were derived twice by different routes (Lagrangian intersections for $n\le3$; support counting and the $q$-binomial theorem for all $n$) and agree.
- I did not open Gurvits's 2004 paper. Step 2 was checked against arXiv:1511.03730v4 (pages listed above) and by the direct proof written in this report.
- I did not open Kueng–Gross (arXiv:1510.02767) or Zhu–Kueng–Grassl–Gross. The 3-design property (used only in section (b), not in the theorem) and the claim that no quartic vanishes on all stabilizer states are from memory; the second is flagged as unverified.
- I did not read the card S42000 itself, nor S4512, S39690, S41568, nor arXiv:2610.02172. The "Connections" paragraph and the sentences about the Majorana-matrix certificate are unchecked.
- For restricted Cayley matrices with $A\ne B$ I did not determine $C$.
- No exhaustive search at $n=2$: I did not classify the linear maps with $R>C$ there, and I do not know the largest ratio at $n=2$ (it is at least $4/3$ and, by the theorem, at most $8/5$).
- Novelty: I looked at two papers of the rank-method barrier line and found nothing that implies the statement. This is not a literature search.
- The real-linear sketch in Remark 4 is unverified.
