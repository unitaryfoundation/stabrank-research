# Rank-3 decompositions of $W_5$ and type (d) of the rank-4 $K_7$ analysis

Pure reasoning, no computation, hand checks written out. Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Input: `12-rank4-tiles.md` §11–15 (type (d): $A_l=X_{ik}=\{x_i=x_k\}$), route 3 (`03-WxW.md`).

## Plan

1. Say exactly what type (d) needs from $W_5$: a 4-flat $G\subseteq F_l$ on which only the three other terms live, and a "twist" relation along $u=e_i+e_k$.
2. Show that trivial twists are impossible (a $\Pi_{\pm X_iX_k}$ counting argument on $X_{ik}$).
3. Classify all rank-3 decompositions of $W_5$ whose supports all have dimension $1$, $2$ or $3$ (condition (★)): exactly two families.
4. Show that both families are rigid (they admit only trivial twists), so **type (d) closes**.

## 0. Setting and reformulation

**Model of $W_5$.** $g_4=\mathbf 1_S$ on $\mathbb F_2^4$, where $S$ is 5 affinely independent points (e.g. $\{0,e_1,\dots,e_4\}$), and $R$ is the other 11 points. Barycentric labels: every point $z$ is $\sum_{s\in S}\lambda_s(z)s$ with $\sum\lambda=1$, so $z\leftrightarrow\Lambda(z)=\{s:\lambda_s=1\}$, an odd subset of $[5]$. The points are singletons ($=S$), the 10 triples, and $\omega=[5]$. Three points sum to a fourth iff the labels satisfy $\Lambda_4=\Lambda_1\triangle\Lambda_2\triangle\Lambda_3$. For $q\in S$ put $H_q=\{\Lambda\not\ni q\}$ (the 3-flat through $S\setminus q$) and $V_q=\{\Lambda\ni q\}$ (it meets $S$ only in $q$).

**Type (d) setting** (from `12` §13, §15(d); all Proved there). There are 4 terms. $A_4:=A_l=X_{ik}$ is 5-dimensional, with complement $F_l=\{x_i\ne x_k\}\cap V_7$. The other supports $A_1,A_2,A_3$ have dimension 3–5 and are not $V_7$. Each meets both $X_{ik}$ and $F_l$, so its trace $C_m=A_m\cap F_l$ is a hyperplane of $A_m$ of dimension 2–4, and each $C_m$ is invariant under $u=e_i+e_k$. Hence $u\in\vec A_m$ for every $m$, including $m=4$.

**Lemma 0.1 (the section $G$; Proved).** Let $G=F_l\cap\{x_i=0\}$ (a 4-flat, transversal to $u$) and $G'=G+u=F_l\cap\{x_i=1\}$.
- $K_7\cap G=\{kj:j\in J\}$ and $K_7\cap G'=\{ij:j\in J\}$ ($J=[7]\setminus\{i,k\}$). Each is 5 affinely independent points spanning the 4-flat, i.e. a copy of $g_4$, and $+u$ maps one to the other.
- Only terms $1,2,3$ live on $G$. Each $C_m\cap G$ is a hyperplane of $C_m$ (because $u\in\vec C_m$, $u\notin\vec G$), of dimension $1$, $2$ or $3$.
- So $\{t_m\vert_G\}_{m\le3}$ is a 3-term decomposition of $g_4$ satisfying

  (★) *every support has dimension 1, 2 or 3* (no point terms, no full-support terms).
- *Twist:* for a stabilizer state with $u\in\vec A_m$, $t_m(x+u)=\kappa_m(x)t_m(x)$ with $\kappa_m=\kappa_m^0(-1)^{\lambda_m}$, $\lambda_m$ affine on $A_m$. Pulling $G'$ back to $G$ by $+u$, the vectors $\{t_m\vert_G\cdot\kappa_m\}$ are a second (★)-decomposition of the same $g_4$, with the same supports.

## 1. Trivial twists are impossible

**Lemma 1.1 (Proved).** In type (d), the twists $\kappa_1,\kappa_2,\kappa_3$ cannot all be $\equiv1$ on the respective $C_m$.

*Proof.* Put $X_u=X_iX_k$ and $\Pi_\pm=\tfrac12(1\pm X_u)$, so that $\Pi_\pm t_m=\tfrac12t_m(1\pm\kappa_m)$. Split $K_7$'s indicator $\mathbf 1_E$ accordingly. Translation by $u$ maps $ij\leftrightarrow kj$ (both edges), $ik\leftrightarrow0$, and $ab\leftrightarrow ab+ik$ ($a,b\in J$, a non-edge of weight 4). Restrict to $X_{ik}$ and read off on the section $x_i=0$, which is identified with $\mathrm{Even}(J)\cong\mathbb F_2^4$:
- $\Pi_-\mathbf 1_E\vert_{X_{ik}}\leftrightarrow\tfrac12(D^J_2-\delta_0)$;
- $\Pi_+\mathbf 1_E\vert_{X_{ik}}\leftrightarrow\tfrac12(D^J_2+\delta_0)$.

An $X_u$-odd or $X_u$-even stabilizer vector is determined by its values on the section, and those values form a stabilizer vector. Hence at least $\chi(D^5_2\mp\delta_0)$ terms have nonzero $\Pi_\mp$-part on $X_{ik}$.

*Both ranks are $\ge3$.* $D^5_2+\delta_0$ is the indicator of 11 points (`09` Lemma 4.1: a rank-2 indicator is a quadric level set, of even size in dimension $\ge3$, or a symmetric difference of flats, of size $\lvert A_1\rvert+\lvert A_2\rvert-2\lvert B\rvert$). Being odd, $11$ would force one flat to be a point, and then $11\in\{\lvert A_1\rvert\pm1\}$ is not a power of $2$. For the unimodular $D^5_2-\delta_0$ the same case analysis goes through verbatim:
- common support: the zero set is a quadric level set (even) or $\lvert\mathrm{supp}\rvert=8$;
- intersecting supports: $X+Y\in\{0,\pm1\}$ with $X,Y$ unit forces $X+Y=0$ on $B$;
- nested: the inner support is all zeros or all nonzeros of the target.

The resulting sizes are never $11$.

*Counting.* If $\kappa_m\equiv1$ on $C_m$ ($m\le3$), then $\lambda_m$ is constant on the hyperplane $C_m$ of $A_m$. So $\kappa_m\equiv\epsilon_m\in\{\pm1\}$ on the other half $A_m\cap X_{ik}$, and term $m$ contributes to exactly one of $\Pi_\pm$ on $X_{ik}$. Term 4 contributes to at most both. That gives at most $3+2=5$ contributions, but $3+3=6$ are needed. $\square$

## 2. The (★)-decompositions of $W_5$: two families

In the model $g_4=\mathbf 1_S$ on $\mathbb F_2^4$:

- **$\mathcal F_1$ (line + $W_3$-sieve), 10 decompositions.** Pick a pair $\{s,s'\}\subseteq S$ and let $\Pi=\mathrm{aff}(S\setminus\{s,s'\})$, a plane with fourth point $h\notin S$. Then
  $$g_4=\mathbf 1_{\{s,s'\}}+\tfrac12\mathbf 1_\Pi+\tfrac12\sigma_\Pi,\qquad\sigma_\Pi=\mathbf 1_\Pi-2\delta_h .$$
  - Supports: line, $\Pi$, $\Pi$ (dimensions $1,2,2$).
  - Coefficients: modulus $1$, $\tfrac12$, $\tfrac12$.

  In $W_5$ language this is $W_5=\mathbf 1_{\{e_1,e_2\}}+W_3(e_3,e_4,e_5)$ with the junk-free $W_3$ sieve $\tfrac12\mathbf 1_{O_3}+\tfrac12(-1)^{e_2}\mathbf 1_{O_3}$.
- **$\mathcal F_2$ (plane + sieve), 20 decompositions.** Pick a triple $T\subset S$, let $p=p_T$ be the fourth point of $P_T=\mathrm{aff}(T)$, let $\{s,q\}=S\setminus T$, and pick $\epsilon=\pm1$. Let $\Pi=\mathrm{aff}(s,q,p)$ with fourth point $h=s+q+p$. Then
  $$g_4=(\mathbf 1_T-\epsilon\delta_p)+\tfrac12\varphi_++\tfrac12\varphi_-,\qquad\varphi_\pm=\delta_s+\delta_q+\epsilon\delta_p\pm\delta_h$$
  on $\Pi$. Both $\varphi_\pm$ are $\pm1$-valued on a plane, hence stabilizer states.
  - Supports: $P_T$, $\Pi$, $\Pi$ (dimensions $2,2,2$).
  - Coefficients: modulus $1$, $\tfrac12$, $\tfrac12$.

  Hand check with $T=\{0,e_1,e_2\}$: $\mathbf 1_S-(\mathbf 1_T-\epsilon\delta_{e_1+e_2})=\delta_{e_3}+\delta_{e_4}+\epsilon\delta_{e_1+e_2}$, a 3-point function on the plane $\{e_3,e_4,e_1+e_2,e_1+e_2+e_3+e_4\}$. This is $\tfrac12$ times a stabilizer pair agreeing on the three points and opposite at the fourth.

**Remark (False: "every rank-3 decomposition of $W_5$ has a point term").** $\mathcal F_1,\mathcal F_2$ have none. Decompositions *with* point or full-support terms also exist: pairing + point, a $W_4$ decomposition + point, the $W_5$ sieve $\tfrac12\mathbf 1_{O}+\tfrac12(-1)^{e_2}\mathbf 1_O-\delta_{11111}$ (two 4-dimensional terms and a point), and "plane + plane + point" (e.g. $\mathbf 1_{\{(0,e_1),(0,e_2),(1,0),(1,e_1+e_2)\}}$-type terms). Those are outside (★) and not classified here.

**Theorem 2.1 (Proved).** Every 3-term decomposition of $g_4$ satisfying (★) belongs to $\mathcal F_1\cup\mathcal F_2$.

The proof occupies §3.

## 3. Proof of Theorem 2.1

Fix $q\in S$ and coordinates $\mathbb F_2^4=\mathbb F_2^3\times\mathbb F_2$ with $H_q=\{x_4=0\}\supseteq S_3:=S\setminus q=\{0,e_1,e_2,e_3\}$ and $q=(0;1)$. Write each term as $t_m=\lvert0\rangle a_m+\lvert1\rangle b_m$. Then $\sum a_m=g_3$ and $\sum b_m=\delta_0$. If both slices of a term are nonzero, then $b_m\sim a_m$: a Pauli image, with the same support size, direction and modulus. Recall Lemma 2.2 of `03` (the 15 decompositions of $g_3$, types P/L/F, with moduli $1,1,\tfrac12$) and Cor. 2.4/2.5 there. Two facts are used throughout:
- (U) $1\ne u+v$ for $u,v$ of equal modulus with $u/v\in\{\pm1,\pm i\}$, unless the modulus is $\tfrac12$ ($u=v=\tfrac12$) or $\tfrac1{\sqrt2}$;
- $\lvert1-u\rvert\in\{0,\sqrt2,2\}$ for $u\in\{\pm1,\pm i\}$.

**(i) Some term misses $H_q$.** Then exactly two terms meet $H_q$, and $\{a_1,a_2\}$ is one of the 15. Also $t_3=\lvert1\rangle b_3$, with $b_3$ not a point by (★).
- $b_1=b_2=0$: then $b_3=\delta_0$ is a point. ✗
- $b_1\ne0=b_2$: $b_1+b_3=\delta_0$ with $b_1$ of modulus $1$ or $\tfrac12$ and of the same size as $a_1$. The only rank-2 splittings of a point mass are on a common line or plane through $0$ (values $\tfrac12$, or $\tfrac1{\sqrt2}$ on a line), or line + point. These are incompatible with modulus/size $(1,\ge2)$ or $(\tfrac12,8)$. ✗
- $b_1,b_2\ne0$, $b_3=\delta_0-b_1-b_2$ a flat of dimension $\ge1$ with constant modulus:
  - type P ($b_1,b_2$ unit lines of different directions): the union of the two lines and $0$ has 3, 4 or 5 points, and every surviving point has modulus $1$ except points where two units or $1-u$ meet. In each sub-case the support has 3 or 5 points, or a single point. ✗
  - type L ($b_1$ a unit plane, $b_2$ a unit line of direction $111$): the same count gives supports of size $3,5,7$ or $1$, or needs $1=u+v$. ✗
  - type F ($b_{1,2}=\tfrac12\kappa_{1,2}(-1)^{Q+\cdots}$ full): if $\kappa_2/\kappa_1=\pm i$ then $b_3$'s phase exponent is $1+e_2+\lambda+\delta_0$ modulo 2, which is cubic. ✗ If $\kappa_2=\pm\kappa_1$ then $b_3$'s support is $L\cup\{0\}$ or $L\setminus\{0\}$ with $L$ a quadric level set of $\mathbb F_2^3$, of odd size. ✗

**(ii) All three terms meet $H_q$.** Let $J=\{m:b_m\ne0\}$.
- $\lvert J\rvert=1$ (say $m=1$): $t_1$ is a line $\{(y;0),(0;1)\}$ with $a_1=\omega\delta_y$, $\omega\in\{\pm1,\pm i\}$, and $g_3-\omega\delta_y=a_2+a_3$ with both terms of dimension $\ge1$.
  - $y\in S_3$, $\omega=1$: this is a 3-point indicator. Its rank-2 decompositions (all inside $\mathrm{aff}$ of the 3 points: parts sticking out would have to cancel on a line, forcing $1=u+v$) are the 6 of `03` Lemma 2.3, and the only point-free one is $\{\tfrac12\mathbf 1_\Pi,\tfrac12\sigma_\Pi\}$. **This gives $\mathcal F_1$**, with $q$ on the line.
  - $y\in S_3$, $\omega\ne1$ (moduli $1,1,1,\lvert1-\omega\rvert$): the full-support case fails the plane test; plane + line forces $\lvert1-\omega\rvert=1$. ✗
  - $y\in R_3$: the only splittings have a point, or fail by (U), or fail by level-set parity. ✗
- $\lvert J\rvert=2$ ($t_3$ inside $H_q$, $b_1+b_2=\delta_0$):
  - line + point splitting: $a_2$ is a unit point, $a_1$ a unit line, and $a_3=g_3-a_1-a_2$ needs a flat support of unit modulus. Every placement of the line relative to $S_3$ gives a support of size $1$, $3$ or $5$, or needs $1=u+v$. ✗
  - common line, modulus $\tfrac12$ ($\zeta=1$): $a_1\sim a_2$ lie on parallel lines, and disjoint lines fail by moduli. With a common line $\ell$:
    - $\ell\subseteq S_3$ gives $a_1=a_2=\tfrac12\mathbf 1_\ell$ and $a_3=\mathbf 1_{S_3\setminus\ell}$, and the plane test turns $t_1,t_2$ into $\tfrac12\mathbf 1$ and $\tfrac12\sigma$ on a plane through $\ell$ and $q$. **This is $\mathcal F_1$** ($q$ in the sieve triple).
    - $\lvert\ell\cap S_3\rvert=1$, $\ell=\{s,p\}$: this forces $a_1=a_2$, $2a_1=\delta_s\pm\delta_p$ and $a_3=\mathbf 1_T\mp\delta_p$. **This is $\mathcal F_2$.**
    - $\ell\cap S_3=\emptyset$. ✗
  - common line, modulus $\tfrac1{\sqrt2}$: single-covered points would need $\lvert1-a\rvert\in\{0,1\}$ with $a\in\tfrac12\{\pm1\pm i\}$, impossible. A common line leaves $t_1+t_2$ a unimodular 3-point function split into two $\tfrac1{\sqrt2}$-terms, which the plane test forbids ($f\in\{\pm i\}$ on three points gives the product $\pm i$). ✗
  - common plane, modulus $\tfrac12$: $t_1,t_2$ have 3-dimensional supports $K$, and $t_1+t_2=\lvert0\rangle w+\lvert1\rangle\delta_0$. The zero set of $1+\rho$ is a quadric level set of $K$, so the number of zeros of $w$ on the plane is odd. Combined with "support of $a_3$ is a flat of unit modulus", every sub-case ($\lvert\Pi\cap S_3\rvert=3,2,1,0$) is excluded by that parity or leaves a point. ✗
- $\lvert J\rvert=3$: all three terms meet both $H_q$ and $V_q$.

**(iii) If no $q$ gives $\mathcal F_1,\mathcal F_2$, every term meets all ten flats $H_q,V_q$.** For a support $A$ this means: $\bigcup_{z\in A}\Lambda(z)=[5]$ and $\bigcap_{z\in A}\Lambda(z)=\emptyset$. Call such flats *admissible*.

- *Lines.* $\Lambda(x)\cup\Lambda(y)=[5]$ with $\Lambda(x)\cap\Lambda(y)=\emptyset$ is impossible for two odd sets. So no line is admissible.
- *Planes.* In a plane every element of $[5]$ lies in an even number of the four labels. Admissibility then forces every count to be exactly $2$ (a count of $0$ would miss the union, $4$ would hit the intersection), so the total is $10$. Let $k$ be the number of singletons among the labels; the total is $k+3(4-k)$ (or $k+5+3(3-k)$ if $\omega$ is a label).
  - $k=0$ gives 12. ✗
  - $k=2$: only $P_{ab}=\{a,\ b,\ cde,\ \omega\}$.
  - $k=1$: only $Q_{a;xy}=\{a,\ xzw,\ yzw,\ axy\}$, where $\{z,w\}=[5]\setminus\{a,x,y\}$.
  - $k\ge3$ fails the union.
- *3-flats.* Hyperplanes are $K_M=\{\lvert\Lambda\cap M\rvert\text{ odd}\}$ with $M$ taken up to complement. $\lvert M\rvert=1$ and $4$ give $V_a$ and $H_a$ (not admissible), so the admissible ones are:
  - $K_{ab}$ ($S$-points $a,b$; 6 R-points, the triples with exactly one of $a,b$);
  - $K^c_{ab}$ ($S$-points $c,d,e$; R-points $abc,abd,abe,cde,\omega$).

Rules: every $S$-point is covered; **an R-point covered by exactly one term is impossible** (that term is nonzero there, and the target is 0).
- *Some term is $K_{ab}$.* Its 6 R-points $\mathrm{Six}=\{T:\lvert T\cap\{a,b\}\rvert=1\}$ must be covered by the other two. The intersections with $\mathrm{Six}$ are:
  - $K_{cd}$: 4 (the triples through $e$);
  - $K_{ac}$: 3;
  - $K^c_{cd}$: 2;
  - $K^c_{ac}$: 3;
  - $Q$: $\le3$;
  - $P$: $\le1$.

  The possible covers are $4+2$: $(K_{cd},K^c_{cd})$ or $(K_{cd},Q_{e;ab})$; $3+3$: $(K_{ac},K^c_{ac})$, $(K_{ac},Q_{b;de})$, $(K^c_{ac},K^c_{bc})$, $(K^c_{ac},Q_{a;de})$ and symmetric; or a second term on $K_{ab}$. Each fails:
  - $(K_{cd},\cdot)$ leaves $abc,abd$ singly covered;
  - $(K_{ac},K^c_{ac})$ leaves $abd,abe,cde,abc$ singly covered;
  - $(K_{ac},Q_{b;de})$, $(K^c_{ac},K^c_{bc})$ and $(K^c_{ac},Q_{a;de})$ leave an $S$-point uncovered;
  - two terms on $K_{ab}$ force the third to be $K^c_{ab}$ (to cover $c,d,e$), whose R-points are then single.
- *Some term is $K^c_{de}$ (no $K$'s).* Its R-points $dea,deb,dec$ need covering. Only $K^c_{de}$ (3 of them) and the planes $Q_{c;ab},Q_{a;bc},Q_{b;ac}$ (2 each) contain more than one; the other admissible flats contain at most one. The cases:
  - $d,e$ are covered via $P_{de}$: the third term must contain all three $de$-triples, so it is $K^c_{de}$ again; on $K^c_{de}$ the common-support pair would have a 3-point zero set, odd. ✗
  - via $K^c_{ab}$ (or $K^c_{ac},K^c_{bc}$): 4 R-points are left single and no third term covers them. ✗
  - via two separate terms: they carry at most 2 $de$-triples, fewer than the 3 needed. ✗
  - $(Q_{c;ab},K^c_{ab})$ leaves $abd$ single. ✗
- *Only planes.* The $S$-counts are $2$ ($P$) and $1$ ($Q$), so the pattern is $PPQ$ or $PPP$.
  - Distinct $P$'s have distinct triples $T_{[5]\setminus xy}$, each single unless the $Q$ covers it.
  - $P_{ab},P_{cd},Q_{e;\cdot}$: no $Q_{e;xy}$ contains both $cde$ and $abe$.
  - Overlapping pairs leave an $S$-point uncovered. ✗

So (iii) is empty, and Theorem 2.1 follows: some $q$ has $\lvert J_q\rvert\le2$ with all terms meeting $H_q$, and the analysis in (ii) returns $\mathcal F_1$ or $\mathcal F_2$. $\square$

*Honesty note.* (i) and (ii) were checked by hand case by case, as sketched above; each "✗" is a short modulus, size or parity computation that I carried out but compressed here. (iii) is fully written out above.

## 4. Rigidity, and type (d) closes

**Lemma 4.1 ($\mathcal F_1,\mathcal F_2$ admit only trivial twists; Proved).** Let $\{a_m\}$ be a decomposition in $\mathcal F_1\cup\mathcal F_2$, and let $\{a_m\kappa_m\}$ be another (★)-decomposition of $g_4$ with the same supports, where $\kappa_m=\kappa^0_m(-1)^{\lambda_m}$ with $\lambda_m$ affine. Then every $\kappa_m\equiv1$ on its support.

*Proof.* By Theorem 2.1 the twisted decomposition is again in $\mathcal F_1\cup\mathcal F_2$, and the supports determine the family and the data: a line inside $S$ gives $\mathcal F_1$; $P_T$ gives $\mathcal F_2$.
- The term with a support containing private $S$-points ($\mathbf 1_{\{s,s'\}}$, or $\mathbf 1_T\mp\delta_p$) has value $1$ there in both decompositions. So $\kappa=1$ at 2 points of a line, or at 3 affinely independent points of a plane, and hence $\kappa\equiv1$. In particular the sign $\epsilon$ in $\mathcal F_2$ cannot flip ($\delta_p$ on a plane is quadratic, not affine).
- The two sieve terms on $\Pi$ then sum to the same 3-point function, whose only point-free splitting on $\Pi$ is the unordered pair of `03` Lemma 2.3 (or $\{\varphi_+,\varphi_-\}$). So $\tfrac12\mathbf 1_\Pi\,\kappa\in\{\tfrac12\mathbf 1_\Pi,\tfrac12\sigma_\Pi\}$. But $\sigma_\Pi/\mathbf 1_\Pi=(-1)^{\delta_h}$ is quadratic, not of the form $\kappa^0(-1)^{\text{affine}}$. Hence $\kappa\equiv1$, and likewise for the partner. $\square$

**Theorem 4.2 (type (d) is impossible; Proved).** No 4-term decomposition of $K_7$ has a support equal to $X_{ik}=\{x_i=x_k\}$.

*Proof.* Suppose one did. By Lemma 0.1, $\{t_m\vert_G\}_{m\le3}$ is a (★)-decomposition of $g_4$, hence in $\mathcal F_1\cup\mathcal F_2$ (Theorem 2.1). The twisted family $\{t_m\vert_G\,\kappa_m\}$ is a (★)-decomposition with the same supports, so Lemma 4.1 gives $\kappa_m\equiv1$ on $C_m\cap G$. Then $\kappa_m\equiv1$ on all of $C_m$: for $x\in G'$, $\kappa_m(x)=1/\kappa_m(x+u)$. This contradicts Lemma 1.1. $\square$

**Answer to the question in `12` §15(d).** The only support dimensions that occur on the complement side are:
- quotient supports $(1,2,2)$ ($\mathcal F_1$) or $(2,2,2)$ ($\mathcal F_2$);
- lifted traces $\dim C_m=(2,3,3)$ or $(3,3,3)$, i.e. $\dim A_m=(3,4,4)$ or $(4,4,4)$.

Every term must be exactly $X_iX_k$-invariant on $F_l$. That forced invariance kills the configuration on the $X_{ik}$ side, because the $\Pi_\pm$ halves of $K_5\sqcup\{ik\}$ each have rank 3 and 3 invariant terms plus one full term supply only 5 of the 6 needed contributions.

**Corollary 4.3 (for route 1's $K_{2,5}\cong W_5\otimes\text{line}$; Proved).** Let $\mathbf 1_{K_{2,5}}=\sum_{m\le3}t_m$ with every support invariant under the line direction $u$ and of dimension 2–4. Then the decomposition is exactly $t_m=a_m\otimes\mathbf 1_{\{0,u\}}$ with $\{a_m\}\in\mathcal F_1\cup\mathcal F_2$ on a transversal 4-flat. There are 30 such decompositions; all terms are $X_u$-invariant. (Sections at $z=0,1$ plus Theorem 2.1 and Lemma 4.1.)

## 5. $W_6$: the type 3H is empty

Coordinator's reduction (`12` remark after Thm 22.1): with supports of dimension $\ge2$, a rank-3 decomposition of $W_6$ is either nested (Props 16.1/16.2 of `12`: completely known) or of type **3H**. In 3H each support is the union of its two intersections with the others. By `12` Lemma 19.3 the three pieces $B_{12},B_{13},B_{23}$ are cosets of one 3-dimensional $V$, the supports are the 4-flats $A_l=B_{lm}\sqcup B_{ln}$, and the fourth $V$-coset of $F=\mathrm{aff}(P)$ lies in no support.

**Theorem 5.1 (Proved).** Let $P\subseteq\mathbb F_2^5$ be six affinely independent points (so $\mathbf 1_P\cong W_6\cong g_5$). Then $\mathbf 1_P$ has no 3-term decomposition of type 3H. More generally, if a 0/1 function $\mathbf 1_E$ has a 3H decomposition, then $\sum_{x\in E}x=0$.

*Proof.*
- *Pieces.* On a piece $B=B_{lm}$ exactly the terms $l,m$ live, both with full support on $B$. Write $\mathbf 1_{E\cap B}=t_l(1+\rho)$ with $\rho=t_m/t_l$ a stabilizer-type phase. Where $\mathbf 1_E=0$, $\rho=-1$; where it is $1$, $\lvert1+\rho\rvert$ is constant. So either $\rho\in\{\pm i\}$ on $E\cap B$, in which case $E\cap B$ is the complement of the affine hyperplane $\{\rho^2=1\}$, a 2-flat; or $\rho=1$ on $E\cap B$ and $\rho=-1$ elsewhere, i.e. $\rho=2\mathbf 1_{L}-1$ with $L=E\cap B$ a quadric level set, and $t_l=\tfrac12$ on $L$.

  For $E=P$ the 2-flat option is impossible (no 4 points of $P$ form a flat). So on every piece $t_l=\tfrac12\alpha_{lm}$ and $t_m=\tfrac12\alpha_{lm}\sigma_{lm}$ with $\sigma_{lm}=(-1)^{1+\mathbf 1_{L_{lm}}}$ and $\alpha_{lm}$ a stabilizer phase ($L_{lm}=\emptyset$ allowed: then $\sigma=-1$). Each $L_{lm}$ has even size (level sets in dimension 3).
- *Second-difference forms.* For a full-support stabilizer function $f$ on a flat, $\epsilon_f(u,v)=f(x)f(x+u+v)/(f(x+u)f(x+v))\in\{\pm1\}$ is independent of $x$ and bilinear in $(u,v)$. It is multiplicative in $f$, and for $f=(-1)^{\mathbf 1_L}$ it is the polarisation $\omega(L)$ of the quadric $\mathbf 1_L$, an alternating form on $V$. Since $t_l$ is one stabilizer function on the 4-flat $A_l$, its form restricted to $V\times V$ is the same on both halves. Hence
  $$\epsilon(\alpha_{12})=\epsilon(\alpha_{13}),\qquad\epsilon(\alpha_{12})\,\omega(L_{12})=\epsilon(\alpha_{23}),\qquad\epsilon(\alpha_{13})\,\omega(L_{13})=\epsilon(\alpha_{23})\,\omega(L_{23}),$$
  so (additively, over $\mathbb F_2$) $\omega(L_{12})+\omega(L_{13})+\omega(L_{23})=0$.
- *Evaluating $\omega$.* For an even-size $L\subseteq\mathbb F_2^3$, $\omega(L)$ is additive under symmetric difference and translation-invariant. For a pair $\{a,a+d\}$, $\mathbf 1=\ell\ell'$ with $\ell,\ell'$ the two affine functionals cutting out the line, and $\omega=\ell\wedge\ell'$, which under $\Lambda^2(\mathbb F_2^3)^\ast\cong\mathbb F_2^3$ is the vector $d$. Pairs generate all even sets, so **$\omega(L)\leftrightarrow\sum_{x\in L}x$** (well defined on a coset, since $\lvert L\rvert$ is even). Check: for $L=\{0,e_1,e_2,e_3\}=\{e_2=0\}$, the radical of the polarisation of $e_2$ is $111=\sum L$. ✓
- *Conclusion.* $\sum_{x\in E}x=\sum_{\text{pieces}}\sum_{x\in L_{lm}}x$ (all of $E$ lies in the pieces). Each inner sum is $\omega(L_{lm})$ plus an even multiple of the coset offset, so the total is $0$. For $E=P$ this is an affine dependency among six affinely independent points. $\square$

**Consequence (Proved, combining with `12` Props 16.1/16.2 and Summary 7).** Every rank-3 decomposition of $W_6$ with all supports of dimension $\ge2$ is of the nested shape of `12` Prop 16.1: a $W_4$ full-support pair on the 3-flat $C_b=\mathrm{aff}\big((P\setminus\{p,p',p''\})\cup\{r\}\big)$, $r=p+p'+p''$, plus the plane $\{p,p',p'',r\}$.
- $\binom63=20$ choices of the triple.
- The $W_4$ pair on $C_b$ is one of the 4 full-support (F-type) pairs of `03` Lemma 2.2, now on the four points $(P\setminus\{p,p',p''\})\cup\{r\}$ with the sign $-1$ at $r$ (value $\mp\delta_r$ to cancel the plane). Which F-pairs fit the sign pattern was not re-derived here; `12` Prop 16.1 exhibits one.

## 6. Gluing list (for routes 1 and 12)

**$W_5$ ($g_4=\mathbf 1_S$, $S$ an affine basis of $\mathbb F_2^4$), all supports of dimension 1–3 (★). Complete, Theorem 2.1.**

| class | count | terms (support; values) | dims | moduli |
|---|---|---|---|---|
| $\mathcal F_1(s,s')$ | 10 | $\mathbf 1_{\{s,s'\}}$; $\ \tfrac12\mathbf 1_\Pi$; $\ \tfrac12(\mathbf 1_\Pi-2\delta_h)$, where $\Pi=\mathrm{aff}(S\setminus\{s,s'\})=(S\setminus\{s,s'\})\cup\{h\}$ | 1,2,2 | $1,\tfrac12,\tfrac12$ |
| $\mathcal F_2(T,\epsilon)$ | 20 | $\mathbf 1_T-\epsilon\delta_p$ on $P_T=T\cup\{p\}$; $\ \tfrac12(\delta_s+\delta_q+\epsilon\delta_p\pm\delta_h)$ on $\Pi=\{s,q,p,h\}$, where $\{s,q\}=S\setminus T$, $h=s+q+p$ | 2,2,2 | $1,\tfrac12,\tfrac12$ |

Structure:
- In both classes two terms share one plane $\Pi$ (a $W_3$ sieve), and the third term carries the private points.
- Symmetries: $\mathrm{Sym}(S)\cong S_5$ acts transitively on each class, and on $\mathcal F_2$ it preserves $\epsilon$. So there are **three orbits**: $\mathcal F_1$, $\mathcal F_2^+$, $\mathcal F_2^-$. (The diagonal Clifford $(-1)^{\delta_p}$ is not available; $\epsilon$ is a genuine invariant up to $S_5$. Whether some non-permutation Clifford fixing $W_5$ swaps the signs I did not check.)
- Rigidity: only trivial Pauli-$Z$ twists (Lemma 4.1).
- Lifts to $K_{2,5}$ with line-invariant supports: exactly the 30 trivial lifts (Cor. 4.3).

**$W_5$ with a point term or a 4-dimensional term: not classified (open).** Known examples:
- pairing + point;
- any of the 15 $W_4$ decompositions + point;
- the $W_5$ sieve $\tfrac12\mathbf 1_O+\tfrac12(-1)^{e_2}\mathbf 1_O-\delta_{\mathbf 1}$;
- plane + plane + point.

(`12`'s degree lemma forces a point support in the free types 3F and 2F+1H; the classes $\mathcal F_1,\mathcal F_2$ are of the nested/common type.)

**$W_6$ ($\mathbf 1_P$, $P$ an affine basis of $\mathbb F_2^5$), all supports of dimension $\ge2$. Complete, `12` Props 16.1/16.2 + Theorem 5.1 here.** Only the nested class: for a triple $\{p,p',p''\}\subseteq P$ with $r=p+p'+p''$:
- $\mathbf 1_{\{p,p',p'',r\}}$, a unit plane (dimension 2, modulus 1);
- a full-support pair $\tfrac12\phi,\tfrac12\phi'$ on the 3-flat $C_b=\mathrm{aff}\big((P\setminus\{p,p',p''\})\cup\{r\}\big)$ (dimension 3, modulus $\tfrac12$) with $\tfrac12(\phi+\phi')=\mathbf 1_{P\setminus\{p,p',p''\}}-\delta_r$, i.e. $\phi'=\phi\cdot(-1)^{e_2}$ in coordinates where the four points are $0,e_1,e_2,e_3$ (sign at $r$ absorbed).

Type 3H is empty. 3F, 2F+1H and 1F+2H are empty (`12` §19). (The admissible phase pairs $(\phi,\phi')$ on $C_b$ are the F-type pairs of `03` Lemma 2.2 twisted by the sign at $r$; `12` Prop 16.1 gives $\phi=(-1)^w$, $\phi'=(-1)^{w+e_2}$. The full list of these phase choices was not re-derived.)

## Summary

**Proved.**
1. **Theorem 2.1 (classification).** The rank-3 decompositions of $W_5$ whose supports all have dimension 1, 2 or 3 are exactly 30. They fall into $\mathcal F_1$ (10: a pair-line plus a $W_3$ sieve pair on the plane of the other three points; dimensions $1,2,2$) and $\mathcal F_2$ (20: a plane $\mathbf 1_T\mp\delta_{p_T}$ plus a sieve pair on $\mathrm{aff}(S\setminus T\cup\{p_T\})$; dimensions $2,2,2$).
   - Proof: slice along each vertex $q$ using route 3's 15-decomposition list of $W_4$. If no vertex slice produces the families, then every term meets all ten vertex/facet hyperplanes. A barycentric-label count then leaves only four kinds of admissible flats ($P_{ab}$, $Q_{a;xy}$, $K_{ab}$, $K^c_{ab}$), and single-coverage of R-points kills every combination.
   - **False:** "every rank-3 decomposition of $W_5$ has a point term".
2. **Lemma 4.1 (rigidity).** Both families admit only trivial $Z$-Pauli twists.
3. **Lemma 1.1.** In type (d) of the rank-4 $K_7$ analysis, trivial twists are impossible. The two $X_iX_k$-parity parts of $K_5\sqcup\{ik\}$ each have rank 3 (sizes-11 argument), so 6 contributions are needed while only 5 are available.
4. **Theorem 4.2: type (d) is closed.** No 4-term decomposition of $K_7$ has a support $X_{ik}$.
   - The three other terms restrict on a transversal 4-flat $G\subseteq F_l$ to a (★)-decomposition of $W_5$, hence one in $\mathcal F_1\cup\mathcal F_2$.
   - Rigidity forces trivial twists along $e_i+e_k$, which contradicts Lemma 1.1.
   - Corollary 4.3: rank-3 decompositions of $K_{2,5}\cong W_5\otimes$line with line-invariant supports of dimension 2–4 are exactly the 30 trivial lifts.
5. **Theorem 5.1: $W_6$ has no rank-3 decomposition of type 3H.** In any 3H decomposition of $\mathbf 1_E$, gluing the terms across pieces forces $\sum_L\omega(L)=0$ for the polarisations of the piece level sets, and $\omega(L)\leftrightarrow\sum_{x\in L}x$. So $\sum_{x\in E}x=0$, which is impossible for an affine basis. With `12`'s results: **every rank-3 decomposition of $W_6$ with supports of dimension $\ge2$ is of the nested shape of `12` Prop 16.1** (20 triple choices, times the admissible phase pairs).

**Not done.** Rank-3 decompositions of $W_5$ containing a point term or a 4-dimensional term (known examples are listed in §6). The exact list of phase pairs in the $W_6$ nested class. Whether a non-permutation Clifford identifies $\mathcal F_2^+$ with $\mathcal F_2^-$.

**Checks needed.** §3 (i)–(ii) are compressed hand case analyses; each case is a two-line modulus/size/parity computation, done once. §3 (iii) and §5 are written out in full.

**For the coordinator.** With Theorems 12.1, 22.1 of `12` and Theorem 4.2 here, the 5-dimensional support types of the $n_6=0$ case of $K_7$ that remain open are only $\{x_i=0\}$ (type (b)). For type (b), the $W_6$ side is now completely described (nested class only), which is exactly the input the gluing needs.
