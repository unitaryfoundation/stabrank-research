# Referee line 50 (round 52, wave 4): review of line 42 (junk charge, third layer)

Status: DONE. Every proved claim of line 42 checks (S33890–S33893, S33895, Section 1.4 phase formula, Section 1.5(i)–(iii)); HW$_2$ (S33894) is well posed. Section 1.6 is correct but its conclusion is a SKETCH, not "reasons PROVED". One card in `cards-50/`: S34190 uses the exact degree bound already in S33890's Statement to extend S33893 to even $n\ge6$, odd $n\ge7$ (layer 3: even $n\ge8$), with sharp thresholds $h_2(4)=3$, $h_2(5)=5$. No 2-adic arguments, no computation.

Object: `42-junk-charge-third-layer.md`, cards `cards-42/` S33890–S33895. Fix cards (if any): `cards-50/`, ids S34190–S34219.

## 0 Inputs read

- Briefs `00-brief.md`, `00-brief-wave4.md`; line 42 in full; its cards S33890–S33895.
- Line 31 in full (`31-quadratic-third-layer.md`), referee 36 in full; cards S33563, S33565 (`cards-31/`), S33710 (`cards-36/`).
- Line 39, Sections 1.3–1.7 (TD$_\epsilon$, $K$-diverse, S33803–S33805); referee 44 by grep for TD/diverse.
- Ledger: [[S0311]], [[S0314]], [[S0373]]; [[S0371]] checked for $\chi(D^7_3)=3$ (and $\chi(D^4_2)=\chi(D^5_2)=2$, $\chi(D^6_2)=3$).

All checks below are by hand, independently of the author's text. No 2-adic arguments, no NORM-BASED arguments, no computation.

Notation as in line 42. In addition $r^*(n,k)=\max\{r\le n:\binom rk\text{ odd}\}$ for $1\le k\le n$, so $\deg_{\mathbb F_2}\mathbf 1_{\Lambda_k}=r^*(n,k)$.

## 1 Verdicts

### 1.1 S33890 (parity junk charge, degree corollary)

Verdict: **Correct.** Two wording points and one remark (the Statement already carries the sharp bound; the file only uses its crude form). No fix card for S33890 itself; the sharp form is used in S34190 (1.3 below).

(a) Unit terms are $\mu_4$-valued. A stabilizer state has amplitudes $\kappa\,i^{\ell(x)}(-1)^{q(x)}$ on its affine support ($\ell$ affine, $q$ of degree $\le2$, both $\{0,1\}$-valued), so $s(x)/s(y)\in\mu_4$ for $x,y\in A_s$. If $x_s$ is covered by $s$ alone, then $\psi(x_s)=c_ss(x_s)\ne0$, hence $=1$ (so "with $\psi(x_s)=1$" in the definition is automatic), and $c_ss(x)=s(x)/s(x_s)\in\mu_4$ on $A_s$. Checked.

(b) Parity. For $x\notin U$ every term with $x\in A_s$ is a unit term, so $\psi(x)=\sum_{s\ni x}\zeta_s$, $\zeta_s\in\mu_4$, with $\mathrm{mult}(x)$ summands. Each summand changes $a+b$ (for $a+bi$) by $\pm1$, so $a+b\equiv\mathrm{mult}(x)\pmod2$; $\psi(x)=0$ gives $a+b=0$, $\psi(x)=1$ gives $a+b=1$. Points in no support have $\mathrm{mult}=0$ and $\psi=0$. Checked; for tight $T$ ($U=\emptyset$) this is the identity $\sum_s\mathbf 1_{A_s}=\mathbf 1_{\Lambda_k}$ on all of $\mathbb F_2^n$.

(c) Degree, checked step by step.
- $\mathbf 1_A$ for $A=\{Hx=\sigma\}$, $H$ of full row rank $c=n-\dim A$, equals $\prod_{j\le c}(1+h_j\cdot x+\sigma_j)$, of degree $\le c$ (exactly $c$ by affine invariance; only $\le c$ is used). So $\deg\sum_s\mathbf 1_{A_s}\le\max_s(n-d_s)$, and the identity gives $\max_s(n-d_s)\ge\deg\mathbf 1_{\Lambda_k}$, i.e. some $d_s\le n-\deg\mathbf 1_{\Lambda_k}$. This is the step from degree to a small term; it is right, and it uses only that the degree of a sum is at most the largest degree.
- Möbius over $\mathbb F_2$: the coefficient of $x^S$ is $\sum_{R\subseteq S}f(\mathbf 1_R)$, which for $f=\mathbf 1_{\Lambda_k}$ is $\binom{|S|}k\bmod2$, and by Lucas this is $[k\preceq|S|]$. So $\deg\mathbf 1_{\Lambda_k}=r^*(n,k)$ (nonempty since $k\le n$).
- Lower bound: with $2^{b-1}\le k<2^b$, any $r\equiv k\pmod{2^b}$, $r\ge0$, has low $b$ bits equal to those of $k$, so $k\preceq r$; one such $r$ lies in $[n-2^b+1,n]$ when $n\ge2^b-1$, and for $n<2^b-1$ the bound $r^*\ge k>n-2^b+1$ is trivial. So $d_s\le2^b-1$. Checked.
- $k=3$ ($b=2$): $n-r^*(n,3)=0,1,2,3$ for $n\equiv3,0,1,2\pmod4$. $k=2$: $n-r^*(n,2)=0,0,1,2$ for $n\equiv2,3,0,1\pmod4$, so $d_s\le2$ always, as claimed (better than the generic $2^b-1=3$). Checked.

Sanity checks by hand. At $n=4$ the three class states $|1100\rangle+|0011\rangle$, $|1010\rangle+|0101\rangle$, $|1001\rangle+|0110\rangle$ (directions $1111$) form a tight decomposition of $\delta_{4,2}$ with $d_s=1=n-r^*(4,2)$: the bound is attained. The optimal $\delta_{7,3}$ tile of [[S0312]] is not tight (every target point is covered twice), so the corollary says nothing about it, as it should.

Remark (top coefficient). The coefficient of $x^{[n]}$ is $\sum_x f(x)$, so for a tight decomposition $\#\{s:d_s=0\}\equiv\binom nk\pmod2$: if $\binom nk$ is odd, a tight decomposition contains a basis state. This is the case $r^*=n$ of the Statement, and it is what the applications at $n\equiv3\pmod4$ (layer 3) and $n\equiv2,3\pmod4$ (layer 2) need; the file uses only "$d_s\le3$" resp. "$d_s\le2$" and so misses a few small cases (1.2, 1.3 below).

Wording (no card; for the merge). (i) "let $U$ be the union of the supports of the other terms" should read "of the terms that are not unit terms" ("other" can be misread as "other than $s$"). (ii) Add "$1\le k\le n$" (for $k>n$, $\psi=0$, $T=\emptyset$ and "some $s\in T$" fails vacuously). (iii) "Elementary parity, no valuation filtration": agreed; the only arithmetic is $a+b\bmod2$ for sums of fourth roots of unity, which I do not count as a 2-adic depth argument.

### 1.2 S33891 ($h(n)\ge n-1$)

Verdict: **Correct.** The second proof in the file is also correct and, with the sharp form of S33890, works for every $m\ge3$ (not only $m\ge4$).

Reconstruction of the equality case of [[S33563]], checked. In the class $t_3(s)\le N:=\frac{n(n-1)}6$ (Lemma 1.2(ii) of line 31 at $K=1$), so covering gives $|T|\ge\binom n3/N=n-2$. Let $|T|=n-2$ with all $c_s\ne0$ (a minimal spanning set has nonzero coefficients). Apply $\Pi_{\rm odd}$: it fixes $\delta_{n,3}$ and maps each class state to $0$ or to its restriction to odd points, again a class state (direction space $V_s\cap E_n$). The images still span $\delta_{n,3}$, so no image is $0$ and no two coincide (else fewer than $n-2$ class states would span). Now $\sum_st_3(s)\ge\binom n3=(n-2)N$ with each $t_3(s)\le\lfloor N\rfloor$ forces $N\in\mathbb Z$, every $t_3(s)=N$, and every triple covered exactly once. Proposition 1.3 of line 31 (needs odd support, which $\Pi_{\rm odd}$ provides) then gives $n=2^m-1$ and every term an odd Hamming half $A_{H,\pi}$.

- $n\in\{4,5,6\}$: $n+1$ is not a power of $2$, so equality is impossible and $h(n)\ge n-1$ (true but weak: by hand $h(4)=4$, since two weight-3 points of $\mathbb F_2^4$ always differ by a weight-2 vector, and $h(5)\ge5$).
- $n=2^m-1$, $m\ge3$: every term covers $N\ge1$ triples, each singly, so every term is a unit term and $T$ is tight. $\mathbf 1\in A_{H,\pi}$ for every $\pi$: $|\mathbf 1|=n$ is odd and $\sum_{g\ne0}g=0$ in $\mathbb F_2^m$, $m\ge2$. So $\mathrm{mult}(\mathbf 1)=n-2=2^m-3$ is odd, while $\psi(\mathbf 1)=0$ ($n\ge7>3$). Lemma 1.1(b) is violated. Checked.

So $h(n)\ge n-1$ for all $n\ge4$; the statement of the card (class = "no nonzero vector of weight $\le2$", basis states included) is the larger class, so the bound also holds under the "minimum distance $\ge3$" reading of [[S33565]] with either convention for $\{0\}$.

Second proof, all $m\ge3$. For $n=2^m-1$, $\binom n3$ is odd ($3=011\preceq11\dots1$), so by the top-coefficient remark of 1.1 a tight decomposition contains a basis state; odd Hamming halves have dimension $n-m-1\ge3>0$. The file's caveat "at $m=3$ the dimension is $3$" comes from using the crude bound $d_s\le3$; the Statement of S33890 already gives $d_s\le n-r^*(7,3)=0$. Either proof is fine to card; the first is the one carded, and it is correct.

Scope, agreed with the file: $+1$ over [[S33563]] at the lengths $2^m-1$ only. It is a proof that no large set of projective triple systems can carry a decomposition (with any phases); it does not reprove Cayley's theorem at $n=7$ (which excludes the large set itself).

### 1.3 S33892 (slicing, matchings) and S33893 (layer 2 one above covering)

**S33892.** Verdict: **Correct.**

(1) Slicing. For a class state $s$ with $A_s\cap\{x_1=1\}\ne\emptyset$, the slice $v_s$ is a stabilizer state ([[S0373]](1)) with support $\{y:(1,y)\in A_s\}$, whose direction space is $\{v\in V_s:v_1=0\}$ with the first coordinate deleted (if $x_1\equiv1$ on $A_s$ this is all of $V_s$; if $x_1$ is nonconstant, a hyperplane of it). Deleting a coordinate on which $v$ vanishes keeps $|v|$, so the slice is a class state. Terms with $x_1\equiv0$ on $A_s$ slice to $0$. $\delta_{n,k}$ slices to $\delta_{n-1,k-1}$, so the nonzero slices of a class set spanning $\delta_{n,k}$ form a class set of at most $|T|$ states spanning $\delta_{n-1,k-1}$: $h_{k-1}(n-1)\le h_k(n)$ for $2\le k\le n$. Checked.

(2) Matchings. Two weight-2 points of $A_s$ sharing an index differ by a weight-2 direction, so $A_s\cap\Lambda_2$ is a matching. In a 2-flat $\{p,p',p'',p+p'+p''\}$ with three disjoint pairs among the first three, the fourth has weight $6$; so a class flat of dimension $\le2$ holds $\le3$ pairs (and of dimension $\le1$, $\le2$; dimension $0$, $\le1$). Covering gives $h_2(n)\ge\lceil\binom n2/\lfloor n/2\rfloor\rceil$, i.e. $n-1$ ($n$ even) and $n$ ($n$ odd). Hull: disjoint pairs are linearly independent, so $\mathrm{aff}(M_s)=\{\sum_{p\in M_s}y_pp:\sum y_p=1\}$, the odd sums, of dimension $\mu_s-1$. Checked.

Layer-2 barrier ($n=2^m$, $A_v=\{x\text{ even}:\sum x_ig_i=v\}$, $v\ne0$), checked: labels $(g_i,1)\in\mathbb F_2^{m+1}$ are distinct and nonzero and span (they contain $(0,1)$ and $(e_j,1)$), so $A_v$ is a class flat of dimension $n-m-1$; $A_v\cap\Lambda_2=\{\{a,b\}:g_a+g_b=v\}$ is a perfect matching; the $n-1$ matchings partition $\binom{[n]}2$; every $A_v$ meets every slice through its matching edge at $i$; and a class flat holds at most one point of weight $\le1$, so each slice needs $n-1$ class terms. Junk of $A_v$ (even points of weight $\ne2$ with $\sum x_ig_i=v$) lies in $A_v$ alone. At $n=4$ the $A_v$ are junk-free and give $h_2(4)=3$ (the example in 1.1).

**S33893.** Verdict: **Correct.** Proof checked: at $|T|=n-1$ ($n$ even) resp. $|T|=n$ ($n$ odd), $\sum_s\mu_s\ge\binom n2$ and $\mu_s\le\lfloor n/2\rfloor$ force $\mu_s=\lfloor n/2\rfloor$ for all $s$ and every pair covered exactly once; so every term is a unit term, $T$ is tight, and S33890 at $k=2$ gives a term with $d_s\le2$, hence $\mu_s\le3<\lfloor n/2\rfloor$ once $n\ge8$ (even) or $n\ge9$ (odd). Smaller $|T|$ is excluded by covering. The layer-3 consequence is S33892(1) with $n-1$ odd $\ge9$. Checked.

**Sharpening (PROVED here, card S34190).** Use $d_s\le n-r^*(n,2)$ instead of $d_s\le2$. Then: $n\equiv2\pmod4$ gives $d_s=0$, $\mu_s\le1<\frac n2$ for $n\ge6$; $n\equiv0\pmod4$ gives $d_s\le1$, $\mu_s\le2<\frac n2$ for $n\ge8$; $n\equiv3\pmod4$ gives $d_s=0$, $\mu_s\le1<\frac{n-1}2$ for $n\ge7$; $n\equiv1\pmod4$ gives $d_s\le2$, $\mu_s\le3<\frac{n-1}2$ for $n\ge9$. Hence
$$h_2(n)\ge n\ \ (n\text{ even},\ n\ge6),\qquad h_2(n)\ge n+1\ \ (n\text{ odd},\ n\ge7),\qquad h_3(n)\ge n\ \ (n\text{ even},\ n\ge8).$$
New cases: $h_2(6)\ge6$, $h_2(7)\ge8$, $h_3(8)\ge8$. (At $n=6,7$ the argument is the top coefficient alone: $\binom62=15$ and $\binom72=21$ are odd, so a tight decomposition needs a one-point term, which covers $\le1$ pair.) The thresholds are sharp: $h_2(4)=3=n-1$ (the three junk-free states of 1.1) and $h_2(5)=5=n$ (the near-$1$-factorisation $M_i=\{\{a,b\}:a+b\equiv2i\bmod5\}$, $i\in\mathbb Z_5$, two disjoint pairs each, gives five junk-free class states $|p\rangle+|p'\rangle$ with direction of weight $4$; covering gives $\ge5$). Combined with S33891: $h(n)\ge n-1+[n\text{ even}]$ for all $n\ge8$ (the file has $n\ge10$).

Wording (no card): the card S33893 calls the layer-3 consequence "$h_3(n)\ge n$ for even $n\ge10$"; correct, superseded in range by S34190, not wrong.

### 1.4 S33895 (reduction) and S33894 (well-posedness)

**S33895.** Verdict: **Correct.** Strong: $h_2(m)\ge m^{1+\epsilon}$ for $m\ge m_0$ gives $h_3(n)\ge h_2(n-1)\ge(n-1)^{1+\epsilon}\ge n^{1+\epsilon/2}$ for large $n$, which is [[S33565]] with $\epsilon/2$. Weak: $h_3(n)-n\ge(h_2(n-1)-(n-1))-1\to\infty$. Class conventions: $h_k$ ([[S33892]]) includes basis states; if [[S33565]]'s "minimum distance $\ge3$" is read as excluding the zero code, its class is smaller and its minimum is $\ge h_3(n)$, so the implication holds under either reading. The `assumes`/`concludes` fields are right; the weak-to-weak half concludes an uncarded statement, which the card says.

**S33894 (HW$_2$).** Verdict: **well-posed**, open, not trivially decided by anything I found; two remarks on how it is described.
- Defined: $h_2(n)$ is a minimum over a nonempty finite-valued set (basis states), with $n-1\le h_2(n)$ and, better than the file's $\binom n2$, $h_2(n)\le(n-1)\lceil n/4\rceil$ for even $n$ (split each perfect matching of a $1$-factorisation into pairs of disjoint edges; each $|p\rangle+|p'\rangle$ is a junk-free class state). The weak and strong forms are meaningful and monotone in the expected way; the convention for $\{0\}$ changes $h_2$ by a factor $\le2$ (replace $|x\rangle$ by $\frac12(|x\rangle+|y\rangle)+\frac12(|x\rangle-|y\rangle)$, $|x+y|\ge3$), which does not affect the strong form, and S33892 fixes the convention for $\{0\}$ anyway (basis states in).
- Not trivial by counting: the cosets $A_v$ at $n=2^m$ meet covering and all one-coordinate slice counts with $n-1$ terms (checked in 1.3), so a proof must charge junk; and no class decomposition with $o(n^2)$ terms is known (the junk-free bound in the file, at most $2$ pairs per junk-free class state, is correct: $\ge3$ points force a 2-flat and a weight-6 point).
- The unit-phase formula of Section 1.4, checked: on the hull, $c_ss=\kappa i^{L}(-1)^{Q}$ with $L$ affine, $\deg Q\le2$ in hull coordinates $y$ (restricted to $\sum y=1$). If $c_ss(e_p)=1$ for all $p\in M_s$, the linear coefficients of $L$ must all be equal (otherwise $\kappa(-1)^{\cdot}$ and $\kappa i(-1)^{\cdot}$ both equal $1$), so $L$ is constant on odd $y$; likewise the linear part of $Q$; so $c_ss(y)=(-1)^{e_G(y)}$ with $G$ the quadratic support. Correct.
- Description, "nothing is lost by passing to layer 2": a heuristic, not a fact. The reduction is one-way and HW$_2$ (strong) is logically **stronger** than HW: slicing keeps one of $n$ slices of a layer-3 decomposition, so $h_2(n)=O(n)$ is compatible with HW. "Smaller" is right in the sense of simpler objects (matchings instead of partial Steiner systems), not of logical strength. Recommended wording for the merge: "the known counting barrier and the parity and Jamison charges are the same at both layers; HW$_2$ implies HW, the converse is not known, so HW$_2$ may fail while HW holds."

### 1.5 Section 1.6 (no TD in the diverse class)

Verdict: **Correct with a label fix.** The supporting facts are right and I add a witness that makes the key one proved; the conclusion "the charge does not give TD$_\epsilon$" is a correct reading of what Lemma 1.1 and Corollary 1.1 can do on their own, but it is a statement about a method and should be labelled SKETCH, not "reasons PROVED". No card (Section 1.6 is not carded).

Supporting facts, checked.
- Lemma 1.1 says nothing at points of $U$, and Corollary 1.1 needs $T_f=\emptyset$: by definition.
- In the class, near-tightness at $|T|=n-2+c$ is forced by covering (1.5(i), checked in 1.6 below); without the class a term can hold all of $\Lambda_3$ ($A_s=\mathbb F_2^n$), so no covering bound is nearly tight at $|T|\approx f_3(m)+\epsilon m$.
- $K$-diversity (line 39: $|T_{Q,\lambda}|\le K$ for Hermitian $Q$ of $X$-weight $\ge4$) bounds how many terms share a stabilizer, not what one term covers. Correct.
- Witness (mine, PROVED): the optimal tile $\delta_{7,3}=\frac12\mathbf 1_{O_7}-\frac12(-1)^{\binom{|x|}2}\mathbf 1_{O_7}-|1^7\rangle$ ([[S0312]] without its pendant edge; $\chi(D^7_3)=3$ by [[S0371]]) has every term free: each triple is covered by both $O_7$-terms, and $|1^7\rangle$ covers no target point. It is $1$-diverse: the non-diagonal stabilizers of $\mathbf 1_{O_7}$ with $X$-part $S$ ($S$ even, nonzero) are $\pm X^S$ and $\pm X^SZ^{\mathbf 1}$, those of the second term are $\pm X^SZ^{S}$ and $\pm X^SZ^{S+\mathbf 1}$ (conjugate by $G=\prod_{a<b}CZ_{ab}$: $X_a\mapsto X_aZ_{[7]\setminus a}$, so $X^S\mapsto\pm X^SZ^{S}$ for $|S|$ even, and $Z^{\mathbf 1}$ is fixed), and these coincide with $X^S$ or $X^SZ^{\mathbf 1}$ only for $S\in\{0,\mathbf 1\}$, excluded since $S$ is even and nonzero; the basis state has only diagonal stabilizers. So an optimal decomposition in TD's class (at $m=6$, for $\epsilon\ge\frac16$) has $T_f=T$, and Lemma 1.1 is vacuous on it. This upgrades "a decomposition can have $T_f=T$" from an assertion to a fact.

Why the conclusion is only SKETCH. (i) No decomposition violating TD$_\epsilon$ is known, so "such a decomposition may have no unit term" is not a proved property of the objects TD must exclude; the witness above satisfies TD's conclusion at the relevant $\epsilon$. (ii) The charge can be applied not only to $T$ but to its images under restrictions to subcubes and Pauli projections, which can make target points singly covered (slicing is how S33893 reaches layer 2); Section 1.6 does not address these composite uses. So the proved content is: *Lemma 1.1 and Corollary 1.1, applied to $T$ itself, impose no condition on decompositions without unit terms, and TD's class contains such decompositions, among them an optimal one at $n=7$.* The last two sentences of Section 1.6 (the shared barrier, S33805; parity breaks the integral large set at $n=2^m-1$ and not the fractional system) are correct, and consistent with [[S33710]] and referee 44's S33951.

### 1.6 Other remarks

- Section 1.5(i): **Correct.** With $N=\frac{n(n-1)}6$ and $\sigma_1$ the singly covered triples, $2\binom n3-\sigma_1\le\sum_st_3(s)\le(n-2+c)N$ and $\binom n3=(n-2)N$ give $\sigma_1\ge(n-2-c)N$; a singly covered triple belongs to a unit term, which holds $\le N$ triples, so $|T_u|\ge n-2-c$ and $|T_f|\le2c$.
- Section 1.5(ii): **Correct** (the residual is $\sum_{T_f}c_ss$).
- Section 1.5(iii): **Correct** (cleaners cover the $2^D-1$ points of $S\setminus\{x_0\}$; if all $N'$ of them meet $S$ in codimension $\ge j$, then $N'2^{D-j}\ge2^D-1$, so $2^j\le2N'$). The remark on generic relabellings is right in the direction used: a second odd Hamming half is cut out by $m+1$ equations, one of which (odd weight) already holds on $A_s$, so it meets $A_s$ in codimension $\le m\le\log_2N'+1$ when nonempty and $N'\ge\frac{n+1}2$.
- Section 1.5(iv): OPEN and unused, as labelled; the arithmetic $2^j-1+D-j\le n-3+c\Rightarrow2^j-j\le m+c+2$ (with $D\ge n-m-4$) is right. Jamison's $k$-flat bound is quoted from referee 36's memory; **Unchecked** (no literature access), and nothing depends on it.
- Section 2, item 1: the dimension cap $n-\log_2(n+1)$ for class flats is the Hamming bound ($2^{\dim V}(n+1)\le2^n$). Correct.
- Section 2, item 2 (subcube evaluations "checked by hand for $|R|=3$"): **Unchecked**, not load-bearing. The coefficient of $x^R$ in the identity is $\sum_s|A_s\cap\{x\preceq\mathbf 1_R\}|\equiv[k\preceq|R|]$, which is the pointwise identity summed over a subcube, so no new information is expected; I did not check the author's phrasing of the local statement.
- Section 2, item 4: inaccurate as written. It lists Section 1.3 among *fractional* barriers, but the layer-2 barrier $(A_v)$ is integral, and parity does act on it (that is Theorem 1.5). The sentence should read: "the layer-3 counting barrier is fractional ([[S33563]], [[S33710]]); the layer-2 one (Section 1.3) is integral and dies by parity at the covering bound". The conclusion of the item ("a proof of HW must use integrality or exact cancellation globally") is a heuristic.
- The uncarded "near-tight parity" statement: the implication to $h(n)>n+c$ via 1.5(i)–(ii) with $c+2$ is right ($|T|\le n+c$ gives $|T_f|\le2c+4$, and unit terms contain a weight-3 point). It is not trivially false: with $T_u=\emptyset$ it would need $\Lambda_3\subseteq U$, i.e. $\ge n-2$ class flats. Not carded; agreed.
- Status line and Hand-back of line 42: accurate, except "$h(n)\ge n$ for even $n\ge10$", which S34190 extends to $n\ge8$.
- Novelty: I found no ledger card with a parity identity for unit-normalised terms or the degree of $\mathbf 1_{\Lambda_k}$ (INDEX search is the author's; I relied on it and on referee 36's searches for Jamison/Hamming/Steiner). The Lucas computation is classical; its use for tight stabilizer decompositions is new to the ledger as far as I can tell.

## Hand-back

Referee 50 on line 42 (S33890–S33895). All checks by hand; no 2-adic or NORM-BASED arguments, no numerics.
- **S33890** (parity junk charge): **Correct.** Unit terms are $\mu_4$-valued on their support; $a+b\equiv\#$summands for sums of fourth roots of unity gives the parity of $\mathrm{mult}$ off the free supports; tight $\Rightarrow\sum_s\mathbf 1_{A_s}=\mathbf 1_{\Lambda_k}$ over $\mathbb F_2$. Degree: Möbius plus Lucas give $\deg\mathbf 1_{\Lambda_k}=r^*=\max\{r\le n:\binom rk\text{ odd}\}\ge n-2^b+1$, $\deg\mathbf 1_A\le\operatorname{codim}A$, so some $d_s\le n-r^*$; at $k=3$ that is $0,1,2,3$ for $n\equiv3,0,1,2\pmod4$, at $k=2$ it is $\le2$. Bound attained at $n=4$, $k=2$. Wording only: "other terms" means non-unit terms; add $1\le k\le n$. Remark: if $\binom nk$ is odd a tight decomposition contains a basis state (top coefficient).
- **S33891** ($h(n)\ge n-1$, $n\ge4$): **Correct.** Equality case of S33563 re-derived (after $\Pi_{\rm odd}$ every term is an odd Hamming half, every triple covered once, so tight); all halves contain $\mathbf 1$, and $\mathrm{mult}(\mathbf 1)=2^m-3$ is odd. The second proof works for all $m\ge3$ with the exact bound ($\binom{2^m-1}3$ odd forces a basis state).
- **S33892** (slicing, matchings): **Correct.** The slice of a class state is a class state; $h_k(n)\ge h_{k-1}(n-1)$; matchings, $\le3$ pairs in a class 2-flat; the layer-2 barrier $A_v$ at $n=2^m$ checked.
- **S33893**: **Correct.** Sharpened by **S34190** (new card): $h_2(n)\ge n$ (even $n\ge6$), $\ge n+1$ (odd $n\ge7$), $h_3(n)\ge n$ (even $n\ge8$); thresholds sharp, $h_2(4)=3$, $h_2(5)=5$ by explicit junk-free class decompositions.
- **S33895** (HW$_2\Rightarrow$ HW, weak to weak, strong to strong): **Correct**, under either convention for $\{0\}$ in S33565.
- **S33894** (HW$_2$): **well posed**, open. $h_2(n)\le(n-1)\lceil n/4\rceil$ for even $n$ (better than $\binom n2$). Wording fix: "nothing is lost by passing to layer 2" is heuristic; HW$_2$ is logically stronger than HW and could fail while HW holds.
- **Section 1.6** (charge does not give TD$_\epsilon$): **Correct with a label fix** (SKETCH, not PROVED). The facts check, and I add a witness: the optimal $\delta_{7,3}$ tile is 1-diverse with every term free. The conclusion is about a method: it does not cover the charge applied after restrictions or projections, and no TD-violator is known.
- Smaller: Section 2 item 4 wrongly lists the layer-2 barrier as fractional (it is integral and dies by parity). Jamison's $k$-flat bound and Section 2 item 2: Unchecked, unused.
- Fix cards: `cards-50/S34190` only (S34191–S34219 unused). File: `attacks/round52-first-rungs/50-referee-42.md`.
