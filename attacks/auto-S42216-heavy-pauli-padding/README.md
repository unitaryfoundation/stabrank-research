# auto-S42216-heavy-pauli-padding

Claim opened 2026-12-03 from the owner's session (not one of the lettered loop agents).

## Card

S42216 (Conj EXT_lin). It reaches the goal S41800 through S42217 (refereed). The work also bears on S42120 (Q, polynomial rank-extent), which implies S42216 through S42121 and S42218.

## Why

The audit `attacks/audit-2026-12-03-chain-cards/README.md` (same pull request) found that the attempts on S39565, S42125, S42216, S42900 and S4581 stall at the same place: lists of stabilizer states in which no Pauli fixes a constant fraction of the members. It proposed a dichotomy conjecture HP, "every list has a Pauli fixing a fraction $\alpha$ of its members, or its span has polynomial extent", and an induction on the number of qubits that derives EXT_lin from HP by the syndrome split of `attacks/auto-S42216-n-aware-conditioning/README.md#01-halving`.

The owner asked for HP to be carded with a referee.

## Method

1. Before carding HP, test whether it is weaker than S42120. The test: enlarge a list by generic stabilizer states. This cannot lower the span extent, and it may remove every heavy Pauli.
2. If the test shows HP is equivalent to S42120, card the equivalence as a barrier and do not card HP.
3. If not, card HP, the single-Pauli syndrome split, and the reduction HP $\Rightarrow$ EXT_lin.

## Reserved ids

S44420-S44459. No card on `main` has an id above S43999. The open pull requests reserve blocks up to S44380-S44419 (PR 137).

## Overlap

- PR 134 (open) claims S43380 (MC) and shows that MC is equivalent to a capture bound with no Pauli in it. This round does not touch S43380.
- PR 127 (open) states a capture-side case split, SYN_16. It is named in text only.

## Outcome

The test in step 1 succeeded: HP is equivalent to a positive answer to S42120 (S44421, part 3). HP was not carded. Carded instead, both refereed:
- S44420: flat lists exist, and every list can be padded to a flat one.
- S44421: bounds on monotone quantities for flat lists transfer to all lists; HP is equivalent to S42120; EXT_lin may assume a flat list.

The proof is the section `01-padding` below. The audit was corrected in the same pull request.

# 01-padding

## Padding removes heavy Paulis

All states are unit vectors. A *list* is a finite sequence of $n$-qubit stabilizer states; $|L|$ is its length. Notation of [[S2301]] and [[S42120]]: $\xi$ is the stabilizer extent, $\chi$ the stabilizer rank, $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:\chi(v)\le k\}$ over all $n\ge1$.

### Definitions

- A Hermitian Pauli $P\ne\pm I$ *fixes $s$ up to sign* if $Ps=\pm s$, that is, $P$ or $-P$ lies in the stabilizer group of $s$.
- $h(L)=\max_{P\ne\pm I}\#\{i:Ps_i=\pm s_i\}$, the largest number of members one Pauli fixes up to sign.
- For $0<\alpha\le1$ and $0<c\le1$, a list $L$ is *$(\alpha,c)$-flat* if $h(L)<\alpha|L|^c$. With $c=1$: no Pauli fixes a fraction $\alpha$ of the members.
- $S(L)=\sup\{\xi(v)/\|v\|^2:0\ne v\in\mathrm{span}\,L\}$, the span extent.
- $M_{\alpha,c}(t)=\lceil((t+4)/\alpha)^{1/c}\rceil$. It is nondecreasing in $t$ and at least $t+4\ge5$.

### Lemma 1 (one Pauli, a uniform stabilizer state)

Let $n\ge1$ and let $P\ne\pm I$ be a Hermitian $n$-qubit Pauli. Among the $n$-qubit stabilizer states, the fraction fixed by $P$ up to sign is exactly $1/(2^n+1)$.

Proof. Stabilizer states correspond to pairs (Lagrangian subspace $\Lambda\subset\mathbb F_2^{2n}$, sign character on $\Lambda$), and each Lagrangian carries $2^n$ states. The Pauli $P$ has a nonzero symplectic vector $p$, and $Ps=\pm s$ exactly when $p\in\Lambda(s)$. The Lagrangians containing $p$ are in bijection with the Lagrangians of the $(2n-2)$-dimensional symplectic space $p^\perp/p$. A symplectic space of dimension $2m$ has $\prod_{i=1}^m(2^i+1)$ Lagrangians. The fraction is therefore $\prod_{i=1}^{n-1}(2^i+1)/\prod_{i=1}^n(2^i+1)=1/(2^n+1)$. $\square$

### Lemma 2 (flat lists)

Let $n\ge1$ and let $M\ge1$ be an integer with $M\le2^{n/2}$. Let $E$ be a set of at most $M$ stabilizer states on $n$ qubits. There is a list $R$ of $M$ distinct $n$-qubit stabilizer states, none in $E$, with $h(R)\le4$.

Proof. The number of $n$-qubit stabilizer states is $N=2^n\prod_{i=1}^n(2^i+1)\ge2^{n(n+3)/2}$.

If $M\le4$, any $M$ distinct states outside $E$ will do, and $N-|E|\ge M$ holds: $N=6$ for $n=1$ (then $M=1$), $N=60$ for $n=2$, and $N\ge1080$ for $n\ge3$.

Let $M\ge5$, so $n\ge5$. Draw $r_1,\dots,r_M$ independently and uniformly from the stabilizer states.
- Fix a Pauli $P\ne\pm I$ up to sign and five indices. By Lemma 1 and independence, $P$ fixes all five up to sign with probability $(2^n+1)^{-5}$. There are $4^n-1$ such Paulis up to sign and $\binom M5$ index sets. So
$$\Pr[h(R)\ge5]\le(4^n-1)\binom M5(2^n+1)^{-5}<\frac{4^nM^5}{120\cdot2^{5n}}\le\frac{2^{2n+5n/2-5n}}{120}=\frac{2^{-n/2}}{120}.$$
- Some $r_j$ lies in $E$ or equals another $r_i$ with probability at most $(M|E|+\binom M2)/N\le\frac32M^2/N\le\frac32\,2^{n-n(n+3)/2}=\frac32\,2^{-n(n+1)/2}$.

Both bounds decrease in $n$, and at $n=5$ they sum to less than $0.002$. So some outcome has $h(R)\le4$, distinct members, and no member in $E$. $\square$

### Theorem 3 (padding)

Let $0<\alpha\le1$, $0<c\le1$, and let $L'$ be a list of $t\ge1$ stabilizer states on $n\ge1$ qubits with $M_{\alpha,c}(t)\le2^{n/2}$. Then $L'$ is an initial segment of an $(\alpha,c)$-flat list $L$ of $t+M_{\alpha,c}(t)$ stabilizer states on the same $n$ qubits. The added members are distinct and are not members of $L'$.

Proof. Put $M=M_{\alpha,c}(t)\ge t+4\ge5$, so $n\ge5$ and only the case $M\ge5$ of Lemma 2 is used here. Take $R$ from Lemma 2 with $E$ the set of members of $L'$, and let $L$ be $L'$ followed by $R$. A Pauli $P\ne\pm I$ fixes up to sign at most $t$ members of $L'$ and at most $4$ of $R$, so $h(L)\le t+4$. Since $M\ge((t+4)/\alpha)^{1/c}$ we have $\alpha M^c\ge t+4$, and $|L|=t+M>M$ gives $\alpha|L|^c>\alpha M^c\ge t+4\ge h(L)$. $\square$

### Corollary 4 (monotone quantities)

Let $Q$ assign to every list of stabilizer states a value in $[0,\infty]$, with $Q(L')\le Q(L)$ whenever $L'$ is an initial segment of $L$ (same qubits). Let $\Phi(t,n)$ be nondecreasing in $t$. Fix $n$. If $Q(L)\le\Phi(|L|,n)$ for every $(\alpha,c)$-flat list on $n$ qubits, then $Q(L')\le\Phi(t+M_{\alpha,c}(t),n)$ for every list $L'$ of $t\ge1$ states on $n$ qubits with $M_{\alpha,c}(t)\le2^{n/2}$.

Proof. Theorem 3 and monotonicity. The statement is for each $n$ separately. $\square$

Two monotone quantities: the span extent $S(L)$, and the captured mass $\|P_{\mathrm{span}\,L}w\|^2$ of a fixed vector $w$. Both depend on the span only, and the span grows with the list.

### Corollary 5 (extent)

Let $\Phi$ be nondecreasing and suppose $S(L)\le\Phi(|L|)$ for every $(\alpha,c)$-flat list $L$, on any number of qubits. Then for all $k\ge1$
$$\mathcal S_{\rm opt}(k)\le\max\bigl(\Phi(k+M_{\alpha,c}(k)),\ M_{\alpha,c}(k)^2\bigr).$$

Proof. Let $v\ne0$ on $n$ qubits with $\chi(v)\le k$, so $v\in\mathrm{span}\,L'$ for a list $L'$ of $t=\chi(v)$ states, $1\le t\le k$. Write $M=M_{\alpha,c}(t)\le M_{\alpha,c}(k)$.
- If $M>2^{n/2}$: expanding $v=\sum_xv_x|x\rangle$ in the computational basis gives $\xi(v)\le(\sum_x|v_x|)^2\le2^n\|v\|^2<M^2\|v\|^2$.
- If $M\le2^{n/2}$: by Corollary 4 with $Q=S$, $\xi(v)/\|v\|^2\le S(L')\le\Phi(t+M)\le\Phi(k+M_{\alpha,c}(k))$. $\square$

### Corollary 6 (HP is equivalent to S42120)

For $0<\alpha\le1$, $A\ge1$, $B\ge0$ let HP$(\alpha,A,B)$ be: every list $L$ of $t\ge1$ stabilizer states, on any number $n\ge1$ of qubits, has $h(L)\ge\alpha t$ or $S(L)\le At^B$.

1. If $\mathcal S_{\rm opt}(k)\le Ak^C$ for all $k$, then HP$(\alpha,A,C)$ holds for every $\alpha$.
2. If HP$(\alpha,A,B)$ holds, then $\mathcal S_{\rm opt}(k)\le A'k^{\max(B,2)}$ for all $k\ge1$, with $A'=\max(A(7/\alpha)^B,36/\alpha^2)$.

So "HP$(\alpha,A,B)$ holds for some $\alpha,A,B$" is equivalent to a positive answer to [[S42120]].

Proof. (1) Every $v\in\mathrm{span}\,L$ has $\chi(v)\le t$, so $S(L)\le\mathcal S_{\rm opt}(t)\le At^C$. (2) HP$(\alpha,A,B)$ says $S(L)\le A|L|^B$ for every $(\alpha,1)$-flat list. Apply Corollary 5 with $c=1$ and $\Phi(t)=At^B$. For $k\ge1$ and $\alpha\le1$: $M_{\alpha,1}(k)\le(k+4)/\alpha+1\le6k/\alpha$ and $k+M_{\alpha,1}(k)\le7k/\alpha$. Hence $\mathcal S_{\rm opt}(k)\le\max(A(7k/\alpha)^B,36k^2/\alpha^2)\le A'k^{\max(B,2)}$. $\square$

The same holds with the threshold $\alpha t^c$ in place of $\alpha t$, for any fixed $c\in(0,1]$: the degree becomes $\max(B,2)/c$.

### Corollary 7 (EXT_lin may assume a flat list)

Let $\theta'>0$, $\epsilon>0$, $0<\alpha\le1$. Suppose that for all large $n$ every $(\alpha,1)$-flat list $L$ of at most $n^{2+\epsilon}$ stabilizer states on $n$ qubits has $S(L)\le2^{\theta'n}$. Then for every $\epsilon'\in(0,\epsilon)$ and all large $n$, every $v\ne0$ on $n$ qubits with $\chi(v)\le n^{2+\epsilon'}$ has $\xi(v)\le2^{\theta'n}\|v\|^2$. That is EXT_lin ([[S42216]]) with $(\epsilon',\theta')$ when $\theta'<\theta$.

Proof. Let $v\in\mathrm{span}\,L'$ with $|L'|=t\le n^{2+\epsilon'}$. Then $t+M_{\alpha,1}(t)\le7t/\alpha\le n^{2+\epsilon}$ and $M_{\alpha,1}(t)\le6t/\alpha\le2^{n/2}$ for large $n$. Corollary 4 with $Q=S$ and $\Phi(t,n)=2^{\theta'n}$ for $t\le n^{2+\epsilon}$, $\Phi=\infty$ otherwise. $\square$

### What this says about the audit's proposal

The audit proposed HP as a weakening of [[S42120]] and derived EXT_lin from it by an induction on the number of qubits. The induction is correct, but Corollary 6 shows the hypothesis is not weaker: HP is S42120 with other constants. A list can be enlarged by $O(t/\alpha)$ generic stabilizer states. The span extent cannot go down, and no Pauli is heavy any more. So the leaf branch of HP already has to cover every list.

The same argument applies to every dichotomy of the form "a Pauli fixes at least $\alpha t^c$ members, or $Q(L)\le\Phi$", when $Q$ is monotone under enlarging the list. The Pauli branch is empty after padding.

Not covered:
- A dichotomy whose second branch is not monotone under enlarging the list.
- A dichotomy stated for the rank-attaining decompositions of one vector. Padding changes the vector, and nothing here controls the rank-attaining decompositions of the new one.
- Thresholds below every power of $t$, such as $\log t$ members. The padding would then need more than polynomially many states.
- Statements about a hereditary class of lists, such as [[S43900]] (bounded block entanglement). Padding leaves the class.

Remark (MC). PR 134 (open, not on `main`) finds the same collapse for Conjecture MC ([[S43380]]) by a different argument: the Pauli in MC carries no information beyond a capture bound. Corollary 4 with the captured mass gives a second reason for statements of that shape.
