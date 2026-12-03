# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 08-referee-s45260

## Referee report on S45260 (Gram floor of a laminar family)

Proof refereed: `attacks/auto-S43742-tree-lists/README.md#01-laminar-floor`, against the `## Statement` of the card S45260. Independent referee, not the prover. No code was run; every step was recomputed by hand.

### What was checked

#### Structure claims

1. *Chain through a point.* For $x\in\bigcup\mathcal F$ the members containing $x$ pairwise intersect, so by laminarity they are pairwise nested. A finite nonempty totally ordered family has a least element $D(x)$. Correct.

2. *Claim 1, direction $D=D(x)\Rightarrow x\in\mathrm{reg}(D)$.* A child of $D$ is a member properly inside $D$. A member properly inside $D(x)$ containing $x$ would contradict minimality. So $x$ lies in no child. Correct.

3. *Claim 1, converse.* From $x\in\mathrm{reg}(D)\subseteq D$ I get $D(x)\subseteq D$ (both contain $x$, $D(x)$ is least). Assume $D(x)\subsetneq D$. The set $\mathcal C=\{C\in\mathcal F:D(x)\subseteq C\subsetneq D\}$ is nonempty (it contains $D(x)$) and is a chain (all contain $x$); let $C$ be its largest element. If $C\subsetneq C'\subsetneq D$ with $C'\in\mathcal F$ then $C'\supseteq D(x)$, so $C'\in\mathcal C$, against the choice of $C$. So $C$ is a maximal member properly inside $D$, that is a child, and $x\in D(x)\subseteq C$. This contradicts $x\in\mathrm{reg}(D)$. Correct.

4. *Regions disjoint.* If $x\in\mathrm{reg}(D)\cap\mathrm{reg}(D')$ then $D=D(x)=D'$. Also $\bigcup\mathcal F=\bigsqcup_D\mathrm{reg}(D)$, because $x\in\mathrm{reg}(D(x))$. Correct.

5. *Members containing a point of a region.* Let $x\in\mathrm{reg}(D)$, so $D=D(x)$. A member containing $x$ is in the chain of step 1 and so contains its least element $D$. Conversely a member $C\supseteq D$ contains $x$. So the members containing $x$ are exactly the $C\supseteq D$. Correct.

6. *Claim 2.* Two distinct children $C_1,C_2$ of $D$ are disjoint or nested; $C_1\subsetneq C_2\subsetneq D$ would contradict the maximality of $C_1$. So they are disjoint. Their union is $D\setminus\mathrm{reg}(D)$ by the definition of $\mathrm{reg}$, of measure $\mu(D)-\mu(\mathrm{reg}(D))\le(1-\theta)\mu(D)$. Correct.

7. *Parents.* Members properly containing $D$ all contain $D$, which is nonempty because $\mu(D)>0$; so they pairwise intersect and form a chain. If the chain is nonempty, $p(D)$ is its least element. $D$ is a child of $p(D)$: a member $C'$ with $D\subsetneq C'\subsetneq p(D)$ would be in the chain and smaller than $p(D)$. $D$ is a child of no other member: if $D$ is a child of $Q$ then $Q$ is in the chain, so $Q\supseteq p(D)$, and $Q\ne p(D)$ gives $D\subsetneq p(D)\subsetneq Q$, against maximality of $D$ inside $Q$. So the parent is well defined and "child of $P$" is the same as "$p(\cdot)=P$". Correct.

The hypothesis "positive measure" is used here (nonemptiness of $D$) and for the normalisation $\mu(D)^{-1/2}$. "Distinct" is used so that the Gram matrix is indexed by $\mathcal F$.

#### Computation and the constant

Let $a\in\mathbb C^{\mathcal F}$, $g=\sum_Da_D\mu(D)^{-1/2}1_D$, $b_D=\sum_{C\supseteq D}a_C\mu(C)^{-1/2}$, and $S=\sum_D\mu(D)|b_D|^2$.

8. *Value of $g$.* For $x\in\mathrm{reg}(D)$, $g(x)=\sum_{C\ni x}a_C\mu(C)^{-1/2}=b_D$ by step 5; $g=0$ outside $\bigcup\mathcal F$. With step 4,
$$\|g\|^2=\sum_D\mu(\mathrm{reg}(D))|b_D|^2\ \ge\ \theta S.$$
Correct (the weights are positive, so $L^2(\mu)$ is a Hilbert space and the inequality is termwise).

9. *Telescoping.* The members $C\supseteq D$ are $D$ together with the chain of members properly containing $D$, and that chain is $\{C:C\supseteq p(D)\}$ (every member containing $p(D)$ properly contains $D$; every member of the chain contains its least element). So $b_D=a_D\mu(D)^{-1/2}+b_{p(D)}$, with the convention $b_{p(D)}=0$ when $D$ has no parent. Correct.

10. *The constant.* $|a_D|^2=\mu(D)|b_D-b_{p(D)}|^2\le2\mu(D)|b_D|^2+2\mu(D)|b_{p(D)}|^2$ (valid for complex numbers). Summing,
$$\sum_D|a_D|^2\le2S+2\sum_P|b_P|^2\sum_{D:\,p(D)=P}\mu(D).$$
By step 7 the inner sum runs over the children of $P$, by step 6 they are disjoint with union of measure at most $(1-\theta)\mu(P)$. Members without a parent contribute $0$. So
$$\sum_D|a_D|^2\le2S+2(1-\theta)S=(4-2\theta)S\le\frac{4-2\theta}{\theta}\|g\|^2.$$
I recomputed: $2+2(1-\theta)=4-2\theta$. Since $\|g\|^2=a^*Ga$, this gives $\lambda_{\min}(G)\ge\theta/(4-2\theta)$. Correct, with the constant exactly as in the Statement. The range $0<\theta\le1$ keeps $4-2\theta\ge2>0$.

11. *Vectors are unit vectors.* $\|\mu(D)^{-1/2}1_D\|^2=\mu(D)^{-1}\mu(D)=1$. Correct.

#### Hand tests

- *$\theta=1$.* Then no member has a child (a child has positive measure), the family is pairwise disjoint, $G=I$, $\lambda_{\min}=1\ge\frac12$. Consistent.
- *Two nested sets.* $C\subset D$ with $\mu(C)=(1-\theta)\mu(D)$. $G$ has off-diagonal entry $\sqrt{1-\theta}$, so $\lambda_{\min}=1-\sqrt{1-\theta}$. With $s=\sqrt{1-\theta}$ the bound is $(1-s^2)/(2+2s^2)$, and $1-s\ge(1-s)(1+s)/(2(1+s^2))$ because $1+s\le2\le2(1+s^2)$. Consistent ($\theta=\frac12$: $0.293\ge0.167$).
- *One parent, two children.* $\theta=\frac12$, children of measure $\frac14\mu(D)$ each. $G=\begin{pmatrix}1&\frac12&\frac12\\\frac12&1&0\\\frac12&0&1\end{pmatrix}$ has eigenvalues $1,\ 1\pm\frac1{\sqrt2}$, so $\lambda_{\min}=0.293\ge\frac16$. Consistent.
- *Long chain (near-extremal).* $D_1\supset D_2\supset\dots\supset D_m$ with $\mu(D_{i+1})=(1-\theta)\mu(D_i)$; the hypothesis holds with equality except at $D_m$. $G_{ij}=\rho^{|i-j|}$ with $\rho=\sqrt{1-\theta}$, whose least eigenvalue decreases to $(1-\rho)/(1+\rho)$ as $m\to\infty$. The bound is $(1-\rho^2)/(2(1+\rho^2))$, and $(1-\rho)/(1+\rho)\ge(1-\rho)(1+\rho)/(2(1+\rho^2))$ is $(1+\rho)^2\le2(1+\rho^2)$, true. At $\theta=\frac12$: $0.1716$ against $\frac16=0.1667$. So the constant is consistent, and it cannot be improved by more than about $3\%$ at $\theta=\frac12$.

### Issues

**Required fixes.** None.

**Optional remarks.**

- In the "Parents" paragraph the sentence "$D$ is a child of no other member" is stated without its one-line reason (step 7 above). It is true and easy; a reader may want the line.
- Claim 1 uses only laminarity and finiteness (not the measure, not $\theta$). This matters for S45262, which quotes it for families with possibly empty regions.
- The remark at the end of the proof file ("it fails without the hypothesis on $\mathrm{reg}$") is not part of the Statement and was not refereed beyond the two-set example above, where $\lambda_{\min}=1-\sqrt{1-\theta}\to0$ as $\theta\to0$.
- The numerical check quoted in the proof file was not re-run and is not relied on.

Verdict: Correct

# 09-referee-s45261

## Referee report on S45261 (tree families of product stabilizer states have linear frames)

Proof refereed: `attacks/auto-S43742-tree-lists/README.md#02-tree-frames`, against the `## Statement` of the card S45261. It uses S45260 (refereed separately in `referees.md#08-referee-s45260`, verdict Correct). Independent referee, not the prover. No code was run; every step was recomputed by hand.

### What was checked

#### Setting

1. *$\phi^c_Q$ is a product stabilizer state up to a unimodular scalar.* A subcube is never empty and $|Q|=2^{n-|R|}$. I expanded the product
$$\bigotimes_{j\in R}|a_j\rangle\ \otimes\bigotimes_{j\notin R}\frac{|0\rangle+i^{c_j}|1\rangle}{\sqrt2}=2^{-(n-|R|)/2}\sum_{y\in Q}\ \prod_{j\notin R}i^{c_jy_j}\,|y\rangle .$$
On $Q$, $\chi_c(y)=\prod_{j\in R}i^{c_ja_j}\cdot\prod_{j\notin R}i^{c_jy_j}$, so $\phi^c_Q$ equals the product state times the scalar $\prod_{j\in R}i^{c_ja_j}$, a power of $i$. The letters $|0\rangle,|1\rangle$ and $(|0\rangle+i^{c}|1\rangle)/\sqrt2$, $c\in\mathbb Z_4$ (that is $|{+}\rangle,|{+}i\rangle,|{-}\rangle,|{-}i\rangle$) are the six one-qubit stabilizer states, so the product is a stabilizer state in the sense of S0001. $i^{c_jy_j}$ is well defined for $c_j\in\mathbb Z_4$, $y_j\in\{0,1\}$. $\|\phi^c_Q\|=1$. Correct.

2. *Tree facts.* Along a root-to-node path the bits are distinct (no bit is carried by a proper ancestor), so $Q_u$ is a subcube with $|R|=\mathrm{depth}(u)$. If $u$ is a proper ancestor of $u'$ then $Q_{u'}\subsetneq Q_u$ and $|Q_{u'}|\le\frac12|Q_u|$. If neither is an ancestor of the other, they sit below different children of $w=\mathrm{lca}(u,u')$ and differ in the value of $y_{j(w)}$, so $Q_u\cap Q_{u'}=\emptyset$. Hence distinct nodes have distinct subcubes, the family $\{Q_u\}$ is laminar, and $Q_{d'}\subsetneq Q_d$ if and only if $d'$ is strictly below $d$. Correct. A one-node tree (root is a leaf, also $n=0$) is allowed and causes no trouble.

3. *Reduction to $c=0$.* Multiplication by $\chi_c$ is a diagonal unitary $D_c$ with $\phi^c_Q=D_c\phi^0_Q$. It preserves Gram matrices and span inclusions, so the first part of the Statement for $c$ follows from $c=0$. For the consequences one also needs the frame vectors $\phi^c_{Q_d}$ to be stabilizer states; this is item 1 (equivalently $D_c=\bigotimes_jS^{c_j}$ is Clifford). See optional remark (i).

#### Step 1 (closure, $|M|\le2k-1$)

4. *$M\supseteq U$ and closure under lca.* $\mathrm{lca}(x,x)=x$ gives $U\subseteq M$. Let $w=\mathrm{lca}(a,b)$, $w'=\mathrm{lca}(a',b')$, $z=\mathrm{lca}(w,w')$. If $w,w'$ are comparable, $z\in\{w,w'\}\subseteq M$. If not, $z$ is a proper ancestor of both and $w,w'$ are below different children of $z$; $a$ is below $w$ and $a'$ below $w'$, so $a,a'$ are below different children of $z$ and $\mathrm{lca}(a,a')=z\in M$. Correct. A finite nonempty lca-closed set contains the lca of all its elements, which is an ancestor of all of them: the unique highest node $r_M$. Correct.

5. *(a).* Let $x\ne x'$ be $M$-children of $z$; both are strictly below $z$. If both were below the same child $e$ of $z$, then $w=\mathrm{lca}(x,x')\in M$ is below $e$, so strictly below $z$; $w$ is an ancestor-or-equal of both, and it is not equal to both. Say $w\ne x$. Then $w\in M$ is a proper ancestor of $x$ strictly below $z$, against $p(x)=z$. So distinct $M$-children are below distinct $\mathcal T$-children, and there are at most two. Correct.

6. *(b).* For $z\in M\setminus U$ write $z=\mathrm{lca}(u,u')$, $u,u'\in U$. Since $z\notin U$, both are strictly below $z$; if they were below the same child, the lca would be below that child. So they are below different children $e,e'$. On the path from $e$ down to $u$ take the highest node $x$ of $M$ (it exists, $u\in M$). The proper ancestors of $x$ in $M$ strictly below $z$ would lie on that path above $x$: none. So $p(x)=z$. The same in $e'$. Two distinct $M$-children. Correct.

7. *(c).* Every $x\in M\setminus\{r_M\}$ has the proper ancestor $r_M\in M$, so has a parent; $r_M$ has none. So the number of pairs (node, $M$-child) is exactly $|M|-1$. By (b) it is at least $2|M\setminus U|=2(|M|-k)$, using $U\subseteq M$, $|U|=k$. So $2|M|-2k\le|M|-1$, that is $|M|\le2k-1$. Recomputed, correct. For $k=1$: $M=U$, $|M|=1$.

#### Steps 2 and 3 (the frame, its size, the span)

8. *$\mathrm{top}(x)\in M\Rightarrow\mathrm{top}(x)=x$.* $\mathrm{top}(x)$ is an ancestor-or-equal of $x$ strictly below $p(x)$. If it is in $M$ and differs from $x$, it is a proper ancestor of $x$ in $M$ nearer than $p(x)$. Contradiction. Correct.

9. *Size.* $N=(M\setminus M_2)\cup\{\mathrm{top}(x):x\in M\setminus\{r_M\},\ \mathrm{top}(x)\notin M_2\}$, so $|N|\le|M|+(|M|-1)=2|M|-1\le2(2k-1)-1=4k-3$. Recomputed, correct. For $k=1$: $N=U$, $|N|=1=4k-3$.

10. *A fact used later:* $N\cap M=M\setminus M_2$. Indeed the tops that are added and lie in $M$ are not in $M_2$ by definition. So every $d\in N$ is in exactly one of the two cases of Step 4 ($d\notin M$, or $d\in M\setminus M_2$). In particular a node that is both in $M$ and a top is in $M\setminus M_2$ and is handled by the second case. Correct.

11. *Span.* Induction on the number of nodes of $M$ strictly below $x\in M$. If $x\notin M_2$, $x\in N$. If $x\in M_2$ with $M$-children $x_1,x_2$: $p(x_i)=x$, so $\mathrm{top}(x_i)$ is the child of $x$ above $x_i$, and by (a) these are the two children of $x$; hence $1_{Q_x}=1_{Q_{\mathrm{top}(x_1)}}+1_{Q_{\mathrm{top}(x_2)}}$ (the two children split $Q_x$ by the value of $y_{j(x)}$). Each $\mathrm{top}(x_i)$ is in $N$ unless it is in $M_2$; then it is in $M$, so equals $x_i$ by item 8, and $x_i$ has strictly fewer nodes of $M$ strictly below it than $x$. Correct. Since $U\subseteq M$ and $\phi_u$ is a multiple of $1_{Q_u}$, $V\subseteq\mathrm{span}\{\phi_d:d\in N\}$. Correct.

#### Step 4 (floor)

12. *What must be shown.* $\mathcal F=\{Q_d:d\in N\}$ consists of distinct nonempty sets and is laminar (item 2); $\mu$ is the counting measure. By item 2 the members of $\mathcal F$ properly inside $Q_d$ are the $Q_{d'}$ with $d'\in N$ strictly below $d$, and the children of $Q_d$ are among them. So if all such $Q_{d'}$ lie in one subcube $Q'\subseteq Q_d$ with $|Q'|\le\frac12|Q_d|$ (or there are none), then $\mu(\mathrm{reg}(Q_d))\ge\frac12|Q_d|$. This is the hypothesis of S45260 with $\theta=\frac12$. Correct.

13. *Fact.* If $d'=\mathrm{top}(y)$ is strictly below a node $e$, then $p(y)$, the parent of $d'$ in $\mathcal T$, is below $e$ (possibly equal). Correct.

14. *Case $d\notin M$.* Then $d\in N\setminus M$, so $d=\mathrm{top}(x)$ with $x\in M$, and $x\ne d$; $x$ is strictly below $d$ and $d$ is a child of $p(x)$. For $y\in M$ below $d$: $\mathrm{lca}(x,y)\in M$ (closure) is below $d$, hence strictly below $p(x)$, and is an ancestor-or-equal of $x$; a proper ancestor would contradict the choice of $p(x)$, so it equals $x$ and $y$ is below $x$. Now take $d'\in N$ strictly below $d$. If $d'\in M$: $d'$ is below $x$. If $d'\notin M$: $d'=\mathrm{top}(y)$, by the Fact $p(y)\in M$ is below $d$, hence below $x$, and $d'$ is a child of $p(y)$, so strictly below $x$. Either way $Q_{d'}\subseteq Q_x$ and $|Q_x|\le\frac12|Q_d|$. Correct.

15. *Case $d\in M\setminus M_2$.* $d$ has zero or one $M$-child. Take $d'\in N$ strictly below $d$. If $d'\in M$: the proper ancestors of $d'$ in $M$ form a chain containing $d$, and iterating $p$ from $d'$ runs through it; the node just before $d$ is an $M$-child of $d$ and $d'$ is below it. If $d'=\mathrm{top}(y)\notin M$: by the Fact $p(y)$ is below $d$; if $p(y)=d$ then $y$ is an $M$-child of $d$ and $d'=\mathrm{top}(y)$; if $p(y)$ is strictly below $d$ it is below an $M$-child of $d$ (previous sentence) and so is $d'$. So with no $M$-child there is no $d'$; with one $M$-child $y_0$ every $d'$ is below $\mathrm{top}(y_0)$, a child of $d$ in $\mathcal T$, of size $\frac12|Q_d|$. Correct.

16. *Edge cases.* $k=1$: $N=\{u\}$, Gram $=(1)$. $U$ containing the root of $\mathcal T$: then $r_M$ is the root; it is in $N$ only if it has at most one $M$-child, and then item 15 applies; nothing in the argument uses whether $r_M$ is the root. Leaves of $\mathcal T$ in $N$: no node strictly below, $\mathrm{reg}=Q_d$. A node both in $M$ and a top: item 10.

17. *Constant.* S45260 with $\theta=\frac12$: $\frac{1/2}{4-1}=\frac16$. Recomputed, correct.

#### Step 5 (consequences)

18. *$\tau_{\rm stab}$ against the definition in S40887.* There $\tau_{\rm stab}(V)=\min\{\dim W/\lambda_{\min}(G(P))\}$ over $W\supseteq V$ and bases $P$ of $W$ made of normalized stabilizer states, for nonzero $V$. Here $V\ne0$ ($k\ge1$); $P=(\phi^c_{Q_d})_{d\in N}$ is linearly independent because $\lambda_{\min}\ge\frac16>0$, consists of unit stabilizer states (item 1; a unimodular multiple of a stabilizer state is a stabilizer state), and is a basis of $W=\mathrm{span}P\supseteq V$ with $\dim W=|N|$. So $\tau_{\rm stab}(V)\le|N|/\lambda_{\min}\le6(4k-3)$. Correct.

19. *$\xi$ against S2301.* There $\xi=\Lambda_S^2$ with $\Lambda_S(v)$ the least $\sum_i|c_i|$ over stabilizer decompositions. For $v\in V$ write $v=\sum_{d\in N}a_d\phi^c_{Q_d}$. Then $\lambda_{\min}\|a\|_2^2\le a^*Ga=\|v\|^2$, so $\|a\|_2^2\le6\|v\|^2$, and $\xi(v)\le\|a\|_1^2\le|N|\,\|a\|_2^2\le6(4k-3)\|v\|^2$ by Cauchy-Schwarz. Recomputed, correct. (It also follows from item 18 and the inequality $\xi(v)\le\tau_{\rm stab}(V)\|v\|^2$ recorded in S40887.)

20. *Independence of $n$.* $|N|$ and the floor do not involve $n$. Correct.

#### Hand tests

Nodes are written as bit strings (path labels); $\varepsilon$ is the root.

- *Depth 2, $U=\{00,01,10\}$, $k=3$.* $M=\{\varepsilon,0,00,01,10\}$, $|M|=5=2k-1$. $M$-children: $\varepsilon\to0,10$; $0\to00,01$. $M_2=\{\varepsilon,0\}$. Tops: $\mathrm{top}(0)=0\in M_2$ (dropped), $\mathrm{top}(10)=1$, $\mathrm{top}(00)=00$, $\mathrm{top}(01)=01$. $N=\{00,01,10,1\}$, $|N|=4\le9$. The only nesting is $Q_1\supset Q_{10}$ with ratio $\frac12$; $\lambda_{\min}=1-\frac1{\sqrt2}=0.293\ge\frac16$. $U\subseteq N$.
- *Depth 3, $U=\{000,011,1\}$, $k=3$.* $M=\{\varepsilon,0,1,000,011\}$, $M_2=\{\varepsilon,0\}$, tops $1,00,01$ (and $0$, dropped). $N=\{1,000,011,00,01\}$, $|N|=5$. $1_{Q_{000}},1_{Q_{011}},1_{Q_1}\in$ span. Nestings $00\supset000$, $01\supset011$, both ratio $\frac12$; $\lambda_{\min}=0.293$.
- *Caterpillar of the remark, $N=3$ qubits.* Root queries bit 2; child $A=\{y_2=0\}$ queries bit 1; $B=\{y_2=0,y_1=1\}$; $C=\{y_2=0,y_1=0\}$ queries bit 0; $D=\{y_2=y_1=0,y_0=1\}$. $U=\{A,B,D\}=M$ (all lcas are $A$). $M$-children of $A$: $B,D$; $M_2=\{A\}$; $\mathrm{top}(B)=B$, $\mathrm{top}(D)=C$. $N=\{B,C,D\}$, $1_{Q_A}=1_{Q_B}+1_{Q_C}$, $\lambda_{\min}=0.293$. In $U$ itself $\mathrm{reg}(Q_A)$ is one point out of four, which is the ill-conditioning the frame removes. This also confirms the remark about S44580: a Clifford on each qubit sending $|{+}i\rangle,|{-}i\rangle,|{+}\rangle$ to $|0\rangle,|1\rangle$ and an equatorial letter (for instance $HS^\dagger$) turns $e_j$, $j\le N-2$, into "free on qubits $<j$, $1$ on qubit $j$, $0$ on qubits $>j$" and $e_{N-1}$ into "free on qubits $<N-1$, $0$ on qubit $N-1$"; for $N=3$ these are $D,B,A$ above.
- *Path, $U$ = all nodes of a root-to-leaf path of length $m$.* $M=U$, $M_2=\emptyset$, $N=U$, a chain with ratios $\frac12$. Gram $\rho^{|i-j|}$, $\rho=\frac1{\sqrt2}$, least eigenvalue above and tending to $(1-\rho)/(1+\rho)=0.1716\ge\frac16$. So the floor $\frac16$ is nearly attained and cannot be replaced by anything above $0.1716$ for this construction.

### Issues

**Required fixes.** None.

**Optional remarks.**

- (i) The first line of the proof justifies the reduction to $c=0$ by "multiplication by $\chi_c$ is unitary". That is enough for the Gram matrix and the span. For Step 5 one more word is needed: the vectors $\phi^c_{Q_d}$ are stabilizer states (already said in the Setting), or equivalently $\chi_c$ acts as the diagonal Clifford $\bigotimes_jS^{c_j}$, under which $\xi$ and $\tau_{\rm stab}$ are invariant. Wording only; the logic is complete once the Setting is read together with Step 5.
- (ii) In (c) "at most $|M|-1$" is in fact "exactly $|M|-1$"; only the upper bound is used.
- (iii) Step 4 uses silently that the members of the family properly inside $Q_d$ are exactly the $Q_{d'}$ with $d'$ strictly below $d$, and that $N\cap M=M\setminus M_2$, so the two cases are exhaustive. Both are immediate (items 2 and 10 above) but could be said.
- (iv) In the case $d\in M\setminus M_2$, "it is below an $M$-child of $d$" for $d'\in M$ strictly below $d$ rests on iterating $p$; one line (item 15).
- (v) The numerical check quoted in the proof file was not re-run and is not relied on. Its reported least eigenvalue $0.184$ is consistent with the path example above ($>0.1716$).

Verdict: Correct

# 10-referee-s45262

## Referee report on S45262 (laminar product lists reduce to zero sets of hitting families)

Proof refereed: `attacks/auto-S43742-tree-lists/README.md#03-laminar-hitting`, against the `## Statement` of the card S45262. It uses Claim 1 of the proof of S45260 (refereed in `referees.md#08-referee-s45260`). Independent referee, not the prover. No code was run; every step was recomputed by hand.

### What was checked

#### Definitions, finiteness, monotonicity

1. *$\sqrt\xi$ is a norm.* $\xi=\Lambda_S^2$ (S2301), $\Lambda_S(v)$ the least $\sum_i|c_i|$ over decompositions $v=\sum_ic_i\sigma_i$ into stabilizer states. Homogeneity $\Lambda_S(\lambda v)=|\lambda|\Lambda_S(v)$ for $\lambda\in\mathbb C$: scale a decomposition. Triangle inequality: concatenate decompositions. Finite because stabilizer states span; positive because $\|v\|\le\Lambda_S(v)$. The proof uses only homogeneity, the triangle inequality, and $\Lambda_S(\sigma)\le1$. Correct.

2. *$E(c)$ is well defined and finite.* A subcube is nonempty. The supremum is over a nonempty set ($c'=0$, $Z=Q$). For a hitting family of $c'\le c$ subcubes, $1_Z=1_Q-\sum_i1_{Q_i}$ is a combination of $c'+1$ multiples of stabilizer states, so $\chi(v_Z)\le c+1$ and, $v_Z$ being a unit vector, $\xi(v_Z)\le2^{c+1}-1$ by S2301 (2) (the bound $\xi(v)\le(2^k-1)\|v\|^2$ for all $k\ge1$). So $1\le E(c)\le2^{c+1}-1$. Correct.

3. *$S_{\rm lam}(k)$ is well defined and finite.* Nonempty set ($k\ge1$, one subcube). A nonzero $v$ in the span of at most $k$ indicators has $\chi(v)\le k$, so $\xi(v)/\|v\|^2\le2^k-1$. So $1\le S_{\rm lam}(k)\le2^k-1$. Correct. (S2301 (2) is stated for $n\ge1$; for $n=0$ the space is $\mathbb C$ and $\xi(v)=|v|^2$, so the bound is trivial. See optional remark (ii).)

4. *Monotone.* "At most $c$" and "at most $k$" make both suprema nondecreasing. Correct. Neither finiteness nor monotonicity is needed for the two inequalities of the Statement, which make sense in $[0,\infty]$; they are needed only for the "polynomial iff polynomial" sentence of the proof file, which is not in the Statement.

#### First inequality

5. Let $Q_1,\dots,Q_{c'}$, $c'\le c$, be a hitting family in $Q$ with $Z\ne\emptyset$. The $Q_i$ are pairwise disjoint and nonempty, hence distinct; $Q_i\ne Q$ since otherwise $Z=\emptyset$. So $\mathcal F=\{Q,Q_1,\dots,Q_{c'}\}$ has $c'+1\le c+1$ distinct members; $Q_i\subseteq Q$ is nested and $Q_i\cap Q_j=\emptyset$, so $\mathcal F$ is laminar. $v_Z=|Z|^{-1/2}(1_Q-\sum_i1_{Q_i})$ is a nonzero vector of $\mathrm{span}\{1_D:D\in\mathcal F\}$ with $\|v_Z\|=1$. So $\xi(v_Z)=\xi(v_Z)/\|v_Z\|^2\le S_{\rm lam}(c+1)$, and taking the supremum gives $E(c)\le S_{\rm lam}(c+1)$. Correct.

6. *Case $c=0$.* The only hitting family is empty, $Z=Q$, $v_Z=\phi_Q$, $\mathcal F=\{Q\}$, and the inequality reads $E(0)\le S_{\rm lam}(1)$; both equal $1$. Correct. The same $n$ and the same ambient cube are used on both sides, and both suprema run over all $n\ge0$. Correct.

#### Second inequality

Let $\mathcal F$ be laminar with at most $k$ (distinct) subcubes, $v=\sum_Da_D1_D\ne0$, $b_D=\sum_{C\supseteq D}a_C$.

7. *Use of Claim 1 of S45260.* That claim ($x\in\mathrm{reg}(D)$ iff $D$ is the least member containing $x$) uses only laminarity and finiteness, as I checked in `referees.md#08-referee-s45260` (steps 1 to 5); in particular it does not need $\mathrm{reg}(D)\ne\emptyset$ or the hypothesis on $\theta$. It gives: the regions are pairwise disjoint, their union is $\bigcup\mathcal F$, and for $x\in\mathrm{reg}(D)$ the members containing $x$ are the $C\supseteq D$. So $v=b_D$ on $\mathrm{reg}(D)$ and $v=0$ outside $\bigcup\mathcal F$. Correct.

8. *Decomposition.* Hence $v=\sum_{D:\,\mathrm{reg}(D)\ne\emptyset}b_D|\mathrm{reg}(D)|^{1/2}v_{\mathrm{reg}(D)}$ and $\|v\|^2=\sum_D|b_D|^2|\mathrm{reg}(D)|$ (counting measure; empty regions contribute $0$). Recomputed, correct.

9. *Children form a hitting family.* The children of $D$ are subcubes contained in $D$, and two distinct children are disjoint (two distinct maximal members properly inside $D$ cannot be nested, so by laminarity they are disjoint). So they are a hitting family in the subcube $D$, with zero set $D\setminus\bigcup(\text{children})=\mathrm{reg}(D)$. Correct.

10. *Count of children.* Children of $D$ are members of $\mathcal F$ other than $D$, so $c_D\le|\mathcal F|-1\le k-1$. When $\mathrm{reg}(D)\ne\emptyset$ this hitting family is admissible in the definition of $E(c_D)$, so $\xi(v_{\mathrm{reg}(D)})\le E(c_D)\le m:=\max_{0\le c\le k-1}E(c)$. Correct (a leaf has $c_D=0$, which is why the maximum starts at $c=0$).

11. *Count of regions and the final estimate.* There is one region per member, so at most $k$ nonempty regions. By item 1,
$$\Lambda_S(v)\le\sum_{D:\,\mathrm{reg}(D)\ne\emptyset}|b_D|\,|\mathrm{reg}(D)|^{1/2}\,m^{1/2}\le m^{1/2}\,k^{1/2}\Bigl(\sum_D|b_D|^2|\mathrm{reg}(D)|\Bigr)^{1/2}=(km)^{1/2}\|v\|.$$
Squaring, $\xi(v)\le km\|v\|^2$, and the supremum gives $S_{\rm lam}(k)\le k\max_{0\le c\le k-1}E(c)$. Recomputed, correct, constant $k$ as in the Statement.

12. *Hand test, $k=2$.* $\mathcal F=\{Q,Q_1\}$ with $Q_1\subsetneq Q$: regions $Q\setminus Q_1$ (a hitting family of one subcube, bounded by $E(1)$) and $Q_1$ (bounded by $E(0)=1$). The bound reads $\xi(v)\le2\max(E(0),E(1))\|v\|^2$. If $Q_1$ is half of $Q$, both regions are subcubes, $v$ is a combination of two orthogonal stabilizer states and $\xi(v)\le2\|v\|^2$ directly. Consistent. Two disjoint subcubes: both regions are subcubes, $c_D=0$, bound $2E(0)=2$, and indeed $\Lambda_S(v)\le|a_1||Q_1|^{1/2}+|a_2||Q_2|^{1/2}\le\sqrt2\|v\|$. Consistent.

### Issues

**Required fixes.** None.

**Optional remarks.**

- (i) The proof says "Claim 1 there uses only laminarity" and then also uses that the children of $D$ are pairwise disjoint, which is the first half of Claim 2 of `README.md#01-laminar-floor`. That half also uses only laminarity (item 9), so nothing is missing; the citation could name it.
- (ii) Finiteness is attributed to S2301 (2), which is stated for $n\ge1$, while the suprema include $n=0$. For $n=0$ everything is a scalar and $\xi(v)/\|v\|^2=1$. Finiteness is not part of the Statement.
- (iii) If "family" were read as allowing repeated members, the span would be that of the underlying set, with no more members, so the second inequality is unaffected.
- (iv) In the Remarks of the proof file, "$E(c)\le(1+\sqrt c)^2|Q|/|Z|$" is a bound on $\xi(v_Z)$ for one hitting family, not on the supremum $E(c)$ (the ratio $|Q|/|Z|$ is not bounded in terms of $c$). I checked it as a bound on $\xi(v_Z)$: $\Lambda_S(1_Z)\le|Q|^{1/2}+\sum_i|Q_i|^{1/2}\le(1+\sqrt c)|Q|^{1/2}$. The other entries of that list ($E(0)=1$ checked; the bound via S44100 not checked) and the sentence "polynomial iff polynomial" (checked: it follows from the two inequalities and monotonicity) are outside the Statement.

Verdict: Correct

# 11-referee-s45264

## Referee report on S45264 (frame inequality for junta projections)

Referee: independent agent, 2026-12-03. Read: the `## Statement` of the card and `README.md#04-frame-inequality` only.

### What was checked

**0. Statement of the card against the statement of the proof file.** They agree word for word in content: same $J_R$, same averaging formula for $P_R$, same hypotheses ($R_1,\dots,R_k\subseteq[n]$, $k\ge1$, $v\in J_{R_1}+\dots+J_{R_k}$), same conclusion and same refinement with $w_S$, $\hat v(S)=2^{-n}\langle w_S,v\rangle$, $m(S)=\#\{i:S\subseteq R_i\}$. Repeated $R_i$ are allowed and are counted with multiplicity by $m$; the proof handles this.

**1. The averaging formula is the orthogonal projection onto $J_R$.** The Statement asserts this and the proof file's Setting repeats it without a separate argument, so I checked it directly. Let $A_R$ be the operator given by the formula. Its kernel is $K(y,y')=2^{-(n-|R|)}1[y_R=y'_R]$, real and symmetric, so $A_R$ is self-adjoint for $\langle f,g\rangle=\sum_y\overline{f(y)}g(y)$. $(A_Rg)(y)$ depends on $y$ only through $y_R$, so the image is in $J_R$. If $g\in J_R$ then $g$ is constant on each fibre $\{y':y'_R=y_R\}$, which has $2^{n-|R|}$ points, so $A_Rg=g$. Hence $A_R^2=A_R=A_R^*$ with image exactly $J_R$: $A_R=P_R$. The proof's own Walsh computation gives the same conclusion a second way (an operator diagonal in an orthogonal basis with eigenvalues $0,1$ is the orthogonal projection onto the span of its $1$-eigenvectors), so nothing is missing. Edge cases: $R=\emptyset$ gives the mean, $R=[n]$ the identity; both consistent.

**2. Walsh basis.** $\langle w_S,w_T\rangle=\sum_y(-1)^{\sum_{j\in S\triangle T}y_j}=2^n1[S=T]$. So the $2^n$ functions $w_S$ are an orthogonal basis, $\|w_S\|^2=2^n$, $v=\sum_S\hat v(S)w_S$ with $\hat v(S)=2^{-n}\langle w_S,v\rangle$ (the inner product is conjugate-linear in the first slot and $w_S$ is real, so there is no conjugation issue), and $\|v\|^2=2^n\sum_S|\hat v(S)|^2$. Correct.

**3. Action on Walsh functions.** If $S\subseteq R$, $w_S$ depends only on $y_R$, so $w_S\in J_R$ and $P_Rw_S=w_S$. If $S\not\subseteq R$, take $j\in S\setminus R$. The map $y'\mapsto y'\oplus e_j$ is a fixed-point-free involution of the fibre $\{y':y'_R=y_R\}$ (it preserves the fibre because $j\notin R$) and $w_S(y'\oplus e_j)=-w_S(y')$ because $j\in S$. So the fibre sum is $0$ and $P_Rw_S=0$. Hence $P_Rw_S=1[S\subseteq R]w_S$. Correct.

**4. $J_R=\mathrm{span}\{w_S:S\subseteq R\}$.** $\dim J_R=2^{|R|}$ (functions of $y_R\in\mathbb F_2^R$), and the $2^{|R|}$ functions $w_S$, $S\subseteq R$, are nonzero, pairwise orthogonal and in $J_R$. Correct.

**5. The sum of the spaces.** A sum of spans is the span of the union, so $J_{R_1}+\dots+J_{R_k}=\mathrm{span}\{w_S:\exists i,\ S\subseteq R_i\}=\mathrm{span}\{w_S:m(S)\ge1\}$. For $v$ in this space and $m(S)=0$, orthogonality of the Walsh basis gives $\hat v(S)=0$. Correct. The hypothesis $k\ge1$ only ensures the sum is not the empty sum.

**6. The identity and its normalisation.** From step 3, $P_{R_i}v=\sum_{S\subseteq R_i}\hat v(S)w_S$, so $\|P_{R_i}v\|^2=2^n\sum_{S\subseteq R_i}|\hat v(S)|^2$ by step 2 (the factor $2^n$ is $\|w_S\|^2$). Summing over $i$ and exchanging the sums, $\sum_i\|P_{R_i}v\|^2=2^n\sum_S m(S)|\hat v(S)|^2$. This identity holds for every $v$; the hypothesis on $v$ is used only in the next line. Normalisation test by hand: $n=1$, $k=1$, $R_1=\{1\}$, $v=\delta_0$: $\hat v(\emptyset)=\hat v(\{1\})=\frac12$, $m\equiv1$, right side $2\cdot(\frac14+\frac14)=1=\|v\|^2$. Correct.

**7. The inequality.** $2^n\sum_Sm(S)|\hat v(S)|^2\ge2^n\sum_{S:m(S)\ge1}|\hat v(S)|^2=2^n\sum_S|\hat v(S)|^2=\|v\|^2$, the middle equality by step 5. Non-strict, as stated. Equality case by hand: $n=2$, $R_1=\{1\}$, $R_2=\{2\}$, $v=w_{\{1\}}+w_{\{2\}}$: each projection has squared norm $4$, $\|v\|^2=8$, equality. With $v=1$: left side $8$, right side $4$.

**8. The hypothesis is needed and is stated.** $n=2$, $R_1=\{1\}$, $R_2=\{2\}$, $v=w_{\{1,2\}}\notin J_{R_1}+J_{R_2}$: left side $0<4=\|v\|^2$. So the membership hypothesis cannot be dropped, and the Statement has it.

**9. Own numerical check** (script written by the referee, exact rational arithmetic; not the round's script). For $n\le3$, all $R$: the averaging formula is self-adjoint, idempotent, maps into $J_R$, and sends $w_S$ to $1[S\subseteq R]w_S$ for all $S$. For $n\le4$: 1200 random pairs (family of $1\le k\le4$ sets $R_i$ with repetitions allowed, integer-valued $v\in\sum_iJ_{R_i}$): $\hat v(S)=0$ when $m(S)=0$, the identity of step 6 holds exactly, and the inequality holds. No failure.

### Issues

**Required fixes.** None.

**Optional remarks.**

1. The proof file introduces $P_R$ as the orthogonal projection and then writes "Explicitly" the averaging formula, without a line saying why the two agree. The fact is standard and also follows from the proof's own second paragraph (step 1 above), so this is wording only. One sentence would close it: "the operator defined by the formula is diagonal in the Walsh basis with eigenvalues $0,1$, hence is the orthogonal projection onto $\mathrm{span}\{w_S:S\subseteq R\}=J_R$".
2. The identity $\sum_i\|P_{R_i}v\|^2=2^n\sum_Sm(S)|\hat v(S)|^2$ holds for all $v\in\mathbb C^{\mathbb F_2^n}$, not only for $v$ in the sum of the spaces. The Statement is correct as written (it states it under the hypothesis); it is simply a little weaker than what is proved.
3. The Remarks section of the proof file (frame bound for subcube lists, the conjugation by $\chi_c$, the non-extension to other alphabets) is not part of the Statement and I did not referee the last two remarks. The first remark is correct: the $\phi_A$ with fixed set $R_i$ are an orthonormal basis of $J_{R_i}$, so $\sum_A|\langle\phi_A,v\rangle|^2=\|P_{R_i}v\|^2$.

Verdict: Correct

# 12-referee-s45265

## Referee report on S45265 (zero sets of hitting families have polynomial product fidelity)

Referee: independent agent, 2026-12-03. Read: the `## Statement` of the card, `README.md#05-product-fidelity`, the `## Statement` of S45264 with `README.md#04-frame-inequality`, the "Setting" of `README.md#02-tree-frames`, and the `## Statement` of S0001 and S0040.

### What was checked

**0. Statement of the card against the statement of the proof file.** Same hypotheses ($c\ge1$, $T_1,\dots,T_c$ pairwise disjoint subcubes with fixed sets $R_i$, $Z$ nonempty), same parts 1 and 2, same constants $4c^2$, $4c$, $64c^4$, same strict and non-strict signs. The card adds the definition of subcube and of $\phi_A$ and the formula for the overlap; these match the Setting of the proof file and of `README.md#02-tree-frames` (with the phase vector of that file equal to $0$, i.e. $\chi_c=1$; that $c\in\mathbb Z_4^n$ is unrelated to the number of tiles $c$ here).

**1. Degenerate configurations.** A subcube is nonempty by definition, so pairwise disjoint tiles are pairwise distinct; the fixed sets $R_i$ may repeat, which the proof allows (S45264 counts with multiplicity). $Z\ne\emptyset$ excludes a tile equal to $\mathbb F_2^n$ (so every $R_i\ne\emptyset$) and excludes $n=0$. Nothing else degenerate can occur.

**2. $\phi_A$ is a product stabilizer state; the overlap formula.** For $A=\{y:y_j=a_j,\ j\in R\}$, $\bigotimes_{j\in R}|a_j\rangle\otimes\bigotimes_{j\notin R}|{+}\rangle$ has amplitude $2^{-(n-|R|)/2}=|A|^{-1/2}$ on $A$ and $0$ elsewhere, so it equals $\phi_A$; each letter is a one-qubit stabilizer state, so $\phi_A$ is a stabilizer state in the sense of S0001, of norm $1$. For $A=\mathbb F_2^n$ ($R=\emptyset$) it is $|{+}\rangle^{\otimes n}$. Then $\langle\phi_A,v_Z\rangle=|A|^{-1/2}|Z|^{-1/2}|Z\cap A|$, whose square is $|Z\cap A|^2/(|A||Z|)$. Correct.

**3. Transfer to $F$ of S0040.** $v_Z$ is a unit vector. $F(\psi)=\mathrm{cap}_1(\psi)=\max_\phi\|P_{\{\phi\}}\psi\|^2=\max_\phi|\langle\phi,\psi\rangle|^2$ over unit stabilizer states $\phi$. So $F(v_Z)\ge|\langle\phi_A,v_Z\rangle|^2$, and a strict lower bound on the right side is a strict lower bound on $F(v_Z)$. Correct.

**4. Formula $(*)$.** For fixed $R$ the sets $A_a=\{y:y_R=a\}$, $a\in\mathbb F_2^R$, are $2^{|R|}$ disjoint sets of size $a_R=2^{n-|R|}$ covering the cube. The $\phi_{A_a}$ have disjoint supports and norm $1$, lie in $J_R$, and there are $2^{|R|}=\dim J_R$ of them: an orthonormal basis of $J_R$. So $\|P_Rf\|^2=\sum_A|\langle\phi_A,f\rangle|^2=\sum_A|A|^{-1}(\sum_{y\in A}f(y))^2$ for real $f$. Correct. (Consistent with the averaging formula: $P_Rf$ is the constant $a_R^{-1}\sum_Af$ on $A$, squared norm $a_R\cdot a_R^{-2}(\sum_Af)^2$.)

**5. Part 1.** Disjointness gives $1_Z=1-\sum_i1_{T_i}$. $1_{T_i}\in J_{R_i}$, and $1\in J_\emptyset\subseteq J_{R_1}$ (here $c\ge1$ is used). So $1_Z\in\sum_iJ_{R_i}$ and S45264 with $k=c$ applies: $\sum_i\|P_{R_i}1_Z\|^2\ge\|1_Z\|^2=|Z|$. For fixed $i$, with $N_A=|Z\cap A|\ge0$ over the $A$ with fixed set $R_i$ and $a=a_{R_i}$: $\|P_{R_i}1_Z\|^2=a^{-1}\sum_AN_A^2\le a^{-1}(\max_AN_A)\sum_AN_A=\delta_i|Z|$, because $\delta_i=\max_AN_A/a$ by definition and $\sum_AN_A=|Z|$ (the $A$ partition the cube). Dividing by $|Z|>0$: $\sum_i\delta_i\ge1$. Correct. By hand: $c=1$, $T_1=\{y_1=0\}$: $\delta_1=1$. $c=1$, $T_1$ a point of $\mathbb F_2^2$: the $A$ are points, $\delta_1=1$. $c=2$, $n=2$, $T_1=\{00\}$, $T_2=\{11\}$: $\delta_1=\delta_2=1$.

**6. Part 2, the bound on $|W|$.** Small means $|T_i|\le|Z|/(4c^2)$. The small tiles are disjoint and there are at most $c$ of them, so $|W|=\sum_{\rm small}|T_i|\le c\cdot|Z|/(4c^2)=|Z|/(4c)$. $W\cap Z=\emptyset$ because tiles are outside $Z$. Correct.

**7. Part 2, no large tile.** Then all tiles are small, $Z'=Z\cup W=\mathbb F_2^n$, and $2^n=|Z|+|W|\le|Z|(1+\frac1{4c})$. With $A=\mathbb F_2^n$ (allowed by the Statement): $|A|=2^n\ge|Z|>|Z|/(4c^2)$, strict because $|Z|>0$ and $4c^2\ge4$. And $|Z\cap A|=|Z|\ge\frac{4c}{4c+1}|A|\ge\frac45|A|$ (the function $\frac{4c}{4c+1}$ is increasing, value $\frac45$ at $c=1$), and $\frac45\ge\frac14\ge\frac1{4c}$. Correct, including $c=1$. By hand, $c=1$, $n=3$, $T_1$ a point: $|Z|=7$, $|T_1|=1\le\frac74$, so small; $A$ is the cube, $|A|=8>\frac74$, $|Z\cap A|=7\ge2$, overlap squared $\frac78>\frac1{64}$.

**8. Part 2, some large tile: use of S45264 for $Z'$.** Let $L\ne\emptyset$ be the set of large indices, $c'=|L|$, $1\le c'\le c$. $Z'=\mathbb F_2^n\setminus\bigcup_{i\in L}T_i$, so $1_{Z'}=1-\sum_{i\in L}1_{T_i}$, and $1\in J_\emptyset\subseteq J_{R_i}$ for any $i\in L$ (this is where $L\ne\emptyset$ is needed). So $1_{Z'}\in\sum_{i\in L}J_{R_i}$ and S45264 with $k=c'$ gives $\sum_{i\in L}\|P_{R_i}1_{Z'}\|^2\ge|Z'|$. Hence some $i\in L$ has $\|P_{R_i}1_{Z'}\|^2\ge|Z'|/c'\ge|Z'|/c\ge|Z|/c$. Correct. The proof writes $|Z'|/c$ directly; the passage through $c'\le c$ is implicit and harmless.

**9. The $\ell_2$ step and its direction.** For the $A$ with fixed set $R_i$: $|Z'\cap A|=N_A+M_A$ ($Z$ and $W$ disjoint), and $a=a_{R_i}=|T_i|$. By $(*)$, $a^{-1}\sum_A(N_A+M_A)^2\ge|Z|/c$. $0\le M_A\le|A|=a$ and $\sum_AM_A=|W|$ give $\sum_AM_A^2\le a|W|\le a|Z|/(4c)$. With $N=(N_A)_A$, $M=(M_A)_A$: $\|N+M\|_2\le\|N\|_2+\|M\|_2$, so $\|N\|_2\ge\|N+M\|_2-\|M\|_2\ge(a|Z|/c)^{1/2}-(a|Z|/(4c))^{1/2}=\frac12(a|Z|/c)^{1/2}$. The direction is right: a lower bound for $\|N+M\|_2$ and an upper bound for $\|M\|_2$ are what is needed, and the difference is positive. Squaring, $\sum_AN_A^2\ge a|Z|/(4c)$.

**10. Existence of $A$, strictness, and whether $A$ can be a tile.** $\sum_AN_A^2\le(\max_AN_A)\sum_AN_A=(\max_AN_A)|Z|$ and $|Z|>0$ give an $A$ with $N_A\ge a/(4c)$. So $A$ always exists. It has fixed set $R_i$, $|A|=a=|T_i|>|Z|/(4c^2)$, strict because $T_i$ is large, and $|Z\cap A|\ge|A|/(4c)$. Since $N_A\ge a/(4c)>0$, $A$ meets $Z$, so $A$ is not $T_i$ nor any other tile with the same fixed set. (The Statement does not require this; it only confirms the conclusion is not vacuous.)

**11. The constant.** In both cases $|Z\cap A|\ge|A|/(4c)$ and $|A|>|Z|/(4c^2)$, so
$$\frac{|Z\cap A|^2}{|A||Z|}\ge\frac{|A|^2}{16c^2|A||Z|}=\frac{|A|}{16c^2|Z|}>\frac{1}{16c^2}\cdot\frac1{4c^2}=\frac1{64c^4}.$$
Strict, as stated. With step 3, $F(v_Z)>1/(64c^4)$.

**12. The two remarks on subcubes and restrictions** (not part of the Statement). Subcubes: if the $T_i$ and $Z$ live in a subcube $Q$, the coordinate identification $Q\cong\mathbb F_2^{n-|R_Q|}$ maps subcubes to subcubes, and a subcube of the small cube is a subcube of $\mathbb F_2^n$ contained in $Q$ with the same cardinalities, so the theorem applies and $\phi_A$ is still an $n$-qubit product stabilizer state. Correct. Restrictions: $T_i\cap B$ is empty or a subcube of $B$, the nonempty ones are pairwise disjoint, their number $c'$ is at most $c$, and all three bounds are monotone in $c$. Correct provided $Z\cap B\ne\emptyset$ and $c'\ge1$; see optional remark 2.

**13. Own exhaustive check** (script written by the referee, integers only; not the round's scripts). All families of $c\ge1$ pairwise disjoint subcubes of $\mathbb F_2^n$ with $Z\ne\emptyset$, enumerated once each: $2$ families for $n=1$, $26$ for $n=2$, $1934$ for $n=3$, $10\,532\,930$ for $n=4$. For every family: part 1 holds ($\sum_i\delta_i\ge1$, least value exactly $1$); a subcube $A$ as in part 2 exists (cube or fixed set some $R_i$, $4c^2|A|>|Z|$, $4c|Z\cap A|\ge|A|$), and every such $A$ has $64c^4|Z\cap A|^2>|A||Z|$. No counterexample. The least value of $c\cdot\max_A|\langle\phi_A,v_Z\rangle|^2$ over the admissible shapes of $A$ is $\frac34$ at each $n\ge2$.

### Issues

**Required fixes.** None. Every step of the proof was recomputed and establishes the Statement as written, with the stated constants and strictness, for all $c\ge1$ and all $n$.

**Optional remarks.**

1. In the case "some large tile", S45264 is applied to the $c'\le c$ large tiles and yields $|Z'|/c'$; the proof writes $|Z'|/c$ without mentioning $c'$. Harmless ($c'\le c$), a half-line would make it explicit.
2. The remark "it also passes to restrictions" needs two small provisos that it does not state: $Z\cap B\ne\emptyset$, and at least one $T_i\cap B$ nonempty (the theorem assumes $c\ge1$). If no tile meets $B$ then $Z\cap B=B$ and $A=B$ gives overlap $1$, so the conclusion still holds trivially. The remark is not part of the Statement.
3. The proof does not say that the subcube $A$ found in the large-tile case is not a tile; it is not, since $|Z\cap A|\ge|A|/(4c)>0$. Not needed for the Statement.
4. The file `README.md#02-tree-frames` uses the letter $c$ for a vector of $\mathbb Z_4^n$, while here $c$ is the number of tiles. The proof file only imports the case $\chi_c=1$, so there is no ambiguity in the logic, only in notation.
5. The numerical statements in the Remarks of the proof file ($0.75$ over 494 random families, $\frac3{4c}$ with $c$ the least number of tiles) were not refereed as such. My own exhaustive run over all families for $n\le4$ (with $c$ the size of the family) found the least value of $c\cdot\max_A|\langle\phi_A,v_Z\rangle|^2$ equal to $\frac34$, which is consistent with them.

Verdict: Correct

# 13-referee-s45266

## Referee report on S45266 (junta projections of nonnegative vectors, intersection-lattice bound)

### Scope

Refereed: the `## Statement` of card S45266 against the proof in `README.md#06-lattice-criterion`. The Statement in the proof file and the Statement on the card agree in all three parts (the card says "the complement of the union of those $T_i$ with $|T_i|>|Z|/c^2$", the proof file says "the zero set of the family of those $T_i$"; these are the same set).

Taken as given: the Statement of S45264 (`README.md#04-frame-inequality`), namely $P_Rw_S=1[S\subseteq R]\,w_S$ and $J_R=\mathrm{span}\{w_S:S\subseteq R\}$; the definition of $\Lambda_S$ as the least $\sum_i|c_i|$ over stabilizer decompositions (Setting of `README.md#03-laminar-hitting`), which makes $\Lambda_S$ a norm with $\Lambda_S(\sigma)\le1$ on stabilizer states; and that $\phi_Q=|Q|^{-1/2}1_Q$ is a product stabilizer state (Setting of `README.md#02-tree-frames`).

Disclosure: the tool call that opened the card file returned the whole file, so the Description and Evidence sections were displayed. Nothing below relies on them. The read of `README.md#02-tree-frames` and `README.md#03-laminar-hitting` was cut at line 30 and so ran a few lines past their Setting sections; nothing from those lines is used.

### What was checked

#### Part 1

Write $a=2^{n-|R|}$. By the explicit formula of S45264, $(P_Rg)(y)=a^{-1}\sum_{y'_R=y_R}g(y')$.

- Nonnegativity: an average of nonnegative numbers. Correct.
- $\ell_1$ norm: since $P_Rg\ge0$ and $g\ge0$, both norms are plain sums, and $\sum_y(P_Rg)(y)=a^{-1}\sum_{y'}g(y')\cdot\#\{y:y_R=y'_R\}=\sum_{y'}g(y')$. Correct. (Nonnegativity of $g$ is needed here, and it is a hypothesis.)
- Decomposition: the $2^{|R|}$ subcubes $A$ with fixed set $R$ partition $\mathbb F_2^n$, each of size $a$, and $P_Rg$ is constant on $A$ with value $\langle1_A,g\rangle/a$. With $1_A=a^{1/2}\phi_A$ this is $P_Rg=\sum_A\langle1_A,g\rangle a^{-1/2}\phi_A$. The coefficients are nonnegative and sum to $a^{-1/2}\sum_A\langle1_A,g\rangle=\|g\|_1a^{-1/2}$.
- Why this bounds $\Lambda_S$: $\Lambda_S$ is the least $\ell_1$ coefficient sum over stabilizer decompositions and each $\phi_A$ is a stabilizer state, so $\Lambda_S(P_Rg)\le\|g\|_1\,2^{-(n-|R|)/2}$. Correct.

Edge cases recomputed: $R=[n]$ gives $a=1$, $P_R=\mathrm{id}$, and the bound is the computational-basis bound $\Lambda_S(g)\le\|g\|_1$. $R=\emptyset$ gives $P_Rg=2^{-n}\|g\|_1\cdot1=\|g\|_1\,2^{-n/2}\,\phi_{\mathbb F_2^n}$, equality in the bound. $g=0$ gives $0\le0$.

#### Part 2: the function $\mu$

$\mathcal L$ is a finite set of subsets of $[n]$, nonempty because $c\ge1$. The system is $\sum_{R\in\mathcal L}\zeta(L,R)\mu_R=1$ with $\zeta(L,R)=1[R\supseteq L]$. Order $\mathcal L$ by non-increasing size, ties broken arbitrarily. If $R\supseteq L$ and $R\ne L$ then $|R|>|L|$, so $R$ comes strictly before $L$; two different sets of equal size are incomparable. Hence $\zeta$ is triangular with ones on the diagonal in this order: an integer matrix of determinant $1$. So the solution exists, is unique (over $\mathbb R$, hence over $\mathbb Z$), and is integer valued because the recursion $\mu_L=1-\sum_{R\supsetneq L}\mu_R$ only adds and subtracts integers. Correct.

Sanity value: $\mu_R=1$ at every maximal element of $\mathcal L$.

#### Part 2: the identity

- Walsh support. Disjointness gives $1_Z=1-\sum_i1_{T_i}$ (this is the only place where disjointness is used in part 2). $1_{T_i}\in J_{R_i}$, and the constant $1=w_\emptyset$ lies in $J_{R_1}$, which exists because $c\ge1$. So $1_Z\in\sum_iJ_{R_i}=\mathrm{span}\{w_S:S\subseteq R_i\text{ for some }i\}$ by S45264, and $\hat1_Z(S)=0$ for every other $S$. Correct.
- $S=\emptyset$. Here $\hat1_Z(\emptyset)=|Z|/2^n\ne0$, so this component must be reproduced. $\emptyset\subseteq R_i$ for all $i$, so $\mathrm{cl}(\emptyset)=\bigcap_{i\in[c]}R_i$, which is in $\mathcal L$ (take $I=[c]$). The argument below covers it; no special case is needed.
- Closure. For $S$ with $\{i:R_i\supseteq S\}=:I_S\ne\emptyset$, $\mathrm{cl}(S)=\bigcap_{i\in I_S}R_i\in\mathcal L$ and $\mathrm{cl}(S)\supseteq S$. Let $R\in\mathcal L$ and fix any representation $R=\bigcap_{i\in I}R_i$, $I\ne\emptyset$. If $R\supseteq S$ then $R_i\supseteq R\supseteq S$ for each $i\in I$, so $I\subseteq I_S$, and an intersection over a smaller index set is larger: $R\supseteq\mathrm{cl}(S)$. Conversely $R\supseteq\mathrm{cl}(S)\supseteq S$. The representation of $R$ is not unique, but the argument works for every representation, so the equivalence $R\supseteq S\iff R\supseteq\mathrm{cl}(S)$ holds for every $R\in\mathcal L$. Correct.
- Conclusion. $\sum_{R\in\mathcal L}\mu_R1[S\subseteq R]=\sum_{R\in\mathcal L,\,R\supseteq\mathrm{cl}(S)}\mu_R=1$ by the defining equation at $L=\mathrm{cl}(S)\in\mathcal L$. So $\sum_R\mu_RP_R$ has eigenvalue $1$ on every $w_S$ in the Walsh support of $1_Z$, and $\sum_R\mu_RP_R1_Z=1_Z$. Correct.

Hand check, $n=2$, $T_1=\{y_1=0\}$, $T_2=\{(1,0)\}$, $Z=\{(1,1)\}$: $R_1=\{1\}\subset R_2=\{1,2\}$, $\mathcal L=\{R_2,R_1\}$, $\mu_{R_2}=1$, $\mu_{R_1}=1-1=0$, and $P_{[2]}1_Z=1_Z$. Hand check with fixed sets that do not form a chain, $n=3$: $T_1=\{y_1=0,y_2=0\}$, $T_2=\{y_1=1,y_3=0\}$, $Z=\{(0,1,0),(0,1,1),(1,0,1),(1,1,1)\}$, $R_1=\{1,2\}$, $R_2=\{1,3\}$, $\mathcal L=\{R_1,R_2,\{1\}\}$, $\mu=(1,1,-1)$. On the point $y=(0,1,0)\in Z$: $P_{R_1}1_Z=1$, $P_{R_2}1_Z=\frac12$, $P_{\{1\}}1_Z=\frac12$, total $1+\frac12-\frac12=1$. On $y=(0,0,0)\in T_1$: $0+\frac12-\frac12=0$. Agrees.

#### Part 2: the bound

Part 1 with $g=1_Z$ ($\|g\|_1=|Z|$): $\Lambda_S(P_R1_Z)\le|Z|\,2^{-(n-|R|)/2}$. $\Lambda_S$ is a norm, so $\Lambda_S(\mu_Rx)=|\mu_R|\Lambda_S(x)$ and
$$\Lambda_S(1_Z)\le\sum_{R\in\mathcal L}|\mu_R|\,|Z|\,2^{-(n-|R|)/2}.$$
Dividing by $|Z|^{1/2}>0$ ($Z\ne\emptyset$): $\Lambda_S(v_Z)\le\sum_R|\mu_R|\,|Z|^{1/2}2^{(|R|-n)/2}=\sum_R|\mu_R|\big(|Z|\,2^{|R|-n}\big)^{1/2}$. This is the displayed inequality, with the stated normalisation. Correct.

Consistency with the trivial lower bound $\Lambda_S(v_Z)\ge\|v_Z\|_2=1$: in the $n=3$ example above the right-hand side is $(4\cdot\frac12)^{1/2}+(4\cdot\frac12)^{1/2}+(4\cdot\frac14)^{1/2}=2\sqrt2+1\ge1$.

#### Part 3

- Which tiles are removed: exactly the $T_i$ with $|T_i|\le|Z|/c^2$. $Z'$ is the complement of the union of the kept tiles, so $Z'=Z\sqcup\bigsqcup_{\rm removed}T_i$ (the tiles are pairwise disjoint and disjoint from $Z$). So $Z'\supseteq Z$. Correct.
- $|Z'|$: at most $c$ removed tiles, each of size at most $|Z|/c^2$, so $|Z'|-|Z|\le c\cdot|Z|/c^2=|Z|/c$ and $|Z'|\le(1+\frac1c)|Z|$. Correct.
- $\Lambda_S(1_T)\le|T|^{1/2}$: $1_T=|T|^{1/2}\phi_T$ with $\phi_T$ a stabilizer state, so $\Lambda_S(1_T)\le|T|^{1/2}$ (in fact equality, since $\Lambda_S\ge\|\cdot\|_2$). For a removed tile, $|T_i|^{1/2}\le|Z|^{1/2}/c$.
- Final inequality: $1_Z=1_{Z'}-\sum_{\rm removed}1_{T_i}$ and the triangle inequality give $\Lambda_S(1_Z)\le\Lambda_S(1_{Z'})+c\cdot|Z|^{1/2}/c=\Lambda_S(1_{Z'})+|Z|^{1/2}$. Correct.

Edge cases: no tile removed ($Z'=Z$, trivial); all tiles removed ($Z'=\mathbb F_2^n$, the statement still holds as written, since part 3 does not use $\mathcal L$). The latter does occur: $n=1$, $c=1$, $T_1=\{0\}$, $Z=\{1\}$ has $|T_1|=1\le|Z|/c^2=1$.

#### Remarks of the proof file

Not part of the Statement.

- First remark. True with the reading: apply part 2 to the kept family (zero set $Z'$, $c'\le c$ tiles) when it is nonempty. Every $R$ in its lattice is contained in some kept $R_i$, and $2^{n-|R_i|}=|T_i|>|Z|/c^2$, so $2^{|R|}\le2^{|R_i|}<c^2\,2^n/|Z|$. Recomputing the consequence: $\Lambda_S(1_{Z'})\le\sum_R|\mu_R|\,|Z'|\,2^{-(n-|R|)/2}<\sum_R|\mu_R|(1+\frac1c)|Z|\cdot c|Z|^{-1/2}$, so $\Lambda_S(v_Z)<1+(c+1)\sum_R|\mu_R|$, polynomial in $c$ when $|\mathcal L|$ and $\max|\mu_R|$ are. The remark does not say that part 2 is applied to $Z'$ and not to $Z$, nor what happens when no tile is kept (then $1_{Z'}=2^{n/2}\phi_{\mathbb F_2^n}$ and $\Lambda_S(v_Z)\le1+\sqrt2$); see the optional remarks.
- Second remark (chain). True: for a chain, every intersection is the smallest set involved, so $\mathcal L=\{R_i\}$ as a set; $\mu=1$ at the largest set $R_{\max}$, and for every other $L$ the recursion gives $\mu_L=1-1-0=0$ by induction. The identity becomes $1_Z=P_{R_{\max}}1_Z$, which holds because every $1_{T_i}$ and the constant are in $J_{R_{\max}}$.
- Third remark (numerical check of the authors). Not examined; I did not open or run `check_fourier.py`.

#### Machine check

My own script (pure Python, exact `Fraction` arithmetic, not kept in the repository), one run, no assertion failed. Families: all 2126 nonempty sets of pairwise disjoint subcubes of $\mathbb F_2^n$ for $n\le3$; 1800 random families for $n=4$ and 400 for $n=5$ (random subcubes added greedily when disjoint, two densities); the "caterpillar" families $T_i=\{y_1=\dots=y_{i-1}=0,\ y_i=1\}$, $1\le i\le c\le n$, for $n=4,5,6$. Families with $Z=\emptyset$ are skipped; 4045 families with $Z\ne\emptyset$ were checked. For each:

- $\mathcal L$ is built as the closure of $\{R_i\}$ under intersection, $\mu$ by the recursion; the defining equation is re-verified at every $L\in\mathcal L$ and $\mu$ is an integer.
- $\hat1_Z(S)=0$ whenever no $R_i$ contains $S$; for the other $S$, $\mathrm{cl}(S)\in\mathcal L$ and $S\subseteq R\iff\mathrm{cl}(S)\subseteq R$ for every $R\in\mathcal L$.
- $\sum_R\mu_RP_R1_Z=1_Z$ pointwise; each $P_R1_Z\ge0$ with sum $|Z|$; the same two properties of $P_Rg$ for a random integer $g\ge0$.
- The right-hand side of the bound of part 2 is at least $1$ (observed range $1.0$ to $25.96$; lattices of up to 32 sets; $|\mu_R|\le1$ in all samples, which is a feature of these small samples and not a claim of the card).
- Part 3: $c\,|Z'|\le(c+1)|Z|$ in integers and $\sum_{\rm removed}|T_i|^{1/2}\le|Z|^{1/2}$.

Since every bound on $\Lambda_S$ in the card comes from an explicit decomposition into the states $\phi_A$, an exact check of the identities is a complete check of the Statement on these instances. No counterexample was found.

### Issues

#### Required fixes

None.

#### Optional remarks

1. Part 2, "Order $\mathcal L$ by non-increasing size ... determines $\mu_L$ from sets of larger size": it would be cleaner to say in one clause that a proper superset has strictly larger size, so that the system is unitriangular. The argument is complete as it stands.
2. Part 2, the identity: the sentence "$1_Z=1-\sum_i1_{T_i}\in\sum_iJ_{R_i}$" silently uses that the constant function lies in $J_{R_1}$, which needs $c\ge1$. The hypothesis is stated, so nothing is missing.
3. First remark of the proof file: say that part 2 is applied to the kept family and its zero set $Z'$, and that the kept family may be empty (then $Z'=\mathbb F_2^n$ and no lattice is needed). With that reading the remark is true, with $\Lambda_S(v_Z)<1+(c+1)\sum_R|\mu_R|$.
4. In part 3, $\Lambda_S(1_{T_i})=|T_i|^{1/2}$ exactly; the inequality sign is harmless.

Verdict: Correct

# 14-referee-s45267

## Referee report on S45267 (hitting families with few multiplicities have polynomial extent)

### Scope

Refereed: the `## Statement` of card S45267 against the proof in `README.md#07-few-multiplicities`. The Statement in the proof file and the Statement on the card agree (same $I$, same $m$, same $s$, same bound $\xi(v_Z)\le4(1+c)^{2s+2}$).

Taken as given: the Statement of S45264 ($P_Rw_S=1[S\subseteq R]\,w_S$, $J_R=\mathrm{span}\{w_S:S\subseteq R\}$) and the definition of $\Lambda_S=\sqrt\xi$ as a norm with $\Lambda_S(\sigma)\le1$ on stabilizer states. S45266 parts 1 and 3 are used; I refereed them separately (`referees.md#13-referee-s45266`, verdict Correct) and use them here exactly as stated.

Disclosure: the tool call that opened the card file returned the whole file, so the Description and Evidence sections were displayed. Nothing below relies on them.

### What was checked

#### Reduction to $Z'$

The hypotheses of S45266 (2), which part 3 refers to, are exactly those of the card: $c\ge1$, pairwise disjoint subcubes, $Z\ne\emptyset$. The set $Z'$ of S45266 (3) is the complement of the union of the $T_i$ with $|T_i|>|Z|/c^2$, that is of the $T_i$, $i\in I$: the same $Z'$ as in the proof. So $|Z'|\le(1+\frac1c)|Z|$ and $\Lambda_S(1_Z)\le\Lambda_S(1_{Z'})+|Z|^{1/2}$ are available. Correct.

A remark on the definition of $s$: if $I\ne\emptyset$ then $m(\emptyset)=|I|\ge1$, so $s\ge1$. Hence $s=0$ exactly when $I=\emptyset$, and the parenthesis "$s=0$ if $I=\emptyset$" in the Statement is consistent with the general definition ($m\equiv0$ has no positive value).

#### Case $I=\emptyset$

$Z'=\mathbb F_2^n$, $1_{Z'}=2^{n/2}\phi_{\mathbb F_2^n}$ and $\phi_{\mathbb F_2^n}=|{+}\rangle^{\otimes n}$ is a stabilizer state, so $\Lambda_S(1_{Z'})\le2^{n/2}=|Z'|^{1/2}\le(1+\frac1c)^{1/2}|Z|^{1/2}\le\sqrt2\,|Z|^{1/2}$ (as $c\ge1$). Then $\Lambda_S(v_Z)=|Z|^{-1/2}\Lambda_S(1_Z)\le\sqrt2+1<2.4143$. The proof bounds this by $2(1+c)$, which is at least $4$. With $s=0$ the claim is $\xi(v_Z)\le4(1+c)^2$, and $(1+\sqrt2)^2<5.83\le16\le4(1+c)^2$. Correct.

The case is not vacuous: $n=1$, $c=1$, $T_1=\{0\}$, $Z=\{1\}$ has $|T_1|=1\le|Z|/c^2$. In fact for $c=1$ one always has $I=\emptyset$: $|T_1|>|Z|=2^n-|T_1|$ forces $|T_1|=2^n$ and $Z=\emptyset$. Note also that $(1+\sqrt2)^2>4=(1+c)^2$ at $c=1$, so in this case this proof needs a constant of at least $(1+\sqrt2)^2/4<1.46$ in front of $(1+c)^{2s+2}$; the stated constant $4$ suffices.

#### Step (i)

$c'=|I|\ge1$, $K=\frac1{c'}\sum_{i\in I}P_{R_i}$.

- Positivity and $\ell_1$ norm. For $g\ge0$ each $P_{R_i}g$ is $\ge0$ with $\|P_{R_i}g\|_1=\|g\|_1$ (S45266 (1)). $Kg$ is an average of these, so $Kg\ge0$, and on nonnegative vectors the $\ell_1$ norm is the sum of the entries, which is linear: $\|Kg\|_1=\frac1{c'}\sum_{i\in I}\|g\|_1=\|g\|_1$. Correct.
- The bound. Triangle inequality and S45266 (1): $\Lambda_S(Kg)\le\frac1{c'}\sum_{i\in I}\|g\|_1\,2^{-(n-|R_i|)/2}$, and $2^{n-|R_i|}=|T_i|$. For $i\in I$, $|T_i|>|Z|/c^2$ gives $|T_i|^{-1/2}<c\,|Z|^{-1/2}$. Averaging $c'\ge1$ such terms: $\Lambda_S(Kg)<\|g\|_1\,c\,|Z|^{-1/2}$, strictly, provided $\|g\|_1>0$. For $g=0$ both sides are $0$ and the strict sign fails; this case is never used (optional remark 1).
- Induction. $K^01_{Z'}=1_{Z'}\ge0$ with $\ell_1$ norm $|Z'|>0$; by the first bullet $K^{d-1}1_{Z'}\ge0$ with $\ell_1$ norm $|Z'|$ for every $d\ge1$. So $\Lambda_S(K^d1_{Z'})<|Z'|\,c\,|Z|^{-1/2}\le(1+\frac1c)|Z|\cdot c\,|Z|^{-1/2}=(c+1)|Z|^{1/2}$. Correct, for every $d\ge1$, with a bound that does not depend on $d$.

#### Step (ii)

- Eigenvalues. $Kw_S=\frac1{c'}\sum_{i\in I}1[S\subseteq R_i]\,w_S=\frac{m(S)}{c'}w_S$, with $m$ counting only $i\in I$, as in the Statement. Correct. So $K$ is diagonal in the Walsh basis and $p(K)w_S=p(m(S)/c')\,w_S$ for every polynomial $p$.
- Walsh support of $1_{Z'}$. $1_{Z'}=1-\sum_{i\in I}1_{T_i}$ by disjointness; $1_{T_i}\in J_{R_i}$ and the constant $1=w_\emptyset$ is in $J_{R_i}$ for any $i\in I$ ($I\ne\emptyset$ in this case). So $1_{Z'}\in\sum_{i\in I}J_{R_i}=\mathrm{span}\{w_S:m(S)\ge1\}$ by S45264 applied to the sets $R_i$, $i\in I$. Correct. (For $S=\emptyset$: $m(\emptyset)=c'$, eigenvalue $1$, which is one of the $\lambda_j$.)
- The polynomial. $m$ takes values in $\{0,\dots,c'\}$, so $\lambda_j=m_j/c'\in[\frac1{c'},1]$ and $s\le c'$. $q(t)=1-\prod_{j=1}^s(1-t/\lambda_j)$ has $q(0)=1-1=0$ (no constant term), degree $s$, and $q(\lambda_j)=1-0=1$. Every $S$ in the Walsh support of $1_{Z'}$ has $m(S)/c'\in\{\lambda_1,\dots,\lambda_s\}$, so $q(K)1_{Z'}=1_{Z'}$. Because $q_0=0$, $q(K)=\sum_{d=1}^sq_dK^d$ involves no identity term; this is what lets step (i) apply to every summand.
- Coefficients. $\prod_j(1-t/\lambda_j)=\sum_{d=0}^s(-1)^de_d\,t^d$ with $e_d=e_d(1/\lambda_1,\dots,1/\lambda_s)>0$ the elementary symmetric polynomials. So $q_d=(-1)^{d+1}e_d$ for $d\ge1$ and $\sum_{d=1}^s|q_d|=\sum_{d=1}^se_d=\prod_j(1+\frac1{\lambda_j})-1$, with equality (the proof says "at most"). As $1/\lambda_j\le c'\le c$, this is at most $(1+c)^s-1$. Correct.

#### Step (iii) and the constant

$\Lambda_S(1_{Z'})=\Lambda_S\big(\sum_{d=1}^sq_dK^d1_{Z'}\big)\le\sum_{d=1}^s|q_d|\,\Lambda_S(K^d1_{Z'})\le\big((1+c)^s-1\big)(c+1)|Z|^{1/2}$. With the reduction,
$$\Lambda_S(v_Z)\le\frac{\Lambda_S(1_{Z'})+|Z|^{1/2}}{|Z|^{1/2}}\le1+(c+1)\big((1+c)^s-1\big)=(1+c)^{s+1}-c\le(1+c)^{s+1}.$$
Recomputed: $1+(1+c)^{s+1}-(1+c)=(1+c)^{s+1}-c$, and $c\ge1>0$. Correct.

The constant, in all cases:

- $s=0$. Then $I=\emptyset$ (see above) and $\xi(v_Z)\le(1+\sqrt2)^2<5.83\le4(1+c)^2$.
- $s\ge1$. Then $I\ne\emptyset$ and $\xi(v_Z)\le(1+c)^{2s+2}\le4(1+c)^{2s+2}$; the factor $4$ is not needed here.
- $c=1$. Only $I=\emptyset$, $s=0$ occurs, and the bound reads $\xi(v_Z)\le16$; the proof gives $(1+\sqrt2)^2$. If one nevertheless runs the case $I\ne\emptyset$ formally with $c=1$, nothing breaks ($c'=1$, $\lambda_1=1$, $q(t)=t$).

So $\Lambda_S(v_Z)\le2(1+c)^{s+1}$ and $\xi(v_Z)=\Lambda_S(v_Z)^2\le4(1+c)^{2s+2}$ in all cases. Correct.

#### Small cases by hand

- $n=2$, $T_1=\{00\}$, $T_2=\{11\}$, $Z=\{01,10\}$, $c=2$: $|Z|/c^2=\frac12$, $I=\{1,2\}$, $R_1=R_2=[2]$, $m\equiv2$, $s=1$, $\lambda_1=1$, $q(t)=t$, $K=\mathrm{id}$. Step (i): $\Lambda_S(K1_Z)\le\frac12(2+2)=2<|Z|c|Z|^{-1/2}=2\sqrt2$. So $\Lambda_S(v_Z)\le\sqrt2\le(1+c)^2=9$. (True value $1$: $v_Z$ is a stabilizer state.)
- $n=2$, $T_1=\{y_1=0\}$, $T_2=\{10\}$, $Z=\{11\}$, $c=2$: $I=\{1,2\}$, $R_1=\{1\}$, $R_2=\{1,2\}$, $m(\emptyset)=m(\{1\})=2$, $m(\{2\})=m(\{1,2\})=1$, $s=2$, $\lambda=\frac12,1$, $q(t)=1-(1-2t)(1-t)=3t-2t^2$, $\sum|q_d|=5=(1+2)(1+1)-1\le3^2-1$. $K=\frac12(P_{\{1\}}+\mathrm{id})$, $K\delta_{11}=\frac14\delta_{10}+\frac34\delta_{11}$, $K^2\delta_{11}=\frac38\delta_{10}+\frac58\delta_{11}$, and $3K\delta_{11}-2K^2\delta_{11}=(\frac34-\frac34)\delta_{10}+(\frac94-\frac54)\delta_{11}=\delta_{11}$. Agrees.
- No counterexample is possible on cubes with $n\le4$, for a trivial reason: the computational basis gives $\xi(v_Z)\le\|v_Z\|_1^2=|Z|\le2^n-1\le15$, while the claimed bound is at least $4(1+1)^2=16$.

#### Remarks of the proof file

Not part of the Statement.

- First remark. "$s\le c$ always" is true: the positive values of $m$ lie in $\{1,\dots,c'\}$ and $c'\le c$. That $s$ can be of order $c$ for tree families is also true: for $T_i=\{y_1=\dots=y_{i-1}=0,\ y_i=1\}$, $1\le i\le c\le n$, $c\ge2$, one has $|Z|=2^{n-c}$, every tile is in $I$ ($|T_i|=2^{n-i}\ge|Z|>|Z|/c^2$), $R_i=[i]$, and a nonempty $S$ with largest element $j\le c$ has $m(S)=c-j+1$, so $s=c$. The comparison with the bound of `README.md#02-tree-frames` was not examined.
- Second remark (limit of the method). Not refereed, as instructed. It is labelled "heuristic, not proved here" and worded with "suggests"; it is not presented as a result, and nothing in the proof depends on it.
- Third remark (numerical check of the authors). Not examined; I did not open or run `check_fourier.py`.

#### Machine check

My own script (pure Python, exact `Fraction` arithmetic, not kept in the repository), one run, no assertion failed, on the 4045 families with $Z\ne\emptyset$ described in `referees.md#13-referee-s45266` (all families for $n\le3$, random ones for $n=4,5$, caterpillars for $n\le6$). Here $I$ is computed from the definition, not taken to be all tiles. For each family:

- $I=\emptyset$ (71 families): $Z'=\mathbb F_2^n$ and $(2^{n/2}+\sum_{\rm removed}|T_i|^{1/2})\,|Z|^{-1/2}\le1+\sqrt2$.
- $I\ne\emptyset$: $Kw_S=\frac{m(S)}{c'}w_S$ for all $S$; $\hat1_{Z'}(S)=0$ when $m(S)=0$; $s\ge1$ and $\lambda_j\in[\frac1{c'},1]$; $q_0=0$; $\sum_d|q_d|=\prod_j(1+\frac1{\lambda_j})-1\le(1+c)^s-1$ exactly; $K^d1_{Z'}\ge0$ with sum $|Z'|$ for $1\le d\le s$; $\sum_dq_dK^d1_{Z'}=1_{Z'}$ pointwise.
- The coefficient sum of the explicit decomposition produced by the proof, $\big(\sum_d|q_d|\cdot\frac1{c'}\sum_{i\in I}|Z'|\,|T_i|^{-1/2}+\sum_{\rm removed}|T_i|^{1/2}\big)|Z|^{-1/2}$, is at most $(1+c)^{s+1}$ (largest observed ratio $0.262$), and its square is at most $4(1+c)^{2s+2}$.

Values of $s$ up to 13 occurred. No counterexample was found (and none can exist for $n\le4$, see above).

### Issues

#### Required fixes

None.

#### Optional remarks

1. Step (i) states the strict inequality $\Lambda_S(Kg)<\|g\|_1c|Z|^{-1/2}$ "for $g\ge0$". For $g=0$ it reads $0<0$. Say "for $g\ge0$, $g\ne0$", or use $\le$. It is applied only to $g=K^{d-1}1_{Z'}$, of $\ell_1$ norm $|Z'|>0$, and only the non-strict form is used afterwards, so the Statement is not affected.
2. Step (ii): "the sum of the absolute values of its coefficients is at most $\prod_j(1+\frac1{\lambda_j})-1$" is an equality.
3. The proof could note that $s=0$ happens exactly when $I=\emptyset$ (because $m(\emptyset)=|I|$), which is what makes the two cases of the proof match the two readings of $s$ in the Statement.
4. The factor $4$ is used only for $I=\emptyset$. The proof gives the sharper $\xi(v_Z)\le(1+\sqrt2)^2$ for $s=0$ and $\xi(v_Z)\le\big((1+c)^{s+1}-c\big)^2$ for $s\ge1$.

Verdict: Correct
