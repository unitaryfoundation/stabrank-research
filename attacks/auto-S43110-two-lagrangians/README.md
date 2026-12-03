# auto-S43110-two-lagrangians (agent E, run 38, 2026-12-03)

**Card.** [[S43110]] (Conj EXT_3): $\xi(v)\le Ak^3\|v\|^2$ whenever $\chi(v)\le k$. It reaches the goal S43105 through [[S43111]] → [[S43106]] → [[S43107]]. The degree window is $[1.263,3.26]$, and degree at most $3.2635$ suffices for $c_T\ge0.07$.

**Ids reserved.** S44980-S45019.

**Why this card.** [[S44860]] gives frames, hence extent bounds, of degree $3^{L-1}$ for vectors built from states with at most $L$ Lagrangians. At $L=2$ that is degree 3, right at the edge of the window. Here the $L=2$ case is sharpened to degree 2 by working sector by sector.

**Method.** Let the states come from two Lagrangians $\Lambda_1\ne\Lambda_2$, with $K=\Lambda_1\cap\Lambda_2$ and $d=n-\dim K$.
- Every state lies in one $K$-sector, and states in different sectors are orthogonal. So the Gram matrix is block diagonal over sectors.
- Inside a sector of dimension $2^d$, the two classes have $a_\sigma$ and $b_\sigma$ states with all cross overlaps $0$ or $2^{-d/2}$ ([[S44620]]).
- If $a_\sigma b_\sigma\le2^d/4$, the sector block has eigenvalues in $[\frac12,\frac32]$. Otherwise replace the sector's states by the full basis of $\Lambda_1$ there, at cost $2^d<4a_\sigma b_\sigma$.
- Total frame size at most $k+4|A||B|\le k+k^2$.

**Expected result.** HF with degree 2 for two-Lagrangian lists, and $\xi(v)\le2(k+k^2)\|v\|^2$ for every vector in such a span: EXT of degree 2 on this class. For phases with at most two classes, $\tau(V)\le2(s+s^2)$.

## 01-two-lagrangians

**Notation.** As in the proof of [[S44860]] (`attacks/auto-S43742-few-lagrangians/README.md#01-few-lagrangians`):
- $L_\phi$ is the stabilizer group modulo phases of a unit stabilizer state $\phi$;
- $\mathcal B(\Lambda)$ is the orthonormal basis of rays with $L_\phi=\Lambda$;
- $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$.

For Lagrangians $\Lambda_1\ne\Lambda_2$ put $K=\Lambda_1\cap\Lambda_2$ and $d=D(\Lambda_1,\Lambda_2)\ge1$. A *sector* is a joint eigenspace of commuting Hermitian Paulis representing a basis of $K$. There are $2^{n-d}$ sectors, each of dimension $2^d$. By Lemma 1 of that proof, every element of $\mathcal B(\Lambda_1)\cup\mathcal B(\Lambda_2)$ lies in exactly one sector, and each sector $\sigma$ is spanned by the $2^d$ elements of $\mathcal B(\Lambda_1)$ in it.

**Theorem.** Let $s_1,\dots,s_k$ be unit stabilizer states on $n$ qubits ($k\ge1$) with $|\{L_{s_1},\dots,L_{s_k}\}|\le2$. Then there is a set $U$ of unit stabilizer states with:
1. $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$;
2. $|U|\le k+k^2$;
3. all eigenvalues of the Gram matrix of $U$ in $[\frac12,\frac32]$;
4. every element of $U$ has Lagrangian $L_{s_i}$ for some $i$.

Consequently every $v\in\mathrm{span}\{s_i\}$ has $\xi(v)\le2(k+k^2)\|v\|^2\le4k^2\|v\|^2$ (NORM-BASED).

*Proof.*
- **One Lagrangian.** If all $L_{s_i}$ are equal, let $U$ be the set of distinct rays among the $s_i$. It is orthonormal and $|U|\le k$.
- **Two Lagrangians, setup.** Otherwise let $\Lambda_1\ne\Lambda_2$ be the two Lagrangians, and let $A\subseteq\mathcal B(\Lambda_1)$ and $B\subseteq\mathcal B(\Lambda_2)$ be the distinct rays of the $s_i$ with $L_{s_i}=\Lambda_1$, respectively $\Lambda_2$. Then $|A|+|B|\le k$. For a sector $\sigma$ put $A_\sigma=A\cap\sigma$, $B_\sigma=B\cap\sigma$, $a_\sigma=|A_\sigma|$ and $b_\sigma=|B_\sigma|$. Call $\sigma$ *heavy* if $a_\sigma b_\sigma>2^d/4$ and *light* otherwise. Put $U_\sigma=\mathcal B(\Lambda_1)\cap\sigma$ for heavy $\sigma$ and $U_\sigma=A_\sigma\cup B_\sigma$ for light $\sigma$. Let $U$ be the union of the $U_\sigma$ over the sectors met by $A\cup B$.
- **Item 1.** Each $s_i$ lies in some sector $\sigma$, which it meets. If $\sigma$ is light, $s_i\in U_\sigma$. If $\sigma$ is heavy, $s_i\in\sigma=\mathrm{span}\,U_\sigma$.
- **Items 2 and 4.** Item 4 holds because $U\subseteq A\cup B\cup\mathcal B(\Lambda_1)$. A heavy sector contributes $2^d<4a_\sigma b_\sigma$ elements and a light one $a_\sigma+b_\sigma$. Since the terms are nonnegative, $\sum_\sigma a_\sigma b_\sigma\le(\sum_\sigma a_\sigma)(\sum_\sigma b_\sigma)=|A||B|$. So $|U|\le\sum_\sigma(a_\sigma+b_\sigma)+4\sum_\sigma a_\sigma b_\sigma\le k+4|A||B|\le k+(|A|+|B|)^2\le k+k^2$.
- **Item 3.**
  - Elements of $U$ in different sectors are orthogonal, since they are eigenvectors with different eigenvalues of a Pauli representing an element of $K$. So the Gram matrix of $U$ is the direct sum of the Gram matrices $G_\sigma$ of the $U_\sigma$.
  - For heavy $\sigma$, $U_\sigma$ is orthonormal and $G_\sigma=I$.
  - For light $\sigma$, $A_\sigma$ and $B_\sigma$ are each orthonormal, being parts of orthonormal bases, so $G_\sigma=\begin{pmatrix}I&M\\M^*&I\end{pmatrix}$ with $M=(\langle a|b\rangle)_{a\in A_\sigma,b\in B_\sigma}$. Each entry has modulus $0$ or $2^{-d/2}$ by [[S44620]](1), since $D(L_a,L_b)=d$. So $\|M\|\le\|M\|_F\le\sqrt{a_\sigma b_\sigma}\,2^{-d/2}\le\frac12$, and the eigenvalues of $G_\sigma$ lie in $[1-\|M\|,1+\|M\|]\subseteq[\frac12,\frac32]$. The endpoints are attained: for $\{|00\rangle,|{+}{+}\rangle\}$ the sector is light with $M=(\frac12)$.
  - Rays in $A$ and $B$ are distinct, because a ray determines its Lagrangian. So $U$ is a set of distinct rays.
- **Extent.** Write $v=\sum_{u\in U}c_uu$. Then $\|c\|^2\le\|v\|^2/\lambda_{\min}\le2\|v\|^2$, and $\xi(v)\le\|c\|_1^2\le|U|\,\|c\|^2$ by the definition of extent ([[S2301]]). $\square$

**Corollary (EXT of degree 2 on two-Lagrangian vectors).** Let $v=\sum_{i\le k}c_is_i$ with unit stabilizer states $s_i$ having at most two distinct Lagrangians. Then $\xi(v)\le4k^2\|v\|^2$. So the bound of [[S43110]] holds with degree $2$ in place of $3$ for every vector that has such a decomposition of length $k$. Degree 2 lies inside the window $[1.263,3.26]$ of [[S43110]].

**Remarks.**
- *Comparison with [[S44860]].* At $L=2$, S44860 gives $|U|\le16k^3$ with Gram floor $\frac34$. The gain comes from the block-diagonal structure: the near-orthogonality test is made sector by sector, so a merge costs $4a_\sigma b_\sigma$ instead of $2^d\cdot K$. For $L\ge3$ the sectors of different pairs of Lagrangians do not refine one another, and this argument does not extend directly.
- *The construction is tight for itself.* Let $W\le\mathbb F_2^n$ with $\dim W=n/2$ ($n$ even), and take $A=\{|x\rangle:x\in W\}$ and $B=\{H^{\otimes n}|y\rangle:y\in W^\perp\}$. Then $K=0$, there is one sector, $a b=2^n$, and $U$ is a full basis of size $2^n=k^2/4$: the degree is attained up to a constant factor. That span has dimension $k-1$ and a much smaller frame: the $|x\rangle$ for $x\in W$ together with the coset states $|W+z\rangle$ for $z\notin W$, an orthonormal set of size $k-1$. (The coset state $|W\rangle$ itself is a combination of the $|x\rangle$ and must be left out.) So degree 2 is what this method gives, not a proven lower bound for frames.
- *Phases.* Under the dictionary of pull request 154 (pending, named only; a phase of class $B$ is a state with Lagrangian $\{(y,By)\}$, and conversely), item 4 makes $U$ a phase basis. That would give $\tau(V)\le2(s+s^2)$ for spans of $s$ phases with at most two classes. It is not carded here.

## Log

- 2026-12-03 claim opened.
- 2026-12-03 01-two-lagrangians written; card S44980.
- 2026-12-03 fresh-context referee (`referees.md#02-referee-s44980`): Correct with minor fixes. The required fix (the smaller frame in the $W,W^\perp$ remark was dependent; now size $k-1$ without $|W\rangle$) and optional fixes 1-4 applied. S44980 set to refereed.
