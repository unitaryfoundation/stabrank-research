# Line 42 (round 52, wave 4): a junk charge for the singleton-class third layer

Status: DONE. HW (S33565) is not reached, even in its weak form. Proved: a parity junk charge (S33890: unit-normalised terms make junk evenly covered; tight decompositions satisfy an $\mathbb F_2$ identity and need a term of dimension $\le3$), which kills the equality case of S33563, so $h(n)\ge n-1$ for $n\ge4$ (S33891); class slicing $h_3(n)\ge h_2(n-1)$ and layer-2 matchings (S33892); $h_2(n)\ge n+[n\text{ odd}]$ for $n\ge8$, hence $h(n)\ge n$ for even $n\ge10$ (S33893); reduction HW$_2\Rightarrow$ HW (S33895), with HW$_2$ (S33894) as the smallest open statement. Coordinator's TD question: the charge does not give TD$_\epsilon$ (Section 1.6). Ids used S33890–S33895, cards in `cards-42/`; S33896–S33919 unused.

Notation as in line 31: $\delta_{n,3}=\sum_{|x|=3}|x\rangle$; for a stabilizer state $s$: support $A_s$ (affine), $d_s=\dim A_s$, direction space $V_s$, labels $\lambda(i)$, $t_3(s)=|A_s\cap\Lambda_3|$, junk $J_s=A_s\setminus\Lambda_3$. Singleton class $\mathcal H$: $V_s$ has no nonzero vector of weight $\le2$. $h(n)$ = least $|T|$, $T\subseteq\mathcal H$, $\delta_{n,3}\in\operatorname{span}T$.

## 0 Inputs read

- Briefs `00-brief-wave4.md`, `00-brief-wave3.md`, `00-brief.md`; `README.md`.
- Line 31 in full (`31-quadratic-third-layer.md`) and `cards-31/` S33564, S33565; referee 36 in full and `cards-36/S33710`.
- `cards-15/` S33286 (slice counts), S33300 (RL3); ledger [[S3242]] (partial STS), [[S0311]], [[S0302]].
- Coordinator note on line 39 (TD$_\epsilon$, S33803–S33805): read as a message only; I did not read file 39.
- INDEX not re-searched beyond line 31's and referee 36's searches (Jamison, Hamming, Steiner, parity of junk: none in the ledger besides [[S3242]]).

Conventions. $\mu_4=\{\pm1,\pm i\}$. For a function $f$ on $\mathbb F_2^n$ with values in $\mathbb F_2$, $\deg f$ is the degree of its multilinear polynomial over $\mathbb F_2$. $\mathrm{mult}(x)=|\{s\in T:x\in A_s\}|$ (all $c_s\ne0$). For a layer $k$, $h_k(n)$ is the least size of a singleton-class set spanning $\delta_{n,k}$; $h=h_3$. Every stabilizer state has amplitudes $s(x)=\kappa_s\,i^{\ell_s(x)}(-1)^{q_s(x)}$ on $A_s$ ($\ell_s$ affine, $q_s$ of degree $\le2$), so $s(x)/s(y)\in\mu_4$ for $x,y\in A_s$.

## 1 Claims

### 1.1 Unit terms and the parity of junk (PROVED, S33890)

Let $\psi=\sum_{s\in T}c_ss$ with all $c_s\ne0$, where $\psi$ takes values in $\{0,1\}$ (e.g. $\psi=\delta_{n,k}$). Call $s\in T$ a *unit term* if some $x_s\in A_s$ with $\psi(x_s)=1$ is covered by $s$ alone ($\mathrm{mult}(x_s)=1$). Let $T_u$ be the unit terms, $T_f=T\setminus T_u$ the *free* terms, $U=\bigcup_{f\in T_f}A_f$.

**Lemma 1.1.** (a) For a unit term, $c_ss(x)\in\mu_4$ for every $x\in A_s$. (b) For every $x\notin U$: $\mathrm{mult}(x)\equiv\psi(x)\pmod2$. (c) Equivalently, as $\mathbb F_2$-valued functions, $\sum_{s\in T_u}\mathbf 1_{A_s}+\psi$ vanishes off $U$. If $T_f=\emptyset$ (a *tight* decomposition), $\sum_{s\in T}\mathbf 1_{A_s}=\psi$ over $\mathbb F_2$ on all of $\mathbb F_2^n$.

Proof. (a) $c_ss(x_s)=\psi(x_s)=1$, so $c_ss(x)=s(x)/s(x_s)\in\mu_4$. (b) For $x\notin U$, every term at $x$ is a unit term, so $\psi(x)=\sum_{s\ni x}\zeta_s$ with $\zeta_s\in\mu_4$. Writing a sum of $k$ elements of $\mu_4$ as $a+bi$ ($a,b\in\mathbb Z$), each summand changes $a+b$ by $\pm1$, so $a+b\equiv k\pmod2$. For $\psi(x)=0$: $a=b=0$, so $k$ is even; for $\psi(x)=1$: $a+b=1$, so $k$ is odd. (c) is (b) restated. $\square$

This is elementary parity (no valuation filtration, nothing beyond "an odd number of fourth roots of unity cannot sum to $0$"). It strengthens "junk points have $\mathrm{mult}\ne1$" to "$\mathrm{mult}$ even" wherever only unit terms are present, and it is a junk charge in the sense of the brief: it constrains the junk incidences of the terms, not their coverage. It holds for every decomposition, in or out of the singleton class.

**Corollary 1.1 (degree).** Let $T$ be a tight decomposition of $\delta_{n,k}$ (every term unit). Then some $s\in T$ has $n-d_s\ge\deg\mathbf 1_{\Lambda_k}$, where
$$\mathbf 1_{\Lambda_k}=\sum_{S\subseteq[n],\ k\preceq|S|}x^S\quad\text{over }\mathbb F_2,\qquad \deg\mathbf 1_{\Lambda_k}=\max\{r\le n:k\preceq r\},$$
$\preceq$ meaning containment of binary digits. In particular $d_s\le2^b-1$ where $2^{b-1}\le k<2^b$; at $k=3$, $d_s\le3$ ($\deg\mathbf 1_{\Lambda_3}$ is the largest $r\le n$ with $r\equiv3\pmod4$); at $k=2$, $d_s\le2$ ($r\equiv2,3\pmod4$).

Proof. By Lemma 1.1(c), $\sum_s\mathbf 1_{A_s}=\mathbf 1_{\Lambda_k}$. An affine subspace of codimension $c$ is $\{y_1=\beta_1,\dots,y_c=\beta_c\}$ in affine coordinates $y$, so $\mathbf 1_A=\prod_{j\le c}(1+y_j+\beta_j)$ has degree exactly $c$ (degree is invariant under invertible affine changes of variables). So the left side has degree $\le\max_s(n-d_s)$. For a symmetric $f(x)=F(|x|)$, Möbius inversion on the Boolean lattice gives the coefficient of $x^S$ as $\sum_{w}\binom{|S|}wF(w)$, and by Lucas $\binom rw$ is odd iff $w\preceq r$; with $F=[w=k]$ the coefficient is $[k\preceq|S|]$. Among any $2^b$ consecutive integers one is $\equiv k\pmod{2^b}$, and such $r$ has $k\preceq r$; so $\deg\mathbf 1_{\Lambda_k}\ge n-2^b+1$. $\square$

The class plays no role in 1.1. It enters through the equality cases below, which are tight.

### 1.2 The equality case of S33563 is impossible: $h(n)\ge n-1$ (PROVED, S33891)

**Theorem 1.2.** For every $n\ge4$, $h(n)\ge n-1$.

Proof. By [[S33563]] (Corollary 1.3 of line 31), $h(n)\ge n-2$, with equality only if $n=2^m-1$ and there is a decomposition $T$ with $|T|=n-2$ which, after $\Pi_{\rm odd}$ (no term dies, since the count cannot drop below $n-2$), consists of relabelled odd Hamming halves $A_{H,\pi}$ covering every triple exactly once. For $n\le6$ this is impossible ($n\ne2^m-1$ with $m\ge3$), so let $m\ge3$, $n\ge7$. Every term covers $\frac{n(n-1)}6\ge1$ triples, each singly, so $T$ is tight. The all-ones point $\mathbf 1$ lies in every $A_{H,\pi}$: it is odd ($n$ odd) and $\sum_{g\in\mathbb F_2^m\setminus0}g=0$ for $m\ge2$. Since $|\mathbf 1|=n\ne3$, Lemma 1.1(b) forces $\mathrm{mult}(\mathbf 1)=n-2$ to be even; but $n-2=2^m-3$ is odd. $\square$

Second proof for $m\ge4$ (from Corollary 1.1): a tight decomposition of $\delta_{n,3}$ needs a term of dimension $\le3$, while every odd Hamming half has dimension $n-m-1\ge10$. (At $m=3$ the dimension is $3$; there the first proof, or Cayley's theorem that no large set of Fano planes exists, applies.) The first proof is the one to card.

The improvement is $+1$ and only at $n=2^m-1$ (elsewhere [[S33563]] already gives $n-1$). Its interest is the mechanism: the odd Hamming halves meet every counting constraint (the barrier [[S33563]], [[S33710]]) but fail a parity constraint at a single junk point that all of them share. The fractional barrier does not see parity, because averaging destroys the unit normalisation.

### 1.3 Down to layer 2 inside the class (PROVED, S33892, S33893)

**Lemma 1.3 (class slicing).** For $2\le k\le n$, $h_k(n)\ge h_{k-1}(n-1)$.

Proof. Restrict a class decomposition of $\delta_{n,k}$ to $x_1=1$. A term with $x_1\not\equiv0$ on $A_s$ restricts to a stabilizer state on qubits $2,\dots,n$ whose direction space is $\{v\in V_s:v_1=0\}$ with the first coordinate deleted; weights are unchanged, so it has no nonzero vector of weight $\le2$. The target restricts to $\delta_{n-1,k-1}$. $\square$

**Lemma 1.4 (matchings).** For a class term $s$, $A_s\cap\Lambda_2$ is a set of pairwise disjoint pairs (a matching $M_s$), so $\mu_s=|M_s|\le\lfloor n/2\rfloor$. An affine subspace of dimension $\le2$ in the class contains at most $3$ points of weight $2$.

Proof. Two weight-2 points of $A_s$ sharing an index differ by a weight-2 vector of $V_s$. A $2$-flat has $4$ points $p,p',p'',p+p'+p''$; if the first three are disjoint pairs the fourth has weight $6$. $\square$

**Theorem 1.5.** $h_2(n)\ge n$ for even $n\ge8$ and $h_2(n)\ge n+1$ for odd $n\ge9$ (against $n-1$, resp. $n$, from covering alone). Consequently $h(n)=h_3(n)\ge h_2(n-1)\ge n$ for even $n\ge10$.

Proof. Covering: $\sum_s\mu_s\ge\binom n2$. If $n$ is even and $|T|=n-1$, then $\sum_s\mu_s\le(n-1)\frac n2=\binom n2$, so every $\mu_s=\frac n2$ and every pair is covered exactly once; if $n$ is odd and $|T|=n$, likewise every $\mu_s=\frac{n-1}2$ and every pair is covered once. In both cases every term is a unit term, so $T$ is tight, and Corollary 1.1 at $k=2$ gives a term of dimension $\le2$, which by Lemma 1.4 has $\mu_s\le3$. This contradicts $\mu_s\ge4$ for $n\ge8$. The last sentence is Lemma 1.3 with $n-1$ odd. $\square$

Together with Theorem 1.2: $h(n)\ge n-1+[n\text{ even}]$ for $n\ge10$. These are additive constants, no more. They show where the parity charge bites: exactly at the equality cases of the covering bound, which are forced to be tight.

**The layer-2 barrier (PROVED, one line).** For $n=2^m$ label the coordinates by $\mathbb F_2^m$ and put $A_v=\{x:|x|\text{ even},\ \sum_ix_ig_i=v\}$, $v\ne0$. Each $A_v$ is in the class (labels $(g_i,1)$ distinct and nonzero), $A_v\cap\Lambda_2$ is the perfect matching $\{g_a+g_b=v\}$, the $n-1$ matchings partition $\binom{[n]}2$, and every $A_v$ meets every slice $\{x_i=1\}$ (which needs $n-1$ class terms, since a class coset holds at most one point of weight $\le1$). So covering plus slice counts give only $n-1$ at layer 2 as well, and the two layers have the same counting barrier. Parity is what the $A_v$ fail: every even junk point $x$ with $\sum x_ig_i=v\ne0$ lies in exactly one $A_v$, so all their junk is singly covered.

### 1.4 Reduction: the class problem at layer 2 (PROVED, S33895; open statement S33894)

**HW$_2$ (S33894, OPEN).** $h_2(n)-n\to\infty$ (weak form); $h_2(n)\ge n^{1+\epsilon}$ for some $\epsilon>0$ (strong form).

**Reduction.** Weak HW$_2$ implies $h(n)-n\to\infty$; strong HW$_2$ implies HW ([[S33565]]). Proof: Lemma 1.3, $h(n)\ge h_2(n-1)$. $\square$

Why HW$_2$ is the smaller statement. At layer 2 a class term covers a matching $M_s$ and its hull $\mathrm{aff}(M_s)$ is the set of odd sums of its pairs, an affine copy of the odd vectors of $\mathbb F_2^{\mu_s}$; at layer 3 the covered set is a partial Steiner triple system ([[S3242]](1)) with the additive structure of [[S33563]]. Both layers have the same counting barrier (Section 1.3, and [[S33563]], [[S33710]]), the same Jamison charge, and the same parity charge, so nothing is lost by passing to layer 2, and the junk of a hull is explicit: in the coordinates $y\in\mathbb F_2^{\mu_s}$ of the hull, a unit term whose pairs are all singly covered has $c_ss(y)=(-1)^{e_{G}(y)}$ for a graph $G$ on $M_s$ ($e_G(y)$ = number of edges inside $\mathrm{supp}\,y$; the affine part $\ell$ and the linear part of $q$ are constant on odd vectors once they are constant on the unit vectors). The reverse implication (HW $\Rightarrow$ HW$_2$) is not known to me. Upper bounds: $h_2(n)\le\binom n2$ (basis states); a junk-free class term covers at most $2$ pairs (three disjoint pairs in a flat force a weight-6 point), so any $o(n^2)$ class decomposition needs cancelling junk. I know no class decomposition of $\delta_{n,2}$ with $o(n^2)$ terms, nor of $\delta_{n,3}$ with $o(n^3)$ (referee 36's remark).

### 1.5 What the charges give in the near-equality regime (PROVED, with an OPEN step)

Let $T$ be a class decomposition of $\delta_{n,3}$ with $|T|=n-2+c$.

(i) (PROVED) At least $\frac{n(n-1)}6(n-2-c)$ triples are singly covered, so $|T_u|\ge n-2-c$ and $|T_f|\le2c$. Proof: $\sum_st_3(s)\ge\sigma_1+2(\binom n3-\sigma_1)$ with $\sigma_1$ the number of singly covered triples, $\sum_st_3(s)\le|T|\frac{n(n-1)}6$, and a unit term holds at most $\frac{n(n-1)}6$ triples.

(ii) (PROVED) Hence, by Lemma 1.1, $\sum_{s\in T_u}\mathbf 1_{A_s}\equiv\mathbf 1_{\Lambda_3}$ over $\mathbb F_2$ off a union $U$ of at most $2c$ class flats, and the residual $\delta_{n,3}-\sum_{T_u}c_ss$ (with $c_ss$ $\mu_4$-valued) has stabilizer rank $\le2c$.

(iii) (PROVED, trivial) Point count for cleaners. In Lemma J ([[S33564]]) with $S=A_{s_0}\cap F$ of dimension $D$, the cleaners satisfy $\sum_{s'}2^{\dim(A_{s'}\cap S)}\ge2^D-1$, so with $\le N$ cleaners some cleaner meets $S$ in codimension $\le\log_2N+1$ (for $D\ge1$). For odd Hamming halves this is met by generic pairs of relabellings (their intersections have codimension about $m=\log_2(n+1)$ in $A_s$), so it gives nothing.

(iv) (OPEN step, not used) With Jamison's $k$-flat bound ($\ge2^{D-k}-1+k$ flats of dimension $\le k$ cover $AG(D,2)$ minus a point; recalled by referee 36, not proved here, and I do not use it), at $c=O(1)$ every singly covered line $Q$ of a unit term that is an exact odd Hamming half ($D\ge n-m-4$, at most $n-3+c$ cleaners, so $2^j-j\le m+c+2$ if all cleaners have codimension $\ge j$) would have a cleaner meeting $S$ in codimension $j\le\log_2(m+c)+2=O(\log\log n)$: two terms sharing a flat of codimension $O(\log\log n)$, far closer than generic relabellings. I could not turn this, or (ii), into a contradiction: the parity defect of near-Hamming unit terms can sit on a few flats that $\le2c$ free terms absorb, and I have no stability theorem saying that near-extremal class terms ($t_3\ge\frac{n(n-1)}6-O(n)$) all contain a common junk point, which is what made Theorem 1.2 work.

### 1.6 The coordinator's question: does the charge give TD$_\epsilon$ (line 39, S33803) in the diverse class? (No; reasons PROVED)

The parity charge (Lemma 1.1) constrains a decomposition only off the supports of its free terms, and it has force only when most target points are singly covered. In the singleton class this is automatic near $|T|=n-2$, because each term covers at most $\frac13\binom n2$ triples and the covering bound is then nearly tight (1.5(i)). In TD$_\epsilon$ the count to beat is $\chi(D^m_3)+\epsilon m$, and nothing forces near-tight covering there: outside the class a single term can cover all $\binom n3$ triples ($A_s=\mathbb F_2^n$), so there is no covering bound to be nearly tight, and target points may all be multiply covered (already $\chi(D^7_3)=3$, [[S0371]], uses large column classes). Since diversity (no Pauli of $X$-weight $\ge4$ stabilizing more than $\epsilon m$ terms) puts no bound on $t_3(s)$, a decomposition can have $T_f=T$, and then Lemma 1.1 says nothing. Corollary 1.1 needs tightness. So the charge gives TD$_\epsilon$ only for decompositions in which a positive fraction of target points are singly covered and the free region is small, which is not a condition TD$_\epsilon$ provides. The two problems share the barrier (S33805 = the fractional odd Hamming system), and the parity charge does break the integral version of that barrier at the one length where it is exact; it does not break the fractional one, because fractional families have no unit normalisation.

## 2 Obstruction

HW and its weak form $h(n)-n\to\infty$ stay open. What I have is a junk charge of a new kind (parity, Lemma 1.1) that is exact on tight decompositions and gives additive constants: $h(n)\ge n-1+[n\text{ even}]$ for $n\ge10$, $h_2(n)\ge n+[n\text{ odd}]$ for $n\ge8$. Where it stops (labels per item):

1. (PROVED) Parity needs unit normalisation, i.e. singly covered target points. A free term (all of its target points multiply covered, or none) has an arbitrary coefficient and erases the parity identity on its support. At $|T|=n-2+c$ there are at most $2c$ free terms, but their supports are flats of dimension up to $n-\log_2(n+1)$, so they can absorb a parity defect spread over a few flats.
2. (PROVED) Degree is a weak invariant: Corollary 1.1 only says some term has dimension $\le3$ (layer 3) or $\le2$ (layer 2). A tight decomposition can contain one tiny term and otherwise anything; degree does not count terms. Evaluating the $\mathbb F_2$ identity on coordinate subcubes $\{x_{R^c}=0\}$ reproduces only the local statement "weight-1 junk is evenly covered" (checked by hand for $|R|=3$).
3. (OPEN) What made Theorem 1.2 work is a common junk point ($\mathbf 1$) of all extremal terms, with an odd number of them. A stability theorem would extend it: *class terms with $t_3(s)\ge\frac{n(n-1)}6-Kn$ all contain one of $O_K(1)$ fixed junk points determined by their near-Hamming structure*, after which the parity of a near-tight decomposition at those points must be repaired by free terms, each of which must then itself be cleaned. I do not have this stability theorem, and even with it the repair costs $O(1)$ terms per point, so it would give $h(n)\ge n+O(1)$, not growth.
4. (PROVED barrier, both layers) The counting barrier is fractional ([[S33563]], [[S33710]], Section 1.3); parity cannot act on fractional families. A proof of HW must use integrality or exact cancellation globally, not only at equality.
5. Jamison's $k$-flat theorem (referee 36's recollection) is not proved here and not used; 1.5(iii) records the trivial point-count version, which is too weak, and 1.5(iv) what the full theorem would add (close cleaners, codimension $O(\log\log n)$), which I could not convert into a count.
6. No 2-adic or valuation arguments; no NORM-BASED arguments.

Smallest precise open statements:
- **HW$_2$ (S33894):** $h_2(n)-n\to\infty$ for decompositions of $\delta_{n,2}$ by stabilizer states with no nonzero direction of weight $\le2$ (terms cover matchings). It implies the weak form of HW, and its strong form ($h_2\ge n^{1+\epsilon}$) implies HW (S33895). It has the same counting barrier (matching cosets $A_v$) and an explicit junk structure (hull = odd sums of the matched pairs, unit phases $(-1)^{e_G}$).
- **Near-tight parity (purely over $\mathbb F_2$, not carded):** for each fixed $c$ and large $n$, there is no family of at most $n+c$ class flats, each containing a weight-3 point, and no union $U$ of at most $2c+4$ class flats, such that $\sum\mathbf 1_{A_s}+\mathbf 1_{\Lambda_3}$ (over $\mathbb F_2$) vanishes off $U$. By 1.5(i)–(ii) (with $c+2$ in place of $c$) it implies $h(n)>n+c$. It drops the phases and coefficients entirely, so it may be false even if HW is true; I card only HW$_2$.

## Hand-back

HW (S33565) not reached; neither $h(n)\ge n^{1+\epsilon}$ nor $h(n)-n\to\infty$. No 2-adic or valuation arguments (the parity step is "an odd number of fourth roots of unity is nonzero"); no NORM-BASED arguments; no computation. Cards in `cards-42/`, ids S33890–S33895 (S33896–S33919 unused).
- PROVED (S33890, parity junk charge) A unit term (one whose target point is covered by it alone) has $c_ss\in\{\pm1,\pm i\}$ on its whole support. So at every point covered only by unit terms, the multiplicity has the parity of the target value. Junk is evenly covered, not just "not singly covered". For a tight decomposition (all terms unit), $\sum_s\mathbf 1_{A_s}=\mathbf 1_{\Lambda_k}$ over $\mathbb F_2$, and since $\mathbf 1_{\Lambda_k}=\sum_{k\preceq|S|}x^S$ has degree $\ge n-2^b+1$, some term has dimension $\le3$ (layer 3) or $\le2$ (layer 2). This holds for any decomposition, not only in the class.
- PROVED (S33891) $h(n)\ge n-1$ for every $n\ge4$. The equality case of S33563 (a large set of odd Hamming halves) is tight, all its terms contain the junk point $\mathbf 1$, and $n-2=2^m-3$ is odd. This is $+1$, at $n=2^m-1$ only. The integral barrier dies by parity at one shared junk point; the fractional barrier (S33563, S33710) is immune, since it has no unit normalisation.
- PROVED (S33892) The class is closed under slicing, so $h_3(n)\ge h_2(n-1)$. At layer 2 a class term covers a matching, so covering gives $h_2(n)\ge n-1$ ($n$ even) and $n$ ($n$ odd). The same counting barrier holds at layer 2: the matching cosets for $n=2^m$ (Section 1.3).
- PROVED (S33893) $h_2(n)\ge n$ for even $n\ge8$ and $\ge n+1$ for odd $n\ge9$ (at the covering bound the decomposition is tight, and parity plus degree force a term with $\le3$ pairs). Hence $h(n)\ge n$ for even $n\ge10$. Additive constants only.
- PROVED reduction (S33895): HW$_2$ $\Rightarrow$ HW. OPEN (S33894, HW$_2$, smallest statement): $h_2(n)-n\to\infty$ (weak), $h_2(n)\ge n^{1+\epsilon}$ (strong), for decompositions of $D^n_2$ by stabilizer states with no direction of weight $\le2$. It is simpler than HW: matchings instead of Steiner systems, explicit hull junk with phases $(-1)^{e_G}$, and the same barrier. No class decomposition with $o(n^2)$ terms (layer 2) or $o(n^3)$ terms (layer 3) is known.
- Where the charge stops (Section 2): free terms (at most $2c$ when $|T|=n-2+c$, S33890 with 1.5(i)) erase the parity on their supports, and degree only forces one small term. A stability theorem putting all near-extremal class terms through $O(1)$ common junk points is missing, and even with it the gain would be $O(1)$. Jamison's $k$-flat theorem is not proved or used. With it, near-equality would force pairs of terms sharing flats of codimension $O(\log\log n)$, which I could not turn into a count.
- Coordinator (TD$_\epsilon$, S33803): the charge does not give TD in the diverse class. Diversity does not bound coverage, so decompositions need not be near-tight, and every term can be free (Section 1.6).
