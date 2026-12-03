# auto-S43742-tree-lists: product lists as families of subcubes

Owner's session, 2026-12-03. Working notes. Nothing here is carded, claimed or refereed.
Pull request 153 (agent B) holds an open claim on S43822 for product lists (in-span product bases). These notes are about frames that may leave the span (the form of HF, S43742) and about a reduction; they do not search for in-span bases.

Target: polynomial rank-extent for product stabilizer lists with dependent rays on a qubit, the smallest class where S42120 is open (S44100 gives $2^{O(\log^2k)}$, S44580 shows that sublists fail).

## 1. Dictionary

Fix on each qubit $j$ the basis $|0\rangle,|1\rangle$ and a third stabilizer ray $a_j=(|0\rangle+i^{c_j}|1\rangle)/\sqrt2$, $c_j\in\mathbb Z_4$. A word over the alphabet $\{|0\rangle,|1\rangle,a_j\}$ is the unit vector
$$\phi_Q=|Q|^{-1/2}\,1_Q\,\chi,\qquad\chi(y)=\prod_ji^{c_jy_j},$$
where $Q\subseteq\mathbb F_2^n$ is the subcube that fixes $y_j$ where the letter is $|0\rangle$ or $|1\rangle$ and is free where it is $a_j$. Multiplication by $\chi$ is a diagonal Clifford, so one may take $\chi=1$. Every three-ray alphabet that contains an orthogonal pair has this form after a one-qubit Clifford. So:

> a product list over such alphabets is a family of $k$ subcubes of $\mathbb F_2^n$, and its span is the span of their indicators.

With all six rays a word is a subcube with its own $\mathbb Z_4$ product character on the free coordinates. That case, and the alphabets of three mutually unbiased rays, are not treated here.

A family of subcubes is *laminar* if any two members are disjoint or nested. It is a *tree family* if all members are nodes of one decision tree on the bits (a node is the subcube fixed by the queries on its path). Tree families are laminar. The three subcubes $\{y_1=1,y_2=0\}$, $\{y_2=1,y_3=0\}$, $\{y_3=1,y_1=0\}$ are laminar and not a tree family.

## 2. Lemma A (Gram floor of a laminar family)

Let $\mathcal F$ be a finite laminar family of sets of positive finite measure. For $D\in\mathcal F$ its children are the maximal members properly inside $D$, and $\mathrm{reg}(D)$ is $D$ minus its children. If $|\mathrm{reg}(D)|\ge\theta|D|$ for every $D$, the Gram matrix of the unit vectors $|D|^{-1/2}1_D$ has least eigenvalue at least $\theta/(4-2\theta)$.

Proof. Let $g=\sum_Da_D|D|^{-1/2}1_D$. On $\mathrm{reg}(D)$ the function $g$ equals $b_D=\sum_{C\supseteq D}a_C|C|^{-1/2}$, the regions are disjoint, and $g=0$ elsewhere. So $\|g\|^2=\sum_D|\mathrm{reg}(D)||b_D|^2\ge\theta\sum_D|D||b_D|^2$. With $p(D)$ the parent and $b_{p(D)}=0$ for maximal $D$, $a_D=|D|^{1/2}(b_D-b_{p(D)})$, so
$$\sum_D|a_D|^2\le2\sum_D|D||b_D|^2+2\sum_P|b_P|^2\sum_{p(D)=P}|D|\le(4-2\theta)\sum_D|D||b_D|^2,$$
because the children of $P$ are disjoint and cover at most $(1-\theta)|P|$. Hence $\|g\|^2\ge\frac\theta{4-2\theta}\sum|a_D|^2$. $\square$

So a laminar list is well conditioned unless some member is almost tiled by its children. That is the only obstruction, and it is the situation of S44580.

## 3. Theorem C (tree families have linear frames)

Let $U$ be $k$ nodes of a decision tree $\mathcal T$ on $n$ bits, and $V=\mathrm{span}\{\phi_{Q_u}:u\in U\}$. There is a set $N$ of at most $4k-2$ nodes of $\mathcal T$ with $V\subseteq\mathrm{span}\{\phi_{Q_d}:d\in N\}$ whose Gram matrix has least eigenvalue at least $\frac16$. Consequently $\xi(v)\le6(4k-2)\|v\|^2<24k\,\|v\|^2$ for every $v\in V$, and $\tau_{\rm stab}(V)<24k$, for every $n$.

Construction. Let $M\supseteq U$ be the closure of $U$ under lowest common ancestors, $|M|\le2k-1$. For $x\in M$ let $p(x)$ be its nearest proper ancestor in $M$. A node of $M$ has at most two $M$-children, one below each of its two $\mathcal T$-children (two below the same child would have their common ancestor in $M$ between). Let $M_2$ be the nodes of $M$ with two $M$-children. For $x\in M$ with a parent, $\mathrm{top}(x)$ is the $\mathcal T$-child of $p(x)$ on the path to $x$, so $Q_{\mathrm{top}(x)}$ is a half of $Q_{p(x)}$ and contains $Q_x$. Put
$$N=\{x\in M:x\notin M_2\}\ \cup\ \{\mathrm{top}(x):x\in M\text{ has a parent, }\mathrm{top}(x)\notin M_2\}.$$

Span. For $x\in M_2$ with $M$-children $x_1,x_2$, $1_{Q_x}=1_{Q_{\mathrm{top}(x_1)}}+1_{Q_{\mathrm{top}(x_2)}}$. Each top is in $N$, or it lies in $M_2$ and then equals $x_i$. Induction from the bottom of $M$ puts every $1_{Q_x}$, $x\in M$, in the span of $N$.

Floor. $N$ is laminar, and $\theta\ge\frac12$:
- $d=\mathrm{top}(x)\ne x$. Every node of $M$ below $d$ is below or equal to $x$ (otherwise its common ancestor with $x$ would be a node of $M$ strictly between $p(x)$ and $x$). So every member of $N$ properly inside $Q_d$ is inside $Q_x$, and $|Q_x|\le\frac12|Q_d|$.
- $d=x\in M\setminus M_2$. With no $M$-child, nothing of $N$ lies below. With one $M$-child $y$, everything of $N$ below lies in $Q_{\mathrm{top}(y)}$, a half of $Q_x$.

Lemma A with $\theta=\frac12$ gives $\frac16$. Size: $|N|\le|M|+|M|-1\le4k-3$. Extent: $v=\sum_{d\in N}a_d\phi_{Q_d}$ with $\|a\|_2^2\le6\|v\|^2$ and $\xi(v)\le\|a\|_1^2\le|N|\|a\|_2^2$. $\square$

The frame is not inside $V$ in general. The lists $e_j$ of S44580 are nodes of a caterpillar tree, so the theorem covers them, with a frame of at most $4N-2$ states where S44580 has the $N$ states $f_j$ with floor $3-2\sqrt2$.

Check: `check_tree_frame.py` (run as in `scripts/README-MEMORY.md`). On 400 random trees with $n\le9$, $k\le14$ and random characters: least frame eigenvalue $0.184$, $|N|/k\le2.34$, every $u\in U$ in the span, and independent lists themselves reach $0.039$. On 400 random laminar families the ratio of $\lambda_{\min}$ to the bound of Lemma A is at least $1.35$.

## 4. Proposition B (laminar lists are the hitting-formula problem)

A *hitting family* is a set of $c$ pairwise disjoint subcubes $Q_1,\dots,Q_c$ of a cube $Q$. Its zero set is $Z=Q\setminus\bigcup Q_i$, the solution set inside $Q$ of a CNF in which every two clauses clash (a hitting formula; $1-1_Z$ is an unambiguous DNF). Let $v_Z=|Z|^{-1/2}1_Z$ and
$$E(c)=\sup\ \xi(v_Z)\quad\text{over all }n\text{ and all hitting families of at most }c\text{ subcubes with }Z\ne\emptyset.$$
Let $S_{\rm lam}(k)$ be the supremum of $\xi(v)/\|v\|^2$ over spans of laminar lists of $k$ subcube states. Then
$$E(c)\le S_{\rm lam}(c+1),\qquad S_{\rm lam}(k)\le k\max_{c<k}E(c).$$

Proof. $v_Z$ lies in the span of the laminar list $Q,Q_1,\dots,Q_c$. Conversely, for a laminar list $v=\sum_ug_u1_{\mathrm{reg}(u)}$ over the nonempty regions, each region is the zero set of the hitting family of the children of $Q_u$, $c_u$ of them, and the regions are orthogonal. Since $\sqrt\xi$ is a norm, $\sqrt{\xi(v)}\le\sum_u|g_u||\mathrm{reg}(u)|^{1/2}\sqrt{E(c_u)}\le(\sum_uE(c_u))^{1/2}\|v\|$. $\square$

So for laminar lists polynomial rank-extent is exactly: $E(c)\le Ac^C$.

What is known about $E(c)$, with $\zeta=|Z|/|Q|$ the density of zeros:
1. $E(c)\le2^{O(\log^2c)}$, by S44100 on the $c+1$ product states.
2. Signed bound: $1_Z=1_Q-\sum1_{Q_i}$ gives $\xi(v_Z)\le(1+\sqrt c)^2/\zeta$. So only almost tiled cubes matter.
3. Tree families: $\xi(v_Z)\le24c+12$ (Theorem C).
4. Covers: if $Z$ is covered by $L$ disjoint subcubes $A_l$, each meeting $Z$, then applying 2 in each gives $\xi(v_Z)\le(1+\sqrt c)^2L\sum_l|A_l|/|Z|$. So $E$ is polynomial if zero sets always have a cover by polynomially many disjoint subcubes of total volume polynomial in $|Z|$.
5. Balance: with $\alpha_j^b$ the total density of the $Q_i$ that fix $y_j=b$, the zero density of the half $\{y_j=b\}$ is $\zeta+\alpha_j^{1-b}-\alpha_j^b\ge0$, so $|\alpha_j^0-\alpha_j^1|\le\zeta$.
6. A zero $z$ has at most $c$ neighbours in $Q\setminus Z$: a subcube $Q_i$ containing $z\oplus e_j$ fixes $y_j$, so it contains no other neighbour of $z$. With the edge-isoperimetric inequality in $Q$, $\zeta\ge2^{-c}$.

## 5. Question HIT

Is $E(c)$ polynomial in $c$?

- Yes gives polynomial rank-extent for every laminar product list. It does not give general product lists: an arbitrary family of $k$ subcubes has up to $2^k$ cells and is not reduced to laminar families here.
- No refutes S42120 (hence HF S43742 and IN-SPAN S43822) with product states, and puts the truth for product lists at the quasi-polynomial scale of S44100. It would not touch the goal, which needs only $2^{O(k^\gamma)}$, $\gamma<\frac12$ (HF$_{\rm qp}$, S44101).

Literature to read, from abstracts only:
- Balodis, Ben-David, Göös, Jain, Kothari, arXiv:2102.08348: an unambiguous $k$-DNF that needs CNF width $\tilde\Omega(k^2)$. This is about exact monochromatic subcubes inside $Z$. It bears on orthonormal product frames, not on extent, which may use signed sums (item 2) and stabilizer states that are not products.
- Filmus, Hirsch, Riazanov, Smal, Vinyals, arXiv:2302.06241 (hitting formulas, quasi-polynomial proofs) and Filmus et al., arXiv:2212.14685 (irreducible subcube partitions, the almost tiled cubes of item 2).

Status after Sections 6 and 7: the fidelity half of HIT is true (Theorem D), so no counterexample can be certified by stabilizer fidelity. The extent half is open.

## 6. The Fourier side: product fidelity is polynomial

Notation. For $R\subseteq[n]$ let $P_R$ be the orthogonal projection onto functions of $y_R$ (conditional expectation; in qubit terms the identity on the qubits of $R$ and $|{+}\rangle\langle{+}|$ on the others). Its range has the orthonormal basis $\phi_{A}$, $A$ running over the $2^{|R|}$ subcubes that fix exactly $R$, and it is the Fourier multiplier $1[\mathrm{supp}\,\xi\subseteq R]$. The $P_R$ commute and $P_RP_S=P_{R\cap S}$. For a subcube $T$ write $R_T$ for its fixed set; $1_T$ lies in the range of $P_{R_T}$.

**Lemma F (frame inequality).** Let $v$ be in the span of the indicators of subcubes with fixed sets $R_1,\dots,R_k$. Then $\sum_i\|P_{R_i}v\|^2\ge\|v\|^2$.

Proof. $\hat v$ is supported on $\bigcup_i\{\xi:\mathrm{supp}\,\xi\subseteq R_i\}$, and $\sum_i\|P_{R_i}v\|^2=\sum_\xi|\hat v(\xi)|^2\,\#\{i:\mathrm{supp}\,\xi\subseteq R_i\}$ in the normalised Fourier basis. $\square$

**Lemma P (positivity).** If $g\ge0$ pointwise then $P_Rg\ge0$, $\|P_Rg\|_1=\|g\|_1$, and $\sqrt{\xi(P_Rg)}\le\|g\|_1\,2^{-(n-|R|)/2}$. In particular $\xi(P_Rv_Z)\le|Z|/|A|$ for a set $Z$, with $|A|=2^{n-|R|}$.

Proof. $P_Rg=\sum_A|A|^{-1/2}\langle g,1_A\rangle\,\phi_A$ with nonnegative coefficients of sum $\|g\|_1|A|^{-1/2}$. $\square$

**Theorem D.** Let $T_1,\dots,T_c$ ($c\ge1$) be pairwise disjoint subcubes of $\mathbb F_2^n$ with nonempty zero set $Z$. There is a subcube $A$ with
$$|A|>\frac{|Z|}{4c^2},\qquad|Z\cap A|\ge\frac{|A|}{4c},\qquad\text{so}\qquad F_{\rm prod}(v_Z)\ge|\langle v_Z,\phi_A\rangle|^2=\frac{|Z\cap A|^2}{|A||Z|}>\frac1{64c^4}.$$
Unless $A$ is the whole cube, $A$ fixes exactly the coordinates of one of the tiles.

Proof. Call $T_i$ narrow if $|T_i|>|Z|/(4c^2)$, let $W$ be the union of the other tiles, $|W|\le|Z|/(4c)$, and $Z'=Z\cup W$. If no tile is narrow, $A=\mathbb F_2^n$ works. Otherwise $1_{Z'}=1-\sum_{\rm narrow}1_{T_i}$, so by Lemma F some narrow $i$ has $\|P_{R_i}1_{Z'}\|^2\ge|Z'|/c$. With $N_p,M_p$ the numbers of points of $Z,W$ in the $p$-th subcube fixing $R_i$ (each of size $|A|=|T_i|$) this reads $\sum_p(N_p+M_p)^2\ge|A||Z|/c$. Since $\sum_pM_p^2\le|A||W|\le|A||Z|/(4c)$, the triangle inequality gives $\sum_pN_p^2\ge|A||Z|/(4c)$, and $\sum_pN_p^2\le|Z|\max_pN_p$. $\square$

Remarks.
- Without the trimming the proof gives $\sum_i\delta_i\ge1$, where $\delta_i$ is the largest density of $Z$ in a subcube fixing exactly $R_{T_i}$.
- The statement is hereditary: for a subcube $B$, $Z\cap B$ is the zero set of at most $c$ disjoint subcubes of $B$.
- Disjointness is used only through $1_Z\in\mathrm{span}\{1,1_{T_i}\}$ and $1_W\ge0$. Positivity of $v_Z$ is essential: for a general vector of the span, Lemma F gives a large junta projection and no large coefficient.
- Since $\xi\ge1/F$, a counterexample to HIT cannot be certified by fidelity. Since $F\ge F_{\rm prod}$, zero sets are never spread in the additive sense either.

**Proposition E (intersection lattice).** Let $\mathcal L$ be the family of all intersections of the $R_{T_i}$, and $\mu$ the solution of $\sum_{R\in\mathcal L,R\supseteq L}\mu_R=1$ for all $L\in\mathcal L$. Then $1_Z=\sum_{R\in\mathcal L}\mu_RP_R1_Z$ and, by Lemma P,
$$\sqrt{\xi(v_Z)}\le\sum_{R\in\mathcal L}|\mu_R|\,2^{(|R|-\Lambda)/2},\qquad\Lambda=\log_2(1/\zeta).$$
Sets $R$ much smaller than $\Lambda$ cost nothing. Tiles with $|T_i|\le|Z|/c^2$ can be removed first at total cost $1$ in $\sqrt\xi$, so all $|R|<\Lambda+2\log_2c$.

**Proposition G (few multiplicities).** Let $m(S)=\#\{i:R_{T_i}\supseteq S\}$ and let $s$ be the number of distinct values of $m$ on the sets $S$ contained in some $R_{T_i}$. After the same removal of small tiles, $\xi(v_Z)\le9c^2(1+c)^{2s}$.

Proof sketch. $K=\frac1c\sum_iP_{R_i}$ preserves positivity and the $\ell_1$ norm, and $\sqrt{\xi(Kg)}\le\|g\|_1\max_i|T_i|^{-1/2}$ for $g\ge0$. On the span, $K$ has the eigenvalues $\lambda_j=m_j/c$, so $q(K)1_Z=1_Z$ for $q(t)=1-\prod_j(1-t/\lambda_j)$, a polynomial without constant term whose coefficients have absolute sum at most $(1+c)^s$. $\square$

Barrier for this method. With many multiplicities one needs a polynomial $q$ with $q(0)=0$, $q\approx1$ on $[1/c,1]$ and small coefficient sum $B$. Then $|q|\le B$ on the unit disc, and the two-constants theorem with the harmonic measure of the slit $[1/c,1]$ seen from $0$ (which misses the circle with probability of order $c^{-1/2}$) forces $\log B\gtrsim\sqrt c$. So operator calculus in $K$ alone cannot beat $2^{O(\sqrt c)}$. This is an argument sketched here, not written out.

Checks: `check_fourier.py`. On the Paley tiling of Section 7 and on 494 random families of disjoint subcubes with $n\le8$ (exact arithmetic): Lemma F, $\sum_i\delta_i\ge1$ (least value $1.000$), Theorem D, the identity of Proposition E pointwise, and the identity $\prod_j(1-K/\lambda_j)1_Z=0$ (up to 16 multiplicities). The least value of $c\,F_{\rm prod}$ seen is $0.75$.

## 7. Structure and examples

**Boundary tournaments.** For a zero $z$ let $J(z)$ be the directions $j$ with $z\oplus e_j\notin Z$ and $T_j(z)$ the tile containing $z\oplus e_j$. These tiles are distinct, each fixes $y_j$ against $z$ and agrees with $z$ on its other fixed coordinates, and for $j\ne l$ in $J(z)$ either $T_j(z)$ fixes $l$ or $T_l(z)$ fixes $j$ (otherwise both contain $z\oplus e_j\oplus e_l$). So at most $2w-1$ tiles adjacent to $z$ have width at most $w$. For tree families the tournament is transitive. Theorem D made the bound I first derived from this (quasi-polynomial, governed by the domination number of the tournaments) unnecessary.

**Slices.** $Z=\{|y|=w\}$ needs exactly $c=\binom n{w+1}+\binom n{w-1}$ tiles: a tile that avoids $Z$ fixes at least $w+1$ ones or at least $n-w+1$ zeros, and then contains at most one point of weight $w+1$, respectively $w-1$; the tiles "first $w+1$ ones" and "first $n-w+1$ zeros" attain it. Here $1/F_{\rm prod}\le|Z|\le c$, although all cut ranks of $1_Z$ are at most $w+1$. So cut rank does not control $c$.

**Linear codes.** For $Z$ a linear code and $B$ an information set, the rank of $1_Z$ across $(B,B^c)$ is $2^{\rho(B^c)}\le c+1$ and the subcube $\{y_{B^c}=0\}$ has score $2^{-2\rho(B^c)}$. So $F_{\rm prod}\ge(c+1)^{-2}$ while $F=1$. Example: $\{000,111\}^s$ has $F_{\rm prod}=2^{-s}$ and needs $c\ge2^s-1$.

**The Paley tiling.** On $\mathbb Z_7$ with $j\to j+1,j+2,j+4$, the 14 subcubes
$$T_j=\{y_j=1,\ y_{j+1}=y_{j+2}=y_{j+4}=0\},\qquad T'_l=\{y_l=0,\ y_{l-1}=y_{l-2}=y_{l-4}=1\}$$
are pairwise disjoint and leave 16 zeros: $0$, the all-ones word, 7 words of weight 3 and 7 of weight 4. The zero set is not a linear code (I had guessed the Hamming code; the script says otherwise), $F_{\rm prod}=\frac18$ and $F=\frac12$. This is a hitting family that is not a tree family and whose boundary tournaments are not transitive. The same recipe works for any tournament in which every ordered pair of distinct vertices is joined by a directed path of length 2, but for larger Paley tournaments the tiles cover a vanishing fraction of the cube.

**Small cases.** `check_hitting.py`: over all zero sets on $n\le4$ bits, with $c$ the least number of tiles, $1/F_{\rm prod}\le\frac43c$ and $1/F\le\frac43c$.

**What a counterexample to HIT must now be.** A zero set that has a dense subcube of volume about $|Z|$ in every restriction (Theorem D) and still has superpolynomial extent. By item 4 of Section 4 it cannot be covered by polynomially many disjoint subcubes of density $1/\mathrm{poly}$. Greedy use of Theorem D gives such a cover with a number of subcubes I can only bound quasi-polynomially, the scale of S44100.

## 8. Not done

- No referee. Lemma A, Theorem C, Lemma F, Theorem D and Propositions E, G are checked only by the scripts. The barrier paragraph in Section 6 is a sketch.
- HIT (extent) is open, in both directions. Open sub-questions: is $1/F_{\rm prod}=O(c)$; is the number of disjoint dense subcubes needed to cover $Z$ polynomial in $c$.
- General vectors of a laminar span (only the region states $v_Z$ are treated), non-laminar families, characters that differ between words, and alphabets of three mutually unbiased rays. Lemma F needs the projections to commute, which fails for those alphabets.
- Novelty not checked. Lemma A is elementary and may be folklore. The fixed-set Fourier support of an unambiguous DNF is standard; I did not look for Theorem D in the hitting-formula literature.
