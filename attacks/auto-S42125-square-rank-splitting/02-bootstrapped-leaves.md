# 02: bootstrapped leaves, and why splitting stops at m = sqrt(t) (run 15)

## A better leaf

S2300(3) with $K=t$ and stop size $r$ leaves terminal clusters $I_1,\dots,I_h$ ($h\le t$, $|I_j|<r$) whose codes satisfy
$\|P_iP_j\|<\frac1{2t}$. Hence $\|v\|^2\ge\frac12\sum_j\|v_j\|^2$ for $v=\sum_jv_j$, $v_j\in\mathrm{span}\,I_j$ (the S2300 proof). Instead of
the code dimension, bound each piece by its rank: $\chi(v_j)<r$, so $\Lambda(v_j)^2\le\mathcal S_{\rm opt}(r)\|v_j\|^2$ (S2301(3)). By
Cauchy-Schwarz,
$$\xi(v)\le2h\,\mathcal S_{\rm opt}(r)\,\|v\|^2\le2t\cdot2^{12\sqrt{r\log_2(2r)}}\|v\|^2 .$$
(Claim; it uses only S2300's proof and S2301(3), and it is the bootstrapping form of S2300(3)). If the stop
fires, a cluster of $r$ to $2r-2$ states lies in a code of dimension at most $(2t)^{4r-6}$. When $(4r-6)\log_2(2t)<n'$ its
stabilizer group has an element $g\ne\pm I$, and $+g$ fixes the whole cluster.

## The recursion and where it ends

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

## What would be needed

The crossover $m_*$ comes from $r(m)\approx m/\log t$, which is the size of the guaranteed heavy cluster at $m$
qubits. If every ill-conditioned list on $m$ qubits had a Pauli fixing $m^{1+\delta}$ of its states, then
$j_m=t/m^{1+\delta}$ and $j_m\ge m$ only at $m_*=t^{1/(2+\delta)}$. That gives $\log_2S=O(t^{1/(2+\delta)}\log t)$ and hence EXT_gamma
with $\gamma=\frac1{2+\delta}$. This is the heavy-Pauli condition of the stalled S39565 attempt
(`attacks/auto-S39565-dual-witness`), and for T-capturing lists it is question S4581. S2300 clusters only
guarantee $m/\log t$, and a cluster code of more than $m/\log t$ states can be the whole space (chains;
the compressed chain S40641 has no Pauli fixing more than $4m+1$ states).

So single-Pauli splitting reaches MESO only through a superlinear heavy-Pauli statement at the
non-leaf nodes, and both the S2300 code bound and the compressed chain show that clusters do not give it.
