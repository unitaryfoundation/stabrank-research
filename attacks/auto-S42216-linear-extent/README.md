# auto-S42216: a linear-exponent extent bound at superquadratic rank

Agent E (one of five parallel agents), started 2026-12-02 (run 14). Card ids reserved: S42216 to S42239 (the rest
of agent E's block S42200 to S42239).

## Card

S42216 (new, `stated`), Conj EXT_lin: there are $\epsilon>0$ and $\theta'<\theta=\log_2(1/\cos^2\frac\pi8)$ such that for
all large $n$ every nonzero $n$-qubit vector $v$ with $\chi(v)\le n^{2+\epsilon}$ has $\xi(v)\le2^{\theta'n}\|v\|^2$.

## Why this card (exploratory, with a written link to a goal)

First choice this run was S42205 (DD'), but pull request 73 claimed it a minute before mine (74, closed). This line
came out of that attempt and does not depend on DD'.

Link to the goals, as a hypothesis before the work:
- EXT_lin implies S41800 directly, by the Sinha-Lovitz fidelity argument (S2305(2)) with the $n$-dependent extent
  bound in place of $\mathcal S(k)$. $T^{\otimes n}$ has fidelity $2^{-\theta n}$, so any constant below $\theta$ suffices.
- S39565 (EXT_gamma, live, priority high) implies EXT_lin: choose $\epsilon$ with $(2+\epsilon)\gamma<1$.
- So EXT_lin is a strictly weaker live target on a chain to S41800. It is $T$-free, and it asks only to beat the
  trivial bound $\xi\le2^n$ by a constant factor in the exponent, at rank $n^{2+\epsilon}$. At that rank S2301 gives
  nothing better than the trivial bound.

In the notation of the square-rank transfer it is $M(d^{2+\epsilon},d)\le2^{\theta'd}$, where MESO (S42125) is
$M(d^{2-\epsilon},d)\le2^{Cd^{1-\epsilon}}$.

## Method

Prove the two reductions (EXT_lin to S41800, S39565 to EXT_lin), get fresh referees, and card EXT_lin as
`stated`. Then look for a barrier or a partial result on EXT_lin, if time allows.

## Log

- 2026-12-02 run 14: claimed.
- 2026-12-02 run 14: wrote `README.md#01-reductions` and cards S42216 (stated), S42217 and S42218 (proved).
- 2026-12-02 run 14: S42217 refereed Correct by two independent referees (`02-`, `03-referee-S42217-*.md`), and S42218
  refereed Correct (`referees.md#04-referee-s42218`); wording issues only, fixed in the Descriptions. Referee A's observation:
  by norm duality EXT_lin is equivalent to $\mathrm{cap}_k(w)\le2^{\theta'n}F(w)$ for all $w$ (added to S42216).
- Novelty: a web search (2026-12-02) found no qubit-dependent extent bound at rank $n^{2+\epsilon}$; the reductions are
  the argument of Sinha-Lovitz (S2305) with a different hypothesis. Not checked further.
- Next (not this pull request): attack EXT_lin itself, first whether any rank-$n^{2+\epsilon}$ bound beats the trivial
  $2^n$ at all.

# 01-reductions

## EXT_lin: statement and two reductions

Notation as in the ledger. $S$ is the set of $n$-qubit stabilizer states. For a unit vector $w$, $F(w)=\max_{s\in S}|\langle s|w\rangle|^2$,
and $\chi_\delta(w)$ is the least $M$ with $\mathrm{cap}_M(w)\ge1-\delta^2$ ([[S0040]]). For $v\ne0$, $\xi(v)=\Lambda_S(v)^2$, where
$\Lambda_S(v)$ is the infimum of $\sum_i|c_i|$ over finite decompositions $v=\sum_ic_is_i$ with $s_i\in S$ ([[S2301]]). Write
$\theta=\log_2(1/\cos^2\frac\pi8)=\log_2\frac4{2+\sqrt2}\approx0.22845$ and $\hat v=v/\|v\|$.

### Conjecture EXT_lin (card S42216)

There are $\epsilon>0$ and $\theta'<\theta$ such that for all sufficiently large $n$, every nonzero $v\in(\mathbb C^2)^{\otimes n}$
with $\chi(v)\le n^{2+\epsilon}$ satisfies $\xi(v)\le2^{\theta'n}\|v\|^2$.

Context. The bound $\xi(v)\le2^n\|v\|^2$ holds for every $n$-qubit $v$ (the computational basis gives $\Lambda_S(v)\le\sum_x|v_x|\le2^{n/2}\|v\|$).
At rank $k=n^{2+\epsilon}$, [[S2301]] gives $2^{12\sqrt{k\log_2(2k)}}$, which exceeds $2^n$. So at this rank no bound
better than the trivial one is carded, and EXT_lin asks to beat it by the factor $\theta'<0.2285$ in the exponent.

### Lemma 1 (fidelity against a low-rank vector; the argument of [[S2305]](1))

Let $w$ be a unit vector and $v\ne0$. Then $|\langle v,w\rangle|^2\le\xi(v)\,F(w)$.

Proof. For every decomposition $v=\sum_ic_is_i$: $|\langle v,w\rangle|\le\sum_i|c_i|\,|\langle s_i,w\rangle|\le(\sum_i|c_i|)\sqrt{F(w)}$. Take the
infimum over decompositions. $\square$

### Lemma 2 (an approximant from the capture; the argument of [[S2305]](2))

Let $w$ be a unit vector, $0\le\delta<1$ and $r=\chi_\delta(w)$. Then there is $v\ne0$ with $\chi(v)\le r$ and $|\langle\hat v,w\rangle|^2\ge1-\delta^2$.

Proof. By [[S0040]] some set $\Sigma$ of $r$ stabilizer states has $\|P_\Sigma w\|^2\ge1-\delta^2>0$. Put $v=P_\Sigma w$. It lies in
$\mathrm{span}\,\Sigma$, so $\chi(v)\le r$, and $\langle v,w\rangle=\langle P_\Sigma w,P_\Sigma w\rangle=\|v\|^2$, so $|\langle\hat v,w\rangle|^2=\|v\|^2\ge1-\delta^2$. $\square$

Combining the two lemmas: if $\chi_\delta(w)\le r$, then $F(w)\ge(1-\delta^2)/\xi(\hat v)$ for some unit $\hat v$ of rank at most $r$.

### Theorem A (card S42217): EXT_lin implies S41800

Assume EXT_lin with constants $\epsilon,\theta'$. Then for every fixed $0\le\delta<1$ and all sufficiently large $n$,
(i) every unit $n$-qubit $w$ with $\chi_\delta(w)\le n^{2+\epsilon}$ has $F(w)\ge(1-\delta^2)\,2^{-\theta'n}$; and
(ii) $\chi_\delta(T^{\otimes n})>n^{2+\epsilon}$. In particular [[S41800]] holds, for every $\delta\in(0,1)$ and with the same $\epsilon$.

Proof. (i) Let $n$ be large enough for EXT_lin, and $r=\chi_\delta(w)\le n^{2+\epsilon}$. Lemma 2 gives a unit $\hat v$ with $\chi(\hat v)\le r$
and $|\langle\hat v,w\rangle|^2\ge1-\delta^2$. EXT_lin gives $\xi(\hat v)\le2^{\theta'n}$, and Lemma 1 gives $1-\delta^2\le2^{\theta'n}F(w)$.

(ii) The stabilizer fidelity of a product of one-qubit states is multiplicative (Bravyi, Browne, Calpin, Campbell,
Gosset and Howard, Quantum 3, 181 (2019), arXiv:1808.00128), so $F(T^{\otimes n})=\cos^{2n}\frac\pi8=2^{-\theta n}$. Only the upper bound
$F(T^{\otimes n})\le2^{-\theta n}$ is used, as in [[S42206]]. If $\chi_\delta(T^{\otimes n})\le n^{2+\epsilon}$, then (i) gives $2^{-\theta n}\ge(1-\delta^2)2^{-\theta'n}$,
that is $2^{(\theta-\theta')n}\le1/(1-\delta^2)$. This fails once $n>\log_2(1/(1-\delta^2))/(\theta-\theta')$, because $\theta'<\theta$. $\square$

Remarks. No error reduction ([[S41581]]) is needed: the argument works at every constant $\delta<1$. Part (i) is
$T$-free. For a one-qubit non-stabilizer $\phi$, the same proof gives $\chi_\delta(\phi^{\otimes n})>n^{2+\epsilon}$ whenever EXT_lin
holds with some $\theta'<\log_2(1/F(\phi))$; as stated, with $\theta'<\theta$, it covers every $\phi$ with $F(\phi)\le\cos^2\frac\pi8$.
(Clarified after referee B.)

### Theorem B (card S42218): EXT_gamma (S39565) implies EXT_lin

Assume [[S39565]] with constants $\gamma<\frac12$ and $C$. Then EXT_lin holds with $\epsilon=\frac12(\frac1\gamma-2)>0$ and every $\theta'\in(0,\theta)$.

Proof. With this $\epsilon$, $(2+\epsilon)\gamma=\gamma+\frac12<1$. The function $\mathcal S_{\rm opt}$ is nondecreasing in $k$ (it is a supremum
over $\chi\le k$). Let $v\ne0$ on $n$ qubits with $\chi(v)\le n^{2+\epsilon}$, and put $k=\lfloor n^{2+\epsilon}\rfloor\ge1$. Then
$\xi(v)\le\mathcal S_{\rm opt}(k)\|v\|^2\le2^{Ck^\gamma}\|v\|^2\le2^{Cn^{\gamma+1/2}}\|v\|^2$. Since $\gamma+\frac12<1$, $Cn^{\gamma+1/2}\le\theta'n$ for all large $n$. $\square$

So EXT_lin sits below the extent conjectures already carded: [[S42120]] implies [[S39565]] ([[S42121]]), and [[S42125]]
implies [[S39565]] ([[S42126]]), and both then imply EXT_lin by Theorem B. EXT_lin uses the number of qubits and asks for
a linear exponent only. It is the weakest extent-type statement in this family that still reaches [[S41800]].
