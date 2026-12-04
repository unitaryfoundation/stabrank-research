# Case B of the laminar potential bound (S43742, run 81)

## 0 Summary

- Goals 1-3 are not reached. No proof of $f\le\Phi$ or of any polynomial bound in Case B, and no superpolynomial example.
- Proved: Lemma S (exact one-split change of $\Phi$, including pairs that start to meet after restriction) and Lemma A+ (antichain split), which contains Lemma A.
- Found a second gap in the README induction: the isolated-tile reduction $f(S)\le f(S\setminus t)+1$ is used but not proved. With the README's $f=10$, the example's two meeting components have $f\le6$ and $f\le3$, so $f$ is not subadditive over components.
- Proposed the relative problem $g(S;F)$ (covers that must avoid $F$) as the object an induction should bound.

## 1 Conventions and three basic facts

A split at $(q,\beta)$ partitions $S=B_0\sqcup B_1\sqcup U$: $B_c$ = tiles with basis $\beta$ at $q$ and bit $c$, $U$ = tiles with the other basis $\gamma$ at $q$ (duplicated). $\rho$ deletes qubit $q$; $S_c$ is $\rho(B_c\cup U)$ after merging equal tiles. Call $s,t\in U$ *$q$-twins* if they are disjoint and every common-basis disagreement of $s,t$ is at $q$.

**F1.** $f(S)\le f(S_0)+f(S_1)$ (put the two trees under the root split). Leaves of a tree in which some child is empty are never needed: a child is empty only if all tiles have basis $\beta$ and one bit at $q$, and then the qubit is simply dropped.

**F2 (distances and meetings after restriction).** For $s,t\in B_c\cup U$: $A_{\rho s}=A_s\setminus\{q\}$, so $d(\rho s,\rho t)=d(s,t)-[q\in A_s\triangle A_t]$. $\rho s,\rho t$ meet iff $s,t$ agree on every common-basis qubit other than $q$. Hence a meeting pair stays meeting, and a disjoint pair becomes meeting iff it is a pair of $q$-twins (both must have the same basis at $q$ and different bits there, so both lie in $U$; two tiles of $B_c$ have the same bit at $q$).

**F3 (merges).** For a multiset $M$ let $\Phi(M)=|M|+\sum_{\text{meeting pairs of entries}}d$. Merging equal entries never raises $\Phi$: it removes entries and the pairs through them, and equal entries have $d=0$.

## 2 Exact one-split accounting and the antichain lemma

**Lemma S (proved).** With the notation above,
$$\Phi(S_0)+\Phi(S_1)\le\Phi(S)+|U|+\sum_{\{s,t\}\subseteq U\text{ meeting}}d(s,t)+2\sum_{\{s,t\}\subseteq U\ q\text{-twins}}d(s,t)-N,$$
where $N$ is the number of meeting pairs $\{s,u\}$ with $s\in B_0\cup B_1$, $u\in U$.

*Proof.* By F3 it suffices to bound $\Phi$ of the pre-merge multisets $\rho(B_0\cup U)$, $\rho(B_1\cup U)$. Tiles: $|S|+|U|$. Pairs, by type:
(i) both in $B_0\cup B_1$: same basis at $q$; they share a child iff they have the same bit, and then $q$ is not a disagreement, so by F2 they meet in that child iff they met in $S$, with the same $d$ ($q\notin A_s\triangle A_t$). Pairs with different bits at $q$ were disjoint and are separated. Net change $0$.
(ii) $s\in B_c$, $u\in U$: they share only child $c$. $q$ is a basis difference, so by F2 they meet there iff they met in $S$, with $d$ lowered by $1$. Net change $-1$ per meeting pair, total $-N$.
(iii) both in $U$: both have basis $\gamma$ at $q$, so $q\notin A_s\triangle A_t$ and $d$ is unchanged; the pair is in both children. A meeting pair is counted twice ($+d$); a pair of $q$-twins becomes meeting in both children ($+2d$); any other disjoint pair stays disjoint (F2). $\square$

**Lemma A+ (antichain split; proved).** Suppose no two tiles of $U$ meet with $d>0$, no two tiles of $U$ are $q$-twins with $d>0$, and every tile of $U$ meets some tile of $B_0\cup B_1$. Then $\Phi(S_0)+\Phi(S_1)\le\Phi(S)$.

*Proof.* Two tiles of $U$ with $d=0$ that meet are equal, and $q$-twins with $d=0$ become equal and merge, so all $U$-internal terms of Lemma S vanish (after F3). Each $u\in U$ has a partner in $B_0\cup B_1$, so $N\ge|U|$. $\square$

Special cases: the README's Lemma A ($\beta=Z$, $q$ private to a maximal pattern $R$, $U=$ the tiles of pattern $R$, which pairwise have $d=0$); its Fourier dual ($\beta=X$ at a qubit $q$ lying in every pattern but one, $U$ = that one class); free splits ($U=\emptyset$). Lemma A+ also needs no laminarity.

## 3 A second gap: the isolated-tile reduction

The README's proof of Lemma A uses "every tile of $D$ meets some tile", which comes from the reduction "a tile meeting no other tile is removed ($f$ and $\Phi$ both drop by at least 1)". For an induction proving $f\le\Phi$ the needed inequality is the other direction, $f(S)\le f(S\setminus t)+1$ for $t$ isolated, i.e. $f$ drops by *at most* 1. This is not proved anywhere, and the obvious argument fails: in an optimal tree for $S\setminus t$, a split in the basis opposite to $t$'s duplicates $t$, and by F2 a copy of $t$ can start to meet the restriction of a tile that was disjoint from $t$ only at that qubit. Even with no new meeting, duplication alone costs one extra leaf per such split.

Evidence that interference between non-meeting tiles is real (rigorous upper bounds, plus the README's exact value). The meeting graph of the README example has two components, $K_1=\{t_1,t_2,t_3\}$ and $K_2=\{t_4,t_5\}$ (section 5). Explicit trees give $f(K_1)\le6$ and $f(K_2)\le3$. The README's exhaustive search gives $f(S)=10$. If that value is right, then
$$f(K_1\cup K_2)=10>9\ge f(K_1)+f(K_2)$$
although no tile of $K_1$ meets a tile of $K_2$: the cheap covers of $K_1$ stick out into $K_2$ (for instance the leaf $\{x_0=1,\xi_1=1,\xi_2=0,\xi_3=1\}$ of the 6-leaf tree for $K_1$ meets $t_4$). So $f$ is not subadditive over meeting components, and neither "split into components" nor "remove isolated tiles" is a valid reduction without proof. For $K_1\cup\{t_4\}$ ($t_4$ isolated there) the best tree I found has 9 leaves against $f(K_1)+1\le7$; I have no lower bound, so this does not refute the isolated reduction.

**Correct framework (proved, easy).** For lists $S,F$ with no tile of $S$ meeting a tile of $F$, let $g(S;F)$ be the least size of a family of pairwise disjoint tiles covering every tile of $S$ and disjoint from every tile of $F$. Then
(a) $g(S;\emptyset)=f(S)$, and $f(S)\le g(S\setminus t;\{t\})+1$ for $t$ isolated in $S$;
(b) for a split at $(q,\beta)$, apply it to $S$ and $F$ alike; if no pair $s\in S$, $u\in F$ consists of $q$-twins, then $g(S;F)\le g(S_0;F_0)+g(S_1;F_1)$; otherwise some child has an $S$-tile meeting an $F$-tile and is infeasible.
Proof of (b): a cover tile of child $c$ is (the lines fixed by the path) $\times C'$, and an $F$-tile $u$ either is incompatible with the region of $c$ or meets it inside (fixed lines) $\times\rho u$; if $C'\cap\rho u=\emptyset$ the cover tile misses $u$. Feasibility in the children follows from F2 applied to $S\cup F$. $\square$
So the isolated step is exactly the statement $g(S';\{t\})\le\Phi(S')$, i.e. the potential bound for the *relative* problem, where splits are constrained by (b). This is the object an induction must control; I did not prove a bound for it.

## 4 Case B: where each approach breaks

**Shape of $U$ in Case B.** Assume every qubit lies in some pattern (otherwise a free split exists) and every maximal pattern is the disjoint union of its children. For a qubit $q$ let $P_0\supset\dots\supset P_s$ be the patterns containing $q$ (a chain, by laminarity). A Z-split at $q$ has $U$ = tiles with pattern in that chain; Case B forces $s\ge1$, so $U$ can contain two classes with nested patterns $P_i\supset P_j$, whose pairs have $d=|P_i\setminus P_j|\ge1$. An X-split has $U$ = tiles whose pattern misses $q$, which contains every class of every other subtree. Lemma A+ applies exactly when the classes in $U$ neither meet nor are $q$-twins; nothing in Case B forces that.

**Why no pair potential repairs a single split.** In Lemma S the $U$-internal pairs keep their $d$ and both patterns lose only $q$. A potential $|S|+\sum w(A_s,A_t,d)$ that is non-increasing for such doubling *on its own* needs $2w(A_s\setminus q,A_t\setminus q,d)\le w(A_s,A_t,d)$, i.e. $w\ge c\,2^{|A_s\cap A_t|}$ (Z-split) or $2^{|\overline{A_s\cup A_t}|}$ (X-split): exponential. So with polynomial weights the doubled pairs must be paid by the $-N$ term or by merges, and the README example shows that for every split of that list they are not paid (with the weight $d$). This matches the README's failure of the max/min weights.

**Table for the README example** (which pair of $U$ violates Lemma A+):

| split | $U$ | violating pair |
|---|---|---|
| Z at $q_0$ or $q_1$ | $t_3,t_4,t_5$ | $t_4,t_5$ meet, $d=2$ |
| X at $q_0$ or $q_1$ | $t_1,t_2$ | meet, $d=2$ |
| Z at $q_2$ | $t_2,t_3,t_5$ | $t_2,t_3$ meet, $d=3$ |
| X at $q_2$ | $t_1,t_4$ | $q_2$-twins, $d=3$ |
| Z at $q_3$ | $t_1,t_3,t_5$ | $t_1,t_3$ meet, $d=3$ |
| X at $q_3$ | $t_2,t_4$ | $q_3$-twins, $d=3$ |

**Approaches and where they break.**
1. *Components first.* Within each component the example is not Case B ($K_1$: the root $\{0,1,2,3\}$ has private qubits $0,1$; $K_2$ is a chain). But $f$ is not subadditive over components (section 3), so this reduction is not available.
2. *Insert the root class $D$ into a tree for $S\setminus D$.* A tile $t\in D$ follows every branch of a split in the basis opposite to its own; the number of leaves it reaches is not controlled by $\Phi(S)-\Phi(S\setminus D)=|D|+\sum_{t\in D}\sum_{u}d(t,u)$, and at a reached leaf $\rho t$ can meet the leaf tile through restriction (F2). One needs a tree for $S\setminus D$ that avoids $D$ as far as possible, which is again the relative problem $g$.
3. *Peel $D$ first by its own trie* (split along $D$'s bits in $D$'s bases; the leaves are the tiles of $D$ plus at most $|D|n$ residual regions, which no tile of $D$ meets). This is valid and gives $f(S)\le|D|+\sum_r f(S\setminus D\,|_r)$, but a tile of $S\setminus D$ can lie in up to $|D|n$ residuals and pairs are copied too, so the recursion over the $p$ distinct patterns gives only $(kn)^{O(p)}$.
4. *Block tries.* On an atom (a set of qubits on which every tile is uniformly Z or X; the private part of a node of the forest) a Z-trie over the Z-values gives children $S_v$ (one per value, all X-type tiles copied) and at most $|a|\cdot\#\{v\}$ residuals holding only X-type tiles. In Case B the root has no atom of its own, and the X-type side of every child's atom contains the root class and the child class together, which are exactly the doubled pairs above.


## 5 Check on the README example

Tiles per qubit $q_0..q_3$ (letter = basis, digit = bit): $t_1=Z0\,Z1\,Z0\,X1$, $t_2=Z0\,Z1\,X0\,Z0$, $t_3=X0\,X1\,X0\,X1$, $t_4=X1\,X1\,Z1\,Z1$, $t_5=X1\,X1\,X1\,X0$. Patterns $\{3\},\{2\},[4],\{0,1\},[4]$.

Meeting pairs: $t_1t_2$ ($d=2$, common Z bits $01$ agree), $t_1t_3$ ($d=3$, $\xi_3$ agree), $t_2t_3$ ($d=3$, $\xi_2$ agree), $t_4t_5$ ($d=2$, $\xi_0\xi_1$ agree). Disjoint: $t_1t_4$ ($x_2$), $t_1t_5$ ($\xi_3$), $t_2t_4$ ($x_3$), $t_2t_5$ ($\xi_2$), $t_3t_4$, $t_3t_5$ ($\xi_0$). So $\Phi=5+10=15$, $\Phi(K_1)=11$, $\Phi(K_2)=4$.

**Tree for $K_1$ with 6 leaves**, each step checked against Lemma S:
- Z at $q_0$: $U=\{t_3\}$, $N=2$. Child $x_0=1$: $\{t_3\}$, 1 leaf. Child $x_0=0$: $Z1\,Z0\,X1$, $Z1\,X0\,Z0$, $X1\,X0\,X1$ with $d=2,2,2$, $\Phi=9$. Total $10\le11$.
- Z at $q_1$: $U=\{t_3\}$, $N=2$. Child $x_1=0$: 1 leaf. Child $x_1=1$: $t_1=Z0\,X1$, $t_2=X0\,Z0$, $t_3=X0\,X1$, $d=2,1,1$, $\Phi=7$. Total $8\le9$.
- This child is a Case B list (patterns $\{3\},\{2\},\{2,3\}$). Z at $q_2$: $U=\{t_2,t_3\}$, which meet with $d=1$ (Lemma A+ fails; Lemma S bounds by $7+2+1-2=8$). But in child $x_2=0$ the restrictions of $t_1$ and $t_3$ are both $X1$ and merge: $\{X1,Z0\}$, $\Phi=3$; child $x_2=1$: $\{Z0,X1\}$, $\Phi=3$. Total $6\le7$, and each child takes 2 leaves.
Leaves $1+1+2+2=6\le11$.

**Tree for $K_2$ with 3 leaves.** Z at $q_2$ (private to $[4]$ within $K_2$): $U=\{t_5\}$, $N=1$; child $x_2=0$: $\{t_5\}$; child $x_2=1$: $q_0,q_1$ are $X1$ for both and are dropped, leaving $\{Z1,X0\}$ on $q_3$, 2 leaves. Total $3\le4$.

**Whole list.** With the README's value $f(S)=10$: $f(S)>f(K_1)+f(K_2)$ (section 3). The best trees I built by hand for $S$ have 11 to 12 leaves (for example Z at $q_0$, then X at $q_1$ in the $x_0=0$ child); all are within $\Phi=15$ but none comes from Φ-non-increasing steps.

## 6 Verdict

Proved (complete, unrefereed): the exact one-split accounting (Lemma S), including the pairs that start to meet after a restriction ($q$-twins), which the README's accounting did not list; the antichain lemma A+, which contains Lemma A, its Fourier dual and free splits, and needs no laminarity; the relative framework $g(S;F)$ with its split rule; the per-split table for the README example; explicit trees $f(K_1)\le6$, $f(K_2)\le3$ for its two meeting components. Not proved: $f\le\Phi$ in Case B (goal 1), any polynomial bound for laminar lists (goal 2), and any superpolynomial example (goal 3). In addition, the README's induction has a second gap besides Case B: the isolated-tile reduction needs $f(S)\le f(S\setminus t)+1$, which is unproved, and the README's own value $f(S)=10$ together with $f(K_1)+f(K_2)\le9$ shows that covers of non-meeting parts interfere, so that reduction (and splitting into components) must be proved, not assumed. Until it is, Lemma A only gives Φ-monotone steps on lists with no isolated tile of the duplicated class, and the claimed $f\le\Phi$ for chains is not a proof either. The object an induction must control is the relative problem $g(S;F)$; the natural next target is $g(S;F)\le\Phi(S)$ for laminar $S\cup F$ under the split rule of section 3.
