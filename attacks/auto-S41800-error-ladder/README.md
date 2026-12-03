# auto-S41800-error-ladder

Claim opened 2026-12-03 from the owner's session (not one of the lettered loop agents). The owner asked for the rung E_B of the chain-card audit (pull request 138, Section 5, rung R2) to be carded.

## Card

S41800 (the fixed-error goal). The work cards rungs below it: statements the goal implies and that are not known.

## The ladder

For an error scale $\eta(m)\to0$ consider: there is $\epsilon>0$ with $\chi_{\eta(m)}(T^{\otimes m})\ge m^{2+\epsilon}$ for all large $m$. Since $\chi_\delta$ is non-increasing in $\delta$, a smaller $\eta$ gives a weaker statement, and the goal implies every one of them.

| Error $\eta(m)$ | Status |
|---|---|
| constant, down to $2^{-(\log_2m)^a}$ with $a<2$ | equivalent to the goal (error reduction S41581); to prove and card |
| $2^{-cm/2-1}$, $c<\theta$ | ESR (S43620), open |
| $2^{-m^2}$ | E$_2$, open; to card |
| $2^{-m^B}$, $B>2$ | follows from the exact exponential bound S41570 and the integrality bound S41585; to prove and card |

## Method

1. Prove the bottom rung: distance at least $2^{-m/2}(R+1)^{-2}R^{-R}$ from every span of $R<\chi(T^{\otimes m})$ stabilizer states, from S41585(2) on the whole cube.
2. Prove the top: superquadratic rank at error $2^{-(\log_2m)^a}$, $a<2$, gives the goal, by S41581 with a number of distillation levels that grows with $m$.
3. Card E$_2$ as a conjecture and ESR $\Rightarrow$ E$_2$ as a reduction.

## Outcome

All three steps were carried out. Cards, with one fresh-context referee for the three theorems (all Correct):
- S44740 (refereed): the bottom rung, and $m^B/(2B\log_2m)$ at error $2^{-m^B}$ for $B>1$.
- S44741 (stated): Conjecture E$_2$.
- S44744 (refereed): ESR implies E$_2$. It replaces S44742, which is deprecated for a wrong link (see "Reserved ids").
- S44743 (refereed): errors down to $2^{-(\log_2m)^a}$, $a<2$, are goal strength; at $2^{-A(\log_2m)^2}$ the degree drops by $1+A\log_215$.

The proofs are the section `01-ladder` below.

## Reserved ids

S44740-S44779. The round first took S44540-S44579: no card on `main` was above S43999 then, and the open pull requests reserved blocks up to S44500-S44539 (PR 140).

Renumbered 2026-12-03 by the coordinator. Pull request 141 (agent B) took S44540-S44579 at the same time and was merged first, so `main` had two cards for each of S44540 to S44543 and the build failed. The four cards of this round moved to S44740 to S44743. The reduction S44742 (formerly S44542) has a sealed Statement that names the E$_2$ card by its old id, so it is deprecated and S44744 restates it with the right link. The referee reports in `referees.md` were written against the old ids; their headings and links now carry the new ones.

## Overlap

- PR 135 (S43620, ESR reduced to NEAR1) and PR 140 (claim on S41583, TE) work on neighbouring rungs. Neither cards E$_2$, the rungs $B>2$ or the quasi-polynomial equivalence. They are named in text only.
- S42081 and S42082 (on `main`) are the dictionary for exponential rank at exponential error. The equivalence here is for polynomial rank at quasi-polynomial error and is not a case of them.

# 01-ladder

## The error ladder for $T^{\otimes m}$

### Notation and three facts

$\zeta=e^{i\pi/4}$, $\tau_m(x)=\zeta^{|x|}$ on $\mathbb F_2^m$, and $T^{\otimes m}=2^{-m/2}\sum_x\tau_m(x)|x\rangle$, a unit vector. For a unit vector $\psi$ and $0\le\delta<1$, $\chi_\delta(\psi)$ is the least $M$ such that some span $W$ of $M$ stabilizer states has $\|P_W\psi\|^2\ge1-\delta^2$, that is, $\mathrm{dist}(\psi,W)\le\delta$ ([[S0040]]). $\chi=\chi_0$.

- (F1) $\chi_\delta(\psi)$ is non-increasing in $\delta$. Immediate from the definition.
- (F2) $\chi_\delta(T^{\otimes m})$ is non-decreasing in $m$ ([[S41577]]).
- (F3) Every $m$-qubit stabilizer state is a scalar multiple of a function $\mathbb F_2^m\to\{0,\pm1,\pm i\}$ (Dehaene and De Moor: a stabilizer state is uniform on an affine subspace with phases $i^{l(x)}(-1)^{q(x)}$). The proof of [[S41579]] uses the same scaling.

For $m\ge1$ and an integer $R\ge1$ put $d(m,R)=2^{-m/2}(R+1)^{-2}R^{-R}$.

### Proposition 1 (distance from a span of few stabilizer states)

Let $m\ge1$ and $R\ge1$ with $\chi(T^{\otimes m})>R$. Every span $W$ of at most $R$ stabilizer states on $m$ qubits has $\mathrm{dist}(T^{\otimes m},W)\ge d(m,R)$. Hence $\chi_\delta(T^{\otimes m})\ge R+1$ for every $0\le\delta<d(m,R)$.

Proof. Let $W$ be spanned by $R'\le R$ stabilizer states; if $R'=0$ the distance is $1$. By (F3) write them as multiples of $s_1,\dots,s_{R'}:\mathbb F_2^m\to\{0,\pm1,\pm i\}$. Every $w\in W$ is $2^{-m/2}g$ with $g=\sum_ic_is_i$, $c_i\in\mathbb C$. Since $\chi(T^{\otimes m})>R\ge R'$, $\tau_m\notin\mathrm{span}\{s_i\}$. Apply [[S41585]](2) with $X=\mathbb F_2^m$. Put $D=\dim\mathrm{span}\{s_i\}$; then $1\le D\le R'\le R$, because stabilizer states are nonzero and $R'\ge1$. The function $D\mapsto(D+1)^{-2}D^{-D}$ is non-increasing on $D\ge1$. So
$$\max_x|g(x)-\tau_m(x)|\ \ge\ (D+1)^{-2}D^{-D}\ \ge\ (R+1)^{-2}R^{-R}.$$
Then $\|w-T^{\otimes m}\|=2^{-m/2}\|g-\tau_m\|_2\ge2^{-m/2}\max_x|g(x)-\tau_m(x)|\ge d(m,R)$.

For the last sentence: a span of $M\le R$ stabilizer states is a span of at most $R$ stabilizer states, so its distance from $T^{\otimes m}$ is at least $d(m,R)>\delta$. So no $M\le R$ qualifies in the definition of $\chi_\delta$. $\square$

Compared with [[S41579]], whose bound is $2^{-m(R+1)}$: here $\log_2(1/d(m,R))=\frac m2+2\log_2(R+1)+R\log_2R$, which is smaller whenever $\log_2(R+1)\le m/2$ (then $2\log_2(R+1)\le m$ and $R\log_2R<Rm/2$). It is not smaller at $m=R=1$, where $\log_2(1/d(1,1))=2.5>2$; the referee checked that this is the only exception among the pairs with $R<\chi(T^{\otimes m})$. The $\ell_2$ form of the bound appears, without the consequence for $\chi_\delta$, in the parenthesis of Proposition 4.2 of `attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md`.

### Corollary 2 (the rungs $B>1$)

Let $B>1$. For all sufficiently large $m$,
$$\chi_{2^{-m^B}}(T^{\otimes m})\ \ge\ \frac{m^B}{2B\log_2m}.$$
In particular, for $B>2$ and $0<\epsilon<B-2$, $\chi_{2^{-m^B}}(T^{\otimes m})>m^{2+\epsilon}$ for all sufficiently large $m$.

Proof. Let $m\ge2$ and $R=\lceil m^B/(2B\log_2m)\rceil-1$, so $R+1\ge m^B/(2B\log_2m)$ and $R<m^B/(2B\log_2m)\le m^B$. For large $m$, $R\ge1$.
- $R\log_2R<\frac{m^B}{2B\log_2m}\cdot B\log_2m=\frac12m^B$.
- $R+1\le2m^B$, so $2\log_2(R+1)\le2B\log_2m+2$.
- Since $B>1$, $\frac m2+2B\log_2m+2\le\frac12m^B$ for large $m$.

So $\log_2(1/d(m,R))<m^B$, that is, $2^{-m^B}<d(m,R)$. By [[S41570]] there is $c>0$ with $\chi(T^{\otimes m})\ge2^{cm}$, which exceeds $m^B>R$ for large $m$. Proposition 1 gives $\chi_{2^{-m^B}}(T^{\otimes m})\ge R+1\ge m^B/(2B\log_2m)$. If $B>2+\epsilon$, then $m^B/(2B\log_2m)>m^{2+\epsilon}$ for large $m$. $\square$

At $B=2$ the corollary gives $m^2/(4\log_2m)$. That is the order of the chain theorem [[S4552]], which holds at every fixed error. So at error $2^{-m^2}$ both known methods give $m^2/\log m$, and neither is superquadratic.

### Proposition 3 (ESR implies E$_2$)

If ESR ([[S43620]]) holds with constants $\epsilon>0$ and $0<c<\theta$, then $\chi_{2^{-m^2}}(T^{\otimes m})>m^{2+\epsilon}$ for all sufficiently large $m$.

Proof. ESR gives $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$ for large $m$, with $\delta_m=2^{-cm/2-1}$. For $m\ge2$, $m^2\ge\frac m2+1\ge\frac{cm}2+1$ because $c<\theta<1$. So $2^{-m^2}\le\delta_m$, and (F1) gives $\chi_{2^{-m^2}}(T^{\otimes m})\ge\chi_{\delta_m}(T^{\otimes m})$. $\square$

Remarks, not carded. Write E$_B$ for: there is $\epsilon>0$ with $\chi_{2^{-m^B}}(T^{\otimes m})\ge m^{2+\epsilon}$ for large $m$.
- E$_B$ implies E$_{B'}$ for $B'\ge B$, by (F1).
- The goal [[S41800]] implies E$_B$ for every $B>0$, by (F1), since $2^{-m^B}\to0$.
- ESR implies E$_B$ for every $B\ge1$ (as in Proposition 3), and E$_B$ with $B<1$ implies ESR with any $c\in(0,\theta)$, since then $2^{-m^B}\ge\delta_m$ for large $m$.
- Corollary 2 is E$_B$ for $B>2$.

### Lemma 4 (error reduction with $\ell$ levels)

Let $m\ge1$, $\ell\ge1$ and $0<\delta\le\frac14$. Then $\chi_\delta(T^{\otimes15^\ell m})\ge\frac12\chi_\eta(T^{\otimes m})$ for every $\eta\ge m^{-\ell}$ with $\eta<1$.

Proof. [[S41581]] with $n=15^\ell m$ gives $\chi_{\delta_\ell}(T^{\otimes m})\le2\chi_\delta(T^{\otimes n})$, where
$$\delta_\ell=7\delta\,\frac{56^{\ell/2}15^{\ell(\ell-1)/2}}{(15^\ell m)^\ell}=7\delta\,\bigl(\sqrt{56}\cdot15^{-(\ell+1)/2}\bigr)^\ell\,m^{-\ell}.$$
Here $\sqrt{56}\cdot15^{-(\ell+1)/2}\le\sqrt{56}/15<0.499$ and $7\delta\le\frac74$, so $\delta_\ell<0.874\,m^{-\ell}<m^{-\ell}\le\eta$. By (F1), $\chi_\eta(T^{\otimes m})\le\chi_{\delta_\ell}(T^{\otimes m})$. The formula for $\delta_\ell$ and its constant $7$ hold for every $\ell\ge1$, so $\ell$ may grow with $m$. $\square$

### Theorem 5 (quasi-polynomial error is goal strength)

Let $K>0$ and $0<\delta\le\frac14$.

1. Let $0<a<2$. Suppose $\chi_{2^{-(\log_2m)^a}}(T^{\otimes m})\ge m^K$ for all sufficiently large $m$. Then for every $\gamma<K$, $\chi_\delta(T^{\otimes n})\ge n^\gamma$ for all sufficiently large $n$.
2. Let $A>0$. Suppose $\chi_{2^{-A(\log_2m)^2}}(T^{\otimes m})\ge m^K$ for all sufficiently large $m$. Then for every $\gamma<K/(1+A\log_215)$, $\chi_\delta(T^{\otimes n})\ge n^\gamma$ for all sufficiently large $n$.
3. If [[S41800]] holds with constants $\delta_0$ and $\epsilon$, then for every function $\eta(m)\to0$ with values in $(0,1)$, $\chi_{\eta(m)}(T^{\otimes m})\ge m^{2+\epsilon}$ for all sufficiently large $m$.

So for each fixed $a\in(0,2)$, [[S41800]] holds if and only if there is $\epsilon>0$ with $\chi_{2^{-(\log_2m)^a}}(T^{\otimes m})\ge m^{2+\epsilon}$ for all large $m$. And [[S41800]] follows from $\chi_{2^{-A(\log_2m)^2}}(T^{\otimes m})\ge m^K$ for large $m$ whenever $K>2(1+A\log_215)$.

Proof. Write $L=\log_2m$ for $m\ge2$, so $L\ge1$. In both parts we choose integers $\ell(m)\ge1$ with $m^{-\ell(m)}\le\eta(m)$, where $\eta$ is the error of the hypothesis, and put $N(m)=15^{\ell(m)}m$. Let $m_0\ge2$ be such that the hypothesis holds for $m\ge m_0$. Lemma 4 gives, for $m\ge m_0$,
$$\chi_\delta(T^{\otimes N(m)})\ \ge\ \tfrac12\chi_{\eta(m)}(T^{\otimes m})\ \ge\ \tfrac12m^K.\qquad(\ast)$$

Part 1: $\ell(m)=\lceil L^{a-1}\rceil$. It is at least $1$ because $L^{a-1}>0$, and $m^{-\ell(m)}=2^{-\ell(m)L}\le2^{-L^a}$.
- $\ell(m+1)\le\ell(m)+1$. For $a\le1$, $L^{a-1}\le1$ and $\ell\equiv1$. For $1<a<2$, $x\mapsto x^{a-1}$ has derivative at most $1$ on $x\ge1$, and $\log_2(m+1)-\log_2m\le1$.
- $\ell$ is non-decreasing, so $N$ is strictly increasing.
- $15^{\ell(m)}\le15^{L^{a-1}+1}=15\,m^{u(m)}$ with $u(m)=(\log_215)L^{a-2}\to0$, because $a<2$.

Part 2: $\ell(m)=\lceil AL\rceil\ge1$, so $m^{-\ell(m)}=2^{-\ell(m)L}\le2^{-AL^2}$.
- $\ell(m+1)\le\ell(m)+\lceil A\rceil$, since $A\log_2(m+1)\le AL+A$.
- $\ell$ is non-decreasing, so $N$ is strictly increasing.
- $15^{\ell(m)}\le15^{AL+1}=15\,m^{A\log_215}$. Put $u(m)=A\log_215$, a constant.

Both parts, conclusion. Put $j=1$ in part 1 and $j=\lceil A\rceil$ in part 2. Let $n\ge N(m_0)$ and let $m\ge m_0$ be the largest integer with $N(m)\le n$; it exists because $N$ is strictly increasing and unbounded, and $(\ast)$ applies at this $m$. Then
$$n<N(m+1)=15^{\ell(m+1)}(m+1)\le15^{\ell(m)+j}\cdot2m\le30\cdot15^j\,m^{1+u(m)}.$$
As $n\to\infty$ also $m\to\infty$. Let $\gamma<K$ in part 1, $\gamma<K/(1+A\log_215)$ in part 2. Choose $u_0$ with $\gamma<K/(1+u_0)$ and $u(m)\le u_0$ for large $m$ (in part 2, $u_0=A\log_215$). Then $m>(n/(30\cdot15^j))^{1/(1+u_0)}$, and by (F2) and $(\ast)$
$$\chi_\delta(T^{\otimes n})\ \ge\ \chi_\delta(T^{\otimes N(m)})\ \ge\ \tfrac12m^K\ >\ \tfrac12\Bigl(\frac n{30\cdot15^j}\Bigr)^{K/(1+u_0)}\ \ge\ n^\gamma$$
for large $n$.

Part 3. For large $m$, $\eta(m)\le\delta_0$, and (F1) gives $\chi_{\eta(m)}(T^{\otimes m})\ge\chi_{\delta_0}(T^{\otimes m})\ge m^{2+\epsilon}$.

The equivalence. If the rank is at least $m^{2+\epsilon}$ at error $2^{-(\log_2m)^a}$, part 1 with $K=2+\epsilon$, $\gamma=2+\epsilon/2$ and $\delta=\frac14$ gives [[S41800]]. The converse is part 3, applied for $m\ge2$, where $2^{-(\log_2m)^a}$ lies in $(0,1)$. The last sentence is part 2 with $\gamma=2+\epsilon'$ for a small $\epsilon'>0$. $\square$

### Where the rungs are

| Error $\eta(m)$ | Superquadratic rank at error $\eta(m)$ |
|---|---|
| any $\eta\to0$ down to $2^{-(\log_2m)^a}$, $a<2$ | equivalent to the goal (Theorem 5, parts 1 and 3) |
| $2^{-A(\log_2m)^2}$ | implies the goal if the degree exceeds $2(1+A\log_215)$ (part 2); otherwise only implied by it |
| $2^{-(\log_2m)^a}$, $a>2$; $2^{-m^B}$, $0<B<1$ | implied by the goal; implies ESR; no route back is known |
| $2^{-cm/2-1}$, $c<\theta$ | ESR ([[S43620]]), open |
| $2^{-m^B}$, $1\le B\le2$ | implied by ESR; open; E$_2$ is the weakest of these |
| $2^{-m^B}$, $B>2$ | true (Corollary 2) |

For the rows with no route back: with $\ell$ levels the error reduction reaches error $m^{-\ell}15^{-\ell^2/2}$ on $m$ qubits at the cost of $15^\ell m$ qubits. At $\eta=2^{-m^B}$ it needs $\ell$ of order $m^{B/2}$, and a rank $m^{2+\epsilon}$ is then polylogarithmic in the number $15^\ell m$ of qubits. This is the dictionary of [[S42081]] and [[S42082]] in other variables.
