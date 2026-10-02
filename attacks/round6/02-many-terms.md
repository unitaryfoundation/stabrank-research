# R2 — beyond one term per projection (Problem 8.2)

**Summary.** Problem 8.2 is answered, negatively and sharply, by an *Efficiency Principle*
(Thm 1, Proved): for any map $\Pi$ taking stabilizer states to stabilizer states or $0$, an
optimal decomposition of $\psi$ loses at most $\chi(\psi)-\chi(\Pi\psi)$ terms. Hence a
mechanism killing $\Omega(r)$ terms of every $r$-term decomposition at a cost of $O(1)$ qubits
forces $\chi(\psi_{n-c})\le(1-\eta)\chi(\psi_n)$, i.e. **exponential rank** (Cor. 2): Problem
8.2 is impossible for $W_n$, $g_n$, $D^n_2$ and every polynomial-rank family, for *all*
stabilizer-preserving maps and all codimensions at once. This is the cap for the whole
multi-projection class asked for in the brief, strictly stronger than round 4's one-term-per-step
Bell-pair adversary (W2), and it shows that for $\ket T^{\otimes n}$ a Problem-8.2 mechanism is
equivalent in strength to Bravyi--Gosset, not a cheap route to it. The scale-free replacement is
**Theorem 8 / Cor. 8.1 (Proved): a family of fractional qubit cost $\epsilon$ and kill fraction
$\eta$ proves exactly $\chi=\Omega(n^{\alpha})$, $\alpha=\ln(1-\eta)/\ln(1-\epsilon)$, so it
beats linear if and only if $\eta>\epsilon$** -- the projection must kill a larger fraction of the
terms than the fraction of qubits it costs. On the positive side I exhibit the first genuine
many-term mechanism (Prop. 7, Proved modulo Lemma L1): the $X$-type stabilizer code on a random
$t$-subset $T$ of the qubits, $M_T=\{(a,0):\mathrm{supp}(a)\subseteq T\}$, satisfies
$(\Pi_\epsilon D^n_2)\lvert_{x_T=0}=2^{-t}(D^{n-t}_2+\lambda W_{n-t}+\gamma\delta_0)$ (cost $t$
qubits) and annihilates $\tfrac12\epsilon^4r$ terms of every pair decomposition of $D^n_2$,
$\epsilon=t/n$. It is however capped: Cor. 8.2 (any $t$-dimensional subspace of $\mathbb F_2^n$
contains at most $\binom{t+1}2$ weight-$2$ vectors) gives $\eta\le\epsilon^2<\epsilon$, so by
Cor. 8.1 the whole $X$-type-code family cannot prove better than $\Omega(n)$ for $D^n_2$
(Cor. 8.3, the requested barrier theorem; numerically $\max_\epsilon\alpha=0.176$ for the actual
mechanism, $0.925$ for the best conceivable weight-$2$ capture). The single surviving loophole,
stated precisely as L3, is whether the Lagrangians of every decomposition of $\ket T^{\otimes n}$
concentrate on an isotropic subspace beyond its relative size; Fact 5 (a random Lagrangian meets a
$t$-dimensional isotropic subspace with probability $<2^{t-n}$) says nothing generic can help.

---

## 0. Target

Problem 8.2 of `writeup/wstate/main.tex`: find a target $\psi$ and a family $\mathcal F$ of
projections such that **every** $r$-term stabilizer decomposition of $\psi$ has $\Omega(r)$ terms
annihilated by some $\Pi\in\mathcal F$, while $\chi(\Pi\psi)\ge\chi(\psi')$ for a copy $\psi'$ of
$\psi$ on $n-O(1)$ qubits.

Throughout, a *stabilizer-code projection* is $\Pi^M_\epsilon=\prod_{i\le t}\Pi_{\epsilon_iQ_i}$
where $M=\langle q_1,\dots,q_t\rangle\le\mathbb F_2^{2n}$ is isotropic of dimension $t$ and
$\epsilon$ ranges over the $2^t$ consistent sign patterns (= characters of $M$ twisted by the
cocycle). It is the orthogonal projection onto a stabilizer code with $n-t$ logical qubits.
Write $L_j=L_{s_j}$ and $d_j=\dim(M\cap L_j)$.

## 1. Results

- **Thm 1 (Efficiency Principle; Proved).** For *any* map $\Pi$ sending stabilizer states to
  stabilizer states or $0$ and any target $\psi$, some optimal decomposition loses at most
  $\chi(\psi)-\chi(\Pi\psi)$ terms. Kills are bounded by the target's own rank drop.
- **Cor 2 (Problem 8.2 forces exponential rank; Proved).** A Problem-8.2 mechanism for a family
  $(\psi_n)$ with kill fraction $\eta$ and qubit cost $c$ exists only if
  $\chi(\psi_{n-c})\le(1-\eta)\chi(\psi_n)$, hence $\chi(\psi_n)\ge(1-\eta)^{-\lfloor n/c\rfloor}$
  is **exponential**. So Problem 8.2 is *impossible* for $W_n$, $g_n$, $D^n_2$ (and any
  polynomial-rank family) — this is the requested cap for the **whole** multi-projection class,
  strictly stronger than round 4's one-term-per-step Bell-pair cap (W2).
- **Thm 3 (calibration; Proved).** Killing $f(r)$ terms per $O(1)$ qubits yields exactly
  $\chi\ge$ the solution of $R'=f(R)/c$: $f(r)=\Omega(r)\Rightarrow 2^{\Omega(n)}$;
  $f(r)=r^{1-1/\alpha}\Rightarrow n^{\alpha}$; $f(r)=\omega(1)\Rightarrow\omega(n)$. So the
  round's goal ($\omega(n)$) needs only $\omega(1)$ kills per $O(1)$ qubits, a far weaker demand
  than Problem 8.2 as stated.
- **Lem 4 (averaging mechanism; Proved).** For isotropic $M$ there is a sign pattern $\epsilon$
  with $\chi(\Pi^M_\epsilon\psi)\le\sum_j2^{-d_j}$; in particular kills $\ge\lvert J_+\rvert/2$
  where $J_+=\{j:L_j\cap M\ne0\}$.
- (More below.)

## 2. Proofs

### 2.1 Theorem 1 (Efficiency Principle)

**Theorem 1 (Proved).** Let $\psi\in\mathbb C^{2^n}$ with $\chi(\psi)=r$, and let $\Pi$ be any
linear map such that $\Pi s$ is a scalar multiple of a stabilizer state or $0$ for every
stabilizer state $s$ (stabilizer-code projections, restrictions, Cliffords, partial traces on a
stabilizer factor, and all their compositions qualify). Fix any optimal decomposition
$\psi=\sum_{j\le r}c_js_j$ and let $k(\Pi)=\#\{j:\Pi s_j=0\}$. Then
$$k(\Pi)\ \le\ \chi(\psi)-\chi(\Pi\psi).$$

*Proof.* $\Pi\psi=\sum_{j\le r}c_j\,\Pi s_j=\sum_{j\notin K}c_j\,\Pi s_j$ where
$K=\{j:\Pi s_j=0\}$. Every summand on the right is a multiple of a stabilizer state, so
$\chi(\Pi\psi)\le r-\lvert K\rvert=\chi(\psi)-k(\Pi)$. $\square$

Nothing is assumed about $\Pi$ beyond stabilizer-preservation; in particular it holds for
arbitrary codimension $t$, arbitrary signs, and for products of non-commuting projections.

*Re-derivation (second pass).* Count incidences the other way: the $r-k$ surviving terms form a
stabilizer decomposition of $\Pi\psi$ of length $r-k$, and $\chi$ is by definition the minimum
length of such a decomposition, so $\chi(\Pi\psi)\le r-k$; rearrange. Same conclusion.

### 2.2 Corollary 2: Problem 8.2 forces exponential rank

**Corollary 2 (Proved).** Suppose $(\psi_n)$ is a family, $\mathcal F_n$ a family of
stabilizer-preserving maps, $\eta>0$ and $c\in\mathbb N$ are constants, such that

1. every $r$-term stabilizer decomposition of $\psi_n$ has at least $\eta r$ terms annihilated by
   some $\Pi\in\mathcal F_n$, and
2. $\chi(\Pi\psi_n)\ge\chi(\psi_{n-c})$ for every $\Pi\in\mathcal F_n$.

Then $\chi(\psi_{n-c})\le(1-\eta)\,\chi(\psi_n)$ for all $n$, hence
$$\chi(\psi_n)\ \ge\ (1-\eta)^{-\lfloor n/c\rfloor}\,\chi(\psi_{n\bmod c})\ =\ 2^{\Omega(n)}.$$

*Proof.* Apply hypothesis 1 to an optimal decomposition, $r=\chi(\psi_n)$; let $\Pi$ be the
witnessing map. Theorem 1 gives $\eta\chi(\psi_n)\le k(\Pi)\le\chi(\psi_n)-\chi(\Pi\psi_n)\le
\chi(\psi_n)-\chi(\psi_{n-c})$. Iterate. $\square$

**Consequences.**
- $\chi(W_n)=\lceil n/2\rceil$ and $\chi(g_n)=\lfloor n/2\rfloor+1$ are linear, so **no
  Problem-8.2 mechanism exists for the W state**, for *any* family of stabilizer-preserving
  maps whatsoever — not merely Pauli projections. The same holds for $D^n_2$ unless
  $\chi(D^n_2)=2^{\Omega(n)}$, which is false ($\chi(D^n_2)\le n^2/10$ by W2). So **$D^n_2$ is
  also dead** for Problem 8.2.
- This is the cap for the entire multi-projection class requested in the brief, and it is
  stronger than round 4's Bell-pair adversary in three ways: it covers products of arbitrarily
  many projections, arbitrary codimension, and arbitrary stabilizer-preserving maps; it needs no
  explicit adversary construction; and it applies to every polynomial-rank target at once.
- It also shows the two halves of Problem 8.2 are not independent: "$\Omega(r)$ kills" and
  "$O(1)$ qubits lost" can only coexist where the answer is already exponential. There is no
  free lunch: a Problem-8.2 mechanism for $\ket T^{\otimes n}$ is *equivalent in strength* to
  proving $\chi(\ket T^{\otimes n})=2^{\Omega(n)}$ (Bravyi--Gosset), not a cheap route to it.

**Sanity check against $\mathrm{sfc}$ (rule 3).** Theorem 1 and Corollary 2 are *upper* bounds on
a proof mechanism, not lower bounds on any rank, so the $\mathrm{sfc}$ caveat does not apply;
they cannot be vacuous for the reason that coefficient-blind bounds are.

### 2.3 Theorem 3: exact calibration of kill rate against the bound obtained

**Theorem 3 (Proved).** Let $f$ be increasing and suppose every $r$-term decomposition of
$\psi_n$ loses $\ge f(r)$ terms to a projection costing $c$ qubits (i.e. with
$\chi(\Pi\psi_n)\ge\chi(\psi_{n-c})$). Put $R(n)=\chi(\psi_n)$. Then Theorem 1 gives
$$R(n)\ \ge\ R(n-c)+f\big(R(n-c)\big),$$
and this is *both* what the method proves and a necessary condition on the truth. The continuous
form $R'=f(R)/c$ integrates to:

| kill rate $f(r)$ | bound obtained | comment |
|---|---|---|
| $1$ | $R=n/c$ | the present method (Lemma sep) |
| $\omega(1)$ | $\omega(n)$ | **the round's goal needs only this** |
| $r^{1-1/\alpha}$ | $R\sim(n/(\alpha c))^{\alpha}$ | $\alpha=2$ needs $f(r)=\sqrt r$ |
| $r/\log r$ | $R=2^{\Theta(\sqrt{n/c})}$ | already superpolynomial |
| $\eta r$ | $R\ge(1+\eta)^{n/c}$ | Problem 8.2 as stated |

**Corollary 3.1 (Proved; refines Cor. 2).** A mechanism with kill rate $f$ and cost $c$ on a
family with $\chi(\psi_n)=\Theta(n^\alpha)$ forces $f(r)=O(r^{1-1/\alpha})$. Hence:

- $W_n,g_n$ ($\alpha=1$): $f(r)=O(1)$. **Nothing beyond one term per projection is possible**,
  for any stabilizer-preserving map and any codimension. Problem 8.2 has a negative answer here.
- $D^n_2$: literal Problem 8.2 ($f=\eta r$) is impossible since $\chi(D^n_2)\le n^2/10$; but
  $f(r)=\Theta(\sqrt r)$ is *exactly* consistent with $\chi(D^n_2)=\Theta(n^2)$, and would prove
  it (and hence Conjecture H on this family, W2). **This is the sharp thing to aim at for
  $D^n_2$: kill $\sqrt r$ terms per $O(1)$ qubits, not $\Omega(r)$.**
- $D^n_k$ fixed $k$: target $f(r)=r^{1-1/k}$.
- $\ket T^{\otimes n}$: no barrier at any rate up to $f(r)=\eta r$.

This reframing is, I think, the main conceptual output of the route: Problem 8.2 as stated is
*over*-demanding for every target in the round except $\ket T^{\otimes n}$, and for
$\ket T^{\otimes n}$ it is exactly as hard as the Bravyi--Gosset conjecture.

### 2.4 Lemma 4: the averaging mechanism (lead (b) of the brief, made precise)

**Lemma 4 (Proved).** Let $M=\langle q_1,\dots,q_t\rangle$ be isotropic of dimension $t$ and let
$\Pi_\epsilon=\prod_{i\le t}\tfrac12(1+\epsilon_iW_{q_i})$, $\epsilon\in\{\pm1\}^t$. For a
stabilizer state $s$ put $d=\dim(M\cap L_s)$. Then $\Pi_\epsilon s\ne0$ for exactly $2^{t-d}$ of
the $2^t$ sign patterns. Consequently, for $\psi=\sum_{j\le r}c_js_j$,
$$\mathbb E_\epsilon\big[\#\{j:\Pi_\epsilon s_j\ne0\}\big]=\sum_{j\le r}2^{-d_j},
\qquad\text{so some }\epsilon\text{ has }\ \chi(\Pi_\epsilon\psi)\le\sum_{j\le r}2^{-d_j}.$$
In particular, with $J_+=\{j:L_j\cap M\ne0\}$ and $J_0$ its complement, some $\epsilon$ kills at
least $\lvert J_+\rvert/2$ terms.

*Proof.* The $2^t$ sign patterns are a torsor under $\widehat M=\mathrm{Hom}(M,\{\pm1\})$, and
$\Pi_\epsilon s\ne0$ iff the pattern agrees on $M\cap L_s$ with the stabilizer character of $s$.
Restriction $\widehat M\to\widehat{M\cap L_s}$ is onto with kernel of size $2^{t-d}$, so exactly
$2^{t-d}$ patterns agree. Averaging and $\chi(\Pi_\epsilon\psi)\le\#$survivors give the rest.
(Norm check: $\sum_\epsilon\lVert\Pi_\epsilon s\rVert^2=\lVert s\rVert^2$ with $2^{t-d}$ equal
nonzero terms, consistent.) $\square$

**Lemma 4' (safe-sign version; Proved).** If $\mathcal E_{\mathrm{safe}}\subseteq\{\pm1\}^t$ is
the set of patterns for which the target bound $\chi(\Pi_\epsilon\psi)\ge\chi(\psi_{n-c})$ holds
and $\lvert\mathcal E_{\mathrm{safe}}\rvert\ge\theta2^t$, then some safe $\epsilon$ has
$\chi(\Pi_\epsilon\psi)\le\theta^{-1}\sum_j2^{-d_j}$.

So **the whole of Problem 8.2 reduces to a single combinatorial question**:

> **(Q)** For the target $\psi_n$, is there a family $\mathcal F$ of isotropic subspaces, each
> cheap for $\psi_n$ (cost $c$ qubits for every sign pattern), such that for every stabilizer
> decomposition $\psi_n=\sum_{j\le r}c_js_j$ some $M\in\mathcal F$ has
> $\#\{j:L_{s_j}\cap M\ne0\}\ge\eta r$?

By Corollary 2, (Q) has answer **No** for every polynomial-rank target. Sections 2.5--2.6 say
*why* it fails, concretely.

### 2.5 Why (Q) fails: Lagrangian transversality is generic

**Fact 5 (Proved).** $\mathbb F_2^{2n}$ has $N_n=\prod_{k=1}^n(2^k+1)$ Lagrangians; those
containing a fixed $q\ne0$ number $N_{n-1}$ (Lagrangians of $q^\perp/\langle q\rangle$), a
fraction $1/(2^n+1)$. Hence for isotropic $M$ with $\dim M=t$, a uniformly random Lagrangian
satisfies $L\cap M\ne0$ with probability at most $(2^t-1)/(2^n+1)<2^{t-n}$.

**Corollary 5.1 (Proved).** If the Lagrangians $L_1,\dots,L_r$ of a decomposition behaved like
independent uniform Lagrangians, then $\mathbb E\lvert J_+\rvert<r2^{t-n}$, so a mechanism with
kill fraction $\eta$ would need $t\ge n-\log_2(1/\eta)$: a stabilizer code with $O(1)$ logical
qubits, on which $\chi(\Pi\psi)=O(1)$. Cost $c=n-O(1)$, not $O(1)$.

So any mechanism must exploit a *forced* concentration of the $L_j$. The only concentration that
is forced for a low-support target is inside $L_Z$: if $s_j$ has affine support $A_j$ of
dimension $k_j$ then $\dim(L_j\cap L_Z)=n-k_j$, so terms with small supports share a huge
subspace of $L_Z$. But elements of $L_Z$ act as restrictions, whose cost on the target is exactly
their kill count (Section 2.6). **This is the structural reason Theorem 1 is tight.**

### 2.6 An explicit multi-projection adversary for $g_n$ (concrete form of Theorem 1)

Let $P=E_n\cup\{0\}$, so $g_n=\mathbf 1_P$, and fix a pairing $\mathcal A=\{A_1,\dots,A_r\}$ of
$P$ into blocks of size $2$ (and one singleton if $\lvert P\rvert$ is odd),
$r=\lceil(n+1)/2\rceil=\chi(g_n)$ (optimal, Lemma upper). Set $v_j=p+p'$ for $A_j=\{p,p'\}$.
Write $\pi_X(L)=\{a:(a,b)\in L\}$.

**Proposition 6 (Proved).** (i) For $s_j=\mathbf 1_{A_j}$ with $\lvert A_j\rvert=2$,
$\pi_X(L_j)=\langle v_j\rangle$; for a singleton block $L_j=L_Z$, $\pi_X(L_j)=0$.
(ii) The $v_j$ are linearly independent over $\mathbb F_2$ (the blocks form a matching, hence a
forest, on the vertex set $P$; a forest's edge vectors are independent).
(iii) Let $M$ be any isotropic subspace, $M_Z=M\cap L_Z$ with $Z$-parts spanning $B$, and let
$S=\{x:b\cdot x=\beta_b\ \forall b\in B\}$ be the affine subspace selected by the sign pattern.
Then for every sign pattern,
$$\#\{j:\Pi^M_\epsilon s_j=0\}\ \le\ \dim\pi_X(M)\ +\ \big(r-\lceil\tfrac12\lvert P\cap S\rvert\rceil\big),$$
and $\lceil\tfrac12\lvert P\cap S\rvert\rceil\ \ge\ \chi(g_n\lvert_S)$.

*Proof.* (i) $W_{(a,b)}$ translates the support by $a$, so $W_{(a,b)}s_j=\pm s_j$ forces
$A_j+a=A_j$, i.e. $a\in\{0,v_j\}$; both occur. (ii) A matching is a forest and the edge-incidence
vectors of a forest are independent. (iii) A term dies iff some $q\in M\cap L_j$ has the wrong
sign. Split $q\in L_Z$ / $q\notin L_Z$. For $q=(a,b)\notin L_Z$ we need $a=v_j$ by (i) and
$a\in\pi_X(M)$; by (ii) at most $\dim\pi_X(M)$ indices $j$ have $v_j\in\pi_X(M)$. For $q\in M_Z$:
$\Pi_{M_Z}s_j=\mathbf 1_{A_j\cap S}$, which vanishes iff $A_j\cap S=\emptyset$; since each block
has $\le2$ points, at least $\lceil\lvert P\cap S\rvert/2\rceil$ blocks meet $S$. Finally
$g_n\lvert_S=\mathbf 1_{P\cap S}$ has $\chi\le\lceil\lvert P\cap S\rvert/2\rceil$ by pairing.
$\square$

**Reading.** Both kill terms are paid for:
- the $X$-type part kills at most $\dim\pi_X(M)\le\dim M=t$ terms, and $t$ projections cost the
  target $\Theta(t)$ qubits (Lemma xsparse costs $2$ qubits each) — **rate $\le1/2$ term per
  qubit**;
- the $Z$-type part kills at most $r-\chi(g_n\lvert_S)$ terms, i.e. exactly the amount of rank
  it already removed from the target — **rate $\le1$ term per unit of rank lost**.

Both rates are $O(1)$ terms per $O(1)$ qubits: this is the *linear cap for the entire
multi-projection class* on $W_n$, generalising round 4's one-term-per-step Bell-pair adversary
(W2) to arbitrary products of commuting Pauli projections of arbitrary codimension.
A degenerate but instructive extreme: $b=1^n$, $\epsilon$ chosen so that $S$ is the even-weight
hyperplane, kills $r-1$ of the $r$ terms at once — and leaves $g_n\lvert_S=\delta_0$, rank $1$.
Maximal kill, total destruction; Theorem 1 is an equality there.

## 3. The positive side: a genuine many-term mechanism for $D^n_2$ (Route S)

Corollary 3.1 says the literal Problem 8.2 is dead for $D^n_2$, but only because of the
$O(1)$-qubit clause. Dropping that clause, **a mechanism killing a constant fraction does exist**
for $D^n_2$; it is the first such mechanism I know of. It is the $X$-type code
$$M_T=\{(a,0):\mathrm{supp}(a)\subseteq T\},\qquad T\subseteq[n],\ \lvert T\rvert=t=\epsilon n,$$
isotropic of dimension $t$ (all $X$-type Paulis commute), with $\Pi_\epsilon$ the projection onto
one of its $2^t$ joint $X$-eigenspaces.

**Prop 7a (cost; Proved).** For $x$ with $\mathrm{supp}(x)\cap T=\emptyset$, disjointness gives
$\lvert x+a\rvert=\lvert x\rvert+\lvert a\rvert$, so with $\epsilon(a)=(-1)^{c\cdot a}$,
$$\big(\Pi_\epsilon D^n_2\big)\big\lvert_{x_T=0}
=2^{-t}\Big(D^{n-t}_2+\lambda\,W_{n-t}+\gamma\,\delta_0\Big),\quad
\lambda=\!\!\sum_{i\in T}(-1)^{c_i},\ \ \gamma=\tfrac{\lambda^2-t}2 .$$
Restriction does not increase $\chi$, so
$\chi(\Pi_\epsilon D^n_2)\ge\chi(D^{m}_2+\lambda W_m+\gamma\delta_0)$ with $m=n-t$: the cost is
$t$ qubits **provided** Open Lemma L1 below holds. (Choosing $c$ with $\lvert c\cap T\rvert=t/2$
makes $\lambda=0$, leaving exactly round 4's class $D^m_2+\gamma\delta_0$.)

**Prop 7b (kills; Proved for pair decompositions).** Let $D^n_2=\sum_{j\le r}c_j\mathbf 1_{A_j}$
with $\lvert A_j\rvert\le2$, $A_j=\{p,p'\}\subseteq\{\lvert x\rvert=2\}$, $v_j=p+p'$ (so
$\lvert v_j\rvert\in\{2,4\}$). Then $(v_j,0)\in L_j$, so $L_j\cap M_T\ne0$ whenever
$\mathrm{supp}(v_j)\subseteq T$. For uniformly random $T$ of size $t=\epsilon n$,
$\Pr[\mathrm{supp}(v_j)\subseteq T]\ge\epsilon^4(1-o(1))$, hence by Lemma 4 there are $T$ and a
sign pattern with
$$\#\text{killed}\ \ge\ \tfrac12\epsilon^4\,r .$$
*So: a constant fraction of every pair decomposition dies, at a cost of $\epsilon n$ qubits.*

**Prop 7c (what it yields; Proved).** Feeding Prop 7a+7b into Theorem 3,
$r\ge\tfrac12\epsilon^4r+\chi(D^{(1-\epsilon)n}_2)$, i.e.
$R(n)\ge R((1-\epsilon)n)/(1-\epsilon^4/2)$, giving $R(n)=\Omega(n^{\alpha})$ with
$$\alpha(\epsilon)=\frac{\ln\big(1/(1-\epsilon^4/2)\big)}{\ln\big(1/(1-\epsilon)\big)},\qquad
\max_\epsilon\alpha\approx0.17\ \ (\epsilon\approx0.9).$$
**So the mechanism is real but too lossy: $n^{0.17}$, weaker than the existing linear bound.**
The loss is exactly the $\epsilon^4$ capture probability of a weight-$\le4$ vector by an
$\epsilon$-dense coordinate set; and $\lvert T\rvert$-supported codes are essentially optimal for
capturing low-weight vectors (an $[n,t]$ code with disjoint weight-$4$ words has only $t$ of
them, versus $\binom t2+\binom t4$ for $U_T$), so this particular family cannot be improved.

**Verdict on Route S.** Problem 8.2 *without* the $O(1)$-qubit clause: **solved for $D^n_2$ on
pair decompositions** (label: Proved modulo L1). Problem 8.2 *as stated*: impossible (Cor. 2).
The interesting regime is in between, and Theorem 3 says the exact target is
$$\text{kills}\ \gtrsim\ c\cdot r/n\quad\text{at cost }c\text{ qubits}\qquad(\Rightarrow\chi(D^n_2)=\Omega(n^2)),$$
i.e. capture probability $\Omega(t/n)$ rather than $(t/n)^4$. A capture probability linear in
$t/n$ would follow if the relevant difference vectors had weight $\le1$ — impossible here — so a
*different* isotropic family, not $X$-type coordinate codes, is needed.

## 4. The capture criterion: exactly what a many-term mechanism must achieve

Fractional bookkeeping is cleaner than Theorem 3's table. Say a family has **fractional cost**
$\epsilon$ (it costs $\epsilon n$ qubits: $\chi(\Pi\psi_n)\ge\chi(\psi_{(1-\epsilon)n})$) and
**kill fraction** $\eta$ (it annihilates $\ge\eta r$ terms of every $r$-term decomposition).

**Theorem 8 (Proved).** Such a family proves $\chi(\psi_n)=\Omega(n^{\alpha})$ with
$$\alpha=\frac{\ln(1-\eta)}{\ln(1-\epsilon)} .$$
*Proof.* Theorem 1 on an optimal decomposition gives $(1-\eta)\chi(\psi_n)\ge\chi(\psi_{(1-\epsilon)n})$;
substituting $\chi=Cn^\alpha$ and iterating gives exactly this $\alpha$. $\square$

**Corollary 8.1 (Proved).** The mechanism beats linear **iff $\eta>\epsilon$**: the projection must
kill a *larger* fraction of the terms than the fraction of qubits it costs. If $\eta\le\epsilon$
then $1-\eta\ge1-\epsilon$ and $\alpha\le1$. Exponential rank needs $\eta=\Omega(1)$ with
$\epsilon=O(1/n)$, which is Problem 8.2 verbatim.

This is the sharp form of Problem 8.2 and it immediately kills the natural constructions:

**Corollary 8.2 (Proved).** For any subspace $U\le\mathbb F_2^n$ with $\dim U=t$, the number of
weight-$2$ vectors in $U$ is at most $\binom{t+1}2$. *Proof.* The weight-$2$ vectors $e_x+e_y\in U$
are the edges of a graph $G$ on $[n]$ whose cycle space lies in $U$, so
$n-\#\mathrm{comp}(G)=\dim\langle E(G)\rangle\le t$, i.e. $G$ has $\ge n-t$ components; a graph on
$n$ vertices with $\ge n-t$ components has at most $\binom{t+1}2$ edges. $\square$
(Equality for $U=U_T$, all vectors supported on a $(t+1)$-set.)

**Corollary 8.3 (Proved barrier).** Let $\Pi$ be any stabilizer-code projection whose isotropic
$M$ satisfies $\dim\pi_X(M)=t=\epsilon n$, applied to a decomposition of $D^n_2$ into two-point
terms whose difference vectors $v_j$ are *distinct* (e.g. an edge-decomposition of $K_n$ into
cherries with distinct leaf-pairs, $r=\binom n2/2$). Then the kill fraction obeys
$$\eta\ \le\ \frac{\#\{v\in\pi_X(M):\lvert v\rvert\in\{2,4\}\}}{r}\ \le\ \epsilon^2(1+o(1))
\quad(\text{weight-2 part, by Cor. 8.2}),$$
so $\eta<\epsilon$ and by Corollary 8.1 **the mechanism cannot prove better than
$\chi(D^n_2)=\Omega(n)$.** The same holds with $\epsilon^4$ for disjoint-edge pairings.

*This is the requested barrier theorem (lead (c)), and it explains Prop 7c's $n^{0.17}$
structurally: capture probabilities that are polynomial of degree $\ge2$ in the cost fraction can
never beat linear, because $1-\epsilon^k\ge1-\epsilon$.*

**The one remaining loophole.** $\eta>\epsilon$ requires an isotropic $M$ of dimension $\epsilon n$
meeting *more* than an $\epsilon$-fraction of the decomposition's Lagrangians. By Fact 5 a
uniformly random Lagrangian is met with probability $<2^{t-n}=2^{-(1-\epsilon)n}$, astronomically
below $\epsilon$. So the Lagrangians of decompositions of the target must be *forced* to
concentrate far beyond genericity. For $\ket T^{\otimes n}$ this is not excluded by anything
proved here, and Corollary 8.1 says any such statement is worth $2^{\Omega(n)}$.

**Numerical check** (`uv run --with numpy python`, maximising $\alpha(\epsilon)$):
$\eta=\epsilon^4/2\Rightarrow\max\alpha=0.176$; $\eta=\epsilon^4\Rightarrow0.850$;
$\eta=\epsilon^2\Rightarrow0.925$; $\eta=\epsilon\Rightarrow1.000$ exactly. Confirms Cor. 8.1 and
Prop. 7c.

## 5. Where it breaks, and the precise open lemmas

**L1 (cost lemma for $D^n_2$; open, needed for Prop 7a).**
$\chi\big(D^m_2+\lambda W_m+\gamma\delta_0\big)\ \ge\ \chi(D^m_2)-O(1)$ for all
$\lambda,\gamma\in\mathbb C$. Round 4 has the right *class* (radius-$2$ ball states) but only the
linear bound $\max(\lceil m/2\rceil,\lceil\nu/3\rceil,\lceil\Delta/2\rceil)$ there; the statement
needed is relative, not absolute, so it may be provable by a restriction/Clifford argument alone.
Choosing the sign pattern with $\lvert c\cap T\rvert=t/2$ makes $\lambda=0$, reducing L1 to
round 4's own class $D^m_2+\gamma\delta_0$.

**L2 (from pair decompositions to all decompositions; open).** Prop 7b uses
$(v_j,0)\in L_j$, valid when $\lvert A_j\rvert=2$. For a general term with $\dim A_j=k_j$ one has
$\pi_X(L_j)\subseteq V_j$ (direction space) but $(a,0)\in L_j$ additionally requires the quadratic
phase to be invariant under translation by $a$. Needed: for every stabilizer $s$ with
$\dim A=k$ and every $a\in V$, some $(a,b)\in L_s$ — true, with $b$ determined by the phase; so
one should take $M$ *not* purely $X$-type but $M=\{(a,b_a)\}$ adapted to the term, which one
cannot do uniformly. **This is the real technical gap on the positive side.**

**L3 (the capture question; the crux).** Is there a target $\psi_n$ and a cheap isotropic family
$\mathcal F$ with $\eta>\epsilon$ (Cor. 8.1)? Equivalently: are the Lagrangians of every
decomposition of $\psi_n$ forced to concentrate on a $\Theta(\epsilon n)$-dimensional isotropic
subspace to a degree exceeding the subspace's relative size? By Fact 5 this is false for generic
Lagrangians, and by Cor. 8.3 it is false for $D^n_2$ against $X$-type codes. **Open only for
$\ket T^{\otimes n}$, where it is worth $2^{\Omega(n)}$.**

**Failed / excluded approaches (all Proved dead).**
- Any mechanism at all on $W_n$, $g_n$ (linear rank): Cor. 2/3.1.
- $\Omega(r)$ kills at $O(1)$ qubits on $D^n_2$: Cor. 2 plus $\chi(D^n_2)\le n^2/10$ (W2).
- $X$-type coordinate codes on $D^n_2$ against spread pair decompositions: Cor. 8.3.
- Single Paulis or $O(1)$-dimensional $M$ against generic Lagrangians: Fact 5, $\eta<2^{t-n}$.

## 6. Verdict

Problem 8.2 **as stated is impossible for every polynomial-rank target**, in particular for
$W_n$, $g_n$ and $D^n_2$ (Cor. 2, Cor. 3.1): the demand "$\Omega(r)$ kills at $O(1)$ qubits" is
*equivalent* to the target having exponential stabilizer rank, so the only surviving candidate is
$\ket T^{\otimes n}$, where a solution would be equivalent in strength to Bravyi--Gosset. The
useful replacement is Theorem 8 / Corollary 8.1: **kill fraction must exceed cost fraction**,
$\eta>\epsilon$; that is the correct, scale-free statement of "beyond one term per projection",
and it converts Problem 8.2 into a concrete extremal question about the concentration of the
Lagrangians of a decomposition (L3). A genuine many-term mechanism does exist (Prop. 7:
$X$-type stabilizer codes kill $\tfrac12\epsilon^4 r$ terms of every pair decomposition of
$D^n_2$ at $\epsilon n$ qubits), and it is the first of its kind, but Cor. 8.3 shows this whole
family is capped at $\eta\le\epsilon^2<\epsilon$ and therefore at $\Omega(n)$.
