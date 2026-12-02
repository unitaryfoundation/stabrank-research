# auto-S42084-gadget-cost: affine cost of small T gadgets

Agent B, run 15, 2026-12-02. Id block S42090-S42119 (S42092 onward free).

## Why this card

Owner rule of 2026-12-02: no `proved` card on a chain to S41800 or S41810 awaits a referee with in-repository data, so this run attacks a live card from the Weights section. [[S42084]] (Q DENSE) is live, on the chain S42084 -> [[S42085]] (refereed) -> [[S41810]].

Run 14 ([[S42091]]) showed that circuits of products and two-way checks need $2m+c\ge(1-\rho)K-O(\varepsilon K)$, so in the positive model of [[S42087]] and [[S42263]] they need $\tau=4a+2b\ge2(1-\rho)=1.605$, against the target $\tau<1.6415$. The stabilizer-nullity bound [[S42089]] only gives $\tau\ge1-\rho=0.803$ for general syntheses. The factor 2 comes from the price of a check: two $T$ buy one dimension of restriction.

## Method

Every postselected-Clifford image of $|T\rangle^{\otimes k}$ has amplitudes $F(\varphi(z))$ for an affine map $\varphi$ and $F(a,\nu)=\sum_{u\in\mathbb F_2^d}\omega^{|a+Eu|}i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$ on $\mathbb F_2^{k+d}$. A gadget used as a constraint costs, in the rank argument, its affine cost: the least codimension of an affine subspace through a support point inside the support. Restriction never raises it, so the worst case over all gadgets from $k$ $T$ states is a finite computation on $F$. Compute $c^*(k)$ for $k\le4$; extend the rank bound to circuits of gadget constraints, giving $\tau\ge\min_k(k/c^*(k))\cdot(1-\rho)-O(\varepsilon)$ for gadgets of at most $k_0$ $T$ states. A gadget with $k/c^*(k)<2$ would widen the window; none would extend the barrier.

Also in this pull request: [[S42091]] and [[S42090]] list the open questions [[S42086]] and [[S42262]] in `uses` although they only supply the circuit model, which makes the build call [[S42091]] conditional; move them to `related`.

## Log

- Claimed. Overlap check: open PRs 77 (S41673) and 78 (S42219), no overlap.
- Computed $c^*(k)=0,1,1,2,2$ for $k=1,\dots,5$ (`gadget_cost.py 4`, `gadget_cost5.py 5` through run_capped; exact zero tests in $\mathbb Q(\zeta_8)$). Card [[S42092]].
- Rank bound for gadget circuits, $2m+\sum c^*(k_i)\ge K-t-q_x$; with $k_i\le5$ the $T$-count is at least $2(K-t)-O(\varepsilon K)$, so $\tau\ge1.60528021-6.3056702\varepsilon$ and $\varepsilon<0.00055655$, the window of [[S42091]]. Card [[S42093]]. Proof: `README.md#01-gadget-cost`.
- Moved [[S42086]], [[S42262]] from `uses` to `related` in [[S42090]], [[S42091]].
- Not done: $k=6$ ($2^{21}$ functions at $d=6$); syntheses with interfering branches (only [[S42089]] applies).
- Novelty: the affine-cost of supports is the nondeterministic analogue of the multiplicative-complexity substitution (Boyar and Peralta); the computation of $c^*(k)$ is new to the ledger.

# 01-gadget-cost

## 01: affine cost of T gadgets and the rank bound for gadget circuits

Notation: $\omega=e^{i\pi/4}$, $|x|$ the Hamming weight read as an integer. A postselected-Clifford image of $|T\rangle^{\otimes k}$ is $\psi\propto(\langle\phi|\otimes I)C(|T\rangle^{\otimes k}\otimes|0\rangle^{\otimes a})$ as in [[S42260]]. For $G\subseteq\mathbb F_2^s$ and $g\in G$ let $c_g(G)$ be the least codimension (in $\mathbb F_2^s$) of an affine subspace $B$ with $g\in B\subseteq G$; the affine cost of $G$ within an affine $P\supseteq G$ is $c_P(G)=\max_{g\in G}(\dim P-\max\{\dim B:g\in B\subseteq G\})$.

### Lemma 1 (parametrisation)

Let $\psi$ be a postselected-Clifford image of $|T\rangle^{\otimes k}$ on $s$ qubits. There are an affine $P\subseteq\mathbb F_2^s$ (written $P'$ in the card [[S42092]], to distinguish it from the affine hull of $\mathrm{supp}\,\psi$, which it contains), $d\le k$, a $k\times d$ matrix $E$ of rank $d$, $l\in\{0,1\}^d$, a quadratic form $q$ on $\mathbb F_2^d$ without linear part, and an affine map $\varphi:P\to\mathbb F_2^{k+d}$ such that $\psi(z)=0$ off $P$ and, for $z\in P$, $\psi(z)=\kappa(z)\,F(\varphi(z))$ with $|\kappa(z)|$ constant and nonzero, where
$$F(a,\nu)=\sum_{u\in\mathbb F_2^d}\omega^{|a+Eu|}\,i^{\,l\cdot u}\,(-1)^{q(u)+\nu\cdot u},\qquad a\in\mathbb F_2^k,\ \nu\in\mathbb F_2^d .$$

Proof. As in `attacks/auto-S42086-and-count-ball/stab_contract.py`: $\psi(z)\propto\sum_{x\in\mathbb F_2^k}\omega^{|x|}S(x,z)$ for a stabilizer vector $S$ on $k+s$ qubits (postselecting ancillas contracts a stabilizer state with a stabilizer bra). Write $S$ on its affine support $A$ in standard form, $i^{\lambda}(-1)^{Q}$ with $\lambda$ a $\mathbb Z_4$-linear form and $Q$ quadratic in affine coordinates of $A$; this class is closed under affine changes of coordinates (Dehaene and De Moor). Let $P$ be the projection of $A$ to $z$. For $z\in P$ the fibre is $a(z)+D$ with $a$ affine and $D$ fixed; choose a basis $E$ of $D$ and coordinates $(u,z)\mapsto(a(z)+Eu,z)$ of $A$. In them $\lambda=\lambda_1(u)+\lambda_2(z)$ and $Q=Q_1(u)+u^{T}Mz+Q_2(z)+(\text{linear in }u)$. The $z$-only factors form $\kappa(z)$, a power of $i$ times $\pm1$. The even part of the $\mathbb Z_4$ coefficients of $\lambda_1$ (a sign $(-1)^{\text{linear}}$) and the linear part of $Q$ in $u$ are a constant shift of $\nu$, so $\nu(z)=Mz+m_0$; the odd part of $\lambda_1$ is $l$. Set $\varphi(z)=(a(z),\nu(z))$. $\square$

Conversely every such $F$ with $\varphi=\mathrm{id}$ is an image of $|T\rangle^{\otimes k}$ on $k+d$ qubits: $S(x,(a,\nu))=\sum_u[x=a+Eu]\,i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$ is a stabilizer vector.

### Lemma 2 (restriction does not raise cost)

If $G'=\varphi^{-1}(G)\cap P$ for an affine map $\varphi:P\to\mathbb F_2^n$, then $c_P(G')\le\max_{g\in G}c_g(G)$ (cost in $\mathbb F_2^n$).

Proof. For $g'\in G'$ let $B\ni\varphi(g')$ be affine of codimension $c_{\varphi(g')}(G)$ inside $G$. Then $\varphi^{-1}(B)$ is affine, contains $g'$, lies in $G'$, and has codimension at most $\mathrm{codim}\,B$ in $P$. $\square$

So the affine cost of every image of $|T\rangle^{\otimes k}$, within its affine hull of definition $P$, is at most $c^*(k):=\max$ over all $(E,l,q)$ of the cost of $\mathrm{supp}\,F$ in $\mathbb F_2^{k+d}$, a finite quantity.

### Lemma 3 (cost via zero sets)

Let $Z=\mathbb F_2^n\setminus G$ and $g\in G$. Then $c_g(G)\le c$ iff there are linear functionals $f_1,\dots,f_c$ such that every $w\in Z+g$ has $f_i(w)=1$ for some $i$ (the subspace $g+\bigcap\ker f_i$ avoids $Z$). For $c=1$: a nonempty set $R$ lies in some $\{f=1\}$ iff $0\notin\mathrm{aff}(R)$. Hence $\max_gc_g(G)\le1$ iff $Z$ is empty or an affine subspace: if $Z$ is affine, $g+Z$ is an affine subspace not through $0$; if $Z$ is not affine, some $g\in\mathrm{aff}(Z)\setminus Z$ exists and then $0\in\mathrm{aff}(Z+g)$.

### Computation

`gadget_cost.py` enumerates, for each $k$, one basis $E$ per subspace $D\subseteq\mathbb F_2^k$, all $l\in\{0,1\}^d$ and all quadratic $q$ (twice $l$ and the linear part of $q$ shift $\nu$, so they are covered), computes the zero set of $F$ exactly ($\sum_ec_e\omega^e=0$ iff $c_e=c_{e+4}$ for $e<4$, since $1,\omega,\omega^2,\omega^3$ are independent over $\mathbb Q$), tests affinity, and for non-affine zero sets decides $c_g\le2$ exactly by Lemma 3 (one functional removed, then the affine-hull test). `gadget_cost5.py` does the same with numpy zero sets; on $k=4$ it reproduces the counts below.

| $k$ | functions | distinct zero sets | non-affine | $c^*(k)$ |
|---|---|---|---|---|
| 1 | 3 | 2 | 0 | 0 |
| 2 | 15 | 5 | 0 | 1 |
| 3 | 135 | 16 | 0 | 1 |
| 4 | 2295 | 207 | 30 | 2 |
| 5 | 75735 | 2240 | 300 | 2 |

Runs through `scripts/run_capped.py --gib 2`: $k\le4$ with `gadget_cost.py 4` (seconds), $k=5$ with `uv run --with numpy python -u scripts/run_capped.py --gib 2 attacks/auto-S42084-gadget-cost/gadget_cost5.py 5` (minutes, peak 0.22 GiB). The function count is $\sum_d\binom kd_2\,2^d\,2^{\binom d2}$. A $k=5$ witness of cost 2 is printed by the script ($n=7$). The $k=2$ witness is the check of [[S42261]]; the $k=4$ value is attained by the $B(3,1)$-type supports of [[S42265]]. With three $T$ states every zero set is affine, so three $T$ buy no more than a check. Lower bounds with the hull definition: $c^*$ is nondecreasing in $k$ (tensor one more $|T\rangle$ and postselect it on $\langle0|$, a nonzero scalar), so the $k=2$ and $k=4$ witnesses give $c^*(3)\ge1$ and $c^*(5)\ge2$; the $k=4$ witness is the uniform ball state of [[S42260]], cost $2$ at $000$. For $k\le3$ the zero set of $F$ is empty or affine, its pullback under $\varphi$ is empty or affine in $P'$, and so is its intersection with the hull. In all cases $c^*(k)\le\lfloor k/2\rfloor$ for $k\le5$; $k=6$ ($2^{21}$ functions with $d=6$ alone) was not run.

### Gadget circuits

A gadget circuit is a nondeterministic XOR-AND circuit as in [[S42086]] (inputs $x\in\mathbb F_2^K$, guessed $y$, $m$ product gates, affine acceptance conditions) together with gadget constraints: constraint $i$ is an image $\psi_i$ of $|T\rangle^{\otimes k_i}$ on $s_i$ qubits and an affine map $L_i$ from the wires to $\mathbb F_2^{s_i}$, and acceptance also requires $L_i(\text{wires})\in\mathrm{supp}\,\psi_i$. Two-way checks of [[S42262]] are gadgets with $k_i=2$. Its $T$-count is $4m+\sum_ik_i$. When every $\psi_i$ has nonnegative amplitudes on its support (up to one phase), the simulation of [[S42263]] (copy $L_i(\text{wires})$ onto the gadget register by CNOTs and postselect it on $\langle0|$, which multiplies the branch amplitude by $\psi_i(L_i)$) makes the accepted set the support of an output of that many $T$ states; this note does not need it.

### Theorem (rank bound for gadget circuits)

If a gadget circuit accepts $S\subseteq B(K,t)$, $1\le t\le K/2$, then for every $0<\lambda\le\frac12$
$$2m+\sum_ic^*(k_i)\ \ge\ K-t-\frac{\log_2(1/\mu_\lambda(S))}{\log_2(1/(1-\lambda))}.$$
If every $k_i\le5$, its $T$-count is at least $2\big(K-t-\log_2(1/\mu_\lambda(S))/\log_2(1/(1-\lambda))\big)$.

Proof. Lemma B of [[S42091]] (`attacks/auto-S42262-rank-bound/README.md#01-rank-bound`) with one more step. Let $P_i$ be the affine hull of $\mathrm{supp}\,\psi_i$; it lies in the set $P$ of Lemma 1, so the cost of $\mathrm{supp}\,\psi_i$ within $P_i$ is at most its cost within $P$, hence at most the tabulated $c^*(k_i)$. Treat "$L_i(\text{wires})\in P_i$" as ordinary affine acceptance conditions; Steps 1 and 2 there give $\Pi'\ni(x_0,y_0)$ on which every wire is affine and every product, check and condition holds, with $\dim\mathrm{proj}_x\Pi'\ge K-2m-q_x$ when there are no checks (checks are gadgets here) and $S\subseteq V$ of codimension $q_x$. At the base point $w_i=L_i(\text{wires})\in\mathrm{supp}\,\psi_i$; so there is an affine $B_i$ with $w_i\in B_i\subseteq\mathrm{supp}\,\psi_i$ of codimension at most $c^*(k_i)$ in $P_i$. On $\Pi'$ the map $L_i$ is affine with values in $P_i$, so "$L_i\in B_i$" is at most $c^*(k_i)$ affine conditions; let $\Pi''$ be $\Pi'$ cut by all of them. Every point of $\Pi''$ is accepted, $\Pi''\subseteq W$, and the kernel count of Step 3 gives $\dim\mathrm{proj}_x\Pi''\ge K-2m-\sum_ic^*(k_i)-q_x$. This is at most $t$ ([[S42088]] (1)), and $q_x\le\log_2(1/\mu_\lambda(S))/\log_2(1/(1-\lambda))$ by Lemma A there. For $k_i\le5$, $c^*(k_i)\le k_i/2$ by the table, so $4m+\sum k_i\ge2(2m+\sum c^*(k_i))$. $\square$

### Corollary (positive gadget circuits for S42084)

With $\rho=\alpha\theta=0.197359895$ ([[S42163]]) and layer density $2^{-\varepsilon K}$ at the top layer ($\lambda=t_K/K$, as in [[S42091]]), a gadget circuit with all $k_i\le5$ that accepts a layer-dense subset of $B(K,t_K)$ uses at least $\tau K-o(K)$ $T$ states with
$$\tau\ \ge\ 2(1-\rho)-\frac{2\varepsilon}{\log_2(1/(1-\rho))}\ \ge\ 1.60528021-6.3056702\,\varepsilon .$$
[[S42084]] asks for $0.014\tau<0.02298134-\varepsilon$, i.e. $\tau<1.64152428\ldots-71.428571\ldots\varepsilon$; through such circuits both hold only if $\varepsilon<0.00055655$, the window of [[S42091]]. Cheaper small gadgets cannot widen it: a gadget of at most five $T$ states buys at most one dimension per two $T$, exactly the price of a check or of a product ($4$ $T$, two dimensions). Reaching below $\tau=1.6053$ in this model needs gadgets of six or more $T$ states with $c^*(k)>k/2$, or interference between branches (sums whose terms cancel, outside the positive model), which the stabilizer-nullity bound [[S42089]] ($\tau\ge0.8026$) still allows.
