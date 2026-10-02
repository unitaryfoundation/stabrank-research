# Route 28 (round 21): normal forms and exchange lemmas

Pure reasoning, no computation. Labels: **Proved / Sketch / Conjecture / False**. Notation as in `27-rigidity.md`: for a term with support $A$, the *vertex span* is $d(A)=\#\{v:A\not\subseteq\{x_v=0\}\}$, and the *active span* $a(A)$ is the number of coordinates not constant on $A$. For $d\ge5$ let $\chi_d(D^n_2)$ be the least number of terms in a decomposition all of whose terms have vertex span $\le d$.

## Plan

1. Show that a locality normal form is *equivalent* to the quadratic lower bound, so it cannot be cheaper than the main problem.
2. Cost of each proposed move.
3. What an obstruction (a decomposition with essential big terms) must look like, tested against $\chi(W_m)=\lceil m/2\rceil$ and $f(3)=16$.
4. Test cases, and where it breaks.

## 1. Equivalence (Proved)

**Proposition 1.1.** For fixed $d\ge5$, $\ n(n-1)/d(d-1)\le\chi_d(D^n_2)\le\tfrac{3}{32}n^2+o(n^2)$.
- Lower: a term of vertex span $\le d$ contains at most $\binom d2$ edges, and every edge must be covered.
- Upper: the tile16 tiling uses terms of vertex span $7$ (use the $K_5$ tiling, $n^2/10$, for $d=5,6$).

**Corollary 1.2.** The following are equivalent:
- (a) $\chi(D^n_2)=\Omega(n^2)$;
- (b) there are $d$ and $C$ such that every decomposition of $D^n_2$ with $r$ terms can be replaced by one with at most $Cr$ terms of vertex span $\le d$;
- (c) the same with loss $r+o(n^2)$ replaced by $O(r)$, or any loss that is $O(r)$ whenever $r=\Theta(n^2)$.

*Proof.* (a)$\Rightarrow$(b): take the tiling, with $\chi_d=O(n^2)=O(r)$ terms. (b)$\Rightarrow$(a): $Cr\ge\chi_d\ge n(n-1)/d(d-1)$. $\square$

So a normal-form theorem **is** the quadratic lower bound, not a route around it. Any potential that decreases under exchange moves at constant-factor cost is itself a quadratic lower-bound certificate. It cannot come from arguments already known to be capped at linear (`27` §4, route 2's one-term-per-step cap).

## 2. Cost of the proposed moves (Proved)

**Z-splitting.** $s=\Pi_{+Z_v}s+\Pi_{-Z_v}s$ adds at most one term and makes $x_v$ constant on both pieces. The active span drops by one, but the vertex span of the $x_v\equiv1$ piece does not drop. Reducing the active span of a term of active span $a$ to $a_0$ this way costs up to $2^{a-a_0}$ pieces. For the sieve term $\tfrac12\mathbf 1_{V_{\rm even}(n)}$ ($a=n$) that is exponential. Splitting along a larger subflat partition is the same count.

**Exchange by restriction to a partition into subflats.** This is the same as iterated Z/Pauli splitting: a partition of a $k$-flat into $m$ subflats of dimension $k'$ has $m=2^{k-k'}$. The pieces of a big term are *not* individually cheap either: e.g. $\tfrac12\mathbf 1_{V_{\rm even}(S)}$ restricted to any subflat is again a flat indicator carrying junk.

**Local re-tiling.** Let $F$ be the net contribution of a group $G$ of terms. On a region where only the terms of $G$ are nonzero, $F=D$ there. Replace $G$ by a bounded-span tiling of the edges of that region. The cost is about $e(\text{region})/\mathrm{eff}$, with $\mathrm{eff}\le$ the best tile efficiency ($\le6$ known). The move is profitable only if $\lvert G\rvert\gtrsim e(\text{region})/6$, i.e. if the group was already *inefficient*. For an efficient group (efficiency $\ge6$ per term) re-tiling costs a constant factor and nothing is gained. For a hypothetically super-efficient group ($e/\lvert G\rvert\to\infty$), re-tiling costs $e/6\gg\lvert G\rvert$.

**Conclusion (Proved).** Each move costs either exponentially in the active span (splitting) or proportionally to the number of edges handled (re-tiling). A term can be localised at constant cost only if it is already part of a group whose efficiency is $O(1)$, which is again (a).

## 3. What an obstruction must look like (Proved necessary conditions)

An obstruction is a family of decompositions with $r=o(n^2)$. For such a family:
- **(O1) Big terms are unavoidable.** Every star $\{x_v=1\}$ is met by $\ge\lceil\frac{n-1}2\rceil$ terms ($\chi(W_{n-1})$). So $\sum_jd_j\ge n\lceil\frac{n-1}2\rceil$, and the average vertex span is $\ge n^2/2r\to\infty$.
- **(O2) Big terms carry exponential junk.** A $k$-flat of $V_n$ contains at most $\max\big(\binom{k+1}2,\lfloor(k+2)^2/4\rfloor\big)$ edges (round 4-D F1). So a term with $m$ edges has support $\ge2^{\sqrt{2m}-1}$ points, almost all of them zeros of $D$. Every such zero must be covered by $\ge2$ terms, with exact cancellation.
- **(O3) Big terms interact in groups larger than three.** Consider any region on which only three terms are nonzero, i.e. a region of the form $A_1\cup A_2\cup A_3$ minus the other supports. There $D$ is a rank-3 function, so the region contains at most $16$ edges (route 5: $f(3)=16$, applied to the flat pieces). Average edge count per term is $\binom n2/r\to\infty$. So all but $O(\#\{\text{triples with a private region}\})$ edges lie in regions covered by $\ge4$ terms. In particular the cancellations in (O2) must involve many terms simultaneously.
- **(O4) The pattern is the sieve pair, iterated.** The only known mechanism by which two big terms cancel exactly on a large set is a common-support pair $c\,i^{\varphi}(1+\kappa i^{\psi})$, vanishing on a level set of $\psi$, i.e. on a quadric. Route 24's common-subspace configurations are of this type. An obstruction would be a *hierarchy* of such pairs whose junk sets (quadric complements) are themselves cancelled by further pairs, at geometrically shrinking cost. This is exactly an $o(n^2)$-term "sieve of sieves".

**Consistency with the known constraints (Sketch).** Neither $\chi(W_m)=\lceil m/2\rceil$ nor $f(3)=16$ excludes (O1)–(O4). The first is a star count that (O1) already satisfies, and the second is local while (O3) says the obstruction lives in $\ge4$-fold overlaps. So the obstruction family is not ruled out by current tools. Its non-existence is again (a).

## 4. Tests

- **$K_5$ and $K_6$ tilings:** already local (span $5$ or $6$), $\Theta(n^2)$ terms. Consistent.
- **Global sieve on $V_{\rm even}(n)$:** two span-$n$ terms plus junk $=\sum_{k\ge1}D^n_{4k+2}$. The junk is expensive: its rank is at least that of $D^n_6$ restricted suitably. So this decomposition is not an obstruction, and localising it (replace everything by a tiling) is cheap relative to its true size. This is the phenomenon the route hoped to generalise. It generalises only when the junk is provably expensive, which is the lower-bound question for $D^n_{4k+2}$.
- **$n\le6$:** the unique optimal decompositions ($D^5_2$, $D^6_2$, `01` Theorem 7) have span-$n$ terms. So localisation costs a constant factor there. By Theorem 7, $\chi_5(D^6_2)\ge4>3=\chi(D^6_2)$: any decomposition of $D^6_2$ into span-$\le5$ terms has $\ge4$ terms (Proved, since the unique rank-3 decomposition has span-6 terms). Constant-factor losses are unavoidable but harmless.

## Summary

**Proved.**
1. **Equivalence.** A locality normal form (every $r$-term decomposition becomes one with $O(r)$ terms of bounded vertex span) holds **iff** $\chi(D^n_2)=\Omega(n^2)$, since $n^2/d^2\lesssim\chi_d(D^n_2)=O(n^2)$. So the normal-form route is the main problem restated. Any decreasing potential would be a quadratic lower-bound certificate.
2. **Move costs.** Z-splitting and partition exchanges cost $2^{\Delta(\text{active span})}$; local re-tiling costs about edges$/6$. So no move localises an efficient big term at constant cost unless efficiency is already bounded.
3. **Obstruction profile.** An $o(n^2)$ decomposition must have:
   - average vertex span $\to\infty$ (star count);
   - exponential junk per big term, cancelled exactly;
   - almost all edges in regions covered by $\ge4$ terms (from $f(3)=16$).
   
   The only known exact-cancellation mechanism is iterated common-support (sieve) pairs, route 24's family. Current constraints ($\chi(W_m)$, $f(3)$) do not exclude it.
4. **Small $n$:** $\chi_5(D^6_2)\ge4$ by Theorem 7 (localisation loses a constant factor at $n=6$, as expected).

**Where it breaks.** At the first step: the normal form is equivalent to the conjecture. The three suggested moves are either exponentially expensive (splitting) or only break even when efficiency is already bounded (re-tiling). A proof must bound the cost of a *hierarchy of exactly cancelling quadric pairs*, i.e. show that cancelling the junk of a sieve on a $k$-flat costs $\Omega$(edges gained). For one level this is the statement that $D^n_{4k+2}$-type junk sets are expensive. **Most promising next step:** prove a junk-cost lemma. If a common-support pair on a flat $A$ covers $m$ edges, then any decomposition of its junk (the level-set points off $\Lambda_2$) needs $\Omega(m)$ terms. By (O4) this is exactly the one-level version of the obstruction.
