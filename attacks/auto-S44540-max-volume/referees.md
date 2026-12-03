# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s45380

## Referee report: S45380 and S45381

Referee: fresh-context referee (not the prover), 2026-12-03.

### Verdict

- S45380: **Correct.** No required fixes.
- S45381: **Correct.** No required fixes.

Both follow from the proof in `README.md#01-max-volume`, which I re-derived step by step. The optional fixes below are about wording and could go into the Description or History.

### Checked

**Setting.** $S(W)$ is finite: there are finitely many stabilizer rays on $n$ qubits. It spans $W$ because $W$ is spanned by unit stabilizer states, and each of them is a phase times an element of $S(W)$. So at least one basis from $S(W)$ exists, the set of such bases is finite, and both $B^\star$ and $\lambda_{\rm in}(W)$ exist. Ties in $\det G_B$ do not matter: any maximiser works. $F_W$ and $\xi_W$ do not depend on which phase representatives are chosen, so $F_W$ in S45380 is the $F_W$ of S44540, and $\xi_W$ is the $\xi_W$ of S44541.

**$F(W)$ is attained and positive.** $F_W$ is a maximum of finitely many continuous functions, so it attains its minimum on the compact unit sphere of $W$. For every unit $u\in W$, $F_W(u)>0$: otherwise $u\perp S(W)$, which spans $W$, so $u=0$. So $F(W)>0$, and $1/F(W)$ in part (2) makes sense. The proof uses this but does not say it (optional fix 1).

**Step 1 (Cramer), part (1).** $B'=B^\star M$, with $M=I$ except that column $j$ is $\beta$. So $b'_j=\sum_i\beta_ib^\star_i=s$ and $b'_i=b^\star_i$ for $i\ne j$. Then $G_{B'}=M^*G_{B^\star}M$ and $\det M=\beta_j$, so $\det G_{B'}=|\beta_j|^2\det G_{B^\star}$. If $\beta_j\ne0$, $M$ is invertible, so $B'$ is a basis of $W$ made of elements of $S(W)$. Maximality and $\det G_{B^\star}>0$ then give $|\beta_j|\le1$. If $\beta_j=0$ there is nothing to show. If $s$ equals some $b^\star_i$ with $i\ne j$, then $\beta_j=0$, so no list with a repeated vector is ever compared. The bound does not depend on phases, so it holds for every unit stabilizer state in $W$. Part (1) is correct.

**Step 2, part (2).** Lemma 1 of S44541 is stated for any finite-dimensional $E$ and any finite spanning set $X$ of unit vectors. Here it is applied with $E=W$ and $X=S(W)$, so the dual vector already lies in $W$ and nothing needs to be restricted. (By the "Direct form" remark of S44541, a dual vector taken in the whole space only acts through $P_W\omega$ anyway.)
- The maximum over $\omega$ is attained: the ratio is invariant under scaling, continuous on the unit sphere of $W$, and its denominator is positive there.
- Upper bound: for unit $\omega\in W$ the squared ratio is $|\langle\omega|v\rangle|^2/F_W(\omega)\le\|v\|^2/F(W)$.
- Lower bound: taking $v=\omega=u$, where $u$ attains $F(W)$, gives $\xi_W(u)\ge1/F(W)$. The same bound also follows from the $(\Leftarrow)$ step of Theorem 2 of S44541: $\xi_W(u)\ge1/F_W(u)$.
- So $X(W)=1/F(W)$, and the supremum defining $X(W)$ is attained at $u$. Part (2) is correct.

**Step 3, lower bound in part (3).** Write $v=\sum_ja_jb^\star_j$ with $a\ne0$ and scale so that $\|v\|=1$. A decomposition $v=\sum_sc_ss$ over $S(W)$ with $(\sum|c_s|)^2=\xi_W(v)\le X(W)$ exists, since the minimum is attained (Lemma 1's proof). Attainment is not even needed: a decomposition within $\varepsilon$ of the minimum, with $\varepsilon\to0$, gives the same bound.
- Expanding each $s$ in $B^\star$ gives $v=\sum_j(\sum_sc_s\beta_{s,j})b^\star_j$. Coordinates in a basis are unique, so $a_j=\sum_sc_s\beta_{s,j}$.
- By part (1), $|a_j|\le\sum_s|c_s|\le\sqrt{X(W)}$, so $\|a\|_2^2\le d\,X(W)$. This is where the factor $d$ enters.
- Since $a^*G_{B^\star}a=\|v\|^2$, homogeneity gives $a^*Ga\ge\|a\|^2/(dX(W))$ for every $a$. So $\lambda_{\min}(G_{B^\star})\ge1/(dX(W))=F(W)/d$.

The middle inequality of (3) holds by the definition of $\lambda_{\rm in}$.

**Step 4, upper bound in part (3).** Take $G_{ji}=\langle b_j|b_i\rangle$ and $u=\sum_ic_ib_i$. Then $\langle b_j|u\rangle=(Gc)_j$, and $\|Gc\|^2=c^*G^2c$ because $G$ is Hermitian. $G^{1/2}$ commutes with $G$, and $G\succeq\lambda I$, so $G^2-\lambda G=G^{1/2}(G-\lambda I)G^{1/2}\succeq0$. So $\sum_j|\langle b_j|u\rangle|^2\ge\lambda\,c^*Gc=\lambda$, some $j$ has $|\langle b_j|u\rangle|^2\ge\lambda/d$, and $b_j\in S(W)$. This gives $F(W)\ge\lambda_{\min}(G_B)/d$ for every basis $B$ from $S(W)$, and so $\lambda_{\rm in}(W)\le dF(W)$. Correct. This step is the per-span form of S44542, recorded there as a referee remark.

**S45381.** Assume IN-FID holds with $(A,C)$. Let $n$ be any number of qubits, let $\phi_1,\dots,\phi_k$ be any list (dependent, or with repeats, allowed; $k\ge1$), and let $W$ be its span. IN-FID applies to this very list, so $F_W(u)\ge A^{-1}k^{-C}$ for every unit $u$, hence $F(W)\ge A^{-1}k^{-C}$. Since $d\le k$, S45380(3) gives $\lambda_{\min}(G_{B^\star})\ge F(W)/d\ge A^{-1}k^{-C}/k=A^{-1}k^{-(C+1)}$. $B^\star$ consists of unit stabilizer states lying in $W$ and is a basis of $W$. The constants $(A,C+1)$ satisfy $A\ge1$ and $C+1\ge0$, as S43822 requires. In S43822, $V$ "spanned by $k$ stabilizer states" is the same as being spanned by $k$ unit stabilizer states, since rescaling does not change the span. Case $k=1$: $B^\star=(\phi_1)$ and $G=(1)$. The Statement, constants included, follows.

**Novelty against S44541, S44542 and S44543.**
- Part (2) is implicit in the proof of Theorem 2 of S44541: its two directions, read for one span, are $\xi_W\le\|v\|^2/F(W)$ and $\xi_W(u)\ge1/F_W(u)$. The equality is not stated there.
- The upper bound in (3) is the remark on S44542.
- S44543 gives $\lambda^{-1}\le\rho\le k\lambda^{-1}$ only for closed independent lists. With $\rho=X=1/F$, that reads $F\le\lambda\le kF$.
- What is new: part (1), the lower bound $\lambda_{\min}(G_{B^\star})\ge F/d$ on arbitrary spans, and hence S45381, the direction IN-FID $\Rightarrow$ IN-SPAN on every span. Nothing in S44541, S44542 or S44543 gives an in-span basis with a good Gram matrix on spans that hold more stabilizer states than a basis. The cards are not duplicates.

### Required fixes

None.

### Optional fixes

1. In the Setting, say in one line why $F(W)>0$. $S(W)$ spans $W$, so $F_W(u)>0$ for every unit $u$, and the minimum over the compact unit sphere is attained. Part (2) divides by $F(W)$.
2. Step 3 does not need the in-span extent to be attained. A decomposition within $\varepsilon$ of the minimum gives the same bound. The citation "[[S44541]] History" can stay, or be replaced by Lemma 1's own proof (the minimum exists).
3. Step 3 proves the slightly sharper bound $\lambda_{\min}(G_{B^\star})\ge F(W)/\max_{s\in S(W)}\|\beta_s\|_2^2$, because $\|a\|_2\le\sum_s|c_s|\,\|\beta_s\|_2$. On closed independent lists every $\beta_s$ is a phase times a unit coordinate vector, so this recovers $\lambda\ge F$ from S44543. Whether the factor $d$ is needed in general is open. Hand test (b) below shows that the upper bound $\lambda_{\rm in}\le dF$ is attained.
4. The Description of S45380 says "IN-FID is a lower bound on the inradius". It would be more exact to say: the inradius of the absolutely convex hull of $S(W)$ inside $W$ is exactly $\sqrt{F(W)}$, so IN-FID is a lower bound $A^{-1/2}k^{-C/2}$ on that inradius.

### Hand tests

**(a) $W=\mathbb C^2$, one qubit, $d=2$.** $S(W)=\{|0\rangle,|1\rangle,|\pm\rangle,|\pm i\rangle\}$.
- Use Bloch vectors: $|\langle s|u\rangle|^2=(1+r_s\cdot r_u)/2$ with $r_s\in\{\pm e_x,\pm e_y,\pm e_z\}$. So $F_W(u)=(1+\max(|x|,|y|,|z|))/2$, which is smallest at $r_u=(1,1,1)/\sqrt3$. That gives $F(W)=(1+1/\sqrt3)/2\approx0.7887$.
- $X(W)=1/F(W)=2\sqrt3/(\sqrt3+1)=3-\sqrt3\approx1.268$. This is the known stabilizer extent of the single-qubit face (F-type) state, and $\xi_W=\xi$ here since $W$ is the whole space. So $X=1/F$ checks.
- Gram determinants: $1-|\langle s|t\rangle|^2$, which is $1$ for an orthogonal pair and $1/2$ for any other pair. So $B^\star$ is an orthonormal pair, for example $(|0\rangle,|1\rangle)$, and $\lambda_{\min}(G_{B^\star})=1=\lambda_{\rm in}(W)$. No basis does better, since $\lambda_{\min}\le\mathrm{tr}\,G/d=1$.
- Part (1): in the basis $(|0\rangle,|1\rangle)$ the coordinates of $|\pm\rangle$ and $|\pm i\rangle$ have modulus $1/\sqrt2\le1$. The same holds for the other orthonormal pairs by symmetry.
- Part (3): $F/2\approx0.394\le1\le1\le2F\approx1.577$. Holds.

**(b) $W=\mathrm{span}(|000\rangle,|{+}{+}{+}\rangle)$, $d=2$, $t=\langle000|{+}{+}{+}\rangle=2^{-3/2}$.**
- $S(W)$ has exactly these two rays. A vector $a|000\rangle+b|{+}{+}{+}\rangle$ with $ab\ne0$ has amplitude $b/2^{3/2}$ on the seven nonzero strings.
  - If $a+b/2^{3/2}=0$, its support has size $7$, which is not a power of $2$.
  - Otherwise its support is full. A full-support stabilizer state has amplitudes of equal modulus. Up to a global phase, its phase function would then be $g(0)=1$ and $g(x)=\omega$ for $x\ne0$, with $|\omega|=1$ and $\omega\ne1$ (because $a\ne0$).
  - Write $g=i^{q}$ with $q(x)=\sum a_ix_i+2\sum b_{ij}x_ix_j$. Then $g(e_1+e_2)=\omega^2(-1)^{b_{12}}=\omega$, so $\omega=\pm1$, hence $\omega=-1$ and $b_{12}=1$, and likewise $b_{13}=b_{23}=1$. Then $g(e_1+e_2+e_3)=\omega^3(-1)^{3}=1\ne\omega$, a contradiction. So the list is closed.
- $B^\star=(|000\rangle,|{+}{+}{+}\rangle)$ is the only basis. $G=\begin{pmatrix}1&t\\t&1\end{pmatrix}$, so $\lambda_{\min}=\lambda_{\rm in}=1-t\approx0.6464$. Part (1) is trivial here.
- $F(W)$: the two states sit on the Bloch sphere of $W$ with $r_a\cdot r_b=2|t|^2-1=-3/4$. The max of the two fidelities is smallest at $r=-(r_a+r_b)/|r_a+r_b|$, which gives $r\cdot r_a=-(1/4)/\sqrt{1/2}=-2^{-3/2}=-t$. So $F(W)=(1-t)/2\approx0.3232$, attained at $u=(|000\rangle-|{+}{+}{+}\rangle)/\sqrt{2-2t}$. Directly: $\langle000|u\rangle^2=(1-t)^2/(2-2t)=(1-t)/2$.
- $X(W)$: by Theorem 5 of S44541's notes, $X=\rho=\max_c\|c\|_1^2/c^*Gc$. With $c=(1,re^{i\theta})$ the ratio is $(1+r)^2/(1+r^2+2rt\cos\theta)$. Take $\cos\theta=-1$. The result is invariant under $r\mapsto1/r$ and is $1$ at $r=0$ and as $r\to\infty$, so it is largest at $r=1$, where it equals $4/(2-2t)=2/(1-t)\approx3.094=1/F(W)$. So $X=1/F$ checks.
- Part (3): $F/2=(1-t)/4\approx0.1616\le1-t=\lambda_{\min}=\lambda_{\rm in}\le2F=1-t$. The upper bound $\lambda_{\rm in}\le dF$ holds with **equality**. It is sharp, and the hand test is consistent with it.
- Against S44543: $F\le\lambda\le kF$ reads $0.323\le0.646\le0.646$. Holds.
