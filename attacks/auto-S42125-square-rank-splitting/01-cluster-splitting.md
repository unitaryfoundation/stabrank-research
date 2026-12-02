# 01: cluster splitting with a qubit count gives no gain over S2301 (run 14)

Setting: a list of $t\le n^{2-\epsilon}$ stabilizer states on $n$ qubits, and $S(t,n)$ the largest $\xi(v)/\|v\|^2$ over $v$ in
its span (notation of `attacks/auto-S42216-n-aware-conditioning/README.md#01-halving`). MESO asks for
$\log_2S\le Cn^{1-\epsilon}$; S2301 gives $O(\sqrt{t\log t})=O(n^{1-\epsilon/2}\sqrt{\log n})$.

## The recursion

At a node with $t'\le t$ states on $n'$ qubits, apply the S2300(3) dichotomy with $K=t$ and threshold $r$:
- (a) some code $\mathcal C$ of dimension $D\le(2t)^{4r}$ contains $r$ of the states. If $n'>\log_2D$, its stabilizer group has
  a nontrivial element $g$, and $+g$ fixes all $r$ states. Lemma 1 with $G=\langle g\rangle$ gives
  $S(t',n')\le S(t',n'-1)+S(t'-r,n'-1)$;
- (b) otherwise every $v$ in the span has $\xi(v)\le D\|v\|^2$, which is a leaf of cost $D$;
- (c) leaf $n'\le\log_2D$: cost $2^{n'}\le D$.

Every path has at most $n$ levels and at most $t/r$ eliminating ($-$) steps. Lemma 1 adds over leaves, so
$$\log_2S\ \le\ \log_2\sum_{j\le t/r}\binom nj+\log_2D\ \approx\ \frac tr\log_2\frac{enr}t+4r\log_2(2t).$$

## Optimising

Both terms are needed. The first is below $n$ only if $t/r\ll n$, and the second only if $r\ll n/\log t$, so
$t\ll n^2/\log t$ is required at all. The first term is at least $t/r$ and the second is $4r\log_2(2t)$, so the
sum is at least $4\sqrt{t\log_2(2t)}$, attained at $r\approx\sqrt{t/(4\log_2 2t)}$, where it equals S2301 up to the factor
$\log(enr/t)$. **So the qubit count buys nothing here.** The halving of the code on the $+$ side is cancelled by
the binomial number of paths, just as the Jensen factor cancels it in S2301 (`.../README.md#04-rebasis` §3).

## Where the loss is

The term $4r\log_2(2t)$ is the S2300 merging cost, $(2t)^2$ per state added to a cluster. It is tight for
codes. A chain whose consecutive states are at distance $2\log_2(2t)$ needs a code of dimension $(2t)^{2(q-1)}$
to hold $q$ of its states, while its span has an orthonormal stabilizer basis (family A) and extent $O(t)$.
MESO through any cluster method therefore needs one of:
1. clusters of $r$ states inside codes of dimension $2^{o(r\log t)}$, which fails for chains;
2. leaves certified by a re-basis of the span rather than by a code, as in S42820 (compressed chain) and
   S40640 (bent chain).

Option 2 is the third case left open in `attacks/auto-S42216-n-aware-conditioning` (note 03).

## Next

Look for a re-basis lemma: given a cluster that is a path in the close graph, with consecutive states in a common
small code, produce an orthonormal-up-to-$\frac12$ stabilizer basis of its span of size $O(\text{path length})$. Test it
on family A, on the compressed chain and on the bent chain. With leaves of cost $\mathrm{poly}(t)$, the
recursion above costs about $(t/r)\log n$, which is at most $Cn^{1-\epsilon}$ once $r\ge n/C'$. The question then
becomes whether an ill-conditioned list on $n$ qubits has a Pauli fixing $\Omega(n)$ of its states.
