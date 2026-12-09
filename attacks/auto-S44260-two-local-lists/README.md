# S44260 (LOWCAP) on two-local lists with arbitrary pairings

Agent E, claim opened 2026-12-09 (run 140). Reserved ids S47500-S47539.

## 01 Claim

**Card.** [[S44260]] LOWCAP: lists of $n^{2+\epsilon}$ stabilizer states capture less than $2^{-\eta n}$ of $T^{\otimes n}$. It reaches the goal [[S41800]] through [[S44262]] and [[S43380]].

**Class.** Call a stabilizer state *two-local* if it is $\bigotimes_{B}w_B$ over a partition of $[n]$ into blocks of one or two qubits, each $w_B$ a stabilizer state on $B$. The partition may differ from term to term.
- [[S43860]] and [[S43861]] settle the case where every term uses *one shared* partition, up to one global Clifford: orthonormal block-product frames of size $(n+1)^{(2^{b+1}+2)\ln k}$, hence capture at most that size times $F^n$.
- The limits of [[S43861]] name the open case: "a union of two block-local lists with different partitions has no common block".
- Target: the same kind of bound, $\mathrm{cap}_V(T^{\otimes n})\le(n+1)^{O(\ln k)}F^{cn}$ for some $c>0$, for spans $V$ of $k$ two-local terms with arbitrary pairings. This is LOWCAP for this class at every polynomial length.

**Method (plan).** Qubit-counting Pauli splits as in [[S43860]], restricted to single-qubit Paulis so that the class is preserved:
- Let $g=\pm P_j$. Then $P_\pm s$ is again two-local on the other $n-1$ qubits, up to a factor $1/\sqrt2$.
- A pair $\{j,k\}$ through $j$ becomes a singleton at $k$, so splits *break pairs*.
- A heavy single-qubit Pauli exists only at qubits that are singletons in many terms.
- When most incidences are paired, a split costs one qubit, a factor $1/F$, and gains nothing in $k$. It does remove $p_j$ pair incidences.
- The plan is to bound these unproductive splits along every path by $(1-c)n$, using the pair count as a potential, and to weight the branches by $\|P_\pm T\|^2$ (which is $\frac12$ for $Z$, and $F$ or $1-F$ for $X$ and $Y$).

A second lever is the target itself. An entangled two-qubit stabilizer state has fidelity at most $\frac12$ with $T^{\otimes2}$, against $F^2\approx0.729$ for products. So terms with many pairs overlap $T^{\otimes n}$ by at most $F^n(2F^2)^{-p}$, where $p$ is the number of pairs.

## Log

- Run 141: the reset obstacle of section 02 is avoided by measuring *all* the qubits outside a set $R$ at once.
  - If every connected component of the block graph $G$ restricted to $R$ has at most $b'$ qubits, every term becomes block-product on $R$ for one common partition.
  - [[S43860]] and [[S4550]] then give capture at most $(|R|+1)^{(2^{b'+1}+2)\ln k}F^{|R|}$, and $(\alpha(G)+1)^{6\ln k}F^{\alpha(G)}$ with an independent set.
  - Carded as S47500 (proved, proof `README.md#03-proof-independent-set`). It is LOWCAP for block-local lists with $\alpha(G)\ge cn$, for example few distinct partitions.
  - A fresh referee found it Correct (`referees.md#04-referee-s47500`). Its two optional remarks were applied to the proof, and S47500 is now refereed.
  - The round was folded and the attempts file written. Marked ready as a `[result]`.
  - Open: lists that mix many partitions, where $G$ is dense.
- Run 140 (end): `README.md#02-split-recursion`.
  - Single-qubit splits keep the class and break pairs.
  - With the weights $\|P_\pm T\|^2$, a heavy split is free and an unproductive split costs $1/F$, so $c(L)\le(m+1)^{\ln k/\alpha}F^{m-D}$, where $D$ counts unproductive splits on a path.
  - Within a segment where $k$ does not shrink, $D\lesssim m/2$, which would suffice.
  - Obstacle: shrinking $k$ can reset the pair potential. Next run: find a potential that survives term removal.
- Run 140: claim opened. Read the dossier of [[S44260]] and the cards [[S43860]] and [[S43861]]. Next: the split recursion with the pair potential, and checking that no existing card covers varying partitions (only the subcube lists of S46380/S46381 come close, a different class).

# 02-split-recursion

## Single-qubit split recursion for two-local lists (run 140; notes)

**Notation.** $|T\rangle\propto|0\rangle+e^{i\pi/4}|1\rangle$ and $F=\cos^2(\pi/8)$. Then $\langle T|X|T\rangle=\langle T|Y|T\rangle=1/\sqrt2$ and $\langle T|Z|T\rangle=0$. For a list $L$ on a qubit set $Q$ with $|Q|=m$, put $c(L)=\|P_{\mathrm{span}L}T^{\otimes Q}\|^2$.

**Split.** Let $g=\pm P_j$ be a single-qubit Pauli with eigenvectors $e_\pm$, and put $w_\pm=|\langle e_\pm|T\rangle|^2$. Then
$$c(L)\le w_+\,c(L'_+)+w_-\,c(L'_-),\qquad L'_\pm=\{\langle e_\pm|_js\ne0:s\in L\}\ \text{on }Q\setminus j .$$
The proof is the syndrome split of [[S44061]] for one Pauli, followed by factoring out qubit $j$.
- The weights are $(w_+,w_-)=(\frac12,\frac12)$ for $Z$, and $(F,1-F)$ for $X$ and $Y$.
- Each vector $\langle e_\pm|_js$ is again two-local. A pair $\{j,k\}$ of $s$ becomes a singleton at $k$, so the class is closed under splits and splits only break pairs.

**Accounting.** Unfold the recursion down to leaves holding one term, or no qubits.
- A leaf with one term on $m'$ qubits contributes at most $F^{m'}$, by multiplicativity of the stabilizer fidelity of $T$ powers.
- Relative to $F^m$, a split whose two branches keep all $k$ terms costs a factor $(w_++w_-)/F=1/F$.
- A *heavy* split, with $g$ fixing $\alpha k$ terms, costs nothing: the larger branch has weight at most $F$, and the smaller branch has at most $(1-\alpha)k$ terms. This gives the frame recursion $N(k,m)\le N(k,m-1)+N((1-\alpha)k,m-1)$ of [[S43860]], hence $N\le(m+1)^{\ln k/\alpha}$.
- Most heavy splits even gain: when the fixed terms sit in $|{-}\rangle$, the large branch has weight $1-F$, and in the $Z$ basis it has weight $\frac12<F$.

So $c(L)\le(m+1)^{\ln k/\alpha}F^{m-D}$, where $D$ is the largest number of *unproductive* splits on a root-to-leaf path. LOWCAP follows if $D\le(1-c)m$.

**When a heavy Pauli exists.** Let $s_j$ be the number of terms in which $j$ is a singleton. Some signed Pauli at $j$ fixes at least $s_j/6$ terms. So if $\max_js_j\ge\beta k$, there is a heavy split with $\alpha=\beta/6$. Otherwise (case B) every qubit is paired in more than $(1-\beta)k$ terms, so the average pair count per term is $\rho>(1-\beta)m/2$.

**Within one segment (no shrink of $k$).** Put $\Delta=m/2-\rho\ge0$. Case B needs $\Delta<\beta m/2$.
- A case-B split on $Z_j$ breaks at least $(1-\beta)k$ pairs, so it raises $\Delta$ by at least $\frac12-\beta$.
- A heavy split that keeps all terms lowers $\Delta$ by at most $\frac12$.
- So in a segment with $H$ heavy splits, $D\le(\beta m+H)/(1-2\beta)+1$. With $D+H\le m$ this gives $D\le\frac{(1+\beta)m}{2-2\beta}+O(1)$, about $m/2$.
- That is enough: $F^{m/2}$ is exponentially small.

**Obstacle: resets at shrinks.** In the branch where $k$ drops to $(1-\alpha)k$, the terms removed may be the singleton-rich ones, so $\rho$ can jump back to $m/2$ and $\Delta$ to $0$. A path has up to $S=\ln k/\alpha$ segments, and the bound becomes $D\lesssim(S\beta m+H)/(1-2\beta)$. Since $S\beta=6\ln k$, this is useless.

Next run:
- a potential that survives term removal (per-term pair counts never increase; an average over the *final* list of a path);
- or a choice of heavy Pauli that removes pair-rich terms preferentially;
- check the fidelity facts: entangled two-qubit stabilizer states have fidelity at most $\frac12$ with $T^{\otimes2}$, so each pair also costs the term a factor $(2F^2)^{-1}\approx0.686$.

# 03-proof-independent-set

## Proof of S47500: capture by block-local lists with varying partitions (run 141)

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
- Projecting some qubits of a stabilizer state onto computational basis states leaves either the zero vector or a nonzero multiple of a stabilizer state on the remaining qubits. (Each projector $\frac12(I\pm Z_i)$ maps a stabilizer state to zero, to itself, or to $2^{-1/2}$ times a stabilizer state. The nonzero result is $|\sigma\rangle_S\otimes u$ on the measured set $S$, and $u$ is a stabilizer state on the remaining qubits: after the projections, the stabilizer group contains $\pm Z_i$ for $i\in S$, so it has generators acting on $S$ by $I$ or $Z$ only, and their restrictions to the other qubits stabilize $u$.)
- So each factor is zero or a multiple of a stabilizer state on $B\cap R$.
- $B$ is a clique of $G$, so $B\cap R$ is a clique of $G[R]$. It is therefore connected and lies inside a single component $C\in\mathfrak C$.
- Grouping the factors by component shows that $\langle\sigma|_J\phi_l$ is zero or a nonzero multiple of $\bigotimes_{C\in\mathfrak C}u_C$, with each $u_C$ a tensor product of stabilizer states, hence a stabilizer state on $C$.
- So $V_\sigma$ is spanned by at most $k$ block-product stabilizer states for $\mathfrak C$, whose blocks have at most $b'$ qubits.

**Step 3 (frame and fidelity).** If $V_\sigma=0$ there is nothing to prove. Otherwise apply [[S43860]] on the qubit set $R$, with the partition $\mathfrak C$ (blocks of at most $b'$ qubits) and $k'\le k$ nonzero spanning states. These are normalised first, which does not change $V_\sigma$.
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
