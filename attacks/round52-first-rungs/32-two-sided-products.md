# Line 32: two-sided counting for product decompositions (round 52, wave 3)

Status (2026-11-22, complete): Q18 not settled; no quadratic bound for all product decompositions. PROVED: a two-sided basis theorem for products, $|T|\ge\lceil b/2\rceil+(1-1/\lceil a/2\rceil)\,m(\Lambda')$ for every basis $\Lambda'$ of the distinct $L$-factors (basis on $L$, peels on $R$; no bras, so outside the caps S33373/S33440), exact on pair products, $\psi_{3,3}$, $\psi_{3,5}$ and the $\psi_{9,9}$ block; quadratic bounds when the $L$-factors are independent ($\ge\lceil a/2\rceil\lceil b/2\rceil$), when some $L$-basis leaves $\le(1-c)B$ terms outside, or when frame coverage is bounded on one side; Q18 reduces to the product slope $\lambda_0(a)$, and Schmidt rank $\le2^j$ costs a factor $2^j$; product ranks of the small cells. OPEN: decompositions with many light dependent factors on both sides (S33595, S33596).

## 0 Inputs read

`00-brief-wave3.md`, `00-brief.md`, `README.md`; `18-theorem-A-general-a.md` (all), `26-referee-18.md` (all); `cards-18/S33375`, `cards-26/S33440`, `cards-06/S32941`, `cards-04/S32894`, `04-adversary.md` Prop 9 (lines 75–89); `cards-12/S33090`, `S33091`; `cards-16/S33313`, `cards-11/S33065`, `cards-10/S33033`; ledger INDEX entries of S0318, S0321–S0324, S0372; ledger S0030, S0031, S0301, S0317, S0319, S0326, S0339, S0350, S0356; `ledger/TEMPLATE.md`.

## 1 Claims

### 1.1 Setting and reductions

$L=[a]$, $R=[b]$, $A=\lceil a/2\rceil=\chi(W_a)$, $B=\lceil b/2\rceil=\chi(W_b)$ ([[S0030]]). A *product decomposition* of $W_a\otimes W_b$ is $T=\{c_j\,u_j\otimes v_j\}$ with $u_j$ ($v_j$) stabilizer states on $L$ ($R$) and $\sum_jc_ju_j\otimes v_j=W_a\otimes W_b$. $P_j(a,b)$ is the least number of terms of a decomposition of $\psi_{a,b}=W_a\otimes W_b$ into stabilizer states of Schmidt rank $\le2^j$ across $L\mid R$; $P_0$ is the product rank. Q18 is [[S33375]].

Lemma 1 (PROVED; elementary).
(a) $P_j(a,b)=P_j(b,a)$; $P_j$ is nondecreasing in each argument and subadditive in each argument; $\gamma(a,b)\le P_j(a,b)\le P_0(a,b)$.
(b) Every product decomposition can be replaced by one with no more terms in which all $u_j$ are $Z_L$-odd and all $v_j$ are $Z_R$-odd. Every Schmidt-rank-$\le2^j$ decomposition likewise.
(c) $\lambda_0(a):=\lim_bP_0(a,b)/b=\inf_bP_0(a,b)/b$ exists, and Q18 at $j=0$ holds with constant $c$ iff $\lambda_0(a)\ge c\,a$ for all $a$.
(d) $P_0(a,b)\ge P_j(a,b)\ge 2^{-j}P_0(a,b)$. So Q18 at $j=0$ implies Q18 at every $j$, with $c_j=2^{-j}c_0$.
(e) Known values: $\lambda_0(1)=\lambda_0(2)=\frac12$, $\frac7{11}\le\lambda_0(3)\le\frac56$, and for $a\ge3$, $\max\bigl(\frac7{11},\frac3{4+9/(2a)}\bigr)\le\lambda_0(a)\le\frac A2$; the block recursion of [[S0319]] uses product terms only, so $P_0(3k,3l)\le2kl+P_0(k,l)$ and $P_0(3^i,3^i)\le\frac{9^i+3}4$.

Proof. (a) Symmetry: swap the roles of $L$ and $R$; Schmidt rank across a cut is symmetric. Monotone: restricting one qubit of $R$ to $|0\rangle$ maps $W_b$ to $W_{b-1}$ and a stabilizer state to $0$ or a stabilizer state ([[S0373]] (1)) of no larger Schmidt rank, products to products. Subadditive: $W_{b+b'}=W_b\otimes|0^{b'}\rangle+|0^b\rangle\otimes W_{b'}$, and $u\otimes(v\otimes|0\rangle)$ is a product across $L\mid R$. (b) $\Pi^-_{Z_L}\otimes\Pi^-_{Z_R}$ fixes the target, acts locally on each side and sends stabilizer states to $0$ or stabilizer states; drop the zeros. (c) Fekete on (a); if $\lambda_0(a)\ge ca$ then $P_0(a,b)\ge\lambda_0(a)b\ge cab$, and conversely. (d) A stabilizer state $s$ of Schmidt rank $2^j$ has $L$-range a stabilizer code $V_s$ ([[S33372]] Lemma 0, or [[S0373]] for the general sector); take an orthonormal stabilizer basis $\lambda_1,\dots,\lambda_{2^j}$ of $V_s$. Then $s=\sum_i\lambda_i\otimes(\langle\lambda_i|\otimes\mathbb 1)s$, and each contraction is $0$ or a multiple of a stabilizer state. So each term splits into at most $2^j$ product terms. (e) $\lambda_0(1),\lambda_0(2)$: pairings give $B$, and $P_0\ge\gamma\ge B$. $\lambda_0(3)$: [[S32941]] (products need $\frac{14}{11}B$) and the block decomposition ([[S0319]], all terms products). General $a$: [[S33372]] (products need $\frac3{2+9/(4a)}B$), monotonicity in $a$, and the pair product $AB$. In the recursion of [[S0319]] the terms are $\frac12u_{A_i}\otimes u_{B_j}$, $\frac12w_{A_i}\otimes w_{B_j}$ and a decomposition of $F_A\otimes F_B$, a Clifford-and-padding image of $W_k\otimes W_l$; so products in, products out. $\square$

So Q18 is one question, the linear growth of the product slope $\lambda_0(a)$; the Schmidt-rank classes follow at a factor $2^{-j}$.

### 1.2 Grouping, frame rows, and where the junk sits

By Lemma 1 (b) assume all $u_j\in\mathcal O_a$, $v_j\in\mathcal O_b$ (odd sectors). Let $\lambda_1,\dots,\lambda_p$ be the distinct $L$-factors up to scalars, $m_k=\#\{j:u_j\propto\lambda_k\}$ the multiplicity of $\lambda_k$, so $|T|=\sum_km_k$, and
$$r_k:=\sum_{j:\,u_j\propto\lambda_k}c_j\,\tfrac{u_j}{\lambda_k}\,v_j,\qquad \sum_{k=1}^p\lambda_k\otimes r_k=W_a\otimes W_b,\qquad \chi(r_k)\le m_k .\tag{G}$$
Conversely every identity (G) with distinct stabilizer $\lambda_k$ gives a product decomposition with $\sum_k\chi(r_k)$ terms. So $P_0(a,b)=\min\sum_k\chi(r_k)$ over identities (G). For an $L$-bra $\theta$, $\sum_k\langle\theta|\lambda_k\rangle r_k=\langle\theta|W_a\rangle W_b$: the whole content of one-sided contractions. With $\theta=\langle x|$: for $x\in E_a$ the row $\sum_{k:\,x\in\operatorname{supp}\lambda_k}\lambda_k(x)r_k=W_b$ is a decomposition of $W_b$; for $x\in O_a\setminus E_a$ (a junk row) the same sum is $0$, a linear relation among the $r_k$.

Proposition 2 (PROVED; bounded frame coverage). Let $t_j=|\operatorname{supp}(u_j)\cap E_a|$ and $t=\max_jt_j$. Then $|T|\ge aB/t$. In particular, if every $u_j$ has support of dimension $\le d$, then $|T|\ge aB/(d+1)$; symmetrically on $R$.

Proof. For $x=e_i$, $(\langle e_i|\otimes\mathbb 1)$ sends the target to $W_b$ and term $j$ to $c_ju_j(e_i)v_j$, nonzero iff $e_i\in\operatorname{supp}u_j$; the survivors decompose $W_b$, so at least $B$ terms have $e_i\in\operatorname{supp}u_j$. Summing over $i\in L$: $aB\le\sum_jt_j\le t|T|$. A support flat of dimension $d$ meets the affinely independent frame $E_a$ in at most $d+1$ points. $\square$

So in the product class the difficulty is exactly the terms that serve many frame rows on both sides, and these carry junk: a support flat through $t\ge3$ frame points contains the $2^{t-1}-t$ junk points of their affine hull (odd sums of $\ge3$ of them), and every junk row puts $r_k$ into a relation. With junk forbidden on both sides, $|T|\ge ab/4$ (`26-referee-18.md`, 1.6); Proposition 2 is the one-sided version with junk allowed but supports bounded. It already gives $\approx ab/6$ on every block decomposition of [[S0319]] (the $u_{A_i},w_{A_i}$ have $t=3$; the inner factors for $F_A\otimes F_B$ are supported on sums of the $f_{A_i}$ and have $t=0$). The open case is unbounded frame coverage on both sides, which is where the $L$-side fakes of [[S33440]] live (all stabilizer states of $\mathcal O_a$, most of full support).

### 1.3 Two-sided counting: the basis theorem

A *weighted W-state of width $f$* on $R$ is $\omega=\sum_{i\in F}\alpha_i|e_i\rangle$ with $|F|=f$ and all $\alpha_i\ne0$. Its rank is at least $\lceil f/2\rceil$: restrict the qubits outside $F$ to $0$ and apply [[S0317]] at $k=1$.

Lemma 3 (PROVED; peel). Let $\omega$ be a weighted W-state of width $f$ on $R$ and $s$ a stabilizer state with $Z_Rs=-s$. There is a map $\Phi$, a Hermitian Pauli projector $\frac12(\mathbb 1-\sigma)$ with $\sigma$ commuting with $Z_R$ (or $\mathbb 1$) followed by one or two restrictions of qubits to $0$, such that $\Phi s=0$, $\Phi\omega$ is a weighted W-state of width $\ge f-2$ on the remaining qubits, and $\Phi$ sends every $Z$-odd stabilizer state to $0$ or a multiple of a $Z$-odd stabilizer state on the remaining qubits.

Proof. The last clause: Pauli projectors and restrictions keep stabilizer states or kill them ([[S0373]] (1)); $\sigma$ commutes with $Z_R$ and a restriction to $0$ keeps the parity of the other qubits. (i) $s=|y\rangle$ a basis state: $y$ is odd, so $y_k=1$ for some $k$; restrict $y_k=0$. Then $\Phi s=0$ and $\Phi\omega=\sum_{i\in F\setminus k}\alpha_i|e_i\rangle$. (ii) Otherwise the support of $s$ is a flat $y_0+D$ with $D\ne0$ consisting of even vectors (differences of odd strings). Take $u\in D\setminus0$ and the stabilizer element $\sigma=\epsilon X^uZ^v$ of $s$ with $X$-part $u$ ($\sigma s=s$, $\sigma$ Hermitian, $|u|$ even). Then $\frac12(\mathbb 1-\sigma)s=0$ and $\sigma|e_i\rangle=\epsilon(-1)^{v_i}|e_i+u\rangle$. (ii-a) $u=e_k+e_l$: restrict $y_k=0$. This kills $|e_k\rangle$ and every $|e_i+u\rangle$ with $i\ne k$ (all have $y_k=1$), and keeps $|e_k+u\rangle=|e_l\rangle$, so $\Phi\omega=\frac12\bigl(\sum_{i\in F\setminus k}\alpha_i|e_i\rangle-\epsilon(-1)^{v_k}\alpha_k|e_l\rangle\bigr)$ ($\alpha_k:=0$ if $k\notin F$), of width $\ge f-2$. (ii-b) $|u|\ge4$: take $k\ne k'$ in $\operatorname{supp}u$ and restrict $y_k=y_{k'}=0$. Every $e_i+u$ has $y_k=1$ unless $i=k$, and $e_k+u$ has $y_{k'}=1$; so $\Phi\omega=\frac12\sum_{i\in F\setminus\{k,k'\}}\alpha_i|e_i\rangle$. $\square$

Iterating (PROVED): for $Z$-odd stabilizer states $s_1,\dots,s_N$ on $R$ there is a composition $\Phi$ of at most $N$ peels with $\Phi s_i=0$ for all $i$ and $\chi(\Phi W_b)\ge B-N$. (At each step peel the first $s_i$ not yet killed, using its current image; width drops by at most $2$ per step, and $\lceil(b-2N)/2\rceil=B-N$.)

Theorem 4 (PROVED; basis theorem). Let $T$ be a product decomposition of $W_a\otimes W_b$ with $Z_R$-odd $R$-factors, $\Lambda$ its set of distinct $L$-factors (up to scalars) with multiplicities $m(\lambda)$, and $\Lambda'\subseteq\Lambda$ a basis of $\operatorname{span}\Lambda$. Put $m(\Lambda')=\sum_{\lambda\in\Lambda'}m(\lambda)$ and $s=|T|-m(\Lambda')$, the number of terms whose $L$-factor is outside $\Lambda'$. Then
$$m(\Lambda')\ \ge\ A\,(B-s),\qquad\text{equivalently}\qquad |T|\ \ge\ B+\Bigl(1-\frac1A\Bigr)m(\Lambda').$$
The same holds with $L$ and $R$ exchanged.

Proof. Index $\Lambda=\{\lambda_k\}$, $\Lambda'=\{\lambda_k:k\notin I\}$, and write $\lambda_i=\sum_{k\notin I}G_{ik}\lambda_k$ for $i\in I$. In (G), $\sum_{k\notin I}\lambda_k\otimes\bigl(r_k+\sum_{i\in I}G_{ik}r_i\bigr)=W_a\otimes W_b$. The $\lambda_k$, $k\notin I$, are independent; applying the dual functionals gives $r_k+\sum_iG_{ik}r_i=\alpha_kW_b$, where $W_a=\sum_{k\notin I}\alpha_k\lambda_k$. Let $\Phi$ be the iterated peel killing the $s$ states $v_j$ with $u_j\propto\lambda_i$, $i\in I$. Then $\Phi r_i=0$ for $i\in I$, so $\Phi r_k=\alpha_k\Phi W_b$ for $k\notin I$. Since $W_a$ lies in the span of $\{\lambda_k:\alpha_k\ne0\}$, at least $A$ indices have $\alpha_k\ne0$ ([[S0030]]). For each of them, $\Phi r_k$ is a combination of the $m(\lambda_k)$ vectors $\Phi v_j$, each $0$ or a stabilizer multiple, so $m(\lambda_k)\ge\chi(\Phi W_b)\ge B-s$. Summing, $m(\Lambda')\ge A(B-s)$. Substituting $s=|T|-m(\Lambda')$ gives $A|T|\ge AB+(A-1)m(\Lambda')$. $\square$

Which side is used where: the $L$-side enters only through linear algebra (a basis of the $L$-factors and the expansion of $W_a$ in it, which needs $A$ coefficients); the $R$-side enters through the $W$-structure (peels). Neither half alone gives anything quadratic: with $\Lambda'$ but no peel one only has $\alpha_kW_b\in r_k+\operatorname{span}(r_I)$; with peels but no basis one is back to the one-sided cap.

Corollary 5 (PROVED).
(a) If the distinct $L$-factors are linearly independent, $|T|\ge AB=\lceil a/2\rceil\lceil b/2\rceil$. Same for $R$.
(b) If some $L$-basis leaves $s\le(1-c)B$ terms outside, then $|T|\ge AB-(A-1)s\ge c\,AB$.
(c) Contrapositive, the shape of a small decomposition: if $|T|<c\,AB$, then every $L$-basis leaves more than $\frac{(1-c)AB}{A-1}>(1-c)B$ terms outside, and every $R$-basis more than $(1-c)A$. (If all multiplicities are $1$, this says the distinct $L$-factors satisfy more than $(1-c)B$ independent linear relations.)
(d) Batch form: if the $R$-factors of the $s$ outside terms can be killed by $s^*$ peels, then $|T|\ge s+A(B-s^*)$. (Same proof.) Always $s^*\le$ the number of distinct $R$-factors among the outside terms, since one peel kills every term carrying the peeled $R$-factor.
(e) At $a=3$ with $L$-factors in $\{u,w,|111\rangle\}$ (any two form a basis) it gives $|T|\ge2B-\min(m_u,m_w,m_{111})$, the bound $2B-\chi(F)$ of [[S32894]] (Prop 9 of `04-adversary.md`), now for every product decomposition with three distinct $L$-factors spanning two dimensions.

Proof. (a) $\Lambda'=\Lambda$, $s=0$. (b) Theorem 4, first form. (c) The second form gives $m(\Lambda')\le\frac{A(|T|-B)}{A-1}$, so $s=|T|-m(\Lambda')\ge\frac{AB-|T|}{A-1}$. With multiplicities $1$, $s=|\Lambda\setminus\Lambda'|$ is the dimension of the relation space. (d) Replace $N=s$ by $s^*$ in the iterated peel. (e) $A=2$: $|T|\ge B+\frac12(|T|-m_\lambda)$ for the factor $\lambda$ left out. $\square$

Tightness checks (by hand).
- Pair product, $|T|=AB$: the $A$ pair states are independent, $s=0$, equality in (a).
- $\psi_{3,3}=\frac12u\otimes u+\frac12w\otimes w-|111\rangle\otimes|111\rangle$ ([[S0318]], [[S0321]]): $\Lambda=\{u,w,|111\rangle\}$, rank $2$, $\Lambda'=\{u,w\}$, $s=1$: $|T|\ge2+\frac12\cdot2=3$, equality.
- Block $\psi_{9,9}$ ([[S0319]] with $k=l=3$, $|T|=18+3=21$): $L$-factors $u_{A_i},w_{A_i}$ ($i\le3$, multiplicity $3$ each) and $\tilde u=F_A+|1^9\rangle$, $\tilde w=F_A-|1^9\rangle$, $\tilde h=|1^9\rangle$ (multiplicity $1$ each), $F_A=\sum_i|f_{A_i}\rangle$. The first six span $\{W_{A_i},f_{A_i}\}$ (dimension $6$), and $\tilde h$ is new, so rank $7$; $\Lambda'=\{u_{A_i},w_{A_i},\tilde h\}$, $m(\Lambda')=19$, $s=2$. Theorem 4: $|T|\ge5+\frac45\cdot19=20.2$, so $|T|\ge21$: equality.
- Block $\psi_{27,27}$ ($|T|=2\cdot81+21=183$, $A=B=14$): the $18$ outer factors $u_{A_i},w_{A_i}$ ($9$ blocks, multiplicity $9$ each) span $18$ dimensions; the $9$ inner factors (the $\psi_{9,9}$ block on the encoded frame $f_{A_i}$) add $4$: the three inner block points $|f_{\tilde A_t}\rangle$ and $|1^{27}\rangle$. The inner $u_{\tilde A_t}$ (multiplicity $3$) are $\equiv|f_{\tilde A_t}\rangle$ modulo the outer span. Best basis: $162+3\cdot3+1=172$, $s=11$; Theorem 4 gives $|T|\ge14+\frac{13}{14}172>173.7$, against $183$.

So Theorem 4 is exact on the pair products and on the first two levels of the block recursion, and within $5\%$ at the third. What it cannot see: decompositions with many light $L$-factors and many light $R$-factors, (c).

### 1.4 Small cells

Proposition 6 (PROVED, lower bounds through $\gamma$). Upper bounds are explicit product decompositions, checked by hand; lower bounds are $P_0\ge\gamma$ with $\gamma$ from the cited cards (by hand only for $(3,3)$ and the rows $a\le2$, via [[S0317]], [[S0318]]; the others rest on the computation cards [[S0372]], [[S0323]], [[S0324]]).

| $(a,b)$ | $P_0$ | product decomposition attaining the upper bound | $\gamma$ | $ab/4$ |
|---|---|---|---|---|
| $(1,b),(2,b)$ | $B$ | pairing of $W_b$ (times $|e_1\rangle$ or the pair state) | $B$ | $\le B$ |
| $(3,3)$ | $3$ | $\frac12u\otimes u+\frac12w\otimes w-|111\rangle|111\rangle$ | $3$ | $2.25$ |
| $(3,4)$ | $4$ | pair product $2\cdot2$ | $4$ | $3$ |
| $(4,4)$ | $4$ | pair product | $4$ | $4$ |
| $(3,5)$ | $5$ | $(3,3)$ identity on $R$-qubits $1$–$3$, plus $W_3\otimes W_2=(\pi_{12}+|e_3\rangle)\otimes\pi'_{45}$ | $5$ | $3.75$ |
| $(3,6)$ | $5$ | [[S0319]] with $k=1,l=2$: $\sum_{j\le2}\frac12(u\otimes u_{B_j}+w\otimes w_{B_j})-|111\rangle\otimes(|f_{B_1}\rangle+|f_{B_2}\rangle)$ | $5$ | $4.5$ |
| $(4,5)$ | $5$ or $6$ | $W_4\otimes W_3$ ($4$) $+$ $W_4\otimes W_2$ ($2$) | $5$ or $6$ | $5$ |
| $(4,6)$ | $5$ or $6$ | pair product $2\cdot3$ | $\ge5$ | $6$ |
| $(5,5)$ | $5$ to $8$ | $(3,3)$ identity $+\,W_3\otimes W_2+W_2\otimes W_3+W_2\otimes W_2$ | $5$ to $7$ | $6.25$ |
| $(3,7),(3,8)$ | $\le7$ | $(3,3)\oplus(3,4)$; $(3,6)\oplus(3,2)$ | $\ge6$ ([[S0366]]) | $5.25,6$ |
| $(9,9)$ | $\le21$ | [[S0319]] block | $\le21$ | $20.25$ |

So at every cell where $\gamma$ is known, an optimal decomposition can be taken with product terms only: $P_0=\gamma$ there. Comparison with Theorem 4: on all the attaining decompositions above with $s=0$ or the block form, Theorem 4 returns the true size ($(3,3)$, $(9,9)$, pair products); at $(3,5)$ the decomposition has $L$-factors $u,w,|111\rangle,\pi_{12},|e_3\rangle$ with $|111\rangle\in\operatorname{span}(u,w)$ and $\pi_{12}+|e_3\rangle=u-|111\rangle$, so the span is $\operatorname{span}\{\pi_{12},|e_3\rangle,|111\rangle\}$ of rank $3$; every basis has weight $3$, $s=2$, and Theorem 4 gives $|T|\ge3+\frac12\cdot3$, i.e. $\ge5$: exact again. The first undecided product cells are $(4,5)$, $(4,6)$ ($5$ or $6$) and $(5,5)$ ($5$ to $8$); whether the seven-term decomposition of $\psi_{5,5}$ in [[S0319]] has a product form is not recorded in that card.

### 1.5 Schmidt rank at most 2, and general $j$

By Lemma 1 (d) every bound for products transfers with a factor $2^{-j}$. Concretely (PROVED): split each term $s$ of Schmidt rank $2^{j_s}\le2^j$ as $\sum_i\lambda_{s,i}\otimes(\langle\lambda_{s,i}|\otimes\mathbb 1)s$ over a stabilizer basis of its $L$-range $V_s$ (any basis may be chosen, so the splitting can be aligned with the factors of other terms to raise multiplicities). The result is a product decomposition $T^\times$ with $|T^\times|\le2^j|T|$, and Theorem 4 and Proposition 2 apply to $T^\times$:
$$|T|\ \ge\ 2^{-j}\Bigl(B+\bigl(1-\tfrac1A\bigr)m(\Lambda')\Bigr)\quad\text{for every basis }\Lambda'\text{ of the }L\text{-factors of }T^\times .$$
For $j=1$ this gives: if the $L$-ranges $V_s$ (two-dimensional codes) admit stabilizer bases whose union is linearly independent, then $|T|\ge\frac12AB$ (Corollary 5 (a) for $T^\times$). Merging products of the block decomposition does not produce Schmidt-rank-$2$ stabilizer terms (e.g. $\frac12(u\otimes u+w\otimes w)=W_3\otimes W_3+|111\rangle|111\rangle$ has $10$ support points), so I have no example where $j=1$ beats products. I found no argument for $j=1$ that does better than splitting; the junk of a rank-$2$ term is the junk of its two factors, so the open core is the same as for products.

What does not transfer: for terms of maximal Schmidt rank (the class that dominates optimal decompositions when $\lambda(a)=\frac12$, [[S32920]]) the splitting costs $2^{a-1}$ per term, so these results say nothing about [[S0338]] beyond the class.

### 1.6 The other two-sided ideas of the brief

- Pairs of bras $(\beta,\gamma)$, one per side: the doubly contracted target is the scalar $\langle\beta|W_a\rangle\langle\gamma|W_b\rangle$, so the constraint is only "some term survives both". Together with the one-sided constraints ($\sigma_L(T)\ge B$, $\sigma_R(T)\ge A$ of [[S33440]]) it is a statement about the multisets of factors and their pairing, not about linear structure. I did not find a small fake for the combined system, nor a bound from it beyond the one-sided ones. (No claim.)
- Rank of the coefficient pattern on junk rows and columns: in the language of (G), the junk rows give relations $\sum_k\lambda_k(x)r_k=0$ and the rank statement they yield is Sylvester ([[S33090]]): $\operatorname{rank}\operatorname{span}\{u_j\}+\operatorname{rank}\operatorname{span}\{v_j\}\le|T|+1$, additive only. Theorem 4 is the refinement that works: instead of counting the relations it uses one basis to eliminate them and pays for the eliminated rows with $R$-peels.
- Double counting of weight-one incidences is Proposition 2; it is quadratic exactly when frame coverage is bounded on one side.
- Structure of near-optimal $W$ decompositions on each side: each frame row $x=e_i$ of (G) is a decomposition of $W_b$, and each frame column one of $W_a$; I used only their sizes ($\ge B$, $\ge A$, via [[S0030]] and the peel). Rigidity ([[S33313]]) applies only at excess $0$, while a frame row of a decomposition with $|T|=o(ab)$ has no reason to be optimal.

## 2 Obstruction

What is proved. In the product class, three mechanisms give $|T|\ge c\,ab$: bounded frame coverage on one side (Proposition 2), few terms outside some basis of the $L$-factors (Theorem 4, Corollary 5 (b)), and its batch form (Corollary 5 (d)). Theorem 4 is genuinely two-sided (basis on $L$, peels on $R$), escapes the one-sided cap [[S33373]]/[[S33440]] (it uses no bras at all), and is exact on the pair products and on the first two levels of the block recursion of [[S0319]].

What is left. By Corollary 5 (c), a product decomposition with $|T|<c\,AB$ has, for every basis of its distinct $L$-factors, more than $\frac{(1-c)AB}{A-1}$ terms outside the basis, and symmetrically on $R$; and the $R$-factors of those outside terms cannot be killed by $(1-c)B$ peels (Corollary 5 (d)). These are decompositions whose $L$-factors are many, light and linearly dependent, on both sides at once. The $L$-side fake of [[S33440]] (2) (all stabilizer states of $\mathcal O_a$ with equal multiplicity) has exactly this shape. Whether a genuine decomposition can have it is the open point, and every fixed peel family kills a dimension-$d$ factor with probability about $2^{-d}$ (the wave-2 barrier), so batch-killing needs factors of low dimension or aligned stabilizers.

Smallest open statements (OPEN).
- (Q32a, batch peel) There is $c>0$ such that every product decomposition $T$ of $W_a\otimes W_b$ with $|T|<c\,ab$ has a basis $\Lambda'$ of its distinct $L$-factors such that the $R$-factors of the terms outside $\Lambda'$ can be killed by at most $(1-4c)\lceil b/2\rceil$ peels. By Corollary 5 (d) and $AB\ge ab/4$ this implies Q18 at $j=0$ with constant $c$, and then at every $j$ with $2^{-j}c$ (Lemma 1 (d)); conversely Q18 with constant $c$ makes Q32a vacuous. So Q32a is a reformulation that says where the work is: in decompositions with heavy $L$-relations, the $R$-factors carrying the relations must be killable in batches.
- (Q32b, first milestone) Is $\lambda_0(a)>1$ for some $a$, i.e. $P_0(a,b)\ge(1+\varepsilon)b$ for all large $b$? Every one-sided $L$-argument certifies at most slope $1$ at fixed $a$ ([[S33440]] (2)), and the best known product slope is $\max(\frac7{11},\frac3{4+9/(2a)})<\frac34$; so a yes needs both sides, and at fixed $a$ it is about decompositions of size $\le(2+2\varepsilon)B$, which leave at least $\frac{A-2-2\varepsilon}{A-1}B$ terms outside every $L$-basis (Corollary 5 (c)), whose $L$-factors are spread over the $N_{a-1}$ stabilizer states of $\mathcal O_a$.
- Finite cells: $P_0(4,5)$, $P_0(4,6)\in\{5,6\}$ and $P_0(5,5)\in[5,8]$ (Proposition 6).

Bearing on the goal: Q18 at $j=0$ with $c=\frac14$ is the product-class form of [[S0339]]; Theorem 4 is a class result and, by [[S32920]], optimal decompositions at $\lambda(a)=\frac12$ are maximally entangled up to $o(b)$ terms, so none of this reaches [[S0338]] without a way to handle maximal Schmidt rank.

## Hand-back

Line 32 (ids S33590–S33596 used, S33597–S33619 free). Q18 is not settled: no quadratic bound for all product decompositions. Everything is by hand; `ledger/` is untouched.
- PROVED (S33590): $P_j(a,b)$ is symmetric, monotone and subadditive, and $\gamma\le P_j\le P_0\le2^jP_j$. So Q18 is the single question $\lambda_0(a):=\lim_bP_0(a,b)/b\ge c\,a$; Schmidt rank $\le2^j$ follows with $2^{-j}c$. Known: $\max(\frac7{11},\frac3{4+9/(2a)})\le\lambda_0(a)\le\frac12\lceil a/2\rceil$. The block recursion of S0319 is all products, so $P_0(3^i,3^i)\le\frac{9^i+3}4$.
- PROVED (S33591): if every $L$-factor contains at most $t$ weight-one strings, then $|T|\ge a\lceil b/2\rceil/t$. This gives quadratic bounds for bounded support dimension on one side, and about $ab/6$ on every block decomposition.
- PROVED (S33592), peel lemma: any $Z$-odd stabilizer state is killed by one Pauli projector plus at most two restrictions, and a weighted $W$ stays a weighted $W$ of width at least $f-2$. So $N$ chosen states cost at most $N$ in $\chi(W_b)$.
- PROVED (S33593), basis theorem, the main result. For a product decomposition $T$ and any basis $\Lambda'$ of its distinct $L$-factors, with $m(\Lambda')$ the number of terms carrying a basis factor, $|T|\ge B+(1-\frac1A)m(\Lambda')$. Equivalently $m(\Lambda')\ge A(B-s)$, where $s$ is the number of terms outside the basis. Batch form: $|T|\ge s+A(B-s^*)$, with $s^*$ the number of peels needed to kill the outside $R$-factors.
  - It is genuinely two-sided: linear algebra on $L$, $W$-peels on $R$. It uses no bras, so it escapes S33373/S33440.
  - Corollaries: independent $L$-factors give $|T|\ge\lceil a/2\rceil\lceil b/2\rceil$. A basis with $s\le(1-c)B$ gives $|T|\ge cAB$. Any $T$ with $|T|<cAB$ leaves more than $\frac{(1-c)AB}{A-1}$ terms outside every $L$-basis, and more than $(1-c)A$ outside every $R$-basis.
  - Exact on pair products, $\psi_{3,3}$, the 5-term $\psi_{3,5}$ and the $\psi_{9,9}$ block (bound $20.2$, size $21$); $173.7$ against $183$ at $\psi_{27,27}$. At $a=3$ it gives $2B-\min m$, extending S32894 (Prop 9) to every decomposition with three factors spanning two dimensions.
- PROVED (S33594), small cells: $P_0=\gamma$ wherever $\gamma$ is known: rows $a\le2$, $(3,3)=3$, $(3,4)=(4,4)=4$, $(3,5)=(3,6)=5$. All upper bounds are explicit product decompositions. The lower bounds are by hand only for $a\le2$ and $(3,3)$; the others use the computation cards S0372, S0323, S0324. Undecided: $P_0(4,5)$ and $P_0(4,6)$ (each $5$ or $6$), and $5\le P_0(5,5)\le8$.
- $j=1$: splitting each rank-2 term over a stabilizer basis of its $L$-range reduces it to products at a factor $2$. I found nothing better, and the junk is the same.
- The brief's other ideas: bra pairs (scalar target), junk-row rank (only Sylvester, S33090), weight-one incidences (= S33591) and rigidity (applies only at excess $0$). I recorded what each gives in Section 1.6; none goes beyond the results above.
- OPEN, smallest statements:
  - S33595 (batch peel): in small decompositions, can the $R$-factors carrying the $L$-relations be killed in batches, at most $(1-4c)B$ peels for some $L$-basis? A yes implies Q18 with constant $c$. It is a reformulation that locates the work.
  - S33596 (first milestone): is $\lambda_0(a)>1$ for some $a$? One-sided arguments are capped at $1$. At fixed $a$ a counterexample needs $L$-factors spread over the whole odd-sector dictionary, the shape of the S33440 fake.
  - Neither statement touches S0338 beyond the product class (S32920).
- Proposed cards: `cards-32/S33590`–`S33596`.
