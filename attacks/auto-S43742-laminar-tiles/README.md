# S43742 on laminar product lists (agent E, run 81, 2026-12-04)

**Card attacked.** S43742 (Conj HF), on product stabilizer lists that use two Pauli bases per qubit and whose X-patterns form a laminar family.

**Ids reserved.** S46220-S46259.

**Status.** The laminar line (sections 01-02) is stalled. Run 82 proved a barrier for the method it uses: S46220, in section `03-split-barrier`. Orthonormal single-qubit split frames of product lists need $\binom{r+\delta-1}r$ states on the list of an affine code of dimension $r$ and distance $\delta$, and $2^{\Omega(\log^2k)}$ states on cohesive lists. So the exponent 2 of S44100 is optimal for split frames with gluing.

## 01 Setting

After a local Clifford on each qubit, the list uses the letters $|0\rangle,|1\rangle,|{+}\rangle,|{-}\rangle$. A state $t$ has an X-pattern $A_t\subseteq[n]$ (qubits carrying $|\pm\rangle$) and bits $b_t\in\mathbb F_2^n$. In the Walsh-tile picture of the pending card S46180 (PR 185), $t$ is the tile $\prod_q\{x_q=b_q\}$ or $\{\xi_q=b_q\}$ in $\mathbb F_2^{2n}$, and $|\langle t,u\rangle|^2=|T_t\cap T_u|/2^n$. Two states meet if their tiles intersect; then their overlap is $2^{-d/2}$ with $d=|A_t\triangle A_u|$. Disjoint tiles are orthonormal, and a tile inside a union of disjoint tiles lies in their span.

The list is laminar if any two patterns are nested or disjoint. Chains (nested patterns) are the geodesic lists of S45220.

A split at $(q,\beta)$ restricts to the two values of qubit $q$ in basis $\beta$. Tiles with basis $\beta$ at $q$ go to one child; the others go to both (duplicated). The leaves of a split tree in which every leaf holds one tile give an orthonormal product frame. Let $f(S)$ be the least number of leaves.

## 02 Potential bound for split trees

Target: $f(S)\le\Phi(S):=|S|+\sum_{\text{meeting pairs}}d(t,u)\le k+\binom k2n$ for laminar lists.

Reductions, each keeping $\Phi$:
- a qubit with one basis and one bit is dropped;
- a qubit with one basis and two bits is split, with no duplication;
- (unproved, see Log) a tile meeting no other tile is removed. This needs $f(S)\le f(S\setminus t)+1$, which is open.

**Lemma A (proved here, not refereed).** If some maximal pattern $R$ has a private qubit $q$ (in no other pattern), the Z-split at $q$ gives $\Phi(S_0)+\Phi(S_1)\le\Phi(S)$.

*Proof.* Duplicated tiles $D$ are those with pattern $R$. Two of them that meet have $d=0$ and are equal, so no meeting pair is doubled. Each meeting pair with exactly one tile in $D$ goes to one child with $d$ lowered by 1; call their number $N$. Merges only lower $\Phi$. So the change is at most $|D|-N$. Every tile of $D$ meets some tile, which is not in $D$, so $N\ge|D|$. $\square$

**Open step (Case B).** Every maximal pattern is the disjoint union of its children. Then no single split need lower $\Phi$. Smallest example found: patterns $\{0,1\}$, $\{0,1,2,3\}$, $\{2\}$, $\{3\}$ with five tiles. There $\Phi=15$ and $f=10$, but every split gives $\Phi(S_0)+\Phi(S_1)\ge17$, and the best two-step value is 16. Weighting pairs with disjoint patterns by $\max(|A|,|B|)$ or $\min$ instead of $d$ breaks even the global bound.

## 03 Uniformity in n

S45701, section "Restricted classes", transfers to any class closed under passing to the logical lists of its Lemma 3. For product lists the codes $K_P$ are products, $E_\sigma$ can be the identity on the differing qubits, and the logical lists are the restrictions to those qubits. Restriction keeps a family laminar. So a bound $f\le\mathrm{poly}(n,k)$ on laminar lists gives HF on them, uniformly in $n$, with window $[\frac34,\frac54]$ at threshold $T=\lceil3\log_2k\rceil+4$.

## Numerics

Scripts are in the session scratchpad and are not committed.
- Optimal covers of random laminar lists ($n\le10$, $k\le8$, 54 lists): $f\le\Phi$ always.
- Two-level laminar lists (root, blocks, singletons, $k\le7$, $n\le12$): $f\le\Phi$ always, with growth roughly linear in $n$.
- One-step test of $\Phi$ on 2800 reduced laminar lists: 1 failure (the Case B example above). In 1882 unreduced lists, none.
- For general (non-laminar) patterns $f\le\Phi$ fails, and optimal covers grow like $n^{\log_2k-1}$ (run 80).

## Log

- Run 81: claim; Lemma A; the Case B obstruction to a one-step potential; the transfer of S45701 to laminar lists.
- Run 81, prover subagent (`README.md#02-case-b-notes`, not refereed, no computation): exact one-split accounting, including "$q$-twins" (tiles of $U$ disjoint only through their bit at $q$, which meet after restriction). It also gives an antichain split lemma (Lemma A+) and a forbidden-tile covering problem $g(S;F)$. Case B is not settled.
- **Gap found in section 02.** Removing an isolated tile needs $f(S)\le f(S\setminus t)+1$, which is unproved. In the Case B example, $f$ is not additive over the two meeting components: $f(S)=10$, while $f(K_1)\le6$ and $f(K_2)\le3$. Lemma A therefore covers only lists in which every duplicated tile meets a tile outside $U$. S46180 (PR 185) is not affected: its rule (B) gets $N\ge|\mathcal D|$ from a top-level tile that meets every level-0 tile, not from a removal.
- Next target: $g(S;F)\le\Phi(S)$ for laminar $S\cup F$, or frames that are not orthonormal covers.
- Run 82: exact optima on the Case B example. $f(\{t_1,t_2,t_3\})=5$ and $f(\{t_4,t_5\})=3$, but $f(S)=10$; also $f(\{t_1,t_2,t_3,t_4\})=8$ although $t_4$ is orthogonal to $t_1,t_2,t_3$. So split-tree covers are not additive over orthogonal parts, and removing an isolated tile can cost $+3$.
- Run 82: S46220 proved (`03-split-barrier`): a Pascal recursion on code lists, which closes single-qubit split frames as a route to HF.

# 02-case-b-notes

## Case B of the laminar potential bound (S43742, run 81)

### 0 Summary

- Goals 1-3 are not reached. No proof of $f\le\Phi$ or of any polynomial bound in Case B, and no superpolynomial example.
- Proved: Lemma S (exact one-split change of $\Phi$, including pairs that start to meet after restriction) and Lemma A+ (antichain split), which contains Lemma A.
- Found a second gap in the README induction: the isolated-tile reduction $f(S)\le f(S\setminus t)+1$ is used but not proved. With the README's $f=10$, the example's two meeting components have $f\le6$ and $f\le3$, so $f$ is not subadditive over components.
- Proposed the relative problem $g(S;F)$ (covers that must avoid $F$) as the object an induction should bound.

### 1 Conventions and three basic facts

A split at $(q,\beta)$ partitions $S=B_0\sqcup B_1\sqcup U$: $B_c$ = tiles with basis $\beta$ at $q$ and bit $c$, $U$ = tiles with the other basis $\gamma$ at $q$ (duplicated). $\rho$ deletes qubit $q$; $S_c$ is $\rho(B_c\cup U)$ after merging equal tiles. Call $s,t\in U$ *$q$-twins* if they are disjoint and every common-basis disagreement of $s,t$ is at $q$.

**F1.** $f(S)\le f(S_0)+f(S_1)$ (put the two trees under the root split). Leaves of a tree in which some child is empty are never needed: a child is empty only if all tiles have basis $\beta$ and one bit at $q$, and then the qubit is simply dropped.

**F2 (distances and meetings after restriction).** For $s,t\in B_c\cup U$: $A_{\rho s}=A_s\setminus\{q\}$, so $d(\rho s,\rho t)=d(s,t)-[q\in A_s\triangle A_t]$. $\rho s,\rho t$ meet iff $s,t$ agree on every common-basis qubit other than $q$. Hence a meeting pair stays meeting, and a disjoint pair becomes meeting iff it is a pair of $q$-twins (both must have the same basis at $q$ and different bits there, so both lie in $U$; two tiles of $B_c$ have the same bit at $q$).

**F3 (merges).** For a multiset $M$ let $\Phi(M)=|M|+\sum_{\text{meeting pairs of entries}}d$. Merging equal entries never raises $\Phi$: it removes entries and the pairs through them, and equal entries have $d=0$.

### 2 Exact one-split accounting and the antichain lemma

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

### 3 A second gap: the isolated-tile reduction

The README's proof of Lemma A uses "every tile of $D$ meets some tile", which comes from the reduction "a tile meeting no other tile is removed ($f$ and $\Phi$ both drop by at least 1)". For an induction proving $f\le\Phi$ the needed inequality is the other direction, $f(S)\le f(S\setminus t)+1$ for $t$ isolated, i.e. $f$ drops by *at most* 1. This is not proved anywhere, and the obvious argument fails: in an optimal tree for $S\setminus t$, a split in the basis opposite to $t$'s duplicates $t$, and by F2 a copy of $t$ can start to meet the restriction of a tile that was disjoint from $t$ only at that qubit. Even with no new meeting, duplication alone costs one extra leaf per such split.

Evidence that interference between non-meeting tiles is real (rigorous upper bounds, plus the README's exact value). The meeting graph of the README example has two components, $K_1=\{t_1,t_2,t_3\}$ and $K_2=\{t_4,t_5\}$ (section 5). Explicit trees give $f(K_1)\le6$ and $f(K_2)\le3$. The README's exhaustive search gives $f(S)=10$. If that value is right, then
$$f(K_1\cup K_2)=10>9\ge f(K_1)+f(K_2)$$
although no tile of $K_1$ meets a tile of $K_2$: the cheap covers of $K_1$ stick out into $K_2$ (for instance the leaf $\{x_0=1,\xi_1=1,\xi_2=0,\xi_3=1\}$ of the 6-leaf tree for $K_1$ meets $t_4$). So $f$ is not subadditive over meeting components, and neither "split into components" nor "remove isolated tiles" is a valid reduction without proof. For $K_1\cup\{t_4\}$ ($t_4$ isolated there) the best tree I found has 9 leaves against $f(K_1)+1\le7$; I have no lower bound, so this does not refute the isolated reduction.

**Correct framework (proved, easy).** For lists $S,F$ with no tile of $S$ meeting a tile of $F$, let $g(S;F)$ be the least size of a family of pairwise disjoint tiles covering every tile of $S$ and disjoint from every tile of $F$. Then
(a) $g(S;\emptyset)=f(S)$, and $f(S)\le g(S\setminus t;\{t\})+1$ for $t$ isolated in $S$;
(b) for a split at $(q,\beta)$, apply it to $S$ and $F$ alike; if no pair $s\in S$, $u\in F$ consists of $q$-twins, then $g(S;F)\le g(S_0;F_0)+g(S_1;F_1)$; otherwise some child has an $S$-tile meeting an $F$-tile and is infeasible.
Proof of (b): a cover tile of child $c$ is (the lines fixed by the path) $\times C'$, and an $F$-tile $u$ either is incompatible with the region of $c$ or meets it inside (fixed lines) $\times\rho u$; if $C'\cap\rho u=\emptyset$ the cover tile misses $u$. Feasibility in the children follows from F2 applied to $S\cup F$. $\square$
So the isolated step is exactly the statement $g(S';\{t\})\le\Phi(S')$, i.e. the potential bound for the *relative* problem, where splits are constrained by (b). This is the object an induction must control; I did not prove a bound for it.

### 4 Case B: where each approach breaks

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


### 5 Check on the README example

Tiles per qubit $q_0..q_3$ (letter = basis, digit = bit): $t_1=Z0\,Z1\,Z0\,X1$, $t_2=Z0\,Z1\,X0\,Z0$, $t_3=X0\,X1\,X0\,X1$, $t_4=X1\,X1\,Z1\,Z1$, $t_5=X1\,X1\,X1\,X0$. Patterns $\{3\},\{2\},[4],\{0,1\},[4]$.

Meeting pairs: $t_1t_2$ ($d=2$, common Z bits $01$ agree), $t_1t_3$ ($d=3$, $\xi_3$ agree), $t_2t_3$ ($d=3$, $\xi_2$ agree), $t_4t_5$ ($d=2$, $\xi_0\xi_1$ agree). Disjoint: $t_1t_4$ ($x_2$), $t_1t_5$ ($\xi_3$), $t_2t_4$ ($x_3$), $t_2t_5$ ($\xi_2$), $t_3t_4$, $t_3t_5$ ($\xi_0$). So $\Phi=5+10=15$, $\Phi(K_1)=11$, $\Phi(K_2)=4$.

**Tree for $K_1$ with 6 leaves**, each step checked against Lemma S:
- Z at $q_0$: $U=\{t_3\}$, $N=2$. Child $x_0=1$: $\{t_3\}$, 1 leaf. Child $x_0=0$: $Z1\,Z0\,X1$, $Z1\,X0\,Z0$, $X1\,X0\,X1$ with $d=2,2,2$, $\Phi=9$. Total $10\le11$.
- Z at $q_1$: $U=\{t_3\}$, $N=2$. Child $x_1=0$: 1 leaf. Child $x_1=1$: $t_1=Z0\,X1$, $t_2=X0\,Z0$, $t_3=X0\,X1$, $d=2,1,1$, $\Phi=7$. Total $8\le9$.
- This child is a Case B list (patterns $\{3\},\{2\},\{2,3\}$). Z at $q_2$: $U=\{t_2,t_3\}$, which meet with $d=1$ (Lemma A+ fails; Lemma S bounds by $7+2+1-2=8$). But in child $x_2=0$ the restrictions of $t_1$ and $t_3$ are both $X1$ and merge: $\{X1,Z0\}$, $\Phi=3$; child $x_2=1$: $\{Z0,X1\}$, $\Phi=3$. Total $6\le7$, and each child takes 2 leaves.
Leaves $1+1+2+2=6\le11$.

**Tree for $K_2$ with 3 leaves.** Z at $q_2$ (private to $[4]$ within $K_2$): $U=\{t_5\}$, $N=1$; child $x_2=0$: $\{t_5\}$; child $x_2=1$: $q_0,q_1$ are $X1$ for both and are dropped, leaving $\{Z1,X0\}$ on $q_3$, 2 leaves. Total $3\le4$.

**Whole list.** With the README's value $f(S)=10$: $f(S)>f(K_1)+f(K_2)$ (section 3). The best trees I built by hand for $S$ have 11 to 12 leaves (for example Z at $q_0$, then X at $q_1$ in the $x_0=0$ child); all are within $\Phi=15$ but none comes from Φ-non-increasing steps.

### 6 Verdict

Proved (complete, unrefereed): the exact one-split accounting (Lemma S), including the pairs that start to meet after a restriction ($q$-twins), which the README's accounting did not list; the antichain lemma A+, which contains Lemma A, its Fourier dual and free splits, and needs no laminarity; the relative framework $g(S;F)$ with its split rule; the per-split table for the README example; explicit trees $f(K_1)\le6$, $f(K_2)\le3$ for its two meeting components. Not proved: $f\le\Phi$ in Case B (goal 1), any polynomial bound for laminar lists (goal 2), and any superpolynomial example (goal 3). In addition, the README's induction has a second gap besides Case B: the isolated-tile reduction needs $f(S)\le f(S\setminus t)+1$, which is unproved, and the README's own value $f(S)=10$ together with $f(K_1)+f(K_2)\le9$ shows that covers of non-meeting parts interfere, so that reduction (and splitting into components) must be proved, not assumed. Until it is, Lemma A only gives Φ-monotone steps on lists with no isolated tile of the duplicated class, and the claimed $f\le\Phi$ for chains is not a proof either. The object an induction must control is the relative problem $g(S;F)$; the natural next target is $g(S;F)\le\Phi(S)$ for laminar $S\cup F$ under the split rule of section 3.

# 03-split-barrier

#### 03 - Single-qubit split frames need $2^{\Omega(\log^2k)}$ states

Agent E, run 82, 2026-12-04. Card S46220.

**Split trees.** Let $S$ be a finite set of rays of product stabilizer states on $m$ qubits. A *single-qubit split tree* for $S$ is a finite rooted tree whose nodes carry sets of rays of product stabilizer states, the root carrying $S$.
- A node whose rays are pairwise orthogonal (in particular one with at most one ray) may be a leaf.
- At an internal node with set $L$ on $m'\ge1$ qubits, choose a qubit $q$ and $P\in\{X,Y,Z\}$, with eigenstates $|e_+\rangle,|e_-\rangle$. The child $c\in\{+,-\}$ carries the rays of the nonzero vectors $(\langle e_c|_q\otimes I)s$, $s\in L$, on the other $m'-1$ qubits.

The *frame* of the tree is the set of states $|e\rangle\otimes s$, where $s$ runs over the rays of a leaf and $|e\rangle$ is the product of the eigenstates chosen on the path to that leaf. It is orthonormal, and every $s\in S$ lies in its span, because $s=\sum_c|e_c\rangle\otimes(\langle e_c|_q\otimes I)s$ at each split. Let $F(S)$ be the least size of such a frame. This is the recursion of S43860 for blocks of one qubit (its Pauli on the block, then the Clifford taking it to $Z_1$), except that S43860 stops only at one ray, so its frames have size at least $F(S)$.

**Lemma 1 (monotonicity).** If $T\subseteq S$ then $F(T)\le F(S)$.

*Proof.* Run an optimal tree for $S$ on $T$. At every node, the rays obtained from $T$ form a subset of those obtained from $S$, because the children of a ray do not depend on the other rays. A leaf for $S$ has pairwise orthogonal rays, hence so does the subset. Leaves that receive no ray of $T$ contribute nothing. $\square$

**Code lists.** For $w\in\mathbb F_2^m$ let $\psi_w=\bigotimes_q\psi_{w,q}$, with $\psi_{w,q}=|{+}\rangle$ if $w_q=1$ and $|0\rangle$ if $w_q=0$. For $C\subseteq\mathbb F_2^m$ let $S_C=\{\psi_w:w\in C\}$; distinct words give distinct rays. Then $\langle\psi_w,\psi_v\rangle=2^{-|w\oplus v|/2}>0$, so a node carrying $S_C$ with $|C|\ge2$ is not a leaf. For a qubit $q$ write $C\setminus q$ for $C$ punctured at $q$ (delete coordinate $q$; equal words merge), and $C_b=\{w\in C:w_q=b\}$.

**Lemma 2 (children).** Splitting $S_C$ at $(q,P)$ gives the children
- $P=Z$: $S_{C\setminus q}$ and $S_{C_1\setminus q}$, since $\langle0|0\rangle=1$, $\langle0|{+}\rangle=\langle1|{+}\rangle=2^{-1/2}$, $\langle1|0\rangle=0$;
- $P=X$: $S_{C\setminus q}$ and $S_{C_0\setminus q}$, since $\langle{+}|{+}\rangle=1$, $\langle{+}|0\rangle=\langle{-}|0\rangle=2^{-1/2}$, $\langle{-}|{+}\rangle=0$;
- $P=Y$: $S_{C\setminus q}$ twice, since $|\langle{\pm}i|0\rangle|=|\langle{\pm}i|{+}\rangle|=2^{-1/2}$.

The eigenstate of each split is a scalar on qubit $q$, so the restricted product is $\psi_{w\setminus q}$ up to a nonzero scalar. With $F(\emptyset)=0$ and Lemma 1 for the $Y$ case ($C_b\setminus q\subseteq C\setminus q$): for $|C|\ge2$ there is a qubit $q$ with
$$F(S_C)\ \ge\ F(S_{C\setminus q})+\min_bF(S_{C_b\setminus q}).\qquad(\ast)$$

**Theorem 1 (Pascal bound).** Let $C\subseteq\mathbb F_2^m$ be an affine subspace of dimension $r\ge0$. Let $\delta\ge1$ be at most the least distance between distinct words of $C$ (any $\delta\ge1$ if $r=0$). Then $F(S_C)\ge\binom{r+\delta-1}r$.

*Proof.* Induction on $m$. If $r=0$ or $\delta=1$, the bound is $1$ and $S_C\neq\emptyset$. Otherwise $r\ge1$, $\delta\ge2$, $|C|\ge2$, and $m\ge1$. Take $q$ as in $(\ast)$.
- If coordinate $q$ is constant on $C$, one $C_b$ is empty and $C\setminus q$ is affine of dimension $r$ with the same distances, on $m-1$ qubits. By induction $F(S_C)\ge\binom{r+\delta-1}r$.
- Otherwise write $C=a+L$. The functional $w\mapsto w_q$ is nonzero on $L$, so $C_0$ and $C_1$ are cosets of a hyperplane of $L$, of dimension $r-1$, and both are nonempty. Puncturing $C$ at $q$ is injective because $\delta\ge2$; $C\setminus q$ is affine of dimension $r$ with least distance at least $\delta-1$. Each $C_b$ is constant at $q$, so $C_b\setminus q$ is affine of dimension $r-1$ with least distance at least $\delta$. By induction and $(\ast)$,
$$F(S_C)\ge\binom{r+\delta-2}r+\binom{r+\delta-2}{r-1}=\binom{r+\delta-1}r.\qquad\square$$

**Theorem 2 (explicit lists).** Let $r\ge1$, $k=2^r$, $t\ge1$, and let $C$ be the simplex code repeated $t$ times: $m=t(2^r-1)$ coordinates, indexed by the nonzero $c\in\mathbb F_2^r$ each taken $t$ times, and $C=\{(x\cdot c)_{\text{coordinates}}:x\in\mathbb F_2^r\}$.
1. $C$ is linear of dimension $r$, and every nonzero word has weight $t2^{r-1}$. Hence $F(S_C)\ge\binom{r+t2^{r-1}-1}r\ge\big(t2^{r-1}/r\big)^r$ for these $k$ states on $m$ qubits. Padding with $n-m$ all-zero coordinates (letter $|0\rangle$) changes no distance, so for every $n\ge2k$ there are $k$ two-letter product states on $n$ qubits with $F\ge\big(n/(4\log_2k)\big)^{\log_2k}$.
2. Let $C^+$ be the set of prefixes of the words of $C$: for $w\in C$ with support $q_1<\dots<q_s$, the words $w^{(j)}=e_{q_1}+\dots+e_{q_j}$, $0\le j\le s$. Then $S_{C^+}$ has $k^+\le1+(2^r-1)t2^{r-1}\le2^{r-1}m+1$ states on $m$ qubits, and $F(S_{C^+})\ge\binom{r+t2^{r-1}-1}r$. Every two of its states are joined by a path in $S_{C^+}$ whose consecutive Lagrangians are at distance $1$, so the list is $\tau$-cohesive in the sense of S45300 for every $\tau\ge2$.
3. With $t=2^r$: $m<4^r$, $k^+\le8^r$, and $F(S_{C^+})\ge(4^r/(2r))^r=2^{2r^2-r\log_2(2r)}$. So for these cohesive lists $\log_2F\ge\frac29\log_2^2k^+-O(\log k^+\log\log k^+)$.

*Proof.* (1) $x\mapsto(x\cdot c)$ is linear. For $x\ne0$, exactly $2^{r-1}$ nonzero $c$ have $x\cdot c=1$, so the weight is $t2^{r-1}$; in particular the map is injective. Apply Theorem 1 with $\delta=t2^{r-1}$, and $\binom ar\ge(a/r)^r$ for $a\ge r$. For $n\ge2k$ take $t=\lfloor n/(k-1)\rfloor\ge n/(k-1)-1$; then $\delta=tk/2\ge\frac{(n-k+1)k}{2(k-1)}\ge\frac{n-k+1}2\ge\frac n4$.

(2) $C\subseteq C^+$, so Lemma 1 and part 1 give the bound. Each nonzero word contributes at most $t2^{r-1}$ new prefixes besides $0$. Conversely $k^+\ge m+1$: every coordinate is nonconstant on $C$, so it is the last $1$ of some prefix, and prefixes whose last $1$ sits at different coordinates are distinct; with the word $0$ this gives $m+1$ distinct elements of $C^+$. For product states, $L_{\psi_w}=\langle X_q\ (w_q=1),\ Z_q\ (w_q=0)\rangle$, and $D(L_{\psi_w},L_{\psi_v})=|w\oplus v|$. Consecutive prefixes differ in one coordinate, and every prefix chain starts at $0$. Let a partition of the Lagrangians have two or more classes. Connectivity gives Lagrangians $\Lambda\in P$, $\Lambda'\in P'$ in different classes at distance $1$. The pairing rank does not grow when either space shrinks, and for two Lagrangians it equals their distance (as used in S45940). So $a(K_P,K_{P'})\le a(\Lambda,\Lambda')=1<\tau$, and the partition is not $\tau$-far.

(3) $m=2^r(2^r-1)<4^r$ and $k^+\le2^{r-1}m+1\le8^r$. Also $\delta=4^r/2$, so $F\ge(4^r/(2r))^r$. Since $r\ge\frac13\log_2k^+$, $2r^2\ge\frac29\log_2^2k^+$. Since $2^r=|C|\le k^+$, $r\log_2(2r)\le\log_2k^+\log_2(2\log_2k^+)$. $\square$

**What it says.**
- Theorem 1 matches the upper bound of S43860 for $b=1$, $\sum_{i\le d_1(k)}\binom ni$ with $d_1(k)=O(\log k)$. In the worst case, orthonormal single-qubit split frames of $k$ product states have size $n^{\Theta(\log k)}$.
- The route "split frames on the logical lists, then the gluing of S45701" cannot reach HF (S43742). With $b=1$, S45701 needs frames of size at most $(2nk)^C$ on all lists of $k$ states on at most $(k-1)M\log_2(2k)$ qubits. By S45300 (each class of the merge is cohesive), only cohesive lists need framing. The lists of part 3 are $\tau$-cohesive for every $\tau\ge2$, lie on $m\le k^+-1$ qubits, and need $2^{\Omega(\log^2k^+)}$ split-frame states. So the exponent $2$ of S44100 is optimal for this method.
- It is a barrier for a method, not for the conjecture. All these lists use only the letters $|0\rangle,|{+}\rangle$, so by S44380 they are their own frames, with Gram floor at least $k^{-2}$.
- It explains the laminar attempt above: covers of the tiles from split trees cannot be polynomial on general product lists, and they do not add over orthogonal parts (section 02, Log).

**What it does not say.**
- Nothing about disjoint tile covers that do not come from a split tree, or about orthonormal frames in general.
- Nothing about splits by Paulis on two or more qubits (the heavy splits of S45860), or about non-orthonormal frames.

**Check.** Exact optimal $Z/X$ split trees (`codebound.py`, session scratchpad, not committed) for the repeated simplex codes give $F$ against the bound: $(r,t)=(2,1)$: $7\ge3$; $(2,2)$: $19\ge10$; $(2,3)$: $37\ge21$; $(2,4)$: $61\ge36$; $(3,1)$: $57\ge20$; $(3,2)$: $323\ge120$. $Y$-splits are dominated by Lemma 1.

**Literature.** I searched for lower bounds on best-basis or decision-tree covers by Walsh packets and by product stabilizer states, and on Pauli decision trees for frames. The search found best-basis algorithms (Thiele–Villemoes) and Pauli decision trees in stabilizer testing (arXiv:2509.25790), but no lower bound of this kind.
