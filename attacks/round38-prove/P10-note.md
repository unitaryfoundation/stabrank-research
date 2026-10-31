# P10 note: proofs and counterexamples

Round 38, group P10, ids S4410-S4413. Notation of `S0100`: $R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, $v=v_\varpi$, $K=\mathbb Q(i)$, stabilizer states $s=\tau\mathbf 1_A$ with $\tau$ a $\mu_4$-valued Clifford phase. On a plane $Q$ with affine coordinates $(a,b)$, the phase $(-1)^{ab}$ is $-1$ at exactly one point, and by translation at any chosen point.

## S3527: refuted

Reading taken. "Active pieces consist of the cluster pieces" is read strictly in Example A (all of $C_p$ active on the bridge cell) and weakly in Example B (the active pieces of $C_p$). "Interior" is defined in the Statement only by the parenthesis $r_p\ge2$. "Reduced bridge" is read as the restriction of the bridge term to $\Omega_b$; with one bridge, or with disjoint cells, independence is automatic under any reading.

**Rank fact.** If $P\subseteq\mathbb F_2^m$ is a set of $w$ affinely independent points, then $\chi(\mathbf 1_P)\ge\chi(W_w)$. Indeed the affine injection of the affine hull of $P$ into $\mathbb F_2^w$ sending $P$ to $e_1,\dots,e_w$ pushes any stabilizer decomposition of $\mathbf 1_P$ (restricted to the hull) to one of $W_w$ with the same number of terms. By `S0030`, $\chi(W_w)=\lceil w/2\rceil$.

**Example A: $d_p=1$, $r_p=2$, $M=3$, all of $C_p$ active.** Coordinates $(x_1,x_2,x_3,x_4,w)\in\mathbb F_2^5$. Let $q=x_1x_2+x_3x_4$ on $Q=\{w=0\}$ and $a=1100$. The set $\{q=1\}$ has six points: $a$, $b=1110$, $c=1101$, $d=0011$, $e=1011$, $f=0111$. Put
$$s_1=\mathbf 1_Q,\quad s_2=(-1)^q\mathbf 1_Q,\quad s_3=-\delta_{(a,0)}+\delta_{(a,1)},\qquad t=\tfrac12s_1-\tfrac12s_2+s_3 .$$
$s_3$ is a stabilizer state on the line $\{x=a\}$. On $Q$, $\frac12(s_1-s_2)=\mathbf 1_{q=1}$, and $s_3$ removes $(a,0)$ and adds $(a,1)$. So $t=\mathbf 1_P$ with $P=\{(b,0),(c,0),(d,0),(e,0),(f,0),(a,1)\}$, a $0/1$ vector.

$P$ is affinely independent. An even subset containing $(a,1)$ has sum with $w=1$. Pairs in the other five points have non-zero sum. The sum of $b,c,d,e,f$ is $a$, so a $4$-subset omitting $y$ has sum $a+y\ne0$. Hence $\chi(t)\ge\chi(W_6)=3$, so $\chi(t)=3=M$.

Hypotheses. $C_1=\{s_1,s_2\}$ on $A_1=Q$, $C_2=\{s_3\}$ on $A_2=\{x=a\}$. The one bridge cell is $\Omega_b=\{(a,0)\}$, with $T_b=\{s_1,s_2,s_3\}$: all of $C_1$, one bridge piece $l_b=s_3$ with non-zero term, $s_b=0$. $N_1=Q\setminus\{(a,0)\}\ne\emptyset$. One reduced bridge is independent. $r_1=2\ge d_1+1$. The sealed conclusion reads $\chi(t)\le3-1=2$. False. Also "at most $d_p-1=0$ states" would say the cluster sum vanishes.

**Example B: $d_p=2$, $r_p=2$, $M=4$.** On $\mathbb F_2^7$ let $g=e_1+e_2+e_3$, $f=e_4+e_5+e_6$, $Q_1=\{e_1,e_2,e_3,g\}$, $Q_2=\{e_4,e_5,e_6,f\}$, disjoint planes. Let $s_1$ be $+1$ on $e_1,e_2,e_3$ and $-1$ at $g$, supported on $Q_1$; $s_2$ likewise on $Q_2$ with $-1$ at $f$; $s_3=\mathbf 1_{\{g,e_7\}}$; $s_4=\delta_f$. Then $W_7=s_1+s_2+s_3+s_4$: the values at $g$ and $f$ are $-1+1=0$, and every $e_i$ has value $1$. So $\chi(W_7)=4=M$ by `S0030`.

Take $C_1=\{s_1,s_2\}$ on $A_1=\{x_7=0,\ |x|\text{ odd}\}$, $C_2=\{s_3\}$, $C_3=\{s_4\}$. The bridge cells are $\{g\}$ and $\{f\}$, with $T=\{s_1,s_3\}$ and $\{s_2,s_4\}$. $N_1\ne\emptyset$; the two reduced bridges have disjoint supports; $d_1=2$, $r_1=2$. The sealed conclusion reads $\chi(W_7)\le3$. False.

**Not settled.** With all of $C_p$ active on two bridges and $d_p=2$, I have no counterexample: the $W$-type rank bound is the only exact lower bound I can use, and the quadric sizes do not fit. Example A already meets the Statement as sealed.

**What else fails in the text.** For $d_p=0$ it asks for $-1$ states. For $d_p\ge3$, replacing $C_p$ by $d_p-1$ states gives $M-r_p+d_p-1$, which does not imply the display. The missing hypothesis is constancy: in Example A, $t$ is non-constant on $N_1$.

## S4410: successor of S3527

**Statement.** Let $t=\sum_{l\in[M]}c_ls_l$ on $\mathbb F_2^n$ with $c_l\in K$. Let $C\subseteq[M]$, $r=|C|$, let $A$ be a flat containing every $\mathrm{supp}\,s_l$, $l\in C$, let $F_1,\dots,F_d$ ($d\ge0$) be pairwise disjoint non-empty subflats of $A$, $N=A\setminus\bigsqcup_bF_b$, and $h=\sum_{l\in C}c_ls_l$. Suppose $h\equiv n$ on $N$ and $h\equiv h_b$ on $F_b$, for constants $n,h_b\in K$. Then:

1. $h=n\mathbf 1_A+\sum_b(h_b-n)\mathbf 1_{F_b}$ and $\chi(t)\le M-r+1+d$.
2. If $l_1,\dots,l_d\in[M]\setminus C$ are distinct and each $E_b=(h_b-n)\mathbf 1_{F_b}+c_{l_b}s_{l_b}$ has $\chi(E_b)\le1$, then $\chi(t)\le M-(r-1)$.
3. The constancy of $h$ holds if $t\equiv n$ on $N$ with the pieces outside $C$ cancelling there, and if on each $F_b$ the function $t$ is constant and the pieces outside $C$ are $l_b$, with $s_{l_b}$ constant on $F_b$, plus pairwise disjoint subsets with zero sum on $F_b$.

**Proof.** (1) Both sides vanish off $A$, equal $n$ on $N$, and equal $h_b$ on $F_b$. Then $t=h+\sum_{l\notin C}c_ls_l$ gives $(1+d)+(M-r)$ terms. (2) $t=n\mathbf 1_A+\sum_bE_b+\sum_{l\notin C,\ l\ne l_b}c_ls_l$ has $1+d+(M-r-d)$ terms. (3) On $N$, $h=t$. On $F_b$, `S3721` deletes the zero-sum subsets from the cell equation, so $h=t-c_{l_b}s_{l_b}$ is constant. $\square$

Test. Example A fails the hypothesis, since $h=\mathbf 1_{q=1}$ is non-constant on $N$. With $Q$ a plane, $s_2=(-1)^{ab}\mathbf 1_Q$, $F=\{(1,1)\}$, $c_1=c_2=\frac12$, $s_3=\delta_F+\delta_B$, $c_3=1$: $n=1$, $h_F=0$, $E=\delta_B$, and $t=\mathbf 1_Q+\delta_B$ has $\chi\le2=M-1$, as clause 2 says.

If $s_{l_b}=\alpha\mathbf 1_{F_b}+\gamma\mathbf 1_{B_b}$ with $F_b\sqcup B_b$ a flat, then $E_b=(g_b-n)\mathbf 1_{F_b}+c_{l_b}\gamma\mathbf 1_{B_b}$, where $g_b=t|_{F_b}$. So $\chi(E_b)\le1$ if $g_b=n$, or if $c_{l_b}\gamma/(g_b-n)\in\mu_4$. The first is the case of an exact edge term. The global version without phantoms is `S4273`(3).

## S3534: outcome B

**Clause 1.** "Tree-compatible direction spaces" and "distinct level hyperplanes" are defined nowhere (`S2200`, `S0562`, `S0662`, route 14). The parts that can be tested fail. All hypotheses on the fibres hold in both examples below, and no global affine section exists.

*Example C, a two-strand chain, $L=1$.* Coordinates $(x_0,\dots,x_3,\ell)$, $q_0=x_0x_1+x_2$, $F_1=\{x_0=x_2=0\}$, $F_2=\{x_0=1,x_2=x_1\}$, the example of `S0662` as written out in `attacks/round35-repair/succ-14-note.md`, Section 1, without $p_1,p_2$ and without the qubits $y_1,y_2$ there. Pieces: $u=\mathbf 1_{\ell=0}$, $u'=(-1)^{q_0}\mathbf 1_{\ell=0}$, $B_a=(-1)^\ell\mathbf 1_{F_a\times\mathbb F_2}$, $v_a=-(-1)^{x_3}\mathbf 1_{F_a\times\{1\}}$, and
$$t=\tfrac14(u+u')-\tfrac12(B_1+B_2)-\tfrac12(v_1+v_2)=\mathbf 1_{(F_1\sqcup F_2)\cap\{x_3=0\}}\otimes\mathbf 1_{\ell=1}.$$
Lift with one ancilla $y$: $\tilde u=u\otimes\delta_0$, $\tilde u'=u'\otimes\delta_0$, $\tilde B_1=B_1\otimes\delta_0$, $\tilde v_1=v_1\otimes\delta_0$, $\tilde v_2=v_2\otimes\delta_1$, and $\tilde B_2(x,\ell,y)=B_2(x,\ell)\mathbf 1_{y=\ell}$. Each is a stabilizer state: $\tilde B_2$ lives on the flat $F_2\times\{(\ell,\ell)\}$. The same coefficients give $\tilde t$, equal to $t$ placed at $y=0$ over $F_1$ and at $y=1$ over $F_2$. It is $0/1$, and $\Phi_{\mathbf 1}\tilde t=t$. Each cluster (grouped by support) has a graph fibre over its flat, $U^\perp=0$, and the fibres agree on every overlap, since each base point has one height: $0$ at level $0$, $0$ over $F_1\times1$, $1$ over $F_2\times1$.

An affine $y_{\mathrm{glob}}(x,\ell)$ vanishing on $\{\ell=0\}$ is $0$ or $\ell$. The first fails over $F_2\times1$, the second over $F_1\times1$. So clause 1 fails for this chain.

*Example D, lossless, $M=2$.* Base plane $(a,b)$, one ancilla. $\tilde s_1=\mathbf 1_{\{(0,0,1),(1,0,0)\}}$, $\tilde s_2=\mathbf 1_{\{(1,1,0),(0,1,0)\}}$, $\tilde t=\tilde s_1+\tilde s_2$. The four points have non-zero sum, so $\tilde t$ is not a stabilizer state and $\chi(\tilde t)=2$. With $\varphi=(1,i)$, $c=\Phi_\varphi\tilde t$ has values $i,1,1,1$ at $00,10,11,01$. This is not a stabilizer state, since a Clifford phase on a plane with three values $1$ has fourth value $\pm1$. So $\chi(c)=2$, a lossless lift. The clusters are singletons on the lines $\{b=0\}$, $\{b=1\}$, which are distinct level hyperplanes with no overlap, so the fibre hypothesis is vacuous. An affine section would need $y(00)+y(10)+y(11)+y(01)=0$, but the heights $1,0,0,0$ sum to $1$. Here $c$ is not a bridge-forest target in the strict sense of `S2200` (blocks with two pieces), so C alone is not claimed; Example C has no rank attainment.

**Clause 2.** The pullback itself is correct, and is in S4411. "Apply directly" is not. `S2202` and `S3528` are refuted; `S4272` and `S2203` need the stabilizer basis and rank attainment. The pulled-back pieces can be dependent: $\tilde s_1=r\otimes(1,1)$, $\tilde s_2=r\otimes(1,-1)$ with section $y=0$ both give $r$. And $\chi(t^{(0)})$ can drop below $M$: $\tilde t=\mathbf 1_{\{(0,0),(1,0),(1,1)\}}=\delta_0\otimes\delta_0+\delta_1\otimes(1,1)$ has rank $2$, and its section $y=0$ is $\mathbf 1$, of rank $1$.

## S4411: successor of S3534

**Statement.** Let $A_0,\dots,A_K\subseteq\mathbb F_2^n$ be non-empty flats with directions $W_p$, let $G$ be a finite $\mathbb F_2$-space, $f_p:A_p\to G$ affine, $H_j=\mathrm{aff}(A_0\cup\dots\cup A_{j-1})$ with direction $D_j$. Suppose condition (H): for each $j\ge1$, either (a) $H_j\cap A_j=\emptyset$ and $D_j\cap W_j=0$, or (b) there is $i<j$ with $A_i\cap A_j\ne\emptyset$, $f_i=f_j$ on $A_i\cap A_j$, and $D_j\cap W_j\subseteq W_i$. Then:

1. There is an affine $f:\mathbb F_2^n\to G$ with $f|_{A_p}=f_p$ for all $p$.
2. Let $D\le\mathbb F_2^k$, $G=\mathbb F_2^k/D$, and $\tilde t=\sum_{l=1}^M\gamma_l\tilde s_l\in\{0,1\}^{2^{n+k}}$ with $\mathrm{supp}\,\tilde s_l=\{(x,y):x\in A_{p(l)},\ y\in\text{the coset }f_{p(l)}(x)\}$. Then there is an affine $y_{\mathrm{glob}}:\mathbb F_2^n\to\mathbb F_2^k$ with $y_{\mathrm{glob}}(x)\in f_{p(l)}(x)$ for all $l$ and $x\in A_{p(l)}$. The functions $s''_l(x)=\tilde s_l(x,y_{\mathrm{glob}}(x))$ are stabilizer states with support $A_{p(l)}$, and $t^{(0)}(x)=\tilde t(x,y_{\mathrm{glob}}(x))=\sum_l\gamma_ls''_l(x)$ is $0/1$.

**Proof.** (1) Build affine $g_j:H_j\to G$ with $g_j|_{A_i}=f_i$ for $i<j$, starting from $g_1=f_0$. Write bars for linear parts. Given $g_j$:

Case (b). Take $o\in A_i\cap A_j$; then $o\in H_j$. For $w\in D_j\cap W_j$ we have $w\in W_i$, so $o+w\in A_i\cap A_j$, whence $g_j(o+w)=f_i(o+w)=f_j(o+w)$, and also $g_j(o)=f_j(o)$. So $\bar g_j=\bar f_j$ on $D_j\cap W_j$, and $\phi(d+w)=\bar g_jd+\bar f_jw$ is well defined on $D_j+W_j$. Extend $\phi$ linearly to $\mathbb F_2^n$ and put $g(x)=g_j(o)+\phi(x+o)$. On $H_j$, $x+o\in D_j$ gives $g=g_j$. On $A_j$, $x+o\in W_j$ gives $g=f_j(o)+\bar f_j(x+o)=f_j$.

Case (a). Take $o\in H_j$, $o'\in A_j$, $v=o+o'$. Disjointness gives $v\notin D_j+W_j$, and the sum $D_j+W_j$ is direct. So $\phi(d+w+\epsilon v)=\bar g_jd+\bar f_jw+\epsilon(g_j(o)+f_j(o'))$ is well defined. Extend it and put $g(x)=g_j(o)+\phi(x+o)$. On $H_j$, $g=g_j$. For $x=o'+w$, $g(x)=f_j(o')+\bar f_jw=f_j(x)$.

Put $g_{j+1}=g|_{H_{j+1}}$. After step $K$ extend affinely to $\mathbb F_2^n$.

(2) Pick a linear section $\rho:G\to\mathbb F_2^k$ of the quotient and put $y_{\mathrm{glob}}=\rho\circ f$. It is affine, and $y_{\mathrm{glob}}(x)$ lies in the coset $f(x)=f_{p(l)}(x)$. Let $\iota(x)=(x,y_{\mathrm{glob}}(x))$, an affine injection. Then $\iota(x)\in\mathrm{supp}\,\tilde s_l$ iff $x\in A_{p(l)}$. A Clifford phase restricted to a flat and pulled back by an affine injection is a Clifford phase, so $s''_l=\tilde s_l\circ\iota$ is a stabilizer state with support $A_{p(l)}$. The rest is evaluation at $\iota(x)$. $\square$

Test. Two parallel lines fail (a), since $D_1\cap W_1\ne0$: Example D. The chain of Example C fails (b) at the second bridge: $D_j$ contains the level direction $e_\ell$, and $W_i$ for the level-$0$ flat does not. A path of three lines $\{b=0\}$, $\{a=1\}$, $\{b=1\}$ in a plane fails (b) at the third, and indeed heights $1,0,0,0$ glue on overlaps but are not affine. If $A_j=F_j\sqcup(F_j+c_j)$ with $F_j\subseteq A_0$ and $c_1,\dots,c_K$ independent modulo $W_0$, then $D_j\cap W_j=\mathrm{dir}\,F_j\subseteq W_0$, so (b) holds with $i=0$.

## S2510: outcome B

The sealed text cannot be proved as written. "Propagating" has no definition for clusters. $\beta^{\mathrm{nf}}$ needs $n_p$, which does not exist on blocks with $t$ non-constant on $N_p$. Its clause 2 is derived from the false clauses of `S2509`. The main branch of clause 3 is what S4412 proves, under one hypothesis (NM) that is vacuous when all $r_p=2$. What is open is stated at the end of the proof.

## S4412: successor of S2510

**Reading of `S2508`.** Every realised cell inside $N_p$ has at most two pieces, and $\mathcal G_2(N_p)$ is the graph of its $2$-way cells. On $F_b$ the cells are $\{s_{p,1},s_{b,1}\}$ or $\{s_{p,1},s_{p,j},s_{b,1}\}$. So at most one $s_{p,j}$, $j\ge2$, is active at a point of $B_p$; the supports $A_{p,j}$, $j\ge2$, are pairwise disjoint.

**Statement.** Let $\mathfrak H$ be a loopy cluster bridge hypergraph with this reading, $t=\sum c_{p,j}s_{p,j}\in\{0,1\}^{2^n}$, $\chi(t)=M$. Put $e_p=\max_j(-v(c_{p,j}))$. Assume (NM): if $e_p\ge3$ and $A_{p,j},A_{p,j'}$ ($j,j'\ge2$) meet one child footprint, then $t$ has the same value on the $2$-way cells $\{s_{p,1},s_{p,j}\}$ and $\{s_{p,1},s_{p,j'}\}$ of $N_p$. Then:

1. $\mathcal G$ is a rooted forest.
2. If $E:=\max_pe_p\ge3$, there are a root $r$ with $e_r=E$, a subtree $\mathcal T\ni r$ and $L\ge1$ such that blocks of level $<L$ have $e_p\ge3$, some block of level $L$ has $e_p\le2$, every edge of $\mathcal T$ out of a block of level $<L$ has $e_b\ge e_p-2$, and the level sizes satisfy $\beta_k\ge\sum_{i<k}\beta_i$ for $1\le k\le L$.
3. $e^{\min}(V,t)\le e(B,t)\le2\log_2M$.

**Step 0: which pieces are active.** $s_{q,j}$, $j\ge2$, lives in $B_q$, and $s_{q,1}$ on $F_q\sqcup B_q$. So on $N_p$ only $C_p$ is active, and on $F_b$ only $C_p$ and $s_{b,1}$. Since $\chi(t)=M$, every $c_{p,j}\ne0$.

**Step 1: forest.** $|F_b|=|B_b|$ and $F_b\subseteq B_{p(b)}$. Around a directed cycle the sizes are equal, so $F_{p_{j+1}}=B_{p_j}$ and $N_{p_j}=\emptyset$. But $s_{p,1}$ is active on all of $B_p$, so each $2$-way cell in $N_p$ contains it; hence $\mathcal G_2(N_p)$ is a star, and connectedness on $r_p\ge2$ vertices gives a non-empty cell $\Omega_{p,j}=\Omega_{\{s_{p,1},s_{p,j}\}}$ in $N_p$ for each $j\ge2$. So $N_p\ne\emptyset$, a contradiction. A self-loop contradicts $F_b\cap B_b=\emptyset$. In-degree at most $1$ and no directed cycle give a rooted forest.

**Step 2: ties.** If $e_p\ge1$, `S2500`(2) on the cells $\Omega_{p,j}$ gives $-v(c_{p,j})=e_p$ for all $j$, and `S2500`(1) excludes a $1$-way cell in $N_p$. So $N_p=\bigsqcup_{j\ge2}\Omega_{p,j}$.

**Step 3: deep blocks.** Let $e_p\ge3$. By `S4190`(2) no cell $\Omega_{p,j}$ has rank $2$, so by `S4190`(1) $t\equiv n_{p,j}\in\{0,1\}$ on $\Omega_{p,j}$ and the ratio $s_{p,j}/s_{p,1}$ is constant there. Since $s_{p,1}\equiv\gamma_p$ on $B_p$, this gives $s_{p,j}\equiv\theta_{p,j}\in\mu_4$ on $\Omega_{p,j}$. Put $\hat s_{p,j}=\theta_{p,j}^{-1}s_{p,j}$, $\hat c_{p,j}=\theta_{p,j}c_{p,j}$, $a_p=c_{p,1}\gamma_p$. Then $a_p+\hat c_{p,j}=n_{p,j}$, and $v(a_p)=-e_p$.

For $x\in F_b$, $b\in\mathrm{ch}(p)$, let $\lambda(x)=\hat s_{p,j}(x)$ if $s_{p,j}$ is active at $x$, and $\lambda(x)=0$ if no $j\ge2$ is. With $\beta_b=c_{b,1}\alpha_b$,
$$t(x)=a_p(1-\lambda(x))+n_{p,j}\lambda(x)+\beta_b.\tag{1}$$
(the middle term is absent when $\lambda(x)=0$.) For $x,x'\in F_b$, (1) gives $a_p(\lambda(x)-\lambda(x'))\in R$. Distinct elements of $\mu_4\cup\{0\}$ differ by valuation at most $2$, and $e_p\ge3$. So $\lambda\equiv\lambda_b$ is constant on $F_b$.

Call $b$ a *reset* child if $\lambda_b=1$. Otherwise put $\delta_b=v(1-\lambda_b)\in\{0,1,2\}$. By (1), $\beta_b$ differs from $-a_p(1-\lambda_b)$ by an element of $R$, and $-v(a_p(1-\lambda_b))=e_p-\delta_b\ge1$. So $-v(c_{b,1})=e_p-\delta_b$, and Step 2 at $b$ gives
$$e_b=e_p-\delta_b\ge e_p-2.\tag{2}$$

**Step 4: the top reaches a root.** Let $E\ge3$ and take $p$ with $e_p=E$ at least distance from its root. If $p$ is not a root, let $q$ be its parent and $x\in F_p$. The cell at $x$ contains $s_{p,1}$ of depth $E$, and its other pieces lie in $C_q$, of depth less than $E$. That is one top piece, against `S2500`. So $p$ is a root; call it $r$.

**Step 5: the tree.** Let $\mathcal T$ be the smallest set containing $r$ such that if $p\in\mathcal T$ and $e_p\ge3$, then every non-reset child of $p$ is in $\mathcal T$. Level means distance from $r$.

*$\mathcal T$ has a block with $e_p\le2$.* Suppose not. For $p\in\mathcal T$ put $D_p=\gamma_p^{-1}s_{p,1}-\sum_{j\ge2}\hat s_{p,j}$. By Steps 2 and 3 it vanishes on $N_p$, equals $1-\lambda_b$ on $F_b$ for $b\in\mathrm{ch}(p)$, equals $\hat\alpha_p:=\alpha_p/\gamma_p$ on $F_p$ if $p\ne r$, and vanishes elsewhere. Put $w_r=1$ and $w_b=-w_p(1-\lambda_b)/\hat\alpha_b$ for $b\in\mathcal T$ with parent $p$. Then $\sum_{p\in\mathcal T}w_pD_p=0$: the two contributions on $F_b$ cancel for $b\in\mathcal T$, and a reset child contributes $0$. The coefficient of $s_{r,1}$ is $\gamma_r^{-1}\ne0$, against the independence of $B$.

Let $L$ be the least level of a block of $\mathcal T$ with $e_p\le2$. Then $L\ge1$, and (2) gives the edge claim, so $E\le2L+2$.

**Step 6: the level inequality.** Fix $1\le k\le L$. Let $\mathcal P$ be the blocks of $\mathcal T$ of level $<k$, all deep, and $\partial$ those of level $k$, so $|\partial|=\beta_k$. Let $W=\bigsqcup_{p\in\mathcal P}C_p\sqcup\{s_{b,1}:b\in\partial\}$ and let $f$ be the part of $t$ on $W$.

For $p\in\mathcal P$ write $J_1(p)=\{j\ge2:n_{p,j}=1\}$, $J_0(p)=\{j\ge2:n_{p,j}=0\}$, and
$$I_p=\mathbf 1_{B_p}\ \text{ if }J_0(p)=\emptyset,\qquad I_p=\sum_{j\in J_1(p)}\mathbf 1_{A_{p,j}}\ \text{ otherwise.}$$
By Step 2, $I_p=n_{p,j}$ on $\Omega_{p,j}$. On a footprint $F_b$ of $p$ take $x$ with $s_{p,j}$ active: $I_p(x)=n_{p,j}$, in both cases.

*Non-reset child $b$ of $p$.* If $\lambda_b=0$, then no $A_{p,j}$ meets $F_b$, $t=a_p+\beta_b$ is constant on $F_b$ and so is $I_p$. If $\lambda_b\ne0$, every point of $F_b$ lies in exactly one $A_{p,j}$, and by (NM) all these $j$ have one value $n_{p,j}$. So $t$ is constant on $F_b$ by (1), and so is $I_p$. Either way
$$\epsilon_b:=t-I_p\ \text{ is constant on }F_b,\qquad\epsilon_b\in\{0,\pm1\}.$$

*Reset child $b$ of $p$.* For $x\in F_b$, $\lambda(x)=1$, so $\sum_jc_{p,j}s_{p,j}(x)=a_p+\hat c_{p,j}=n_{p,j}=I_p(x)$.

*The identity.* We claim
$$f=\sum_{p\in\mathcal P}I_p+\sum_{b\in\mathcal T,\ 1\le\mathrm{lev}(b)\le k}\epsilon_b\mathbf 1_{F_b}+\sum_{b\in\partial}c_{b,1}\gamma_b\mathbf 1_{B_b}.\tag{3}$$
Check at $x$, using Step 0. On $N_p$, $p\in\mathcal P$: all active pieces are in $W$, so $f=t=n_{p,j}=I_p$. On $F_b$, $b\in\mathcal T$ a child of $p\in\mathcal P$: all active pieces are in $W$, so $f=t=I_p+\epsilon_b$. On $F_b$, $b$ a reset child of $p\in\mathcal P$: the active pieces in $W$ are those of $C_p$, so $f=I_p$. On $B_b$, $b\in\partial$: $f=c_{b,1}\gamma_b$. Every other point has no active piece of $W$ and no term on the right: a non-reset child of $p\in\mathcal P$ always lies in $\mathcal T$, of level at most $k$.

*The count.* For $p\in\mathcal P$, group the terms of (3) that live on $F_p\sqcup B_p$.

- $p=r$: only $I_r$. It costs $1$ if $J_0=\emptyset$, and $|J_1|\le r_r-2$ otherwise.
- $p\ne r$, $J_0(p)=\emptyset$: $\epsilon_p\mathbf 1_{F_p}+\mathbf 1_{B_p}$ on the flat $S_p=F_p\sqcup B_p$ is $\mathbf 1_{B_p}$, $\mathbf 1_{S_p}$, or $(-1)^{\ell}\mathbf 1_{S_p}$ with $\ell$ the affine form cutting $S_p$. One stabilizer state.
- $p\ne r$, $J_0(p)\ne\emptyset$: one state for $\epsilon_p\mathbf 1_{F_p}$ and $|J_1(p)|\le r_p-2$ flats.

In every case the cost is at most $r_p-1$. Each $b\in\partial$ costs at most $2$ against the one piece $s_{b,1}$. So
$$\chi(t)\le\chi(f)+(M-|W|)\le\sum_{\mathcal P}(r_p-1)+2|\partial|+M-\sum_{\mathcal P}r_p-|\partial|=M-|\mathcal P|+|\partial|.$$
With $\chi(t)=M$: $\beta_k\ge\sum_{i<k}\beta_i$. No constancy is used at level $k$.

**Step 7: conclusion.** If $E\le2$, then $e(B,t)\le2\le2\log_2M$, as $M\ge2$. If $E\ge3$: $\Sigma_k=\sum_{i\le k}\beta_i$ has $\Sigma_0=1$ and $\Sigma_k\ge2\Sigma_{k-1}$ for $k\le L$, so $|V(\mathcal T)|\ge2^L$. As $r_p\ge2$, $M\ge2^{L+1}$. With Step 5, $E\le2L+2\le2\log_2M$. Finally $e^{\min}(V,t)\le e(B,t)$ by `S0100`. $\square$

**Tests.** $M=2$, one root: Step 5 gives $E\le2$; $\frac12(\mathbf 1+(-1)^q)$ attains it. Path $p_0\to p_1\to p_2$ with $p_0,p_1$ deep, all $r=2$: (3) writes five pieces as four states, so $\chi(t)\le M-1$: such a $t$ is not rank-attaining, which is what the failed inequality $\beta_2=1\ge2$ says. Note A of `referee-N69.md` ($r=3,2$, $M=5$, depth $4$): (NM) holds, and $4\le2\log_25$; the deeper chain $M=7$, depth $6$, has $6>2\log_27$, so the theorem says it is not rank-attaining, and indeed $k=2$ gives $\chi\le6$. The two-strand chain has $\beta=(1,2,2,\dots)$, so $k=2$ fails: $\chi<M$, as in `S0921`. The value $2\log_2M$ is attained at $M=2$.

**Against the sealed text and the gaps of `referee-N69.md`.** Gap 1, constancy for $r_p\ge3$: replaced by cell values and the flats $\mathbf 1_{A_{p,j}}$. Gap 2, terminal blocks: the cut does not touch level $k$, so nothing is asked of them. Gap 3: $\mathcal T$ starts at a root and is defined here, and non-members are reset children, handled in (3). Gap 4: the bound is on block count, and needs no $c^{\mathrm{cut}}$. Gap 5: depth at most $2$ at the end is Step 5's independence argument, and $2$-way footprints are $\lambda_b=0$, $\delta_b=0$.

**What stays open.** The proof uses (NM) only at non-reset children, and there it can fail only with $\lambda_b=-1$. Indeed, by (1), $t=\beta'+n_{p,j}\lambda_b$ on $F_b$ with $\beta'$ constant, so two values of $n_{p,j}$ force $\beta',\beta'+\lambda_b\in\{0,1\}$, that is $\lambda_b=-1$, $\beta'=1$, $t=1-n_{p,j}$. Then $\epsilon_b$ is $\pm1$ on a partition of $F_b$ into subflats, and using $s_{p,j}$ in place of $\mathbf 1_{A_{p,j}}$ loses the merge at other children. So the clusters with such a footprint remain open; I have neither a proof nor a counterexample.

**Remark on `S2203`.** Blocks with $N_p\ne\emptyset$ and $r_p=2$ are the case $r_p=2$ here, and the hypothesis $Z_p=\bigsqcup F_b$ of `S2203` is not needed. So the last bound of `S2203` clause 2 holds for rank-attaining $t$ when every $N_p\ne\emptyset$, in spite of the gap at terminal blocks. The inequality with $\beta^{\mathrm{nf}}$ in `S2203` clause 1 is not recovered: S4412 gives $\beta_k$.

## S3538: outcome D

At $k=0$ (no ancilla, $y_{\mathrm{glob}}$ trivial, $c=\tilde t$) hypotheses (1), (2) are empty and (3) says $(B,c)$ is phantom-collapsible above shell $2$ (`S4274`). So S3538 contains:

**(L)** If $t=\sum_{l\le M}c_ls_l$ is $0/1$, $\chi(t)=M$, and the decomposition is phantom-collapsible above shell $2$, then $\max_l(-v(c_l))\le2\log_2M+2$.

Every multiplicity-$3$ rank-attaining decomposition is an instance. That is a basis form of `S0925` on such spans, stronger in one way since it bounds the given basis and not $e^{\min}$. I could not prove it: Step 6 above needs the tree of $\mathcal G$, and (L) has no such structure. I found no counterexample, since one needs an exact lower bound on $\chi$.

A second lemma is missing for $k\ge1$. Pulling back gives a $0/1$ vector $t^{(0)}$ with the same coefficients, but $\chi(t^{(0)})$ may be below $M$ (Section S3534), and then (L) does not apply to it. Collapsibility of the pullback does not obviously pass to $(\tilde B,\tilde t)$ or to $(B,c)$: their cells are the same sets over $x$, but with other phases and coefficients.

The parenthesis in sealed hypothesis (2), that a section exists automatically on a bridge forest or level-stratified chain, is false: Example C. It does not affect the truth of the implication.

## S4413: partial result for S3538

**Statement.** Let $\tilde t=\sum_{l=1}^M\gamma_l\tilde s_l\in\{0,1\}^{2^{n+k}}$, let $y:\mathbb F_2^n\to\mathbb F_2^k$ be affine, $\iota(x)=(x,y(x))$, $s''_l=\tilde s_l\circ\iota$, $t^{(0)}=\tilde t\circ\iota$. If every $s''_l\ne0$, the states $s''_l$ form a loopy cluster bridge hypergraph with (NM) for $t^{(0)}=\sum_l\gamma_ls''_l$, and $\chi(t^{(0)})=M$, then $\max_l(-v(\gamma_l))\le2\log_2M$.

**Proof.** A stabilizer state composed with an affine injection is a stabilizer state or $0$, as in S4411. $t^{(0)}$ is $0/1$. Apply S4412(3) to $t^{(0)}$, whose basis $(s''_l)$ has coefficients $\gamma_l$. $\square$

In the setting of S3538, $e_l=-v(2^{d_0}\gamma_l)\le-v(\gamma_l)$, so under these hypotheses $E_{\max}\le2\log_2M$. Rank attainment of the pullback and the block structure replace hypothesis (3).

<!-- end -->
