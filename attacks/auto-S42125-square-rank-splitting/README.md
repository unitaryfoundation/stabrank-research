# auto-S42125-square-rank-splitting

Agent C, run 14, 2026-12-02. Reserved card ids S42821 to S42859 (the rest of the block of PR 81).

## Card

S42125 (Conj MESO): there are $\epsilon\in(0,1)$ and $C>0$ such that every nonzero $n$-qubit $u$ with
$\chi(u)\le n^{2-\epsilon}$ has $\xi(u)\le2^{Cn^{1-\epsilon}}\|u\|^2$.

## Why this card

- Live, priority high, with refereed chains to the goal: S42125 -> S42126 (refereed) -> S39565 -> S41811 (refereed) -> S41800,
  and on through S42218 -> S42216 -> S42217.
- No attempt is recorded on it, and no open pull request claims it (PRs 86 to 93 checked).
- New owner rule: no refereeing this run; this is an attack on a live card. Branch cut from origin/main.

## Method

S2301 gives $\log_2\xi=O(n^{1-\epsilon/2}\sqrt{\log n})$ at rank $n^{2-\epsilon}$; MESO asks for $n^{1-\epsilon}$. Combine two tools:
- the single-Pauli split with a qubit count, from `attacks/auto-S42216-n-aware-conditioning` (Lemma 1 there);
- the S2300 clustering dichotomy, whose cluster codes give Paulis fixing whole clusters with one sign.

A root-to-leaf path with $j$ eliminating steps and $n$ levels gives the binomial count $\sum_{j\le t/r}\binom nj$. So
the exponent is about $(t/r)\log n$ plus the leaf cost. Questions:
1. What cluster size $r$, as a function of $n$, does an ill-conditioned list on $n$ qubits force?
2. Which leaves remain, and is their extent small?

S42820 (the compressed chain has linear span extent) is the test case for 2.

## Log

- 2026-12-02 run 14: claimed (draft PR 95). `README.md#01-cluster-splitting`: the single-Pauli split with S2300
  cluster codes and a qubit count gives $\log_2S\ge4\sqrt{t\log_2(2t)}$ at best, no gain over S2301. The binomial
  path count cancels the qubit halving, and the S2300 merging cost $(2t)^2$ per state is tight for chains.
  Next: a re-basis lemma for path clusters, then the question whether ill-conditioned lists on $n$ qubits have a
  Pauli fixing $\Omega(n)$ states.
- 2026-12-02 run 15: `README.md#02-bootstrapped-leaves`. Leaves bounded by $\mathcal S_{\rm opt}$ of the cluster rank cost only
  $2^{O(\sqrt n)}$, but the $+$ branches keep every state, and staged halving reaches the square-rank regime at
  $m_*\approx\sqrt{8t\log t}$ qubits. So the exponent stays $\Theta(\sqrt{t\log t}\log n)$. Splitting reaches MESO only if
  ill-conditioned lists on $m$ qubits have Paulis fixing $m^{1+\delta}$ states (S4581-type), which clusters do not supply.
  Run 2 of 6 with no card.
- 2026-12-02 run 16: `README.md#03-connected-chain-barrier`, card S42821 (proved, referee pending). The psi-chain
  $\Psi=(\psi_0,\dots,\psi_L)$ of S40641 spans the same space as $\Phi$, is a single close-graph cluster (consecutive
  overlaps $2^{-1/2}$), has no Pauli fixing more than $4n+1$ states, and has span extent $\le\frac43(L+1)$. So the
  heavy-Pauli step of note 02 is false for clusters, on a benign list: a barrier for heavy-Pauli splitting.
- 2026-12-02 run 16, later: the fresh referee (`referees.md#referee-s42821`) found S42821 Correct, with a required fix to
  its scope. $\Psi$ is well-conditioned ($\lambda_{\min}\ge\frac34(3-2\sqrt2)$, verified), so the barrier closes splitting
  whose leaves are certified by S2300 codes and Paulis only, not splitting with Gram-matrix leaves. Description and
  note 03 narrowed; S42821 refereed. Claim closed with a result: attempt lines in
  `ledger/attempts/S42125-2026-12-02-auto-s42125-square-rank-splitting.md`.

## Open for a later claim

- An ill-conditioned, linearly independent list that is a single close-graph cluster with no Pauli fixing
  $\omega(n)$ of its states (combine the properties of $\Phi$ and $\Psi$); or a proof that ill-conditioned single
  clusters have heavy Paulis, which would restart splitting with Gram leaves.

# 01-cluster-splitting

## 01: cluster splitting with a qubit count gives no gain over S2301 (run 14)

Setting: a list of $t\le n^{2-\epsilon}$ stabilizer states on $n$ qubits, and $S(t,n)$ the largest $\xi(v)/\|v\|^2$ over $v$ in
its span (notation of `attacks/auto-S42216-n-aware-conditioning/README.md#01-halving`). MESO asks for
$\log_2S\le Cn^{1-\epsilon}$; S2301 gives $O(\sqrt{t\log t})=O(n^{1-\epsilon/2}\sqrt{\log n})$.

### The recursion

At a node with $t'\le t$ states on $n'$ qubits, apply the S2300(3) dichotomy with $K=t$ and threshold $r$:
- (a) some code $\mathcal C$ of dimension $D\le(2t)^{4r}$ contains $r$ of the states. If $n'>\log_2D$, its stabilizer group has
  a nontrivial element $g$, and $+g$ fixes all $r$ states. Lemma 1 with $G=\langle g\rangle$ gives
  $S(t',n')\le S(t',n'-1)+S(t'-r,n'-1)$;
- (b) otherwise every $v$ in the span has $\xi(v)\le D\|v\|^2$, which is a leaf of cost $D$;
- (c) leaf $n'\le\log_2D$: cost $2^{n'}\le D$.

Every path has at most $n$ levels and at most $t/r$ eliminating ($-$) steps. Lemma 1 adds over leaves, so
$$\log_2S\ \le\ \log_2\sum_{j\le t/r}\binom nj+\log_2D\ \approx\ \frac tr\log_2\frac{enr}t+4r\log_2(2t).$$

### Optimising

Both terms are needed. The first is below $n$ only if $t/r\ll n$, and the second only if $r\ll n/\log t$, so
$t\ll n^2/\log t$ is required at all. The first term is at least $t/r$ and the second is $4r\log_2(2t)$, so the
sum is at least $4\sqrt{t\log_2(2t)}$, attained at $r\approx\sqrt{t/(4\log_2 2t)}$, where it equals S2301 up to the factor
$\log(enr/t)$. **So the qubit count buys nothing here.** The halving of the code on the $+$ side is cancelled by
the binomial number of paths, just as the Jensen factor cancels it in S2301 (`.../README.md#04-rebasis` §3).

### Where the loss is

The term $4r\log_2(2t)$ is the S2300 merging cost, $(2t)^2$ per state added to a cluster. It is tight for
codes. A chain whose consecutive states are at distance $2\log_2(2t)$ needs a code of dimension $(2t)^{2(q-1)}$
to hold $q$ of its states, while its span has an orthonormal stabilizer basis (family A) and extent $O(t)$.
MESO through any cluster method therefore needs one of:
1. clusters of $r$ states inside codes of dimension $2^{o(r\log t)}$, which fails for chains;
2. leaves certified by a re-basis of the span rather than by a code, as in S42820 (compressed chain) and
   S40640 (bent chain).

Option 2 is the third case left open in `attacks/auto-S42216-n-aware-conditioning` (note 03).

### Next

Look for a re-basis lemma: given a cluster that is a path in the close graph, with consecutive states in a common
small code, produce an orthonormal-up-to-$\frac12$ stabilizer basis of its span of size $O(\text{path length})$. Test it
on family A, on the compressed chain and on the bent chain. With leaves of cost $\mathrm{poly}(t)$, the
recursion above costs about $(t/r)\log n$, which is at most $Cn^{1-\epsilon}$ once $r\ge n/C'$. The question then
becomes whether an ill-conditioned list on $n$ qubits has a Pauli fixing $\Omega(n)$ of its states.

# 02-bootstrapped-leaves

## 02: bootstrapped leaves, and why splitting stops at m = sqrt(t) (run 15)

### A better leaf

S2300(3) with $K=t$ and stop size $r$ leaves terminal clusters $I_1,\dots,I_h$ ($h\le t$, $|I_j|<r$) whose codes satisfy
$\|P_iP_j\|<\frac1{2t}$. Hence $\|v\|^2\ge\frac12\sum_j\|v_j\|^2$ for $v=\sum_jv_j$, $v_j\in\mathrm{span}\,I_j$ (the S2300 proof). Instead of
the code dimension, bound each piece by its rank: $\chi(v_j)<r$, so $\Lambda(v_j)^2\le\mathcal S_{\rm opt}(r)\|v_j\|^2$ (S2301(3)). By
Cauchy-Schwarz,
$$\xi(v)\le2h\,\mathcal S_{\rm opt}(r)\,\|v\|^2\le2t\cdot2^{12\sqrt{r\log_2(2r)}}\|v\|^2 .$$
(Claim; it uses only S2300's proof and S2301(3), and it is the bootstrapping form of S2300(3)). If the stop
fires, a cluster of $r$ to $2r-2$ states lies in a code of dimension at most $(2t)^{4r-6}$. When $(4r-6)\log_2(2t)<n'$ its
stabilizer group has an element $g\ne\pm I$, and $+g$ fixes the whole cluster.

### The recursion and where it ends

With $r(n')=\lfloor n'/(4\log_2 2t)\rfloor$, at $n'$ qubits either the leaf costs $2t\,2^{O(\sqrt{n'})}$, or Lemma 1 splits
along $g$: $S(t',n')\le S(t',n'-1)+S(t'-r(n'),n'-1)$. The leaf is now cheap. The cost is in the paths: the $+$
branch keeps every state and loses one qubit. Halve the qubits in stages $n\to n/2\to n/4\to\cdots$. Between
$m$ and $m/2$ qubits a path has at most $j_m=t/r(m/2)\approx8t\log_2(2t)/m$ eliminating steps, so the stage multiplies
by about $\binom m{j_m}\approx2^{j_m\log m}$. These factors grow as $m$ shrinks, and the count is trivial ($2^m$) once
$j_m\ge m$, that is at
$$m_*\approx\sqrt{8t\log_2(2t)} .$$
Summing the geometric series, $\log_2S=\Theta(m_*\log n)=\Theta(\sqrt{t\log t}\,\log n)$, the S2301 scale again. At rank
$t=n^{2-\epsilon}$ the recursion runs into the square-rank regime $t\approx m^2$ at $m_*\approx n^{1-\epsilon/2}$ qubits, whatever
the leaf.

### What would be needed

The crossover $m_*$ comes from $r(m)\approx m/\log t$, which is the size of the guaranteed heavy cluster at $m$
qubits. If every ill-conditioned list on $m$ qubits had a Pauli fixing $m^{1+\delta}$ of its states, then
$j_m=t/m^{1+\delta}$ and $j_m\ge m$ only at $m_*=t^{1/(2+\delta)}$. That gives $\log_2S=O(t^{1/(2+\delta)}\log t)$ and hence EXT_gamma
with $\gamma=\frac1{2+\delta}$. This is the heavy-Pauli condition of the stalled S39565 attempt
(`attacks/auto-S39565-dual-witness`), and for T-capturing lists it is question S4581. S2300 clusters only
guarantee $m/\log t$, and a cluster code of more than $m/\log t$ states can be the whole space (chains;
the compressed chain S40641 has no Pauli fixing more than $4m+1$ states).

So single-Pauli splitting reaches MESO only through a superlinear heavy-Pauli statement at the
non-leaf nodes, and both the S2300 code bound and the compressed chain show that clusters do not give it.

# 03-connected-chain-barrier

## 03: the psi-chain - a connected list with no heavy Pauli and linear span extent (run 16)

Notes 01 and 02 reduce single-Pauli splitting to a heavy-Pauli statement at the non-leaf nodes: a cluster of
the close graph that is too large to be a leaf must have a Pauli fixing many of its states. Note 02 cites the
compressed chain $\Phi$ of [[S40641]] against it, but $\Phi$ is not a cluster: for independent $\ell$'s, $B_{k-1}\perp B_k$
for $k\ge2$. Here is a list that is one cluster at every threshold below $2^{-1/2}$.

### Setting

Notation of [[S40641]]: $\psi_0=1$, $\psi_k(x)=\prod_{j\le k}i^{\ell_j(x)}$, $B_k=\psi_{k-1}(-i)^{\ell_k}$, $\Phi=(1,B_1,\dots,B_L)$,
with $\ell_j(x)\in\{0,1\}$ read as integers. Fix $L\ge2$, $n\ge9\log_2(2L)+14$ and $\ell_1,\dots,\ell_L$ as given by [[S42820]]:
$\Phi$ has properties (1)-(3) of [[S40641]] and $\xi(v)\le\frac43(L+1)\|v\|^2$ on $\mathrm{span}\,\Phi$. Put $\Psi=(\psi_0,\dots,\psi_L)$.
Each $\psi_k$ is a full-support $\mathbb Z_4$-quadratic phase, i.e. a stabilizer state (same reason as for $B_k$).

### Theorem (S42821)

(1) $\mathrm{span}\,\Psi=\mathrm{span}\,\Phi$ and $\Psi$ is linearly independent.
(2) $|\langle\psi_{k-1},\psi_k\rangle|=2^{-1/2}\|\psi_{k-1}\|\|\psi_k\|$ for $1\le k\le L$.
(3) Every non-identity Hermitian signed Pauli $g$ satisfies $g\psi=\pm\psi$ for at most $4n+1$ of the $\psi_k$.
(4) $\xi(v)\le\frac43(L+1)\|v\|^2$ for every $v\in\mathrm{span}\,\Psi$.

### Proof

Write $[\ell]$ for the indicator of $\ell(x)=1$. Then $i^{\ell}=1+(i-1)[\ell]$ and $(-i)^\ell=1+(-i-1)[\ell]$, so
$i^\ell=(1+i)-i(-i)^\ell$ (check at $\ell=0$: $1+i-i=1$; at $\ell=1$: $1+i-1=i$). Multiplying by $\psi_{k-1}$,
$$\psi_k=(1+i)\,\psi_{k-1}-i\,B_k\qquad(1\le k\le L).\tag{*}$$

(1) By induction on $k$, (*) gives $\psi_k\in\mathrm{span}(1,B_1,\dots,B_k)$, and conversely $B_k=-i\big((1+i)\psi_{k-1}-\psi_k\big)$
lies in $\mathrm{span}(\psi_0,\dots,\psi_k)$. So the two spans agree, and they have dimension $L+1$ by (1) of [[S40641]];
hence the $L+1$ vectors of $\Psi$ are independent.

(2) First, $\ell_k\ne0$: if $\ell_k=0$ then $B_k=\psi_{k-1}\in\mathrm{span}(1,B_1,\dots,B_{k-1})$ by (1), contradicting
independence of $\Phi$. All phases have modulus one, so $\|\psi\|^2=2^n$ and
$\langle\psi_{k-1},\psi_k\rangle/2^n=\mathbb E_x\,i^{\ell_k(x)}=\frac{1+i}2$, of modulus $2^{-1/2}$.

(3) For a full-support phase $\phi$ and $g=\theta X^aZ^b$, $g\phi=\pm\phi$ holds iff $\phi(x+a)\overline{\phi(x)}=c(-1)^{b\cdot x}$
for a constant $c$; this is the eigen-condition used for $\Phi$ in [[S40641]]. If $\ell\cdot a=0$ then $\ell(x+a)=\ell(x)$;
if $\ell\cdot a=1$ then $\ell(x+a)=1-\ell(x)$, so $i^{\ell(x+a)-\ell(x)}=i\,(-1)^{\ell(x)}$ and $(-i)^{\ell(x+a)-\ell(x)}=-i\,(-1)^{\ell(x)}$.
Hence, with $v_k(a)=\sum_{j\le k}(\ell_j\cdot a)\,\ell_j\in\mathbb F_2^n$ and constants $c,c'$,
$$\psi_k(x+a)\overline{\psi_k(x)}=c\,(-1)^{v_k(a)\cdot x},\qquad B_k(x+a)\overline{B_k(x)}=c'\,(-1)^{v_k(a)\cdot x}.$$
So for $k\ge1$, $\psi_k$ is a $\pm$-eigenvector of $g$ iff $v_k(a)=b$ iff $B_k$ is; and $\psi_0=1$ is the first entry of
$\Phi$ as well. The bijection $\psi_k\leftrightarrow k$-th entry of $\Phi$ preserves the set of states fixed by $g$, so
(3) of [[S40641]] gives the bound $4n+1$.

(4) is the extent bound of [[S42820]] on $\mathrm{span}\,\Phi=\mathrm{span}\,\Psi$. $\square$

### Consequence for splitting

Let $\epsilon\in(0,1)$ and $s=L+1=\lfloor n^{2-\epsilon}\rfloor$; for large $n$, $n\ge9\log_2(2L)+14$ holds. Then $\Psi$ is a list of
$s$ stabilizer states on $n$ qubits in the MESO rank regime such that:
- its close graph at any threshold $\eta<2^{-1/2}$ (in particular $\frac1{2t}$ of [[S2300]]) contains the path
  $\psi_0-\psi_1-\dots-\psi_L$ as a spanning path, and so does that of every consecutive sublist; it is one cluster;
- no Pauli fixes more than $4n+1=O(s^{1/(2-\epsilon)})$ of its states. This is $o(s^{1-\gamma})$ for every
  $\gamma<\frac{1-\epsilon}{2-\epsilon}$, and below $n^{1+\delta}$ for every $\delta>0$ once $n$ is large, so the condition of
  note 02 (a Pauli fixing $m^{1+\delta}$ states at $m$ qubits) fails at the root;
- and still every $v$ in its span has $\xi(v)\le\frac43s\|v\|^2$.

So the unconditional step "a close-graph cluster of $r$ states on $m$ qubits has a Pauli fixing $\omega(m)$ of
them" is false, on a list that MESO itself does not care about (extent linear in $s$). By (3) any stabilizer code
containing more than $4n+1$ of the $\psi_k$ is the whole space, so a splitting scheme whose leaf test uses only
[[S2300]] codes and Paulis (notes 01 and 02) cannot terminate on $\Psi$ below the trivial bound.

### Conditioning (referee remark, verified)

$\Psi$ is well-conditioned. With $\alpha=\frac{1-i}2$, $\beta=\frac{1+i}2$, $i^\ell=\beta+\alpha(-1)^\ell$, so $\psi_k=\beta\psi_{k-1}+\alpha u_k$ with
the $u_k$ of [[S42820]], and $u_k=\alpha^{-1}(\psi_k-\beta\psi_{k-1})$. The matrix taking $\Psi$ to $(u_k)$ is bidiagonal with
operator norm at most $(1+|\beta|)/|\alpha|=\sqrt2+1$, so $\lambda_{\min}(G(\Psi))\ge(\sqrt2-1)^2\cdot\frac34=\frac34(3-2\sqrt2)$ (normalized
states). For independent windows the Gram is the Toeplitz matrix $\beta^{k-j}$, whose symbol is $\frac{1/2}{|1-\beta e^{i\theta}|^2}\ge3-2\sqrt2$.
So a Gram-matrix leaf test certifies $\Psi$ at once, and $\Psi$ does **not** refute the condition of note 02, which
is stated for ill-conditioned lists; $\Phi$ already refutes that condition in list form ([[S40641]]), but $\Phi$
is not a cluster. Open: a list that is ill-conditioned, linearly independent and a single cluster, with no heavy
Pauli. (The union $\Phi\cup\Psi$ is a single cluster with no Pauli fixing more than $8n+2$ states, but it is
linearly dependent, so it cannot come from a minimal decomposition.)

The barrier therefore closes code-certified splitting (notes 01 and 02 as written), not splitting with Gram leaves.
