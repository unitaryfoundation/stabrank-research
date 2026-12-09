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
  - Carded as S47500 (proved, proof `03-proof-independent-set.md`). It is LOWCAP for block-local lists with $\alpha(G)\ge cn$, for example few distinct partitions.
  - A fresh referee has been launched.
  - Open: lists that mix many partitions, where $G$ is dense.
- Run 140 (end): `02-split-recursion.md`.
  - Single-qubit splits keep the class and break pairs.
  - With the weights $\|P_\pm T\|^2$, a heavy split is free and an unproductive split costs $1/F$, so $c(L)\le(m+1)^{\ln k/\alpha}F^{m-D}$, where $D$ counts unproductive splits on a path.
  - Within a segment where $k$ does not shrink, $D\lesssim m/2$, which would suffice.
  - Obstacle: shrinking $k$ can reset the pair potential. Next run: find a potential that survives term removal.
- Run 140: claim opened. Read the dossier of [[S44260]] and the cards [[S43860]] and [[S43861]]. Next: the split recursion with the pair potential, and checking that no existing card covers varying partitions (only the subcube lists of S46380/S46381 come close, a different class).
