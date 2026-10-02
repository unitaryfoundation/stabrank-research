# Round 20, angle 06: minimal counterexample and size reduction

2026-09-19. Pure math, no computation.

## Plan

1. Recall the framework (round 18 README, round 19 09-descent-cap, 02-n7-A1).
2. (a) Catalogue size-reducing operations on a heterogeneous identity $T^{\otimes n}=\sum_j F_j(T^{\otimes m_j})$: contraction of one output qubit with a stabilizer bra; pair contractions with gadgets; input-side operations. Compute how each changes $n$ and the savings $d_j$.
3. Determine the "pattern dynamics" and whether wall patterns can be driven to small size or into dead patterns.
4. (b) Kill the wall patterns at their smallest admissible sizes by hand.
5. Verdict.

## Entry 1 (2026-09-19): reducers and the loss/absorption lemma

Setting: $T^{\otimes n}=\sum_{j}A_j$, $A_j=F_j(T^{\otimes m_j})$, savings $d_j=n-m_j$. Call a stabilizer map $\Gamma:(\mathbb C^2)^{\otimes n}\to(\mathbb C^2)^{\otimes n'}$ with $n'<n$ a **reducer of size $s=n-n'$** if $\Gamma T^{\otimes n}=c\,T^{\otimes n'}$ with $c\ne0$. Examples:
- one-site bras $\langle p\rvert_i$, $p$ any of the six stabilizer states ($\langle p\vert T\rangle\ne0$), $s=1$;
- two-site bras $\langle\beta\rvert_{ik}$ with $\langle\beta\vert T^{\otimes2}\rangle\ne0$ (all stabilizer $\beta$ except $\Psi^-$ and $\ket{00}-i\ket{11}$ up to scalars; round 19 route 02), $s=2$;
- descent gadgets $\Gamma_Q\Pi_{-\sigma Q}$, $s=2$, and the $Z^{\otimes n}$-glue $\langle\mathrm{cat}_2\rvert(T\otimes\Pi_{-\sigma Z^{\otimes n}}\,\cdot)$, $s=1$ (with loss 2, see below);
- compositions.

**Lemma 1.1 (loss/absorption, Proved).** Applying a reducer of size $s$ gives $T^{\otimes n'}=\sum_jc^{-1}\Gamma A_j$. Each surviving term is $(\Gamma F_j)(T^{\otimes m_j})$, a stabilizer map image with $n'$ outputs, so its new saving is $d_j'=d_j-s+a_j$, where the **absorption** $a_j\ge0$ is the number of input $T$'s that $\Gamma F_j$ discards up to a nonzero scalar. By (M) we may always take $a_j=0$; any $a_j>0$ is a property of the specific identity, not of the pattern.

*Proof.* Composition of stabilizer maps is a stabilizer map; a map that factors as $G\circ(\langle q\rvert_l\otimes I)$ on an input $l$ sends $T^{\otimes m}$ to $\langle q\vert T\rangle G(T^{\otimes(m-1)})$. $\square$

**When is a one-site bra absorbing? (Proved).** $\langle p\rvert_iF_j$ factors through a one-input bra $\langle q\rvert_l$ iff the Choi state of $F_j$ has a signed check $P_i\otimes Q_l$ (output site $i$, input site $l$) with $p$ an eigenstate of $P_i$. Indeed $\langle p\rvert_i(P_i\otimes Q_l)=\varepsilon\langle p\rvert_iQ_l$, so $\langle p\rvert_i\mathrm{Choi}$ acquires the single-site check $\pm Q_l$, i.e. a product factor on input $l$. Conversely a product factor on input $l$ after contracting $i$ lifts to such a weight-2 Choi check. A literal $T$-wire (output $i$ = input $l$ up to a local Clifford) is absorbing for all six $p$.

**When does a one-site bra kill a term? (Proved).** $\langle p\rvert_iA_j=0$ iff $A_j=\ket{p^\perp}_i\otimes A_j'$, i.e. iff $A_j$ has a weight-1 check at $i$. More generally, $\langle p\rvert_i\Pi_{-\sigma Q}T^{\otimes n}\propto T^{\otimes(n-1)}$ forces $Q$ to have weight 1: otherwise the result is $\tfrac12\big(\langle p\vert T\rangle-\sigma\langle p\vert Q_i\vert T\rangle Q_r\big)T^{\otimes(n-1)}$ with $Q_r\ne I$, which is not a multiple of $T^{\otimes(n-1)}$ since no Pauli $\ne I$ fixes $T^{\otimes(n-1)}$.

(Caveat to the converse: the lifted check is $P_i^e\otimes Q_l$ with $e\in\{0,1\}$; $e=0$ means $F_j$ already discards input $l$, i.e. $m_j$ was not minimal. So with $m_j$ minimal, absorption at $i$ is exactly a weight-2 output–input Choi check through $i$.)

The $Z^{\otimes n}$-glue consumes one extra $T$, so it is a size-1 step with loss 2 on every other term.

## Entry 2 (2026-09-19): pattern dynamics of the wall under reducers

**Cheap descent (Proved).** If a term $A_j$ has a weight-1 check at site $i$, then $\langle p^\perp\rvert_i$ with $A_j=\ket p_i\otimes A'_j$ kills $A_j$ at size cost $s=1$. The result is an identity at $n-1$ whose pattern is a sub-multiset of $\{d_i-1\}_{i\ne j}$ (terms may also vanish). By the last paragraph of Entry 1, weight-1 checks are the **only** way to delete a term at cost 1 by a one-site bra after a Pauli projection. Every other deletion costs 2 (descent).

**Theorem 2.1 (no weight-1 checks, Proved).** Apply cheap descent to each wall pattern and use Theorem 1.2 of round 19 route 09 (criterion $d_{(t)}\ge2t-1$) on the result:

| pattern | delete | result at $n-1$ | status |
|---|---|---|---|
| $\{4,5,6,6\}$ | $4$ | $\{4,5,5\}$ | dead |
| | $5$ | $\{3,5,5\}$ | dead |
| | $6$ | $\{3,4,5\}$ | dead |
| $\{5,5,5,6\}$ | $5$ | $\{4,4,5\}$ | dead |
| | $6$ | $\{4,4,4\}$ | **realized** |
| $\{6,6,6,6\}$ | $6$ | $\{5,5,5\}$ | dead |
| $\{6^5\}$ | $6$ | $\{5,5,5,5\}$ | $W>1$, not known dead |

Sub-multisets of dead patterns are dead (fewer terms, same order statistics shift up), so vanishing terms do not help. Hence:
- no term of a $\{4,5,6,6\}$ or $\{6,6,6,6\}$ identity has a weight-1 check, at any $n$;
- in $\{5,5,5,6\}$ only the $d=6$ term may have one, and then $\langle p^\perp\rvert_i$ produces a $\{4,4,4\}$ identity at $n-1$ in which **no term vanishes** (a vanishing term leaves $\{4,4\}$, dead). By round 19 route 09 Cor 2.2 this is a $W=1$ extremal (QPG-type) identity.

Round 18 entry 4 had "no weight-1 stabilizer" only at $n=6$ via cheap sets. This is the all-$n$ version, by hand.

**Multi-kill reducers (Proved, as consistency constraints).** A reducer of size $s$ that kills a set $K$ of terms leaves a pattern $\le\{d_i-s\}_{i\notin K}$ at $n-s$. For the wall this must not be dead. For $\{4,5,6,6\}$:
- $s=1$: only weight-1 kills, excluded above.
- $s=2$, $\lvert K\rvert\ge2$: two survivors with savings $\ge\{2,3\}$, dead (2-term patterns need $d_{(2)}\le2$). So **no size-2 reducer kills two terms**; this contains Prop 2.4 of route 09 and also covers two-site bras $\langle\beta\rvert_{ik}$ that annihilate two terms.
- $s=3$, $\lvert K\rvert=2$: survivors $\{d-3\}$ are $\{3,3\}$, $\{2,3\}$, $\{1,3\}$ (all dead) unless $K$ is the two $6$'s, leaving $\{1,2\}$ (realized).
- $s\le d_{\rm rem}-1$, $\lvert K\rvert=3$: one survivor, dead by the base.

Same computation for $\{5,5,5,6\}$: size-2 double kills are excluded; size-3 double kills are allowed only for $K\ni6$ (leaving $\{2,2\}$). For $\{6,6,6,6\}$: size-2 double kills leave $\{4,4\}$, dead; size-3 double kills leave $\{3,3\}$, dead; size-4 leave $\{2,2\}$, allowed.

## Entry 3 (2026-09-19): input-side operations, and why the dynamics cannot make the wall finite

**Input-side operations (Proved, all useless for winners).**
- *Input expansion.* Write one input $T=\ket0+\omega\ket1$ of $F_j$: the term splits into two terms of saving $d_j+1$. Weight change $+(2\cdot3^{-1/4}-1)3^{-d_j/4}>0$.
- *Contract-and-expand.* A one-site bra at output $i$ followed by expanding one input of every non-absorbing term gives an identity at $n-1$ with the **same** savings, but each non-absorbing term doubled. For $\{4,5,6,6\}$ even one doubled $6$ gives $W=0.971+0.192>1$; for $\{5,5,5,6\}$, $0.952+0.192>1$. So it preserves a winner only when every term is absorbing at $i$, i.e. when the identity is already padded at $i$ (up to Choi structure).
- *Feeding an extra $T$ into an input.* This is the upward direction (tensoring, or the $Z^{\otimes n}$-glue of descent), not a reduction.

**Pattern dynamics, summary (Proved).** On pairs $(n,P)$ the available moves are:
- (U) $(n,P)\to(n+1,P)$;
- (M), (S);
- descent $(n,P)\to(n-2,\le P\setminus\{d_j\}-2)$ or the glue version at $n-1$;
- cheap descent $(n,P)\to(n-1,\le P\setminus\{d_j\}-1)$, only for a term with a weight-1 check;
- reducers $(n,P)\to(n-s,P-s+a)$ with absorption $a$.

Only full absorption ($a_j=s$ for every surviving term) moves a winner to a winner at smaller $n$. Every other move lands on non-winners or deletes a term.

**Theorem 3.1 (pattern-level barrier, Proved).** Let $P\in\{\{4,5,6,6\},\{5,5,5,6\}\}$ and $N\ge8$. Consider the hypothetical world where $P$ (and its splits and everything below them) is realized exactly at the sizes $n\ge N$, and otherwise the true realized set holds. It is closed under every pattern-level move above: (U), (M), (S), descent, glue, and reducers with $a=0$. So no argument that uses only these moves, plus the base facts and the dead criterion, can bound the minimal size $n_0(P)$. In particular the wall cannot be made finite by pattern dynamics alone.

*Proof.* Moves out of the new pairs $(n\ge N,Q)$ with $Q\le\mathrm{split}(P)$ land in three places.
1. **Descent/glue.** A deleted term leaves a sub-multiset of $Q\setminus\{d\}-2$ at $n-2\ge6$ or $n-1$. For a 4-term $Q$ this lies below $\{4,4,4\}$ (Theorem 3.2 of route 09), which is truly realized at every size $\ge5$ (QPG plus U). For split $Q$ with more terms, the same holds with $\{4,4,4\}$ replaced by a split of it.
2. **Reducers with $a=0$.** They give $Q-s$ at $n-s$. The key inequalities are $P-1\le\{4,4,5,5\}$ pointwise after sorting: $\{3,4,5,5\}\le\{4,4,5,5\}$ and $\{4,4,4,5\}\le\{4,4,5,5\}$. The pattern $\{4,4,5,5\}$ is truly realized at $n=5$: take QPG's three pairs and expand the input of one pair into two rays. For $s\ge2$, $P-s\le\{4,4,5,5\}-(s-1)$, which is truly realized at $5-(s-1)\le n-s$.
3. **Tracking splits.** Splits are handled by the same pointwise matching, splitting the dominating realized pattern alongside. Reducers applied to those true identities show that $\{4,4,5,5\}-t$ is truly realized at $5-t$, so every landing point is truly realized. $\square$

**Remark 3.2: $\{6,6,6,6\}$ is different; a genuine reduction (Proved).** The barrier needs $P-1$ to be realized. For $\{6,6,6,6\}$, $P-1=\{5,5,5,5\}$, and $\{5,5,5,5\}$ is **not known to be realized**. It has $W=4\cdot3^{-5/4}=1.013$ (rate $2/5$, not a winner), it survives the descent criterion ($d_{(4)}=5<7$), and it is not below any known realized pattern. So a one-site bra gives:

$$\{6,6,6,6\}\text{ at }n\ \Longrightarrow\ \{5,5,5,5\}\text{ at }n-1 .$$

Likewise $\{6^5\}$ at $n$ gives $\{5^5\}$ at $n-1$. Killing the non-winner $\{5,5,5,5\}$ is a *stronger* statement than killing $\{6,6,6,6\}$ (the dead set is up-closed). It is a natural intermediate target, because the barrier of Theorem 3.1 applies to $\{5,5,5,5\}$ itself ($\{4,4,4,4\}$ is realized). So the chain stops after one step.

**Remark 3.3 (structure-level finiteness, Heuristic).** By Theorem 3.1, a finite wall would need a structural statement: "every winning identity at $n>N$ has a site where all terms absorb with a common bra". Nothing forces this. The Clifford stabilizer of $T^{\otimes n}$ is generated by permutations and the local $K$'s, which preserve absorbing sites. But the $F_j$ are unrestricted $n$-qubit Cliffords, so there is no locality to compactify, and the one global constraint available, $\sum_j\langle T^\perp\rvert_iA_j=0$ for every site $i$ (with $\langle T^\perp\rvert=\langle1\rvert-\omega\langle0\rvert$), is linear and non-stabilizer. I see no route to a finite wall, and I estimate under 10% that one exists.

**Normal form at the minimal size (Proved, tautological).** At $n_0(P)$ the identity has no site at which a common stabilizer bra is absorbed by every term. With $m_j$ minimal, that means: for each site $i$ and each Pauli axis $P_i$, some term's Choi state has no check $P_i\otimes Q_l$. This carries information only when the smaller sizes are not already known to be dead.

## Entry 4 (2026-09-19): (b) the smallest sizes, instance by instance

Notation: $\chi(0..6)=1,2,2,3,4,6,6$ and $7\le\chi(7)\le9$ (hand lower bound, round 16). $[c]$ marks round-13 computer input: $\nu(T^{\otimes6})\ge5$, $\nu(T^{\otimes7})=6$, cheap sets. By hand, $\nu(T^{\otimes n})\ge\lfloor n/2\rfloor+1$. "Ranks" means the sum of $\chi(T^{\otimes m_j})$.

| pattern | $n$ | terms ($m_j$) | ranks | status | what decides it |
|---|---|---|---|---|---|
| $\{4,5,6,6\}$ | 6 | $2,1,0,0$ | $6=\chi(6)$ | dead $[c]$ | by hand: Q1 below |
| | 7 (A2) | $3,2,1,1$ | $9\ge\chi(7)$ | **open** | $\nu$-tight $[c]$; joint 2-cheap lookup (route 02, round 19) |
| | 8 | $4,3,2,2$ | $11$ | open | nothing known bites |
| $\{5,5,5,6\}$ | 6 | $1,1,1,0$ | $7$ | dead $[c]$ | $\nu(T^{\otimes6})\ge5$; hand gives only $\ge4$ |
| | 7 (B6) | $2,2,2,1$ | $8$ | **open** | **dead if $\chi(T^{\otimes7})\ge9$** |
| | 8 | $3,3,3,2$ | $11$ | open | nothing known bites |
| $\{6,6,6,6\}$ | 6 | rays | $4<6$ | dead by hand | counting |
| | 7 | $1^4$ | $8$ | dead $[c]$ | $\nu(T^{\otimes7})=6$; hand $\chi(7)\ge7$ is too weak |
| | 8 | $2^4$ | $8$ | **open** | Remark 3.2: gives $\{5,5,5,5\}$ at 7, rank $\le8$; **dead if $\chi(T^{\otimes7})\ge9$** |
| | 9 | $3^4$ | $12$ | open | gives $\{5^4\}$ at 8, rank $12$; nothing bites |

**Observation 4.1 (Proved).** One statement, $\chi(T^{\otimes7})\ge9$, kills $\{5,5,5,6\}$ at $n\le7$, $\{6,6,6,6\}$ at $n\le8$ and $\{5,5,5,5\}$ at $n\le7$ at once.
- At $n=7$, $\{5,5,5,6\}$ has rank $\le2+2+2+2=8$.
- At $n=8$, $\{6,6,6,6\}$ contracts (Remark 3.2, $a=0$) to four $T^{\otimes2}$-images at $n=7$, again rank $\le8$.

$\chi(T^{\otimes7})\le9$ is known, and an extensive annealer search (round 11–13 memory) found no rank 8. So $\chi(T^{\otimes7})=9$ is plausible. By hand, $\chi(T^{\otimes7})\ge8$ is only reduced to (E5) (round 19 route 03). **This is the single most leveraged finite statement for the small-$n$ wall.** It does nothing for $\{4,5,6,6\}$, whose small instances have rank sum $\ge9$.

**Hand structure at the minimal open sizes (Proved, from Entry 2).**
- *A2 at $n=7$.* No term has a weight-1 check. Route 02's types (Z), (X), (G) already satisfy this. So Theorem 2.1 is a hand proof of that part of route 02's computer-derived cheap set, but it is **not** new information at $n=7$.
- *B6 at $n=7$.* The three $T^{\otimes2}$-images have no weight-1 check. If the pair term $u$ has one, then $\langle p^\perp\rvert_i$ gives $T^{\otimes6}$ as three $T^{\otimes2}$-images, with ranks $2+2+2=\chi(6)$: an optimal decomposition, and a $\{4,4,4\}$ identity at the non-minimal size 6. Otherwise $u$ is a pair with no single-qubit factor. In both cases the 8 rays form 4 "couples", each sharing a $\ge5$-dimensional group. By the multi-kill lemma (round 19 route 11) each couple forces $\chi\ge\chi(5)+2=8$, so the count is tight: every projection $\Pi_{-\sigma Q}$ by a couple's check leaves rank exactly $6=\chi(5)$.
- *$\{6,6,6,6\}$ at $n=8$.* No weight-1 checks; pairwise signed-disjoint groups (each $\dim\ge6$); no reducer of size $\le3$ kills two terms (Entry 2).

## Entry 5 (2026-09-19): the general weight-1 rule and the $n=6$ hand reduction

**Corollary 5.1 (Proved).** Call $P$ *1-rigid at $d_j$* if $\{d_i-1\}_{i\ne j}$ is dead. Then in every identity with pattern $P$, the $d_j$-terms have no weight-1 check.

Sanity checks (all consistent with known identities):
- $\{2,2\}$ ($T^{\otimes2}=\mathrm{cat}_2+\omega\Psi^+$, both entangled);
- $\{4,4,4\}$ ($\{3,3\}$ dead, so QPG's units at $n=5$ have no single-qubit factor);
- route 02's explicit descendants $\{2,4,4\}$ and $\{2,3,4\}$ at $n=5$. Their terms $\phi_0\otimes T^{\otimes3}$, $\phi_1\otimes T\otimes\phi_{0/1}$ have only weight-$\ge2$ checks. For $\{2,3,4\}$ only the $4$-term is not 1-rigid.

**$\{4,5,6,6\}$ at $n=6$ by hand (Proved reduction, not a kill).** Descend along any check of the $d=4$ term. This gives $T^{\otimes4}=u+r_1+r_2$, with $u$ a pair and $r_k$ rays, rank $4=\chi(4)$ (round 18 route 05's question Q1). New constraints from Corollary 5.1 applied to $\{3,4,4\}$ ($\{3,3\}$ and $\{2,3\}$ are dead):
- $r_1,r_2$ are 4-qubit stabilizer states with no single-qubit factor;
- $u$'s 3-dimensional agreement group has no weight-1 element.

In addition, $\mathrm{span}(a,Pa,r_1,r_2)\ni\mathrm{cat}_4,D_4$ (Galois span lemma), and for each of the 7 checks $\sigma Q$ of $u$, $\Pi_{-\sigma Q}(r_1+r_2)=\Pi_{-\sigma Q}T^{\otimes4}$ has rank exactly $2$. This is a finite hand classification at $n=4$, i.e. the 449 optimal $T^{\otimes4}$ decompositions of round 10 restricted to the shape "pair + 2 entangled rays". I did not finish it. Status: dead only via round-13 $[c]$ data (route 02, round 18).

## Verdict

- **(a) Size reduction (Proved).**
  - Loss/absorption lemma: a reducer of size $s$ lowers each saving by $s-a_j$, where $a_j$ is structural absorption, characterized for one-site bras by weight-2 output–input Choi checks.
  - Cheap descent: a weight-1 check deletes a term at cost 1.
  - Consequences for the wall: no weight-1 checks in $\{4,5,6,6\}$ or $\{6,6,6,6\}$ identities, and only on the $6$-term in $\{5,5,5,6\}$, where it forces an extremal $\{4,4,4\}$ at $n-1$. No size-2 reducer kills two terms; size-3 double kills only hit the two largest savings.
  - Input-side moves only add weight.
  - **Barrier (Theorem 3.1):** pattern-level dynamics cannot bound $n_0$ for $\{4,5,6,6\}$ or $\{5,5,5,6\}$, because $P-1\le\{4,4,5,5\}$, which is realized at $n=5$. **The wall cannot be made finite this way.** Finiteness would need a structural compactness statement ("some site absorbs in every term"), which nothing supports (under 10%).
  - The exception is $\{6,6,6,6\}$, which reduces to the non-winner $\{5,5,5,5\}$ at $n-1$. That is a genuine one-step reduction, after which the barrier applies.
- **(b) Smallest sizes.** No new hand kill.
  - Every open small instance except A2 is killed by the one statement $\chi(T^{\otimes7})\ge9$: $\{5,5,5,6\}$ at $n\le7$, $\{6,6,6,6\}$ at $n\le8$, and $\{5,5,5,5\}$ at $n\le7$.
  - A2 at $n=7$ stays on route 02's lookup.
  - $\{4,5,6,6\}$ at $n=6$ reduces by hand to classifying "$T^{\otimes4}=$ pair $+$ 2 entangled rays".
- **Confidence.** Entries 1–2: 90%. Theorem 3.1: 85% (it depends on listing all pattern-level moves). Observation 4.1: 95%. That the wall is finite: under 10%.
