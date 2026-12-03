# auto-S45660: the least exponent of BWX

Agent B, run 57, 2026-12-03. Ids S45660-S45699 (above PR 171's block S45620-S45659).

## Claim

**Card.** S45660 (new, exploratory): Q BWX_exp. Let $C^*$ be the infimum of the exponents $C$ for which BWX ([[S45100]]) holds with some constant $A$ ($C^*=\infty$ if BWX fails). Is $C^*\le4$?

**Why not S45100 itself.** S45100 is claimed by PR 164 (my run 52, ready, unmerged). This run edits neither S45100 nor PR 164's cards.

**Link to the goals (hypothesis).**
- [[S45103]] (refereed) turns BWX$(A,C)$ into a rank-extent bound of degree $C-1$. That gives EXT_3 ([[S43110]]) when $C\le4$, and S43105 when $C\le4.2635$.
- Any finite $C$ gives S41800 through [[S45102]].
- So $C^*$ decides whether the Barnes–Wall route can reach the second goal.
- Known lower bounds: $C^*\ge1+\log_2(12/5)=2.263$ ([[S42214]] with S45103), and $2.5$ in PRs 164 and 167 (unmerged).

**Method.**
- Enumerate the short vectors of $L_n$ for $n\le3$, by the recursion of [[S45101]] and a Möbius membership test (`bw_short.py`).
- Compute their extent by SOCP.
- Raise the best one to tensor powers. Extent is multiplicative on products of states of at most three qubits (Bravyi, Browne, Calpin, Campbell, Gosset, Howard, arXiv:1808.00128, Prop. 1, as used in S42214).

## 01-floor

Conventions. $\omega=e^{i\pi/4}$, $\varphi=1+i=\sqrt2\,\omega$, $|{+i}\rangle=(|0\rangle+i|1\rangle)/\sqrt2$, $S={\rm diag}(1,i)$. $L_n$ is the lattice of [[S45101]]: $L_0=\mathbb Z[i]$ and $L_n=\{(a,a+\varphi c)/\sqrt2:a,c\in L_{n-1}\}$, where $(a,w)$ lists the components with first bit 0, then 1. $\xi$ is the extent of [[S2301]].

**Lemma 1 (tensor products).** Each $L_m$ is closed under addition (it is a lattice, [[S45101]](1); directly, the recursion is additive in $(a,c)$) and a $\mathbb Z[i]$-module. If $b\in L_n$ and $b'\in L_m$, then $b\otimes b'\in L_{n+m}$, with the qubits of $b$ first.

*Proof.* The module property follows by induction on $m$, from $i(a,a+\varphi c)/\sqrt2=(ia,ia+\varphi(ic))/\sqrt2$. For the tensor product, induct on $n$. The case $n=0$ is the module property. For $n\ge1$ write $b=(a,a+\varphi c)/\sqrt2$ with $a,c\in L_{n-1}$. Then $b\otimes b'=(a\otimes b',\,a\otimes b'+\varphi\,c\otimes b')/\sqrt2$, and $a\otimes b',c\otimes b'\in L_{n-1+m}$ by induction. $\square$

**Lemma 2 (small members).**
1. $\sqrt2|0\rangle\in L_1$, with $a=2$, $c=-(1-i)$.
2. $|{+i}\rangle\in L_1$, with $a=1$, $c=i$.
3. $|00\rangle\in L_2$, with $a=\sqrt2|0\rangle$ and $c=-(1-i)|0\rangle/\sqrt2\in L_1$ (itself with $a=-(1-i)$, $c=-i$).
4. $\varphi|00\rangle\in L_2$, by the module property.

Each item is checked by $a$ equal to the first half times $\sqrt2$ and $a+\varphi c$ equal to the second half times $\sqrt2$.

**Lemma 3 (the vector).** Put $b_*=i\,|{+i}\rangle^{\otimes3}-\omega|000\rangle$ and $v_*=|000\rangle+e^{3\pi i/4}|{+}{+}{+}\rangle$, the vector of [[S42214]]. Then:
1. $b_*\in L_3$;
2. $b_*=-\omega\,S^{\otimes3}\,\overline{v_*}$, the bar denoting complex conjugation in the computational basis;
3. $\|b_*\|^2=3/2$.

*Proof.* (1) Split on the first qubit, $b_*=(u,w)/\sqrt2$. The entries of $|{+i}\rangle^{\otimes k}$ are $2^{-k/2}i^{|y|}$, so
- $u=i|{+i}\rangle^{\otimes2}-\varphi|00\rangle$;
- $w=i\cdot i\,|{+i}\rangle^{\otimes2}=-|{+i}\rangle^{\otimes2}$.

Here $u\in L_2$ by Lemmas 1 and 2. Also $(w-u)/\varphi=(-(1+i)|{+i}\rangle^{\otimes2}+\varphi|00\rangle)/\varphi=|00\rangle-|{+i}\rangle^{\otimes2}\in L_2$. So $b_*\in L_3$.

(2) We have $\overline{v_*}=|000\rangle+\omega^{-3}|{+}{+}{+}\rangle$ and $S|{+}\rangle=|{+i}\rangle$. So $-\omega S^{\otimes3}\overline{v_*}=-\omega|000\rangle-\omega^{-2}|{+i}\rangle^{\otimes3}=-\omega|000\rangle+i|{+i}\rangle^{\otimes3}$.

(3) By (2), $\|b_*\|=\|v_*\|$. Directly, $\|v_*\|^2=2+2\,\mathrm{Re}(e^{3\pi i/4}2^{-3/2})=2-\tfrac12$. $\square$

## 02-theorem

**Theorem 4 (S45661).** Let $b_*$ be as in Lemma 3. For every $m\ge1$:
- $b_*^{\otimes m}\in L_{3m}$;
- $\|b_*^{\otimes m}\|^2=(3/2)^m$;
- $\xi(b_*^{\otimes m})=(18/5)^m$.

Consequently, if BWX ([[S45100]]) holds with constants $(A,C)$, then $C\ge\log(18/5)/\log(3/2)=3.1591\ldots$. In the notation of S45660, $C^*\ge3.1591\ldots$.

*Proof.*
- Membership: Lemma 3(1) and Lemma 1, applied $m-1$ times.
- Norm: norms multiply under tensor products.
- Extent of one factor:
  - $\xi$ is invariant under Clifford unitaries such as $S^{\otimes3}$, which permute the stabilizer states.
  - $\xi$ is invariant under complex conjugation in the computational basis. Conjugation maps stabilizer states to stabilizer states, since it conjugates every Pauli stabilizer group to another Pauli group: $\overline{X}=X$, $\overline{Z}=Z$, $\overline{Y}=-Y$.
  - $\xi(\lambda v)=|\lambda|^2\xi(v)$.
  - So Lemma 3(2) and [[S42214]] give $\xi(b_*)=\xi(v_*)=\frac{12}5\|v_*\|^2=\frac{12}5\cdot\frac32=\frac{18}5$.
- Extent of the power: $b_*$ is a three-qubit vector, and extent is multiplicative on tensor products of states on at most three qubits each (arXiv:1808.00128, Prop. 1, the citation of S42214, checked by its referee). Scaling by $\|b_*\|^m$ does not affect this. So $\xi(b_*^{\otimes m})=(18/5)^m$.
- Exponent: BWX$(A,C)$ gives $(18/5)^m\le A(3/2)^{mC}$ for every $m$. Take logarithms, divide by $m$ and let $m\to\infty$. $\square$

**Remarks.**
- With [[S45103]], the Barnes–Wall route reaches EXT_3 ([[S43110]]) only if BWX holds with some $C\in[3.159,4]$, and S43105 only with $C\in[3.159,4.2635]$. Before this, the windows started at $2.263$ (on `main`) or $2.5$ (PRs 164, 167).
- Conditional on PR 171 (S45620 and S45622, not on `main`): $b_*$ is flat in the sense used there, since $\|b_*\|<\sqrt2$, and with S45622 the same floor applies to BWX_flat.
- Within $n\le3$ and $\|b\|^2\le2$, no single vector does better (computation in the Log, one extent per fingerprint class). For $\|b\|^2\ge2$, a better vector would need $\xi/\|b\|^2>2^{2.159}=4.47$, a three-qubit unit vector of extent above $4.47$. We know of none (the largest we know is $12/5$), but the trivial bound $\xi\le2^3=8$ does not rule out the window $(4.47,8]$.
- The norm-1 vectors of $L_n$, $n\le3$, are exactly the unit multiples of stabilizer states. By [[S45101]](3) each stabilizer state has a phase in $L_n$, and its four $\mathbb Z[i]$-unit multiples have norm 1. The computed shells have $240$ and $4320$ vectors ($24$ for $n=1$ is the $D_4$ kissing number), which is $4\times$ the number of stabilizer states, so there are no others. This rests on the computation.
- This covers single vectors of $L_3$ up to $\|b\|^2\le2$, and products of lattice vectors. It does not cover lattice vectors of $L_{3m}$ that are tensor products of non-lattice factors. The obvious candidate $b_*^{\otimes2}/\varphi$ is not in $L_6$ (referee). So every factor with $\|b\|^2>1$ has a ratio $\log\xi/\log\|b\|^2$. That of a product of such vectors on at most three qubits each is a weighted mean of the factors' ratios, and cannot exceed the best one.
- The vector is the rank-2 state of S42214 seen in the lattice: its norm $3/2$ lies between the first two shells of $L_n$ normalised to minimum 1, which is what makes the exponent large.

## Log

- Run 57: claim opened.
- First computation (`bw_short.py`):
  - $n=2$, norms $\le3$: shells $240,2160,6720$; the best ratio is $\log\xi/\log\|b\|^2=1.678$.
  - $n=3$, norms $\le2$: shells $4320,61440,522720$. The shell $3/2$ is one fingerprint class, with $F=5/12$, $\xi=18/5$ and ratio $\log(18/5)/\log(3/2)=3.159$. In shell $2$ the best ratio is $\log_2(32/9)=1.830$, from $(1+i)$ times the CCZ state.
- Run 57: Theorem 4 (S45661) proved and carded. Referee next.
- Run 57: fresh referee (report 03): Correct, no required fixes; the six optional fixes are applied. Status refereed.
- Next: raise the floor with vectors on four or more qubits (no extent multiplicativity there), or attack $C^*\le4$ from above.
