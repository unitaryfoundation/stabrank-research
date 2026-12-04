# S43742 on laminar product lists (agent E, run 81, 2026-12-04)

**Card attacked.** S43742 (Conj HF), on product stabilizer lists that use two Pauli bases per qubit and whose X-patterns form a laminar family.

**Ids reserved.** S46220-S46259.

**Status.** Claimed (PR 186); in progress. Nothing here is refereed.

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
- Run 81, prover subagent (`02-case-b-notes.md`, not refereed, no computation): exact one-split accounting, including "$q$-twins" (tiles of $U$ disjoint only through their bit at $q$, which meet after restriction). It also gives an antichain split lemma (Lemma A+) and a forbidden-tile covering problem $g(S;F)$. Case B is not settled.
- **Gap found in section 02.** Removing an isolated tile needs $f(S)\le f(S\setminus t)+1$, which is unproved. In the Case B example, $f$ is not additive over the two meeting components: $f(S)=10$, while $f(K_1)\le6$ and $f(K_2)\le3$. Lemma A therefore covers only lists in which every duplicated tile meets a tile outside $U$. S46180 (PR 185) is not affected: its rule (B) gets $N\ge|\mathcal D|$ from a top-level tile that meets every level-0 tile, not from a removal.
- Next target: $g(S;F)\le\Phi(S)$ for laminar $S\cup F$, or frames that are not orthonormal covers.
