# 01-referee-S45180

Referee: fresh-context agent (not the prover), 2026-12-03. Card [[S45180]], proof `README.md#01-codimension`.

## Verdict

Correct.

## Checks

1. **Definition of $a$.** Let $M$ be the matrix of $\omega$ on bases of $K_1$ (rows) and $K_2$ (columns). Its right kernel is $K_2\cap K_1^\perp$, so $a=\mathrm{rk}\,M=\dim K_2-\dim(K_2\cap K_1^\perp)$. Row rank equals column rank, so $a$ is symmetric. For Lagrangians $a=n-\dim(\Lambda_1\cap\Lambda_2)=D$, consistent with [[S44620]](1).
2. **Lemma A.** Checked.
   - The signed generators $\tau_rP^{(2)}_r$ are independent commuting Hermitian Paulis, so $G_2\cong\mathbb F_2^{m_2}$, $-I\notin G_2$, and $\Pi_2=\prod_r\frac{I+\tau_rP_r}2=2^{-m_2}\sum_{g\in G_2}g$.
   - If $g$ anticommutes with some element of $K_1$, it anticommutes with some generator $P^{(1)}_r$. Then $g\Pi_1g^{-1}$ is the sector with that sign flipped, and $\Pi_1g\Pi_1=\Pi_1\Pi_{\sigma'}g=0$. Otherwise $g$ commutes with every $P^{(1)}_r$, and so with $\Pi_1$.
   - $G_2'$ is the subgroup over $K_2\cap K_1^\perp$, of order $2^{m_2-a}$ by item 1. $\Pi'$ is the average of an abelian group of Hermitian Paulis without $-I$, so it is a projector, and it commutes with $\Pi_1$. Hence $\Pi_1\Pi_2\Pi_1=2^{-a}\Pi'\Pi_1$ with $\Pi'\Pi_1$ a projector, and $\|\Pi_1\Pi_2\|^2=\|\Pi_1\Pi_2\Pi_1\|\in\{0,2^{-a}\}$.
   - Edge cases: $K_1=0$ gives $a=0$ and $\Pi_1=I$, fine. For $n=1$, $K_1=\langle Z\rangle$, $K_2=\langle X\rangle$: $a=1$ and $\|\,|0\rangle\langle0|\,|{+}\rangle\langle{+}|\,\|^2=1/2$.
3. **Lemma B.** Put $x_\tau=\Pi^{K_2}_\tau x$, so that $\Pi_{C_2}x=\sum_{\tau\in S_2}x_\tau$ and $\Pi_\tau x_\tau=x_\tau$. Then $\|\Pi_{C_1}\Pi_{C_2}x\|^2=\sum_{\sigma\in S_1}\|\sum_\tau\Pi_\sigma\Pi_\tau x_\tau\|^2$, by orthogonality of the $K_1$-sectors. Each inner norm is at most $\sum_\tau\|\Pi_\sigma\Pi_\tau\|\|x_\tau\|$ (triangle inequality, left implicit in the text). Cauchy–Schwarz then gives $\sum_{\sigma,\tau}\|\Pi_\sigma\Pi_\tau\|^2\cdot\|x\|^2\le s_1s_2\,2^{-a}\|x\|^2$. Correct.
4. **Lemma C.** The pullback of $\omega$ to $K_1\oplus K_2$ is $\omega(x_1,y_2)+\omega(x_2,y_1)$, since both $K_j$ are isotropic. Its matrix $\begin{pmatrix}0&M\\M^T&0\end{pmatrix}$ has rank $2a$. The kernel of the surjection onto $V=K_1+K_2$ lies in the radical, so $\omega|_V$ has rank $2a$ and $\dim R=\dim V-2a$. $R=V\cap V^\perp$ is isotropic and $V\subseteq R^\perp$, so $\dim V\le2n-\dim V+2a$, which gives $\dim V\le n+a$. Then $\dim(K_1\cap K_2)\ge(n-c_1)+(n-c_2)-(n+a)$. Correct. It is tight at $n=1$, $\langle Z\rangle,\langle X\rangle$: codimension $1=0+0+1$.
5. **Lemma D.** Take $K\subseteq K'$ and $v\in K$. A Hermitian Pauli over $v$ equals a product of the Hermitian generators of $K'$ up to a phase, and that phase is $\pm1$ because both operators are Hermitian. So the $K$-generators are constant on each $K'$-sector, which lies in one $K$-sector. The second claim follows by extending the $K$-generators by $Q_1,\dots,Q_c$ to a basis of $\Lambda$, exactly as in Lemma 1(b) of [[S44860]]. That proof uses only $K\subseteq\Lambda_1$. Sectors do not depend on the choice of generators. Correct.
6. **Start and invariants.**
   - Start: a $\Lambda_j$-sector is a ray of $\mathcal B(\Lambda_j)$. Each $s_i$ with $L_{s_i}=\Lambda_j$ is such a ray, so (I1) holds, and $\sum_js(C_j)\le k$, $\sum m=m\le L$ and $c=0$ give (I2) and (I3).
   - Merge: $K=K_1\cap K_2\subseteq K_j$, so by Lemma D each sector of $S_j$ lies in one $K$-sector. This gives $V_{C_1}+V_{C_2}\subseteq V_C$ and $s(C)\le s_1+s_2$, so (I1) and (I2) are kept. Lemma C and $a<\tau$ give $c(C)<(m_1+m_2-1)\tau$, so (I3) is kept.
   - Termination: each merge removes a class, and there are at most $m\le L$ classes at the start. At the end every pair has $a\ge\tau\ge4>0$.
7. **Size.**
   - A Lagrangian $\Lambda_C\supseteq K$ exists, and $U_C$ is an orthonormal basis of $V_C$ of stabilizer states, by Lemma D.
   - $|U|\le\sum_Cs(C)2^{c(C)}\le\sum_Cs(C)2^{(L-1)\tau}\le k(16L^2k^2)^{L-1}$, using $m(C)\le\sum m\le L$. Correct; $c(C)$ is an integer and $\tau$ need not be, which is harmless.
8. **Gram.**
   - $U_CU_C^*=\Pi_{V_C}$ and the $U_C$ are isometries, so $\|U_C^*U_{C'}\|=\|\Pi_{V_C}\Pi_{V_{C'}}\|$.
   - $\Pi_{V_C}$ is the sector sum of $S$, so Lemma B applies with $a(K,K')\ge\tau$. Distinct classes have $s+s'\le k$, so $\sqrt{ss'}\le k/2$, and $2^{-\tau/2}=1/(4Lk)$. Hence $\|G_{CC'}\|\le1/(8L)$.
   - There are at most $L$ classes, since each has $m\ge1$. Lemma 3 of [[S44860]] (block Gershgorin, checked: $\|J-I\|=m-1$) puts the spectrum in $[1-\frac{L-1}{8L},1+\frac{L-1}{8L}]\subset(7/8,9/8)$.
9. **No repeated rays.** A ray in two classes gives an entry of modulus $1>1/(8L)$ in an off-diagonal block, which contradicts the block bound; equivalently, it gives a singular $2\times2$ principal minor. So the list is a set. Correct.
10. **Extent.** $\|v\|^2=c^*Gc\ge\frac78\|c\|^2$, then $\xi(v)\le\|c\|_1^2\le|U|\|c\|^2\le\frac87|U|\|v\|^2$, by the definition of extent in [[S2301]] (min of $\|c\|_1^2$ over stabilizer decompositions). Correct.
11. **Quasi-polynomial clause.**
   - The construction run with $m$ (the number of distinct Lagrangians) in place of $L$ yields items 1 and 3, and item 2 with $m$. The bound $k(16L^2k^2)^{L-1}$ is increasing in $L$, so that $U$ also satisfies the Statement with $L$.
   - $m\le k$ gives $16m^2k^2\le(2k)^4$, so $|U|\le k(2k)^{4(m-1)}\le(2k)^{4m}\le(2k)^{4L}\le2^{4\log_2^{b+1}(2k)}$. Correct.
   - The reduction is needed: if $L>k$ (possible when $b>1$, e.g. $k=2$, $L=4$, $b=2$), the run with $\tau(L)$ gives only $k\,2^{(m-1)\tau(L)}$. See optional fix 1.
12. **Small cases.**
   - $L=1$: $U=\{s_i\}$ deduplicated, orthonormal, $|U|\le k$.
   - $n=1$, $s=(|0\rangle,|{+}\rangle)$, $k=L=2$: $\tau=8>a=1$, so the classes merge into $K=0$, $c=1$, $s=1$. Then $U=\{|0\rangle,|1\rangle\}$, and $2\le2\cdot256$.
   - $n=2$, $\Lambda_1=\langle Z_1,Z_2\rangle$, $\Lambda_2=\langle Z_1,X_2\rangle$: $a=1$, $K=\langle Z_1\rangle$, codimension $1\le\tau$, with frame the $\Lambda_1$-basis on the touched $Z_1$-sectors. Consistent.
13. **Statement versus proof.** Items 1–3 and both consequences are those proved, with $U$ taken as in item 11. `uses` is adequate.
14. **Description.**
   - The exponent is $(16L^2)^{L-1}k^{2L-1}$, so it is $2L-1$ against $3^{L-1}$, and $L=2$ gives $k^3$ for both. Correct.
   - HF_qp: with $b=a-1$, $|U|\le2^{4\log_2^a(2k)}$ and $\lambda_{\min}>7/8\ge2^{-4\log_2^a(2k)}$, so $A=4$ holds for every real $a\ge1$. The comparison with $1+\log_3\log_2(2k)$ matches the Corollary of [[S44860]]. Correct.
   - Block-$X$ example: $\Lambda_j=\langle Z_i\,(i\notin B_j),X_i\,(i\in B_j)\rangle$ with disjoint blocks. Then $\Lambda_i\cap\Lambda_j=\langle Z_l:l\notin B_i\cup B_j\rangle$, so $D=2t$. The intersection of all $m$ has dimension $n-mt$, so codimension $mt$. Inside the merge scheme, the merged code $\langle Z_l:l\notin B_1\cup B_2\rangle$ has pairing rank $t$ with $\Lambda_3$, so Lemma C is tight there. Correct.
   - The claim that these lists are block-product (in fact product, of $Z$- and $X$-basis letters) and that [[S44100]] covers them was not checked against S44100. It is a remark only.


## Required fixes

None.

## Optional fixes

1. *Proof, Consequences.* The Statement's last sentence speaks of the same $U$ as items 1–3. Say once, at the start of the proof, that the construction is run with $m=|\{L_{s_i}\}|\le\min(L,k)$ in place of $L$. Monotonicity in $L$ gives item 2 for $L$, and the same $U$ then satisfies the quasi-polynomial clause. As written, "we may assume $L\le k$" appears only after $U$ has been built with $\tau=\tau(L)$.
2. *Description.* "a class built from $m$ Lagrangians has codimension below $(m-1)\log_2(16L^2k^2)$" fails at $m=1$, where it is $0$. Write "at most", which matches (I3).
3. *Lemma B.* Insert the triangle-inequality step $\|\sum_\tau\Pi_\sigma\Pi_\tau x_\tau\|\le\sum_\tau\|\Pi_\sigma\Pi_\tau\|\|x_\tau\|$ before Cauchy–Schwarz.
4. *Lemma A.* Add the half-line explaining why "anticommutes with some element of $K_1$" gives a different sector: $g$ then anticommutes with some generator $P^{(1)}_r$ and flips that sign.
5. *Last paragraph.* State that the blocks $B_j$ are disjoint and that $mt\le n$. Optionally add the $n=1$ example ($\langle Z\rangle,\langle X\rangle$), which shows Lemma C is tight.
