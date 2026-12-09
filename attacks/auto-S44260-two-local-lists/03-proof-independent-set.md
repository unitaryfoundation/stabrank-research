# Proof of S47500: capture by block-local lists with varying partitions (run 141)

**Setting.**
- Let $F=\cos^2(\pi/8)$ and $|T\rangle\propto|0\rangle+e^{i\pi/4}|1\rangle$, so that $|\langle x|T\rangle|^2=\frac12$ for $x\in\{0,1\}$.
- Each $\phi_l=\bigotimes_{B\in\mathfrak B_l}w^{(l)}_B$ is a product over its own partition $\mathfrak B_l$ of $[n]$ into blocks of at most $b$ qubits, with $w^{(l)}_B$ a stabilizer state on $B$.
- The block graph $G$ has an edge $\{i,j\}$ ($i\ne j$) whenever $i,j$ lie in a common block of some $\mathfrak B_l$.
- Fix $R\subseteq[n]$ such that every connected component of the induced graph $G[R]$ has at most $b'$ vertices, and put $J=[n]\setminus R$.
- Let $\mathfrak C$ be the partition of $R$ into the vertex sets of these components, and $V=\mathrm{span}\{\phi_1,\dots,\phi_k\}$.

**Step 1 (measuring $J$ loses nothing).** For $\sigma\in\{0,1\}^J$ put $P_\sigma=|\sigma\rangle\langle\sigma|_J\otimes I_R$.
- These are orthogonal projectors with $\sum_\sigma P_\sigma=I$, so every $v\in V$ equals $\sum_\sigma P_\sigma v$, and $V\subseteq\bigoplus_\sigma P_\sigma V$.
- The summands lie in the mutually orthogonal ranges of the $P_\sigma$. Hence, with $t=T^{\otimes n}$,
$$\|P_Vt\|^2\le\sum_\sigma\|P_{P_\sigma V}t\|^2=\sum_\sigma\|P_{P_\sigma V}P_\sigma t\|^2 .$$
- Now $P_\sigma V=|\sigma\rangle_J\otimes V_\sigma$, where $V_\sigma=\mathrm{span}\{\langle\sigma|_J\phi_l\}_l$ is a space on $R$, and $P_\sigma t=\langle\sigma|T^{\otimes J}\rangle\,|\sigma\rangle_J\otimes T^{\otimes R}$ with $|\langle\sigma|T^{\otimes J}\rangle|^2=2^{-|J|}$.
- Therefore
$$\|P_Vt\|^2\le\sum_\sigma2^{-|J|}\|P_{V_\sigma}T^{\otimes R}\|^2\le\max_\sigma\|P_{V_\sigma}T^{\otimes R}\|^2 .$$

**Step 2 (each $V_\sigma$ is spanned by block-product states for $\mathfrak C$).** Fix $\sigma$ and $l$. Then
$$\langle\sigma|_J\phi_l=\bigotimes_{B\in\mathfrak B_l}\langle\sigma_{B\cap J}|\,w^{(l)}_B ,$$
where the factor for $B$ is a vector on $B\cap R$ (a scalar if $B\cap R=\emptyset$).
- Projecting some qubits of a stabilizer state onto computational basis states leaves either the zero vector or a nonzero multiple of a stabilizer state on the remaining qubits. (Each projector $\frac12(I\pm Z_i)$ maps a stabilizer state to zero, to itself, or to $2^{-1/2}$ times a stabilizer state.)
- So each factor is zero or a multiple of a stabilizer state on $B\cap R$.
- $B$ is a clique of $G$, so $B\cap R$ is a clique of $G[R]$. It is therefore connected and lies inside a single component $C\in\mathfrak C$.
- Grouping the factors by component shows that $\langle\sigma|_J\phi_l$ is zero or a nonzero multiple of $\bigotimes_{C\in\mathfrak C}u_C$, with each $u_C$ a tensor product of stabilizer states, hence a stabilizer state on $C$.
- So $V_\sigma$ is spanned by at most $k$ block-product stabilizer states for $\mathfrak C$, whose blocks have at most $b'$ qubits.

**Step 3 (frame and fidelity).** If $V_\sigma=0$ there is nothing to prove. Otherwise apply [[S43860]] on the qubit set $R$, with the partition $\mathfrak C$ (blocks of at most $b'$ qubits) and $k'\le k$ nonzero spanning states.
- It gives an orthonormal family $U$ of block-product stabilizer states with $V_\sigma\subseteq\mathrm{span}\,U$ and $|U|\le\min\big(2^{|R|},(|R|+1)^{(2^{b'+1}+2)\ln k}\big)$, using $\ln k'\le\ln k$.
- It also gives $\|P_{V_\sigma}T^{\otimes R}\|^2\le\sum_{u\in U}|\langle u|T^{\otimes R}\rangle|^2$.
- Each $u$ is a stabilizer state on $|R|$ qubits, and the stabilizer fidelity of $T^{\otimes|R|}$ is $F^{|R|}$ ([[S4550]] at $\ell=|R|$). So the sum is at most $|U|F^{|R|}$.

With Step 1 this proves
$$\|P_VT^{\otimes n}\|^2\le\min\big(2^{|R|},(|R|+1)^{(2^{b'+1}+2)\ln k}\big)\,F^{|R|}.$$

**Special cases.**
- If $R$ is an independent set of $G$, then $b'=1$, the factor is $(|R|+1)^{6\ln k}$, and the best choice is $|R|=\alpha(G)$.
- In every partition $\mathfrak B_l$, a qubit shares a block with at most $b-1$ others. So if the list uses at most $r$ distinct partitions, then $\Delta(G)\le r(b-1)$, and $\alpha(G)\ge n/(r(b-1)+1)$ by the greedy bound.
- At $R=\emptyset$ the bound is $1$.

**LOWCAP consequence.** Let $\alpha(G)\ge cn$ and $k\le n^{A}$. The bound is at most $2^{6A\ln n\,\log_2(n+1)-cn\log_2(4-2\sqrt2)}$, using $1/F=4-2\sqrt2$. So for every $\eta<c\log_2(4-2\sqrt2)$ it is below $2^{-\eta n}$ once $n$ is large enough in terms of $A$, $c$ and $\eta$. NORM-BASED.

**Approximate rank.** Capture $1-\delta^2$ forces
$$6\ln k\,\log_2(\alpha(G)+1)\ \ge\ \alpha(G)\log_2(4-2\sqrt2)+\log_2(1-\delta^2),$$
so $\ln k=\Omega(n/\log n)$ when $\alpha(G)=\Omega(n)$.
