# Round 26 route 01: are the known log towers rank-attaining?

**Status (2026-10-06, closed by the coordinator): DONE for S0154, PARTIAL for S0134 and S0170.** S0154 refuted in both clauses (Theorem 2.2, Prop 1.3, card [[S0361]]): $\chi(t_1^{\otimes2})=3$, so the rigid tower is never rank-attaining for $m\ge2$. Symmetric-square lemma [[S0360]], product-piece converse [[S0362]], generic multiplicativity of rigid spans [[S0363]], restriction chain [[S0364]]. S0134 (sieve tower) stays open: every optimal span of $t_2$ is rigid, so the $m=2$ decision $\chi(u\otimes u)\overset?=4$ needs a 6-qubit computation that was not run. S0170's open clause reduces to the same vector for the tensor family (Lemma 4.1). The agent's session ended before a hand-back section was written; §5 below was added at review.

Targets: S0154 (rigid tower $t_1^{\otimes m}$), S0134 (sieve tower $t_2^{\otimes m}$), open clause of S0170 ($\chi(s|_{q=0})=2^d$). Id block S0360 to S0379.

## 0. Conventions

$R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, stabilizer states unnormalised $\tau\mathbf 1_A$ (S0100). Restriction to a flat $F$: for $t=\sum_lc_ls_l$, $t|_F=\sum_lc_l\,s_l|_F$ and each $s_l|_F$ is $0$ or a stabilizer state on $F$ (identified with $\mathbb F_2^{\dim F}$ by an affine bijection, which maps stabilizer states to stabilizer states). Hence $\chi(t|_F)\le\chi(t)$, with $\chi(t|_F)$ computed on $\dim F$ qubits. This monotonicity is used throughout.

## 1. Reductions (all three families meet in one 2-qubit vector)

Notation: $u'=\mathbf 1_{\{x_1x_2=0\}}=\mathbf 1_{\{00,10,01\}}$ on 2 qubits ($\chi(u')=2$: $u'=\mathbf 1_{\{x_2=0\}}+\delta_{01}$); $u=\mathbf 1_{\{|y|\le1\}}$ on 3 qubits ($u=\mathbf 1_{\{000,100\}}+\mathbf 1_{\{010,001\}}=\frac12(\mathbf 1+(-1)^{e_2(y)})$); $t_2^{(n_0)}=\mathbf 1_{\{|x|\equiv1(4)\}}$ on $n_0$ qubits; $t_1=\varpi^{-1}(i^{x_1}(-1)^{x_2}-1)$, with values $t_1(00)=0$, $t_1(10)=i$, $t_1(01)=i-1$, $t_1(11)=-1$ (order $x_1x_2$).

**Lemma 1.1 (restriction chain). Proved.** For all $m\ge1$ and $n_0\ge4$:
$$2^m\ \ge\ \chi\big((t_2^{(n_0)})^{\otimes m}\big)\ \ge\ \chi\big((t_2^{(4)})^{\otimes m}\big)\ =\ \chi(u^{\otimes m})\ \ge\ \chi(u'^{\otimes m}).$$

*Proof.* Upper bound: the product decomposition. Each inequality is $\chi(t|_F)\le\chi(t)$ (§0) for a product flat $F=F_0^m$: (i) $t_2^{(n_0)}|_{\{x_5=\dots=x_{n_0}=0\}}=t_2^{(4)}$. (ii) $t_2^{(4)}$ vanishes off the odd hyperplane $H$; the affine bijection $H\to\mathbb F_2^3$, $x\mapsto(x_1,x_2,x_3)$ (inverse $x_4=1+x_1+x_2+x_3$) maps the weight-1 points $1000,0100,0010,0001$ to $100,010,001,000$, so $t_2^{(4)}|_H\cong u$; since $t_2^{(4)\otimes m}$ is supported in $H^m$, a decomposition of $u^{\otimes m}$ on $H^m$ extends by zero, so equality holds. (iii) $u|_{\{y_1=0\}}=\mathbf 1_{\{000,010,001\}}\cong\mathbf 1_{\{00,10,01\}}=u'$ in coordinates $(y_2,y_3)$. $\square$

So multiplicativity at $n_0=4$ gives it for every $n_0\ge4$, and $\chi(u'^{\otimes m})=2^m$ gives it for the sieve tower outright.

**Lemma 1.2 (a quadric Hadamard family contains the same vector). Proved.** For $d\ge1$ let $k=d+1$ and let $q_1,\dots,q_d$ be hyperbolic quadrics $q_j(y^{(j)})=\sum_{i\le k}y^{(j)}_{2i-1}y^{(j)}_{2i}$ on disjoint blocks of $2k$ variables, $A=\mathbb F_2^{2kd}$, $s=\mathbf 1_A$. Then the hypothesis of S0170 holds (every $\epsilon\cdot q$, $\epsilon\ne0$, has alternating rank $2k|\epsilon|\ge2d+2>2d$), $Q=\bigotimes_j\mathbf 1_{\{q_j=0\}}$, and $\chi(Q)\ge\chi(u'^{\otimes d})$.

*Proof.* Alternating forms of disjoint blocks add, each $q_j$ has rank $2k$. Restrict each block to the flat $\{y^{(j)}_3=\dots=y^{(j)}_{2k}=0\}$: there $q_j=y^{(j)}_1y^{(j)}_2$ and $\mathbf 1_{\{q_j=0\}}\cong u'$. $\square$

So a proof of $\chi(u'^{\otimes m})=2^m$ for all $m$ would settle S0134 (for every $n_0\ge4$) and the open clause of S0170 for one infinite family (not for all high-rank systems).

**Proposition 1.3 (S0154's second clause is false for every $m$). Proved.** For every $m\ge1$, $e^{\min}(t_1^{\otimes m})\ne m$: if $\chi(t_1^{\otimes m})=2^m$ then $e^{\min}(t_1^{\otimes m})=0$, and otherwise the tower decomposition is not rank-attaining. In either case the tower decomposition of [[S0105]] is never exchange-stable (S0150) as a decomposition of $t_1^{\otimes m}$.

*Proof.* By S0105, $t_1=(i-1)\mathbf 1_{\{x_2=1\}}+i(-1)^{x_2}\mathbf 1_{\{x_1=1\}}$ is a rank-attaining decomposition of depth $0$ (unit coefficients). Its $m$-th tensor power is a decomposition of $t_1^{\otimes m}$ into $2^m$ product stabilizer states with unit coefficients, depth $0$ (this is the last clause of S0104). If $\chi(t_1^{\otimes m})=2^m$ it is rank-attaining, so $e^{\min}(t_1^{\otimes m})=0<m$, and the whole web $W=[2^m]$ of the tower decomposition (depth $m$) admits a rank-attaining decomposition of depth $0$: not exchange-stable. If $\chi(t_1^{\otimes m})<2^m$ the tower decomposition is not rank-attaining at all. $\square$

The same argument applies to the sieve tower at $n_0\in\{4,5,6\}$, where $e^{\min}(t_2^{(n_0)})=0$ (S0182): if $\chi(t_2^{\otimes m})=2^m$ then $e^{\min}(t_2^{\otimes m})=0$, although the tower decomposition has depth $2m$. For $n_0\ge7$ ($e^{\min}(t_2)=2$) multiplicativity would give $e^{\min}(t_2^{\otimes m})\le2m$ only.

## 2. The symmetric-square mechanism; the rigid tower is not rank-attaining

**Lemma 2.1 (symmetric square). Proved.** Let $W$ be a $2$-dimensional space containing three pairwise non-proportional stabilizer states $g_1,g_2,g_3$, and $\psi\in W$. Then $\psi\otimes\psi\in\mathrm{span}(g_1\otimes g_1,g_2\otimes g_2,g_3\otimes g_3)$, so $\chi(\psi^{\otimes2})\le3$ and $\chi(\psi^{\otimes m})\le3^{\lfloor m/2\rfloor}2^{m-2\lfloor m/2\rfloor}$ for all $m$ (if $\chi(\psi)\le2$). Explicitly, if $g_1=g_2+g_3$ (after rescaling) and $\psi=v_1g_2+v_2g_3$, then
$$\psi\otimes\psi=v_1v_2\,g_1\otimes g_1+(v_1^2-v_1v_2)\,g_2\otimes g_2+(v_2^2-v_1v_2)\,g_3\otimes g_3 .$$

*Proof.* In the basis $(g_2,g_3)$ the right side is the matrix $v_1v_2\begin{pmatrix}1&1\\1&1\end{pmatrix}+\begin{pmatrix}v_1^2-v_1v_2&0\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\0&v_2^2-v_1v_2\end{pmatrix}=\begin{pmatrix}v_1^2&v_1v_2\\v_1v_2&v_2^2\end{pmatrix}$, which is $\psi\otimes\psi$. Products of stabilizer states are stabilizer states. The bound for $m$ follows by grouping factors in pairs and sub-multiplicativity. $\square$

By S0122 a $2$-dimensional span of two stabilizer states has $2$, $3$ or $6$ rays; so Lemma 2.1 applies to $\psi$ as soon as $\psi$ lies in **some non-rigid** optimal span. This is the $M=2$ shadow of the QPG mechanism for $T$ ($T$ lies in a $6$-ray span), and it needs only three rays.

**Theorem 2.2 (S0154 refuted). Proved.** $t_1$ lies in the non-rigid span $W'=\mathrm{span}(h_2,h_3)$, $h_2=\mathbf 1_{\{x_2=1\}}=\delta_{01}+\delta_{11}$, $h_3=(-1)^{x_2}\mathbf 1_{\{x_1=1\}}=\delta_{10}-\delta_{11}$, which contains the third ray $h_1=h_2+h_3=\mathbf 1_{\{x_1+x_2=1\}}=\delta_{10}+\delta_{01}$; and $t_1=(i-1)h_2+ih_3$ (S0105's depth-0 decomposition). Hence
$$t_1\otimes t_1=-(1+i)\,h_1\otimes h_1+(1-i)\,h_2\otimes h_2+i\,h_3\otimes h_3,$$
a decomposition with integral coefficients (depth $0$), and $\chi(t_1^{\otimes m})\le3^{\lfloor m/2\rfloor}2^{m-2\lfloor m/2\rfloor}<2^m$ for every $m\ge2$. With the computation below, $\chi(t_1^{\otimes2})=3$ and $e^{\min}(t_1^{\otimes2})=0$.

*Proof.* Lemma 2.1 with $(v_1,v_2)=(i-1,i)$: $v_1v_2=-1-i$, $v_1^2-v_1v_2=-2i+1+i=1-i$, $v_2^2-v_1v_2=-1+1+i=i$. Check at the point $(10,10)$: $t_1(10)^2=-1$ and the right side gives $-(1+i)\cdot1+0+i\cdot1=-1$. The lower bound $\chi\ge3$ is Computed (below). $\square$

So both clauses of S0154 are false: $\chi(t_1^{\otimes m})<2^m$ for all $m\ge2$, and the rigid tower $V_1^{\otimes m}$ (rigid, $a_{\max}=m$, S0105) is **never a rank-attaining span** for $t_1^{\otimes m}$, $m\ge2$. The sub-web $\{\epsilon:\epsilon_1,\epsilon_2\text{ free},\ \epsilon_3,\dots\text{ fixed}\}$ already violates hereditary rigidity. The only known log tower of depth $\log_2M$ disappears as a candidate, exactly as the round-25 Description of S0154 expected, and earlier than expected ($m=2$).

**Corollary 2.3 (u'). Proved.** $u'=\mathbf 1-\delta_{11}$ lies in $\mathrm{span}(\mathbf 1,\delta_{11})$, which contains the third ray $(-1)^{x_1x_2}=\mathbf 1-2\delta_{11}$; Lemma 2.1 gives
$$u'\otimes u'=\tfrac12\mathbf 1+\tfrac12(-1)^{x_1x_2+x_3x_4}-\delta_{1111},$$
i.e. $\mathbf 1_{\{x_1x_2=0=x_3x_4\}}=\mathbf 1_{\{x_1x_2+x_3x_4=0\}}-\mathbf 1_{\{x_1x_2=1=x_3x_4\}}$. So $\chi(u'^{\otimes2})=3$ (lower bound Computed below) and the restriction chain of Lemma 1.1 cannot certify $\chi(t_2^{\otimes2})=4$ at $m=2$.

**Computed (script `scripts/r26_01_m2.py`, command `python3 -u scripts/r26_01_m2.py both`, 4-qubit enumeration of all 36720 stabilizer rays, s1 over the 25245 rays covering a fixed support point, exact Gaussian-integer arithmetic).** Output: `t1 witnesses: [(7040, 28692, 36646)] time 76s` with pieces $i^{x_2}\mathbf 1_{\{x_3+x_4=1\}}$, $(-i)^{x_1+x_2}(-1)^{x_1x_2}\mathbf 1_{\{x_4=1\}}$, $(-1)^{x_2+x_4}\mathbf 1_{\{x_1=0,x_3=1\}}$ and coefficients $(-1,1,1)$ (a second, different depth-0 decomposition of $t_1^{\otimes2}$); `up witnesses: [(8608, 8641, 36719)]` with pieces $\mathbf 1$, $(-1)^{x_1x_2+x_3x_4}$, $\delta_{1111}$ and coefficients $(\frac12,\frac12,-1)$, i.e. Corollary 2.3. Sanity checks: `scripts/r26_01_sanity.py` (ray counts 6, 60, 1080, 36720; a planted 4-qubit rank-3 vector is found; random vectors give no witness).

**Computed (script `scripts/r26_01_rank2spans.py`, command `python3 -u scripts/r26_01_rank2spans.py`, exact; all optimal 2-dimensional spans of a rank-2 target, found as the spans $\mathrm{span}(t,s_1)$ containing a second ray, $s_1$ over all rays covering a support point).** Output:
```
t1 : number of optimal 2-dim spans = 7 ; rays per span: [2, 2, 2, 3, 3, 3, 3]
u' : number of optimal 2-dim spans = 4 ; rays per span: [2, 2, 2, 3]
u = t2 at n0=4 : number of optimal 2-dim spans = 15 ; rays per span: [2 (x15)]
t2 at n0=5 : number of optimal 2-dim spans = 36 ; rays per span: [2 (x36)]
t1 (x)2: number of s1 (covering x0) with a rank-2 partner: 0 -> chi >= 3
u' (x)2: number of s1 (covering x0) with a rank-2 partner: 0 -> chi >= 3
```
So $\chi(t_1^{\otimes2})=\chi(u'^{\otimes2})=3$ exactly. For the sieve vector at $n_0=4$ and $n_0=5$ (computed on the odd hyperplane, which is exact by the restriction/extension argument of Lemma 1.1), **every optimal span is rigid**: Lemma 2.1 does not apply, and $t_2$ is the first target of the three where the $M=2$ shadow of QPG is absent.

## 3. The sieve tower: the rigid case

The question S0134 at $m=2$ is now exactly $\chi(u\otimes u)\overset?=4$ on $6$ qubits for $n_0=4$ (Lemma 1.1), with $u=\mathbf 1_P$, $P=\{000,100,010,001\}$ an affine frame of $\mathbb F_2^3$, and $\chi(u\otimes u)=4$ would give $\chi(t_2^{\otimes2})=4$ for every $n_0\ge4$.

**Proposition 3.1 (product pieces need a non-rigid span). Proved.** Let $\psi,\psi'$ be non-stabilizer vectors on registers $A,B$. If $\psi\otimes\psi'=\sum_{l\le3}c_l\,\alpha_l\otimes\beta_l$ with all pieces product stabilizer states, then $\psi$ lies in a $2$-dimensional span containing $3$ stabilizer rays $\alpha_1,\alpha_2,\alpha_3$, and so does $\psi'$ (with $\beta_1,\beta_2,\beta_3$).

*Proof.* As matrices, $\psi\psi'^{T}=\sum_lc_l\alpha_l\beta_l^T$. If the $\beta_l$ (with $c_l\ne0$) were independent, a dual functional $f_k$ ($f_k(\beta_l)=\delta_{kl}$) gives $c_k\alpha_k=f_k(\psi')\psi$, and $f_k(\psi')\ne0$ for some $k$ because $\psi'\in\mathrm{span}(\beta_l)$ (apply any functional on $A$ not killing $\psi$); so $\psi$ is a stabilizer state, a contradiction. If they span a line, $\psi'$ is a stabilizer state. So exactly three pieces, $\beta_1,\beta_2,\beta_3$ pairwise non-proportional in a plane (proportional ones could be merged, reducing to the independent case); write $\beta_3=a\beta_1+b\beta_2$, $ab\ne0$. Then $\psi\psi'^T=(c_1\alpha_1+ac_3\alpha_3)\beta_1^T+(c_2\alpha_2+bc_3\alpha_3)\beta_2^T$, so $c_1\alpha_1+ac_3\alpha_3$ and $c_2\alpha_2+bc_3\alpha_3$ are both multiples of $\psi$; neither is $0$ (else e.g. $\alpha_1\propto\alpha_3$ and the first multiple of $\psi$ vanishes, forcing $\psi'\propto\beta_2$). Hence $\psi\in\mathrm{span}(\alpha_1,\alpha_3)\cap\mathrm{span}(\alpha_2,\alpha_3)$, the $\alpha$'s are pairwise non-proportional (else $\psi$ is stabilizer), and the two planes coincide since they share $\alpha_3$ and $\psi\not\propto\alpha_3$. Symmetrically for $\psi'$. $\square$

So for $u$ (all optimal spans rigid) every $3$-term decomposition of $u\otimes u$, if one exists, uses a piece entangled across the cut $A|B$. Lemma 2.1 is thus the only product mechanism, and Proposition 3.1 is its converse.

**Theorem 3.2 (rigid spans are generically multiplicative at $m=2$). Proved.** Let $V$ be a $2$-dimensional stabilizer-spanned space with exactly two stabilizer rays $g_1,g_2$ (rigid, S0120). Then $E(V)=\{[\psi]\in\mathbb P(V):\chi(\psi\otimes\psi)\le3\}$ is finite: each stabilizer-spanned $U$ with $\dim U\le3$ (on $2n$ qubits) contributes at most $2$ points. So $\chi(\psi^{\otimes2})=4$ for all but finitely many rays of $V$.

*Proof.* Let $\mathrm{Sym}^2V=\mathrm{span}(e_0,e_1,e_2)$, $e_0=g_1\otimes g_1$, $e_1=g_1\otimes g_2+g_2\otimes g_1$, $e_2=g_2\otimes g_2$, of dimension $3$; $\psi=ag_1+bg_2$ gives $\psi\otimes\psi=a^2e_0+ab\,e_1+b^2e_2$. By S0123, $V\otimes V$ is rigid with $\Sigma(V\otimes V)=\{g_i\otimes g_j\}$; a symmetric tensor has equal coordinates on $g_1\otimes g_2$ and $g_2\otimes g_1$, so the only stabilizer rays in $\mathrm{Sym}^2V$ are $e_0,e_2$, and $\mathrm{Sym}^2V$ is not stabilizer-spanned. If $\chi(\psi\otimes\psi)\le3$ then $\psi\otimes\psi\in U$ for a stabilizer-spanned $U$ of dimension $\le3$, and $U\ne\mathrm{Sym}^2V$, so $L=U\cap\mathrm{Sym}^2V$ has dimension $\le2$. In the coordinates $(y_0,y_1,y_2)$ of $\mathrm{Sym}^2V$ the points $[\psi\otimes\psi]$ form the irreducible conic $y_1^2=y_0y_2$ (Veronese), which meets the line or point $\mathbb P(L)$ in at most $2$ points, and $[\psi]\mapsto[\psi\otimes\psi]$ is injective. There are finitely many $U$ (finitely many stabilizer states on $2n$ qubits). $\square$

*Reading.* Lemma 2.1 and Theorem 3.2 are the two halves of the $m=2$ picture: a vector in a non-rigid span always drops ($\chi(\psi^{\otimes2})\le3$), a vector whose optimal spans are all rigid drops only if it is one of finitely many exceptional points of each of its optimal spans, cut out by $3$-dimensional stabilizer spans meeting $\mathrm{Sym}^2V$ in a line. The targets of S0134 are special points: $u=\frac12(g_1+g_2)$ in $V_2=\mathrm{span}(\mathbf 1,(-1)^{e_2})$ is the fixed ray of the Clifford symmetry $(-1)^{e_2}$ that swaps $g_1,g_2$ (and fixes $u$ since $e_2=0$ on $P$), so Theorem 3.2 does not decide them; a direct computation is needed. The same holds for $t_2^{(n_0)}$ for every $n_0$ ($(-1)^{e_2}$ swaps the two pieces of $V_2$ and fixes $t_2$).

*Caveat.* Theorem 3.2 rests on S0123 (rigidity of $V\otimes V$), which is `proved` but not yet refereed.

## 4. Quadric Hadamard targets (S0170, open clause)

**Lemma 4.1 (the tensor family restricts to the sieve generators). Proved.** Let $q$ be a quadric on $\mathbb F_2^{2k}$, $k\ge2$, with alternating rank $2k$, in the hyperbolic normal form $q=\sum_{i\le k}x_{2i-1}x_{2i}$. Then $\mathbf 1_{\{q=0\}}$ restricts to $u$ on the $3$-flat spanned by $b_1=e_1$, $b_2=e_2$, $b_3=e_1+e_2+e_3+e_4$, and to $u'$ on the $2$-flat spanned by $e_1,e_2$. Hence for the tensor family $Q_d=\bigotimes_{j\le d}\mathbf 1_{\{q_j=0\}}$ of Lemma 1.2 ($k=d+1$; S0170 hypothesis satisfied) and every $a+b=d$: $\chi(Q_d)\ge\chi(u'^{\otimes a}\otimes u^{\otimes b})$; in particular $\chi(Q_d)\ge\chi(u^{\otimes d})=\chi((t_2^{(4)})^{\otimes d})$.

*Proof.* $q(\sum y_ib_i)=\sum_{i<j}y_iy_jB(b_i,b_j)+\sum_iy_iq(b_i)$ with $B$ the polar form. Here $q(b_1)=q(b_2)=0$, $q(b_3)=1+1=0$, $B(b_1,b_2)=B(b_1,b_3)=B(b_2,b_3)=1$, so $q|_F=e_2(y)$ and $\{q=0\}\cap F=\{|y|\le1\}=P$. On $\mathrm{span}(e_1,e_2)$, $q=x_1x_2$. Then restrict factorwise (S0364). $\square$

So the sieve tower at $n_0=4$ and the tensor quadric family are governed by the same vectors, and a positive answer to S0134 at $n_0=4$ gives $\chi(Q_d)=2^d$ for the tensor family. The general high-rank systems at the smallest flat dimension ($d=2$, $d'=6$, a pencil $q_1,q_2,q_1+q_2$ of alternating rank $6$ on $\mathbb F_2^6$, $|Z|\in\{10,14,18,22\}$ by the Fourier count of Prop 3.8 of round 25 route 04) are not tensor products and need a 6-qubit decision.

**Computed (4-flat restrictions do not certify anything; script `scripts/r26_01_restrict4.py`, commands `python3 -u scripts/r26_01_restrict4.py uu` and `... Q 1`, `Q 2`, `Q 3`, run on the box, logs in `attacks/round26-towers/data/`).** For $u\otimes u$ and for three random admissible pencils with random linear terms ($|Z|=10,22,14$), every restriction to an affine 4-flat (all 2604, grouped into $AGL(4,2)$-classes of the restricted set) has $\chi\le3$; the largest restricted sets have $9$ points ($u\otimes u$; this is $u'\otimes u'$) and $8$ points. (The script line printing `chi>=4` for the empty restriction is an artefact of the first run, fixed in the script: the empty set has $\chi=0$.) So $\chi(Q)=4$ at $d=2$ can only be certified on $\ge5$ qubits.

**Computed (no cheap real decomposition; script `scripts/r26_01_qsearch.py`, command `python3 -u scripts/r26_01_qsearch.py f8` on the box).** Pencil $q_\alpha(u,v)=\mathrm{Tr}_{\mathbb F_8/\mathbb F_2}(\alpha uv)$ on $\mathbb F_8^2$, $\alpha\in\{1,a\}$ (all three nonzero members have alternating rank $6$), with all $2^{14}$ choices of linear terms and constants: $|Z|$ distribution `{22: 2304, 14: 6912, 18: 5376, 10: 1792}`, and **no** choice admits a decomposition $\mathbf 1_Z=\pm\mathbf 1_{A_1}\pm\mathbf 1_{A_2}\pm\mathbf 1_{A_3}$ of the shapes "$\mathbf 1_{A_1}-\mathbf 1_{A_1\setminus Z}+\mathbf 1_{Z\setminus A_1}$" or "$Z$ a union of two flats, or of three disjoint flats". This excludes the obvious real cheap decompositions only.

## 5. Hand-back (written by the coordinator at review, 2026-10-06)

**Main results.** Proved: Lemma 2.1 ([[S0360]]), Theorem 2.2 ([[S0361]], refutes [[S0154]]), Prop 3.1 ([[S0362]]), Theorem 3.2 ([[S0363]], rests on unrefereed [[S0123]]), Lemma 1.1 / Lemma 4.1 ([[S0364]]). Computed and independently re-run on the laptop on 2026-10-06 (`scripts/r26_01_rank2spans.py`, `scripts/r26_01_m2.py both`): identical output to §2, in particular `t1 (x)2: ... 0 -> chi >= 3` and the witnesses `(7040, 28692, 36646)`, `(8608, 8641, 36719)`; the displayed identities of Theorem 2.2 and Cor 2.3 were also checked exactly by hand.

**Missing logs.** The box logs cited in §4 (`r26_01_restrict4.py`, `r26_01_qsearch.py`) were never copied back to `data/` and the box `stabrank-r26` was unreachable on 2026-10-06; the two §4 "Computed" paragraphs therefore rest on the agent's quoted output only and should be re-run before being cited elsewhere.

**What it says about the exchange law.** With route 02's [[S0381]] the sharpness of a log law no longer needs any tower target to be rank-attaining, so S0134 and S0170's open clause are now questions about specific targets (and about $A_{01}$, [[S0386]]), not about the law.

**Next step.** Decide $\chi(u\otimes u)$ on 6 qubits ($u=\mathbf 1_{\{|y|\le1\}}$ on 3 qubits), which settles S0134 at $m=2$ for every $n_0\ge4$ and $\chi(Q_2)=4$ for the tensor quadric family; list all rank-attaining spans of $t_2^{\otimes2}$ and their lattice depths (route 02 §5, item 1).
