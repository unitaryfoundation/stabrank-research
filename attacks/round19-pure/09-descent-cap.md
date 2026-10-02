# Route 09 (round 19): how far descent goes toward a cap

Pure math, no computation (brief `00-brief.md`). Conventions: `attacks/round18-pure/README.md`. A *pattern* is the multiset of savings $d_j=n-m_j\ge1$ of an identity $T^{\otimes n}=\sum_{j=1}^kF_j(T^{\otimes m_j})$ with stabilizer maps $F_j$. It is *realized* if such an identity exists at some $n$. Weight: $W=\sum_j3^{-d_j/4}$. A pattern *wins* (beats QPG) iff $W<1$. Rate: $\alpha=\log_2\lambda$ with $\sum_j\lambda^{-d_j}=1$.

**Plan.**
1. Make descent uniform, so that every term can be deleted, $d=1$ terms included.
2. Get the sharp combinatorial criterion, and from it caps for restricted classes: few terms, bounded savings.
3. Find out exactly where descent runs out, and which finite statements would close the next class.

## Entry 1 (2026-09-19): uniform descent and the sharp criterion

**Two structural facts (Proved, trivial).**
- (M) *Monotonicity.* If a pattern is realized at $n$, then so is every pattern with pointwise smaller savings (still $\ge1$), at the same $n$. A stabilizer map may discard input qubits with $\bra0$, and $\langle0\vert T\rangle=1$. It is also realized at every $n'\ge n$ (tensor with $T^{\otimes(n'-n)}$).
- (S) *Splitting.* If $P$ is realized, so is $P\cup\{d_j\}$ for any $d_j\in P$: write $F_j=\tfrac12F_j+\tfrac12F_j$.

So the realized set is down-closed in the savings and the dead set is up-closed.

**Lemma 1.1 (uniform descent, Proved).** Suppose $P=\{d_1,\dots,d_k\}$ is realized at $n$ and $j$ is any index. Then some sub-multiset of $\{d_i-2\}_{i\ne j}$ is realized at $n-2$ or at $n-1$. This includes the case $d_j=1$.

*Proof.* The term $A_j=F_j(T^{\otimes m_j})$ has at least $d_j\ge1$ ancilla checks, so it is fixed by some signed $\sigma Q\ne\pm I$. There are two cases.
- **$Q\ne Z^{\otimes n}$.** Route 05's Theorem 2.4 gives a stabilizer map $\Gamma_Q$ (singlet or $\bra{00}$ gadget, then a Clifford) with $\Gamma_Q\Pi_{-\sigma Q}T^{\otimes n}=T^{\otimes(n-2)}$. Apply $\Gamma_Q\Pi_{-\sigma Q}$ to the identity. Term $j$ dies, and each other term becomes a stabilizer map of $T^{\otimes m_i}$ at size $n-2$ (or $0$), with saving $d_i-2$.
- **$Q=Z^{\otimes n}$.** The rest realizes $\Pi_{-\sigma Z^{\otimes n}}T^{\otimes n}\in\{\mathrm{cat}_n,\omega D_n\}$. Glue with $\langle\mathrm{cat}_2\rvert(T\otimes\cdot)$, which sends both to multiples of $T^{\otimes(n-1)}$ (round 18 route 03, entry 3, checked there on both parities). Each remaining term becomes a stabilizer map of $T^{\otimes(m_i+1)}$ at size $n-1$, with saving $d_i-2$.

Vanishing terms are dropped. $\square$

Route 05's Theorem 3.3 needed $d_j\ge2$, and route 03 treated $d=1$ separately with a single-$X$ exception. Route 05's Theorem 2.4 removes that exception, and the $Z^{\otimes n}$ case costs the same 2, so every term is deletable.

**Base (Proved; route 05, Lemma 3.2).** $T^{\otimes n}$ is not fixed by any signed Pauli $\ne I$. So $\{d\}$ with $d\ge1$ is dead, and so is $\emptyset$.

**Theorem 1.2 (sharp descent criterion, Proved).** Sort $d_{(1)}\le\dots\le d_{(k)}$. If
$$d_{(t)}\ \ge\ 2t-1\qquad\text{for all }1\le t\le k,$$
then the pattern is realized at no $n$.

*Proof.* Induction on $k$. For $k=1$ this is the base. For $k\ge2$, delete the term with saving $d_{(1)}\ge1$ (Lemma 1.1). The survivors form a sub-multiset of $\{d_{(t+1)}-2\}_{t=1}^{k-1}$, and $d_{(t+1)}-2\ge2t-1$. So they satisfy the criterion with $k-1$, and sub-multisets inherit it, since order statistics only go up. $\square$

This improves route 05's criterion ($d_{(t)}\ge2t$ for $t<k$) by 1 in every slot except the last. Examples:
- $\{1,d\}$ is dead for $d\ge3$, and $\{3,3\}$ is dead. These are route 11's Cor 3.5, re-derived.
- $\{3,3,5\}$, $\{1,3,5\}$ and $\{1,3,5,7\}$ are dead.

**Optimality within descent (Proved).** Deleting in increasing order of savings is optimal. The term deleted at step $t$ must still have saving $\ge1$, i.e. original $d\ge2t-1$, and an exchange argument shows sorted order is best. So Theorem 1.2 is exactly the set of patterns that iterated descent plus the base can kill.

**All-rays sanity check.** $k$ stabilizer rays at size $n$ is the pattern $\{n^k\}$. It is dead iff $n\ge2k-1$, i.e. $\chi(n)\ge\lfloor n/2\rfloor+1$. **The descent criterion is precisely the heterogeneous form of the linear lower bound $\chi(n)\ge\chi(n-2)+1$.** This already tells us its reach (Entry 3).

## Entry 2 (2026-09-19): caps for restricted classes

A pattern that survives Theorem 1.2 has some $t\ge2$ with $d_{(t)}\le2t-2$. (The case $t=1$ would need $d\le0$.) So at least $t$ terms have saving $\le2t-2$. Then $1=\sum_j\lambda^{-d_j}\ge t\lambda^{-(2t-2)}$, which gives $\log_2\lambda\ge\log_2t/(2t-2)$.

**Theorem 2.1 ($k$-term cap, Proved).** Every heterogeneous identity with at most $k$ terms has rate
$$\alpha\ \ge\ \frac{\log_2k}{2k-2}.$$
*Proof.* Combine the display above with $t\le k$. The map $t\mapsto\ln t/(t-1)$ is decreasing for $t\ge2$, because the sign of its derivative is that of $1-1/t-\ln t<0$. $\square$

The values are $\tfrac12$ for $k=2$, $\log_23/4$ for $k=3$, $\tfrac13$ for $k=4$, $\log_25/8\approx0.290$ for $k=5$, and $\log_26/10\approx0.258$ for $k=6$.

**Corollary 2.2 (QPG is optimal among identities with at most 3 terms, Proved).** Every identity with at most 3 terms has
$$\sum_j3^{-d_j/4}\ \ge\ 1,$$
with equality iff the pattern is exactly $\{4,4,4\}$.

*Proof.* The witness $t$ is 2 or 3. If $t=2$, then $W\ge2\cdot3^{-1/2}>1$. If $t=3$, then $W\ge3\cdot3^{-1}=1$, with equality iff all three savings are 4 and there are no other terms. $\square$

This is **unconditional**. Round 18 route 11 had it only conditionally, via Prop 4.1 assuming $D_2\le4$. The gain comes from using the gadget contraction, i.e. a genuine identity at $n-2$, instead of stabilizer dimension alone. It is also sharper than route 03's Theorem 1, which only said an irreducible winner has at least 3 terms.

**Theorem 2.3 (bounded savings, Proved).** If every saving is at most $D$, then
$$\alpha\ \ge\ \min_{t\ge2}\frac{\log_2t}{\min(2t-2,D)}.$$
The minimum is attained at $t=\lfloor D/2\rfloor+1$ or $\lfloor D/2\rfloor+2$. This gives:

| $D$ | $\le5$ | $6$ | $7$ | $8$ |
|---|---|---|---|---|
| bound | $\log_23/4$ (QPG) | $1/3$ | $\log_25/7\approx0.332$ | $\log_25/8\approx0.290$ |

In particular, **if all savings are $\le5$, then $W\ge1$, with equality iff the pattern is $\{4,4,4\}$** (Proved). With at least 4 terms, $W\ge4\cdot3^{-5/4}>1$ (since $3^{5/4}<4$); with at most 3 terms, use Cor 2.2.

These classes are **not universal**, so there is no clash with round 16's Theorem U. The all-rays patterns have unbounded $k$ and unbounded $d$, and they are excluded from each class. The caps are shadows of the linear lower bound, not exponential lower bounds. That is exactly why they can be proved.

**Proposition 2.4 (no shared signed checks in a 4-term winner, Proved).** In a winning identity with 4 terms, no two terms are fixed by the same signed Pauli.

*Proof.* A 4-term winner has all savings $\ge4$ and $d_{(2)}\ge5$ (see the list in Entry 3). Suppose terms $i$ and $j$ share $\sigma Q$. Then $\Pi_{-\sigma Q}$ kills both. If $Q=Z^{\otimes n}$, the gluing variant does the same. The descendant is a 2-term pattern with both savings $\ge2$, and one of them is $\ge3$ in every case of the list, so Theorem 1.2 kills it. $\square$

This is the heterogeneous analogue of route 06's Lemma 1.1 and route 07's Thm S.

## Entry 3 (2026-09-19): where descent runs out (Proved), and the exact finite frontier

**Theorem 3.1 (complete classification of 2- and 3-term patterns with $d_{(2)}\ge3$, Proved).**
- *Two terms.* $\{d_1\le d_2\}$ is realized iff $d_2\le2$. The pattern $\{2,2\}$ is realized at $n=2$ by $T^{\otimes2}=\mathrm{cat}_2+\omega\Psi^+$. Use (M) for the smaller patterns and Theorem 1.2 for the rest.
- *Three terms with $d_{(2)}\ge3$.* The pattern is realized iff $d_{(3)}\le4$.
  - If $d_{(3)}\le4$, it lies below $\{4,4,4\}$, which QPG realizes at $n=5$ (3 units). Apply (M).
  - If $d_{(3)}\ge5$, Theorem 1.2 kills it.

**Theorem 3.2 (descent is exhausted at 4 terms, Proved).** Let $P$ be a 4-term pattern that survives Theorem 1.2, with $d_{(2)}\ge3$ and $d_{(3)}\ge5$ (so $d_{(4)}\le6$). Then **every** descendant of $P$ is realized. Deleting any one term leaves savings $\le4$, which lie below $\{4,4,4\}$. So no argument of the form "realized $\Rightarrow$ descendants realized", with any choice of deleted term, any check and any depth, plus any base facts about realized patterns, can kill $P$.

Combined with the optimality remark in Entry 1, this shows that **Theorem 2.1 is the exact limit of descent**. For $k=4$ the method cannot go below $\alpha=1/3$ without new input.

**The 4-term winners (Proved by listing).** A 4-term survivor with $W<1$ has $d_{(1)}\ge4$ and all $d\le6$. It is one of:

| pattern | $W$ | round-18 name |
|---|---|---|
| $\{4,5,6,6\}$ | $0.971$ | $n=6$ survivor Q1; A2 at $n=7$ |
| $\{5,5,5,6\}$ | $0.952$ | B6 at $n=7$ |
| $\{4,6,6,6\}$ | $0.909$ | A1 |
| $\{5,5,6,6\}$ | $0.890$ | B3 |
| $\{5,6,6,6\}$ | $0.829$ | B1 |
| $\{6,6,6,6\}$ | $0.770$ | rate $1/3$ |

Every other 4-term survivor has $W>1$: $\{4,5,5,6\}$ has $1.032$, $\{4,4,6,6\}$ has $1.052$, $\{5,5,5,5\}$ has $1.013$, $\{3,6,6,6\}$ has $1.016$, and patterns with $d_{(1)}\le2$ are larger.

Because the dead set is up-closed under (M), the **minimal** winners decide everything. Every row of the table dominates $\{4,5,6,6\}$ or $\{5,5,5,6\}$. So:

**Corollary 3.3 (Proved).** "No identity with at most 4 terms beats QPG" is **equivalent** to: $\{4,5,6,6\}$ and $\{5,5,5,6\}$ are realized at no $n$.

Likewise, "no identity with all savings $\le6$ beats QPG" is equivalent to killing $\{4,5,6,6\}$, $\{5,5,5,6\}$ and $\{6,6,6,6,6\}$ ($W=0.962$). These are the only minimal winners with savings $\le6$; every 5-term pattern with a saving $\le5$ has $W\ge1.02$.

Neither minimal winner can fall to descent (Theorem 3.2), because their descendants $\{3,4,4\}$, $\{2,4,4\}$, $\{2,3,4\}$, $\{3,3,4\}$ and $\{3,3,3\}$ all lie below $\{4,4,4\}$. At a fixed $n$ they can be attacked by counting. At $n=7$ this is route 02's question (A2) and $\chi(T^{\otimes7})\le8$ (B6). Killing them at all $n$ needs a new invariant. Structural constraints that any such identity must satisfy (Proved):
1. No two terms share a signed check (Prop 2.4).
2. For every check $Q$ of the $d=4$ term of $\{4,5,6,6\}$, the three projected-and-contracted terms form a $\{3,4,4\}$ identity at $n-2$ in which **no term vanishes**, since all its sub-patterns are dead.
3. Every descendant of $\{4,6,6,6\}$, $\{5,6,6,6\}$ and $\{6,6,6,6\}$ is an identity with pattern exactly $\{4,4,4\}$ and $W=1$. By Cor 2.2 it is extremal. So a proof that **every $\{4,4,4\}$ identity is rigid (QPG-like)** would be the natural new input for those three rows.

**Why a full cap is out of reach (Heuristic, sharp for the method).** The frontier family of Theorem 1.2 is $\{(2t-2)^t\}$. For $t=2,3$ these are $\{2,2\}$ and QPG's $\{4,4,4\}$, both realized. If they were realized for every $t$, the rate would tend to $0$. Excluding them for large $t$ is an exponential lower bound. That is Theorem U's obstruction, now located precisely: it begins at $t=4$, i.e. at $\{6,6,6,6\}$.

## Verdict

- **Proved (about 90%; relies on route 05 Thm 2.4 and on cat gluing, which I re-checked by hand):**
  - Uniform descent (every term deletable, $d=1$ included).
  - Sharp criterion $d_{(t)}\ge2t-1$, which improves route 05.
  - **$k$-term cap $\alpha\ge\log_2k/(2k-2)$.** In particular **QPG is optimal among all identities with at most 3 terms**: $\sum3^{-d_j/4}\ge1$, with equality only at $\{4,4,4\}$. This is unconditional and supersedes route 11's conditional Prop 4.1.
  - **Bounded savings:** all $d_j\le5$ implies $W\ge1$. For $d\le6,7,8$ the bounds are $1/3$, $0.332$, $0.290$.
  - Complete classification of 2-term patterns, and of 3-term patterns with $d_{(2)}\ge3$.
- **Proved limit.** Descent is exhausted at 4 terms. The 4-term cap is equivalent to killing exactly $\{4,5,6,6\}$ and $\{5,5,5,6\}$. The savings-$\le6$ cap adds $\{6^5\}$.
- **Next input needed:** rigidity of $\{4,4,4\}$ identities, or a non-descent invariant for the two minimal 4-term winners.
- Confidence that a 4-term winner exists: under 5%.
