# Line 61 (round 52): referee of line 55 (HW$_2$ by matchings)

Status: DONE. Every proved claim of line 55 checks: S34340 (entry by entry), S34342, S34343 (all of (a)–(e), including $\rho(5)=4$ and the four-flat partition of $J_5$), S34341, S34344, and the hull-only Proposition 1.6. Fixes: metadata and wording only. S34342 lists the open S33894 in `uses`, which would make S34342–S34344 show as `stated`; S34344 concludes S33894 but proves only its weak form (fix card S34520). Also: one non-sequitur in S34345's Description, "up to $\frac29$", and $\frac2{r-1}$ at $r=4$. Remark: the $\mu=5$ gain is the parity charge of S33890 inside the window. No 2-adic, NORM-BASED or computational arguments.

Object: `55-hw2-matchings.md`, cards `cards-55/` S34340–S34345. Fix cards: `cards-61/`, ids S34520–S34549 (S34520 used).

## 0 Inputs read

- Brief `00-brief.md`; line 55 in full; its cards `cards-55/` S34340–S34345.
- Line 42 in full; referee 50 in full; cards S33892, S33894, S33895 (`cards-42/`), S34190 (`cards-50/`), S33564 (`cards-31/`); Lemma J as stated in line 31 (Section 1.4) and its verdict in referee 36.
- Ledger: [[S0373]] (full), `ledger/README.md` (reductions section), `ledger/TEMPLATE.md`.

All checks by hand, independently of the author's text. No 2-adic, NORM-BASED or computational arguments. Notation as in line 55 ($\iota$, $\phi_G$, $O_\mu,E_\mu,P_\mu,J_\mu$, $\mu_4$).

## 1 Verdicts

### 1.1 S34340 ($h_2(6)=6$)

Verdict: **Correct.**

Lower bound, re-derived. Covering: $15$ pairs, a class term holds $\le3$ ([[S33892]](2)), so $|T|\ge5$. At $|T|=5$ (all $c_s\ne0$ by minimality) every $\mu_s=3$ and every pair is covered once, so every term is a unit term and $T$ is tight; summing the $\mathbb F_2$ identity $\sum_s\mathbf 1_{A_s}=\mathbf 1_{\Lambda_2}$ of [[S33890]] over all of $\mathbb F_2^6$ gives $\#\{s:d_s=0\}\equiv\binom62=15\equiv1$, so some term is a basis state and holds $\le1$ pair, against $\mu_s=3$. So $h_2(6)\ge6$, which is [[S34190]] at $n=6$.

Upper bound, entry by entry. Fix a $1$-factorisation $M_1,\dots,M_5$ of $K_6$, $M_j=\{p_{j1},p_{j2},p_{j3}\}$.
- Flat. The three pairs of $M_j$ have disjoint supports covering $[6]$, so $p_{j1}+p_{j2}+p_{j3}=\mathbf 1$ and the four points $p_{j1},p_{j2},p_{j3},\mathbf 1$ sum to $0$: a 2-flat (four distinct points with zero sum). Direction space $\{0,p_{j1}+p_{j2},p_{j1}+p_{j3},p_{j2}+p_{j3}\}$, nonzero vectors of weight $4$. Class. $t_j$ is the uniform superposition on a 2-flat, a stabilizer state ($|{+}{+}\rangle$ in the affine coordinates $(y_1,y_2)\mapsto p_{j1}+y_1(p_{j1}+p_{j2})+y_2(p_{j1}+p_{j3})$).
- Point cleaner. $|\mathbf 1\rangle$ has $V=\{0\}$: class (basis states are in the class, [[S33892]]).
- Values. At a pair $p$: $p$ lies in exactly one $M_j$; the weight-2 points of $H(M_k)$ are exactly $p_{k1},p_{k2},p_{k3}$, so $p$ lies in exactly one $t_j$; value $1$. At $\mathbf 1$: $5-5=0$. At every other $x$: in no $t_j$, value $0$. So $\sum_jt_j-5|\mathbf 1\rangle=\delta_{6,2}$.

Remarks, checked. (i) Each $t_j$ is a unit term, $|\mathbf 1\rangle$ is free, $\mathrm{mult}(\mathbf 1)=6$: consistent with [[S33890]]. (ii) Any stabilizer state on $H(M_j)$ with value $1$ at the three pairs has value $\pm1$ at $\mathbf 1$ ((F2)), so the last coefficient is minus a sum of five signs, odd, never $0$. (iii) For $n\equiv2\pmod4$, $n\ge10$, a perfect-matching hull ($\mu=n/2$ odd) has junk on $L_{4j+2}$ for $6\le4j+2\le n$, i.e. $L_6,\dots,L_{n-4}$ and $L_n$. Correct.

Card wording (no fix card): the Description cites "the top-coefficient remark of [[S33890]]"; that remark is referee 50's (Section 1.1), carded in [[S34190]]. Add [[S33890]] to `uses` or replace the citation by [[S34190]].

### 1.2 S34342 (window lemma, dichotomy)

Verdict: **Correct.** One redundant step (monotonicity is not needed for $|T|\ge1+\rho(\mu^1_s)$), no fix.

(F1), (F2). A stabilizer state is $\kappa i^{\ell}(-1)^q\mathbf 1_A$ ($\ell$ affine and $q$ of degree $\le2$, $\{0,1\}$-valued). Pulling back along an affine map $\iota$ gives $\kappa i^{\ell\circ\iota}(-1)^{q\circ\iota}\mathbf 1_{\iota^{-1}(A)}$, with $\ell\circ\iota$ affine, $q\circ\iota$ of degree $\le2$, $\iota^{-1}(A)$ empty or affine: $0$ or a stabilizer state. Any affine (quadratic) function on a flat $B\subseteq\mathbb F_2^\mu$ extends to one on $\mathbb F_2^\mu$ (write $B$ in coordinates), which is what licenses the ambient-coordinate form $L,Q$ used on $O_\mu$. (F2): on a 2-flat $\ell(a)+\ell(d)-\ell(b)-\ell(c)$ is an even integer, so $i^{\ell}$ contributes $\pm1$. Checked.

The map. Disjoint pairs: $\iota(y)=\mathbf 1_{\bigcup_{y_j=1}p_j}$, injective, $|\iota(y)|=2|y|$, so $\delta_{n,2}\circ\iota=\mathbf 1_{P_\mu}$. Checked.

The term $s$. $\iota^{-1}(A_s)\supseteq P_\mu$, so $\supseteq\operatorname{aff}(P_\mu)=O_\mu$ (odd sums of units). $O_\mu$ is a hyperplane coset, so a further even point gives all of $\mathbb F_2^\mu$, then $0,e_1\in\iota^{-1}(A_s)$ and $p_1=\iota(e_1)-\iota(0)\in V_s$ has weight $2$: excluded. Hence $\iota^{-1}(A_s)=O_\mu$. With $c_ss(p_j)=1$ for all $j$ (only $s$ covers $p_j$): $L(e_j)=\beta+\alpha_j$; two different values would make $c_ss(e_j)/c_ss(e_k)=\pm i\ne1$, so all $\alpha_j=\alpha$ and $L\equiv\beta+\alpha$ on $O_\mu$; then $(-1)^{\gamma+\gamma_j}$ is independent of $j$, all $\gamma_j$ are equal, the linear part of $Q$ is constant on $O_\mu$, and normalising at $e_j$ (where the quadratic part vanishes) gives $c_ss\circ\iota=(-1)^{\sum_{jk\in G}y_jy_k}\mathbf 1_{O_\mu}=\phi_G$. Checked (this is also referee 50's check of line 42, Section 1.4).

The other terms. $p_j\notin A_{s'}$ for $s'\ne s$, so $\iota^{-1}(A_{s'})\cap P_\mu=\emptyset$; a nonzero direction $v$ has $\iota(v)\in V_{s'}\setminus0$, so $2|v|\ge3$ and $|v|\ge2$. So $s'\circ\iota$ is $0$ or a cleaner, and it is nonzero iff $A_{s'}$ meets $\operatorname{span}(M)$. Then $\sum_{s'\ne s}c_{s'}s'\circ\iota=\mathbf 1_{P_\mu}-\phi_G=-\phi_G\mathbf 1_{J_\mu}$ (since $\phi_G=1$ on $P_\mu$). Distinct terms may pull back to proportional cleaners; that only lowers the count of distinct cleaners, so the number of terms meeting $\operatorname{span}(M)$ is $\ge\rho(\mu,G)\ge\rho(\mu)$. $\rho$ is finite (the basis states $|y\rangle$, $y\in J_\mu$, are cleaners). Checked. The sentence "uses monotonicity" is unnecessary: $M=M^1_s$ gives $|T|\ge1+\rho(\mu^1_s)$ directly, and in Corollary 1.3 one can take any $M\subseteq M^1_s$ of size $\lceil\epsilon n\rceil$.

Corollary 1.3, checked. Every pair is covered (target value $1$), so $\sum_s\mu_s=\sum_p\mathrm{mult}(p)\ge\sigma_1+2(\binom n2-\sigma_1)$; with $\mu_s\le\lfloor n/2\rfloor$ and $\sigma_1\le|T|m$: $|T|(\lfloor n/2\rfloor+m)\ge n(n-1)$, which gives the first inequality. If $m<\epsilon n$ then $|T|>n(n-1)/((\frac12+\epsilon)n)=2(n-1)/(1+2\epsilon)$; otherwise $m\ge\lceil\epsilon n\rceil$ and the window lemma applies. Correct.

Scope remark (agreed with the file): the charge is per term; one cleaner may serve several windows, so nothing sums.

### 1.3 S34343 ($\rho$: monotonicity, Lemma J bound, small values, doubling, covering)

Verdict: **Correct**, with one wording fix in the file ("up to $\frac29$") and one remark (the $\mu=5$ step is the parity charge of [[S33890]]; (F2) is not needed). No fix card.

Projection to $O_\mu$. Multiplying a cleaner by $\mathbf 1_{O_\mu}$ (the projector $\frac12(1-Z^{\mathbf 1})$) gives $0$ or a stabilizer state on $A_\tau\cap O_\mu$, still unit-avoiding, with directions in $V_\tau\cap E_\mu$; the target is unchanged. So WLOG every cleaner lies in $J_\mu$. Checked.

(a) Restriction to $\{y_{\mu+1}=0\}\cong\mathbb F_2^\mu$: units go to units, directions keep their weight, $\phi_G(y,0)=\phi_{G-(\mu+1)}(y)$ (edges at $\mu+1$ contribute $0$), $J_{\mu+1}\cap\{y_{\mu+1}=0\}=J_\mu$. Min and max over $G$ pass through, since every graph on $[\mu]$ is some $G-(\mu+1)$. Checked.

(b) $\mathbf 1_{P_\mu}=\phi_G-\sum_\tau c_\tau\tau$, window $F=\{y\in O_\mu:y_a=1\}$ (affine, $\dim\mu-2$), $\mathbf 1_{P_\mu}|_F=\delta_{e_a}$, only $\phi_G$ covers $e_a$, $A_{\phi_G}\cap F=F$. All hypotheses of [[S33564]] hold, so $\ge\mu-2$ cleaners meet $F$. Checked.

(c) A flat $B\subseteq O_\mu$ avoiding $P_\mu$: if $B=O_\mu$ or $B=\{\lambda=1\}$ for a nonconstant affine $\lambda$ on $O_\mu$, then (in the second case) all units lie in $\{\lambda=0\}$, a flat whose affine hull would contain $O_\mu$, so $\lambda\equiv0$: contradiction. So $\operatorname{codim}_{O_\mu}B\ge2$, $|B|\le2^{\mu-3}$. Checked.
- $\mu=3$: $J_3=\{111\}$, the cleaner $|111\rangle$. $\mu=4$: $|J_4|=4$, cleaners $\le2$ points, so $\ge2$; $\{1110,1101\}$ (direction $0011$) and $\{1011,0111\}$ (direction $1100$) partition $J_4$ and any $\pm1$ function on a 1-flat is a stabilizer state. Checked.
- $\mu=5$, lower bound. $|J_5|=10+1=11$, cleaners have $\le4$ points, so $\ge3$; with three, $12$ incidences cover $11$ points, so all three are 2-flats and exactly one point $x$ is doubly covered (a triple point would need $13$). Each of $\tau_1,\tau_2$ has private points, where $c_i\tau_i=\pm\phi_G\in\{\pm1\}$. Then $c_1\tau_1(x)+c_2\tau_2(x)$ must equal $\pm\phi_G(x)$, a unit. Checked. Remark: (F2) is more than is needed. $c_i\tau_i$ is $\mu_4$-valued on its support (one private value in $\mu_4$, ratios in $\mu_4$), and a sum of two elements of $\mu_4$ is never in $\mu_4$ ($a+b$ even, [[S33890]](b)). So "the excess comes from exact cancellation (F2)" should read "from the parity of unit-normalised cleaners ([[S33890]] applied inside the window)": points of $J_\mu$ covered only by cleaners that have a private point are covered an odd number of times. This is the same charge as line 42's, one level down, and it may be the right handle on [[S34345]].
- $\mu=5$, upper bound. As vectors: $B_1=\{11100,11010,11001,11111\}$ (sum $0$; $=\{y_1=y_2=1,\pi_{345}=1\}$), $B_2=\{10101,10011,01101,01011\}$ ($=\{y_5=1,\pi_{12}=\pi_{34}=1\}$), $B_3=\{10110,01110\}$ (direction $11000$), $B_4=\{00111\}$. The ten triples are $123,124,125\in B_1$; $135,145,235,245\in B_2$; $134,234\in B_3$; $345\in B_4$; and $12345\in B_1$: a partition of $J_5$ by unit-avoiding flats, each carrying the restriction of $\phi_G$ (a stabilizer state, (F1)). So $\rho(5,G)=4$ for every $G$. Checked.

(d) The four-piece partition of $J_\mu$: an odd $y$ has exactly one odd half; if the even half is $0$ the odd half has weight $\ge3$, otherwise $|y|\ge1+2$. Checked. The chain $\{\lambda_1=1\},\{\lambda_1=0,\lambda_2=1\},\dots$ partitions $E_R\setminus0$ into $\nu_2-1$ flats. $O_L\times F$ avoids units (both halves nonzero) and has directions $(u,v)\in E_L\times E_R$, weight $\ge2$. The embedded optimal combinations for $(\nu_i,G[L])$, $(\nu_i,G[R])$ vanish off $\mathbb F_2^L\times0$ resp. $0\times\mathbb F_2^R$, so pieces do not interfere. Count and induction checked, using $\lceil\log_2\lceil\mu/2\rceil\rceil=\lceil\log_2\mu\rceil-1$ ($\mu\ge2$); in fact $\bar\rho(\mu)\le\mu\lceil\log_2\mu\rceil-2$ for $\mu\ge2$. $\bar\rho(6)\le6$, $\bar\rho(8)\le10$, $\bar\rho(16)\le34$, $\bar\rho(32)\le98$ (S34345's figure). Checked.

(e) Covering. $\mu-2\le\kappa(\mu)$: the covering step of Lemma J on the same window $F$ ($F\setminus e_a\subseteq J_\mu$, and flats missing $e_a$ lie in hyperplanes of $F$ missing $e_a$). $\kappa\le\rho(\mu,G)$: the target is nonzero on all of $J_\mu$. 3-partition flats: three equations, inside $O_\mu$, unit-avoiding (a unit has exactly one odd class). Character count: $\frac18\sum_{S\subseteq\{X,Y,Z\}}(-1)^{|S|}(3-2|S|)^w=\frac{3^w-3}4$ for odd $w$, so the probability is $\frac14(1-3^{1-w})\ge\frac29$, equality at $w=3$. Union bound: $(\frac79)^r\le2^{-\mu}$ for $r\ge\mu\ln2/\ln\frac97\approx2.758\mu$, and $|J_\mu|<2^{\mu}$. Checked.

Wording fix (file, Section 1.4, and S34343 Description): "contains $|X||Y||Z|$ points of weight $3$, up to $\frac29$ of all of them" is false for finite $\mu$: a balanced split with $3\mid\mu$ holds a fraction $\frac{(\mu/3)^3}{\binom\mu3}=\frac{2\mu^2}{9(\mu-1)(\mu-2)}>\frac29$ (it is $1$ at $\mu=3$, $\frac25$ at $\mu=6$). Read "about $\frac29$, tending to $\frac29$ from above". The point of the remark (these flats defeat counting) only gets stronger.

### 1.4 S34341 (subadditivity, constants) and S34344 (reduction)

**S34341.** Verdict: **Correct** (Wilson's theorem cited, as the card says). One wording fix in the file.
- Subadditivity. Padding a class state on $B$ with $|0\rangle^{\otimes([n]\setminus B)}$ gives support $A\times\{0\}$, directions $V\times\{0\}$, same weights: class. Each block identity is exact and $\sum_j\delta_{B_j,2}\otimes|0\rangle=\delta_{n,2}$ because every pair lies in exactly one $B_j$. Monotonicity: the slice at $x_{n+1}=0$ of a class state is $0$ or a class state ([[S0373]](1); directions $\{v\in V_s:v_{n+1}=0\}$, weights kept), and $\delta_{n+1,2}$ slices to $\delta_{n,2}$. Checked.
- Constants. $PG(2,5)$: $31$ points, $31$ lines of $6$ points, two points on one line; $31\cdot6=186=\frac25\cdot465$. $S(2,6,n)$ has $\binom n2/15$ blocks, so $6\binom n2/15=\frac25\binom n2$. Admissibility of $S(2,6,n)$: $n\equiv1\pmod5$ and $30\mid n(n-1)$, i.e. $n\equiv1,6\pmod{15}$; consecutive admissible values differ by $5$ or $10$, so $n'-n\le9$. Checked. The general remark ($\limsup h_2(n)/\binom n2\le h_2(r)/\binom r2$ via Wilson for $S(2,r,n)$, admissible gaps $O_r(1)$) and the equivalence with $\inf_r=0$ are right.
- Junk-free bound. A class flat with $\ge3$ points of $\Lambda_2$ contains a 2-flat on three disjoint pairs, whose fourth point has weight $6$; so a junk-free class state holds $\le2$ pairs and $\ge\frac12\binom n2$ terms are needed. Checked.
- Wording fix (file, end of Section 1.2): "lower bounds give only $h_2(r)/\binom r2\ge\frac2{r-1}$" fails at $r=4$ ($h_2(4)=3$, ratio $\frac12<\frac23$) and $r=2$. It holds for $r=3$ and $r\ge5$ ([[S34190]], $h_2(5)=5$). Note $r=7,8$ are the first lengths where the known lower bounds ($8/21$, $8/28$) leave room below $\frac25$.

**S34344.** Verdict: **Correct with fixes** (frontmatter; one sentence of the Description).
- (a) checked. $(n-1-c)(n+c)=n^2-n-c-c^2\le n(n-1)$, so $m\ge\frac n2-1-c$; for integer $c$ (WLOG) $m\ge\lceil\frac n2\rceil-c-1$; then $|T|\ge1+\rho(\lceil\frac n2\rceil-c-1)\ge2\lceil\frac n2\rceil+c+3\ge n+c+3$. Layer 3 by [[S33892]](1): $h_3(n)-n\ge h_2(n-1)-(n-1)-1$.
- (b) checked. $(2+\delta)(\frac12-\frac\delta8)=1+\frac\delta4-\frac{\delta^2}8\ge1+\frac\delta8$ for $\delta\le1$; $\frac{2(n-1)}{2-\delta/4}=\frac{n-1}{1-\delta/8}\ge(1+\frac\delta8)(n-1)$.
- Threshold. Correct that $2$ is exact for this route: $\mu^1_s\le\lfloor n/2\rfloor$, so the best the window lemma can give is $1+\rho(\lfloor n/2\rfloor)$, and covering alone gives only $\lceil\binom n2/\lfloor n/2\rfloor\rceil\le n$; if $\rho(\mu)\le2\mu+C$ the route yields at most $n+C+1$. The stated reason ("decompositions with most pairs covered twice already need about $2n$") is not the reason for the weak form; it explains the $(2-o(1))n$ ceiling of the strong form. Replace by "a window holds at most $\lfloor n/2\rfloor$ pairs".
- Frontmatter fix. `concludes: [S33894]` overstates: S33894's Statement asserts the strong form too (and is equivalent to it), which S34345 does not give; FRONTIER Weights would show S34345 as settling S33894. Fix card **S34520** (weak HW$_2$, conjecture); set `concludes: [S34520]` in S34344 (frontmatter is not sealed). The weak layer-3 conclusion stays uncarded, as in [[S33895]].

### 1.5 Section 1.6 hull-only remark

Verdict: **Correct** (Proposition 1.6 as PROVED); the closing sentence "that is the whole difference" is a heuristic and should be labelled SKETCH. A small free sharpening: $2n-O(\sqrt n)$.

- Model. $A_s=H(M_s)$ is a class flat (directions are even sums of $\ge2$ disjoint pairs, weight $\ge4$) with $A_s\cap\Lambda_2=M_s$; basis states $|p\rangle$ are hulls ($\mu=1$), so $h^H$ is finite and $h^H\ge h_2$. Checked.
- Weight-3 points. $y=e_a+e_b+e_c\in J_\mu$, $\iota(y)=\mathbf 1_U$, $|U|=6$; the window target is $0$ there and $\phi_G(y)=\pm1$, so some $s'\ne s$ has $\mathbf 1_U\in H(M_{s'})$. An odd sum of $k$ disjoint pairs has weight $2k$, so this holds iff three pairs of $M_{s'}$ partition $U$. They avoid $p_a,p_b,p_c$ (covered by $s$ alone). Checked.
- Packing. In the graph $M\cup M_{s'}$ (two matchings, maximum degree $2$) every vertex of such a $U$ has both partners in $U$, so $U$ is a union of components; two edge-disjoint perfect matchings of a 6-set form a single 6-cycle (a 4-cycle would leave a doubled edge). So the 6-sets of one $s'$ are distinct components, pairwise disjoint, each using three pairs of $M$: at most $\lfloor\mu/3\rfloor$ per cleaner. Hence $\ge\binom\mu3/\lfloor\mu/3\rfloor\ge\frac{(\mu-1)(\mu-2)}2$ cleaners. Checked; the proof also works for any $M\subseteq M^1_s$.
- Asymptotics. Corollary 1.3 carries over (it uses only $\mu_s\le\lfloor n/2\rfloor$ and the window bound for subsets of $M^1_s$). With $\epsilon=n^{-1/3}$: branch 1 is $\gtrsim n^{4/3}/2$, branch 2 is $2(n-1)/(1+2n^{-1/3})=2n-O(n^{2/3})$. Checked. With $\epsilon=2n^{-1/2}$ branch 1 is already $\ge2n$ for large $n$, so $h^H(n)\ge2n-O(\sqrt n)$.
- The comparison with the full class. Correct as a fact: $\iota(B_{XYZ})$ is a class flat (directions of weight $2|v|\ge4$) inside $\operatorname{span}(M)$ with no weight-2 point, so the full class has a junk-only term that pulls back to a 3-partition flat holding a $\approx\frac29$ fraction of the weight-3 points. "That is the whole difference" is not proved (the full class also has cleaners that are neither hulls nor 3-partition flats, and point cleaners); SKETCH.

### 1.6 Other items (Section 1.7, Obstruction)

- Section 1.7 item 1: **Correct.** The sieve identity holds ($i^{|x|}=(-1)^{|x|/2}$ on even $x$; $i^{|x|}\mathbf 1_{E_n}$ is a product state projected to $E_n$), both sieve terms have directions of weight $2$, and the hull junk count is $\binom{\mu_s}{2j+1}$ on $L_{4j+2}$, $2^{\mu_s-1}-\mu_s$ in all. "Analog of S34131 (line 47)": **Unchecked** (not read), not load-bearing.
- Section 1.7 items 2–3: **Correct** as scoped to windows (the window term has no even points; cleaners project to $O_\mu$). Item 4: SKETCH, as labelled.
- Section 2 item 4, the $n=10$ claim: **Correct.** With only the nine hull terms at $L_6$, all are unit terms; $\mathbf 1_{[10]\setminus Q}\in H(M_k)$ iff $M_k$ restricts to a perfect matching of the 4-set $Q$, so its multiplicity is the number of monochromatic perfect matchings of $Q$, which [[S33890]](b) forces to be even. $M_j\cup M_k$ is 2-regular on $10$ vertices without 2-cycles, of type $(10)$ or $(4,6)$, so at most one alternating 4-cycle per other colour: $\le8<\binom52$. Checked.
- Section 2 item 2: "two unit-normalised cleaners cannot share one point" should read "no point of $J_\mu$ is covered by exactly two cleaners that both have a private point" (parity, 1.3 above; a third cleaner or a free cleaner at that point is allowed). Item 3 (PROVED): accept, with the reason replaced as in 1.4 (a window holds $\le\lfloor n/2\rfloor$ pairs). Item 1: SKETCH, as labelled.
- Section 1.5, "the constant 2 is forced by the second branch of Corollary 1.3": same fix as in 1.4.
- Status line and Hand-back of line 55: accurate, except that S34344 concludes only the weak form (frontmatter fix above).
- Novelty: the objects $\rho,\bar\rho,\kappa$ are new to round 52 as far as the searches of lines 31, 42 and referee 50 go; I did not re-search INDEX. The 3-partition covering and the alternating-cycle packing are elementary; I know of no ledger card stating either.

### 1.7 Card metadata and Descriptions (for the merge)

- **S34342 `uses` lists [[S33894]], an open conjecture.** By the effective-status rule (`ledger/README.md`), S34342 and everything that uses it (S34343, S34344) would show as `stated`. Nothing in S34342 depends on S33894 (its Statement does not even mention $h_2$). Fix: move S33894 from `uses` to `related` (frontmatter is not sealed).
- **S34344 `concludes: [S33894]`**: change to `concludes: [S34520]` (1.4).
- **S34345 Description**, "Covering alone cannot prove it unless the covering constant exceeds 2 … So a proof must use exact cancellation": the "So" does not follow. Only $\mu-2\le\kappa(\mu)\le2.76\mu+1$ is known, and $\kappa(\mu)\ge(2+\delta)\mu$ is not excluded. Read: "a proof by covering alone needs $\kappa(\mu)-2\mu\to\infty$, which is open; the one known gain over covering ($\rho(5)=4>\kappa(5)=3$) comes from the parity of unit-normalised cleaners." ($\kappa(5)=3$: $B_1$, $B_2$ and the 2-flat $\{134,234,345,12345\}$ cover $J_5$, overlapping at $12345$.) Side facts, by hand: (i) a nonempty codimension-2 unit-avoiding flat in $O_\mu$ is exactly a 3-partition flat with $X,Y,Z\ne\emptyset$ (colour $j$ by $(\lambda_1,\lambda_2)(e_j)\in\mathbb F_2^2$; the target colour class is empty, and the system for the parities of the other three classes has the unique solution $(1,1,1)$); (ii) since one such flat holds about $\frac29$ of the weight-3 points, counting weight-3 points forces at most about $5$ cleaners, and the only linear lower bound on $\kappa$ is Jamison's.
- **S34343 Description**: "$\rho(5)=4>\mu-2$ is an exact-cancellation effect": add "(the parity of [[S33890]] inside the window)"; "hold up to $\frac29$": as in 1.3.
- **S34340 Description**: top-coefficient remark citation (1.1).

## 2 Fix cards

- **S34520** (conjecture, `cards-61/`): weak HW$_2$, $h_2(n)-n\to\infty$, split off [[S33894]] so that [[S34344]] can conclude exactly what it proves. No other card is needed: every other fix is to frontmatter or Description text, both editable at merge.

## Hand-back

Referee 61 on line 55 (S34340–S34345, Section 1.6). All by hand; no 2-adic, NORM-BASED or computational arguments.
- **S34340** ($h_2(6)=6$): **Correct.** The five hulls $\{p_{j1},p_{j2},p_{j3},\mathbf 1\}$ are 2-flats with all directions of weight $4$; values are $1$ at each pair, $5-5=0$ at $\mathbf 1$, $0$ elsewhere; $|\mathbf 1\rangle$ is in the class. Lower bound via [[S34190]] re-derived. Wording only: the top-coefficient remark is referee 50's/[[S34190]], not [[S33890]]'s.
- **S34342** (window lemma, dichotomy): **Correct.** $\iota^{-1}(A_s)=O_\mu$, the $\mu_4$-normalisation gives $\phi_G$, other terms pull back to cleaners, and the covering count holds. Monotonicity is not needed. **Metadata fix:** `uses` lists the open [[S33894]], which would make S34342, S34343 and S34344 show as `stated`. Move it to `related`.
- **S34343** ($\rho$): **Correct**, all of (a)–(e). Monotone; $\ge\mu-2$ via [[S33564]]; $\rho(3),\rho(4),\rho(5)=1,2,4$ for every $G$ (the four flats partition $J_5$, checked vector by vector); doubling recursion and $\bar\rho\le\mu\lceil\log_2\mu\rceil$ (even $-2$); random 3-partition covering $\le2.758\mu$. Wording fix: a balanced 3-partition flat holds $\frac{2\mu^2}{9(\mu-1)(\mu-2)}>\frac29$ of the weight-3 points, not "up to $\frac29$". Remark: the $\mu=5$ step needs only parity ([[S33890]]: two $\mu_4$-values never sum to a unit), not (F2); $\kappa(5)=3$.
- **S34341**: **Correct** (Wilson cited; $n\equiv1,6\pmod{15}$, gaps $\le9$). File wording: $h_2(r)/\binom r2\ge\frac2{r-1}$ fails at $r=2,4$.
- **S34344**: **Correct with fixes.** (a), (b) and the arithmetic check. `concludes: [S33894]` overstates (only the weak form follows): set it to the new **S34520**. The threshold $2$ is exact, but the reason is that a window holds at most $\lfloor n/2\rfloor$ pairs, not "most pairs covered twice".
- **S34345**: well posed, open. Description fix: "so a proof must use exact cancellation" does not follow, because $\kappa(\mu)\ge(2+\delta)\mu$ is not excluded.
- **Section 1.6** (hull-only): **Correct.** The alternating 6-cycles are disjoint components of $M\cup M_{s'}$, giving $\le\lfloor\mu/3\rfloor$ weight-3 points per cleaner and $\ge\frac{(\mu-1)(\mu-2)}2$ cleaners; $h^H(n)\ge2n-O(n^{2/3})$, in fact $2n-O(\sqrt n)$. "That is the whole difference" is SKETCH.
- Section 1.7, items 1–3: **Correct**; the "analog of S34131" is **Unchecked**. Section 2 item 4 ($n=10$, at most $8<10$ alternating 4-cycles): **Correct**.
- Fix card: `cards-61/S34520` (weak HW$_2$, $h_2(n)-n\to\infty$). S34521–S34549 unused. File: `attacks/round52-first-rungs/61-referee-55.md`.
