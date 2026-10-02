# W6 — role-play: a symplectic geometer reads the paper

*In role: I work on symplectic and orthogonal geometry over finite fields, polar spaces, quadratic
forms over $\mathbb F_2$. I do not work in quantum information. I was shown this paper because it is
full of Lagrangians.*

---

## 1. Is the language right?

Yes, and it is used correctly, which is more than I expected.

* $\omega((a,b),(a',b'))=a\cdot b'+a'\cdot b$ on $\F_2^{2n}$ is nondegenerate and **alternating**
  ($\omega(v,v)=2a\cdot b=0$), which is the right hypothesis in characteristic $2$ — "antisymmetric"
  would not be. The paper does not say "alternating" but never abuses it. Fine.
* Maximal isotropic $=$ Lagrangian $=$ dimension $n$ $=$ $L^\perp=L$: all three characterisations are
  used and they are equivalent. Correct.
* "An isotropic subgroup of order $2^n$ is a Lagrangian" (proof of `lem:ghzlag`) — correct, and it is
  the cheapest of the three.

**Where coordinates are hiding an invariant statement.** Three places, all in §2, and all of them
matter later.

**(1a) A stabilizer state is a pair $(L,\epsilon)$.** The paper defines
$L_s=\{q:W_qs=\pm s\}$ and then says separately "for each $q\in L_s$ exactly one sign occurs" and
"the stabilizer states with Lagrangian $L$ are indexed by the characters of $L$". Those are the same
sentence. Say it once, as a bijection:
$$\{\text{stabilizer states}\}/\text{phase}\ \xrightarrow{\ \sim\ }\ \{(L,\epsilon):L\in\mathcal L_n,\ \epsilon\in\widehat L=\mathrm{Hom}(L,\{\pm1\})\},$$
i.e. the set of stabilizer states is the total space of a bundle over the **Lagrangian Grassmannian**
$\mathcal L_n=\Sp(2n,\F_2)/P_n$, $\lvert\mathcal L_n\rvert=\prod_{k\le n}(2^k+1)$, whose fibre over $L$
is a torsor under $\widehat L\cong\F_2^n$. Count $2^n\prod_{k\le n}(2^k+1)$: the standard one.
**This is idea (I) of the brief, stated properly.** A rank-$r$ decomposition is an $r$-element
multiset of points of that total space plus coefficients. If the paper wants its reframing to be the
subject, this is the display it should open with.

**(1b) "The $X$-part $a$" is not an invariant; the class $q\bmod L_0$ is.** Via $\omega$,
$\F_2^{2n}/L_0\cong\widehat{L_0}$, and this quotient acts **simply transitively** on the orthonormal
basis attached to $L_0$ (Weyl operators translate the basis; those in $L_0$ act trivially up to sign).
So:
> "$q\notin L_0$" $=$ "$W_q$ moves the $L_0$-basis", and for $L_0=L_Z$ the translation is by $a$.

The paper twice presents "$q\notin L_Z$ means the projector has nonzero $X$-part" as content
(line after `lem:sep`, and `sec:idea`). It is a tautology in a chart. Stating it invariantly makes
`lem:xsparse` frame-free — see (5c).

**(1c) `P1` should be a computation, not a "standard fact".** In the coordinates of (1a), for $q\notin L$,
$$\Pi_{\epsilon W_q}\,(L,\epsilon_L)\ =\ \big(\,(L\cap q^\perp)+\langle q\rangle,\ \epsilon'\,\big),
\qquad\text{and for }q\in L,\ \Pi_{\epsilon W_q}(L,\epsilon_L)=\begin{cases}(L,\epsilon_L)&\epsilon_L(q)=\epsilon\\ 0&\text{else.}\end{cases}$$
That is the whole of `P1`, visibly. And note $\dim(L\cap L')\ge n-1$ for $L'=(L\cap q^\perp)+\langle q\rangle$:
**a Pauli projection moves a Lagrangian a distance at most $1$.**

---

## 2. The central dichotomy, in my language

The proof of `lem:sep` argues: $L_{s_j}\ne L_0$, both $n$-dimensional, hence $L_{s_j}\not\subseteq L_0$.
That is correct and it is the observation that **maximal isotropics are pairwise incomparable** —
the Lagrangians are the maximal flags of the polar space $W(2n-1,2)$, a building of type $C_n$, and
distinct maximal simplices are incomparable. Nothing wrong; but the phrase "since both are
$n$-dimensional" is the shadow of a structure the paper never names:

* $\mathcal L_n$ with $d(L,L')=\codim(L\cap L')=n-\dim(L\cap L')$ is the **dual polar space**
  $\mathcal{DW}(2n-1,2)$, a near $2n$-gon of diameter $n$.
* By (1c), each Pauli projection is a **step of length $\le1$ in that graph**.
* So the induction in this paper is a *walk on the dual polar space*, and `lem:sep` is its one move.

Two things follow that the paper is not using, and one of them is a strictly better theorem.

### 2a. The lemma is stated too weakly. Put a $\max$ where the $\min$ is.

As written, the second branch is $\min_{q\notin L_0}$. But the argument chooses $q$: it needs only
*some* $q\in L_{s_j}\setminus L_0$, and *every* such $q$ works. The honest statement is

> **Lemma (sep, sharp).** For every $\psi$ and every Lagrangian $L_0$,
> $$\chi(\psi)\ \ge\ \min\Big(\ \lvert\supp_{L_0}\psi\rvert,\ \ 1+\min_{L\in\mathcal L_n,\ L\ne L_0}\ \ \max_{q\in L\setminus L_0}\ \ \min_{\epsilon=\pm1}\ \chi\big(\Pi_{\epsilon W_q}\psi\big)\Big).$$

Same three-line proof. Strictly stronger, because every $q\notin L_0$ lies in *some* Lagrangian
$\ne L_0$, so the old $\min_{q\notin L_0}$ is the inner $\max$ replaced by a $\min$.
**Label: Proved (same proof as `lem:sep`).**

The point of the $\max$ is a counting fact from the dual polar space: for $L\ne L_0$,
$$\lvert L\setminus L_0\rvert\ =\ 2^n-2^{\,n-d(L,L_0)}\ \ge\ 2^{n-1}.$$
So **at least half of every competing Lagrangian is usable**. A "bad set" $B$ of Paulis on which the
per-step estimate fails can only defeat the sharp lemma if some Lagrangian $L\ne L_0$ has
$L\setminus L_0\subseteq B$; in particular

> **Corollary.** If $\lvert B\setminus L_0\rvert<2^{n-1}$ then no such $L$ exists and the sharp lemma
> runs with $q\notin L_0\cup B$.

### 2b. Consequence: §7.3 (`sec:universal`, the GHZ Lagrangian) is not needed, and the result improves

In `thm:universalphi` the bad set is the four **uniform** points
$B=\{(0,0),(1^n,0),(0,1^n),(1^n,1^n)\}$ (`cor:phinonuniform`). Take $L_0=L_Z$. Then
$B\setminus L_Z=\{(1^n,0),(1^n,1^n)\}$ has $2$ elements, and $2<2^{n-1}$ for $n\ge3$. So by the sharp
lemma, for **every** non-stabilizer $\ket\phi$ and every $n\ge3$,
$$\chi(\ket\phi^{\otimes n})\ \ge\ \min\big(2^n,\ 1+\chi(\ket\phi^{\otimes(n-2)})\big)\ =\ 1+\chi(\ket\phi^{\otimes(n-2)}),$$
with **no parity restriction and no change of Lagrangian**. With $\chi(\phi)=\chi(\phi^{\otimes2})=2$:
$$\boxed{\ \chi(\ket\phi^{\otimes n})\ \ge\ \lfloor n/2\rfloor+1\ (n\ \text{even}),\qquad \lfloor n/2\rfloor+2\ (n\ \text{odd})\ }$$
for every non-stabilizer single-qubit $\ket\phi$. **Label: Proved**, modulo only `thm:phistep` +
`cor:phinonuniform`, which I read and which need exactly "$q$ non-uniform".

This *merges* `thm:otherphi` and `thm:universalphi` into one theorem, gets the odd-$n$ improvement for
all $\phi$ rather than for twenty of them, and deletes `lem:ghzlag`, `lem:ghzsupp`, `lem:mono` and the
sentence "the three statements are listed separately because the last is not subsumed by the second".
It also removes the paper's only asymmetry between parities. Sanity check on the edge: at $n=2$ the
counting fails, and indeed $L_{\mathrm{GHZ}}=\{(00,00),(00,11),(11,00),(11,11)\}$ is precisely a
Lagrangian with $L\setminus L_Z\subseteq B$ — so the exceptional case is real and is exactly $n=2$,
where the bound is trivial anyway.

*(If the authors want to keep the GHZ trick as an illustration of idea (III), fine — but it should be
billed as an illustration, not as the thing that makes the theorem true.)*

### 2c. The support branch is the degenerate case of a family

The first branch exists only because $L_0$ is fixed in advance. Let $\mathcal F$ be **any** family of
pairwise distinct Lagrangians. If $\chi(\psi)<\lvert\mathcal F\rvert$ then some $L_0\in\mathcal F$ is
the Lagrangian of no term, and the first branch is vacuous:
$$\chi(\psi)\ \ge\ \min\Big(\lvert\mathcal F\rvert,\ 1+\min_{L_0\in\mathcal F}\min_{L\ne L_0}\max_{q\in L\setminus L_0}\min_\epsilon\chi(\Pi_{\epsilon W_q}\psi)\Big).$$
**Label: Proved (pigeonhole).** Take $\mathcal F$ a **symplectic spread** (a set of $2^n+1$ pairwise
transverse Lagrangians, i.e. a complete set of mutually unbiased bases) and the support branch is
$2^n+1$, i.e. gone for any target of subexponential rank. The paper's $\lvert\supp_{L_0}\psi\rvert$ is
then revealed as what it is: the $\lvert\mathcal F\rvert=1$ instance of a counting principle.

---

## 3. The GHZ Lagrangian trick

**The right sentence is not the paper's.** The paper proves `lem:ghzlag` by three cases of a
coordinate computation and then remarks separately that for odd $n$ the three uniform Paulis pairwise
anticommute. Both are one line:
$$U:=\langle(1^n,0),(0,1^n)\rangle\ \subseteq\F_2^{2n},\qquad \omega\big((1^n,0),(0,1^n)\big)=1^n\cdot1^n=n\bmod2 .$$
So $U$ (the four uniform Paulis) **is isotropic if and only if $n$ is even**, and then, by the standard
extension theorem for isotropic subspaces, it lies in a Lagrangian — one of which is
$\langle Z_1Z_2,\dots,Z_{n-1}Z_n,X^{\otimes n}\rangle$, but *any* Lagrangian containing $U$ will do,
and the paper should not need to exhibit one. The parity is not a coincidence to be checked; it is the
value of the symplectic form.

**Yes, the general principle the question guesses at is the right one, and it should be a named lemma:**

> **Lemma (hiding an obstruction).** Let $B\subseteq\F_2^{2n}$ be the set of phase-space points on
> which a per-step estimate fails. If $B$ spans an isotropic subspace — equivalently, **if the bad
> Paulis pairwise commute** — then any Lagrangian $L_0\supseteq\langle B\rangle$ makes the bad case
> unreachable, since $q\notin L_0$ forces $q\notin B$.

That is a clean statement, it explains *why* $n$ even is the hypothesis, and it generalises to any
future target. Note also what it costs: moving $L_0$ changes $\lvert\supp_{L_0}\psi\rvert$ and can
change the induction's base case — which is exactly where the paper loses its odd-$n$ term.

**But** by §2a–2b the hypothesis "$B$ isotropic" is far stronger than necessary: "$\lvert B\rvert<2^{n-1}$"
suffices, with $L_0$ arbitrary. So the correct hierarchy to present is

1. $B$ small ($<2^{n-1}$ off $L_0$): any frame works, nothing is lost. *(This is the $\phi^{\otimes n}$ case.)*
2. $B$ large but **isotropic**: hide it inside a Lagrangian, paying with the support branch.
3. $B$ large and non-isotropic: genuinely stuck — and here the paper's `prop:symobstruct` says why.

That hierarchy is a better §7.3 than the one in the paper, and it is the general principle the authors
are looking for.

---

## 4. Known objects wearing other names

* **Lagrangian Grassmannian / dual polar space / $C_n$ building.** §2 above. The $\Sp(2n,\F_2)$-orbit
  structure on pairs of Lagrangians is by $\dim(L\cap L')$ alone (Witt), so "$d(L,L_0)$" is *the*
  invariant of the situation. The paper never writes it down.
* **Mutually unbiased bases and spreads.** $L,L'$ transverse $\iff$ the two stabilizer bases are
  unbiased. A symplectic spread gives the standard $2^n+1$ MUBs. Used in §2c above.
* **Uncertainty principle, and `lem:ghzsupp` as a special case.** If $d(L,L')=k$ the change of basis
  between the two stabilizer bases is block diagonal with $2^{n-k}$ blocks of size $2^k$, each block an
  unbiased (Hadamard-type) matrix. Hence
  $$\lvert\supp_L\psi\rvert\ \ge\ \#\{\text{$L'$-blocks meeting }\supp_{L'}\psi\}\ \ge\ 2^{-k}\lvert\supp_{L'}\psi\rvert .$$
  `lem:ghzsupp` ($\ge2^{n-1}$ for $L_{\mathrm{GHZ}}$) is exactly the case $k=1$, $L'=L_Z$, full support:
  blocks are the pairs $\{x,\bar x\}$. The paper proves it by hand. Also worth knowing: for transverse
  $L,L'$ one gets $\lvert\supp_L\psi\rvert\cdot\lvert\supp_{L'}\psi\rvert\ge2^n$ (Donoho–Stark for
  unbiased bases), so a target sparse in one frame — like $W_n$, with $n+1$ — is automatically dense
  in every frame transverse to it. That is worth one remark: it tells you the support branch can only
  bind at one member of a spread.
* **$\Z_4$-valued quadratic forms.** §2's "$s=\bone_Ai^q$ with $q$ quadratic" is the statement that the
  phase data is a **quadratic refinement of $\omega$ valued in $\Z_4$**; the Gauss sum of such a form is
  $\sqrt{\lvert A\rvert}$ times an $8$th root of unity whose exponent is the **Brown invariant**
  (refining Arf). The paper cites `[DDM,vdN]` and never uses the invariant, which is fine — but if a
  future argument needs to distinguish stabilizer states in one Lagrangian fibre by more than a
  character, Brown/Arf is the tool, and saying so costs a sentence.
* **Witt's extension theorem** (used at `thm:weighted`'s lemma) is correct but heavy. The content is:
  $\Sp(2n,\F_2)$ acts transitively on pairs $(L,M)$ with $L$ Lagrangian, $M$ isotropic of dimension $m$,
  $M\cap L=0$ — because it acts transitively on symplectic bases. That is one sentence and is how the
  "Clifford orbit" statement should be phrased: **the class of Theorem `thm:weighted` is a single
  $\Sp$-orbit of configurations**, which is why it is a single Clifford orbit.
* **Sidon sets.** See (5c): the arithmetic condition behind `lem:xsparse` is that
  $E_n\cup\{0\}$ is a **Sidon set** in $\F_2^n$ ($\lvert S\cap(S+t)\rvert\le2$ for all $t\ne0$).
* **The Clifford group as an extension.** $1\to\F_2^{2n}\to\mathcal C/U(1)\to\Sp(2n,\F_2)\to1$. The
  paper uses this implicitly ("$g$ is induced by a Clifford $C_0$"); it should state it once.

---

## 5. What I want stated that is not

**(5a) The bundle picture** $s\leftrightarrow(L,\epsilon)$ over $\mathcal L_n$, and `P1` as the formula
in (1c). This converts two "standard facts" into one computation, and it is the honest home of idea (I).

**(5b) The distance $d(L,L_0)=\codim(L\cap L_0)$**, and: a Pauli projection moves a Lagrangian by at most
$1$; at least $2^{n-1}$ of the points of any competing Lagrangian are usable. Both are one line and both
are load-bearing (§2a).

**(5c) A name for the target-side hypothesis.** `lem:xsparse` is not about "$X$-sparsity"; it is a
property of the pair (support set, translation) in the frame $L_0$. Invariantly, writing
$S=\supp_{L_0}\psi\subseteq\widehat{L_0}$ and $t=q\bmod L_0\in\widehat{L_0}$:
$$\Pi_{\epsilon W_q}\psi\ \text{is supported in}\ S\cup(S+t),\ \text{and equals}\ \tfrac12\psi\ \text{on}\ S\setminus(S+t).$$
So the hypothesis that makes a target cheap is:

> **Definition (peelable at cost $c$).** $\psi$ is *$c$-peelable* w.r.t. $L_0$ if for every $t\ne0$ there
> is a coordinate subspace of codimension $\le c$ (or: an affine subspace obtained by $\le c$ hyperplane
> restrictions) on which $S$ survives essentially intact and $S+t$ leaves at most a controlled residue.

For $S=E_n\cup\{0\}$ this holds with $c=2$ because $S$ is a **Sidon set**: $\lvert S\cap(S+t)\rvert\le2$
for every $t\ne0$ (equivalently all pairwise sums of distinct elements are distinct), *and* the residue
sits on a single fibre of a coordinate hyperplane. The Sidon condition alone is not sufficient — a random
Sidon set is not peelable — and the paper should say that too. But naming the property is what turns
Theorem 1 from "a fact about $W_n$" into "an instance", which is precisely what an ideas-first rebuild
needs. Right now the reader is told "the mechanism is general, the accounting is not" without ever being
told what the accounting *is a hypothesis about*.

**(5d) The uncertainty principle of §4**, replacing `lem:ghzsupp`'s hand computation.

**(5e) Isotropy of the uniform subgroup $=n\bmod2$** (§3), replacing the case check in `lem:ghzlag`.

**(5f) A remark on why one cannot kill many terms at once**, in the geometric language, because every
reader will ask. If $q$ lies in $k$ of the $L_{s_j}$, the characters $\epsilon_{s_j}(q)$ split those $k$
into two classes and one sign kills $\ge k/2$. Averaging over nonzero $q$: some $q$ lies in
$\ge r(2^n-1)/(2^{2n}-1)\approx r2^{-n}$ of them, so one kills $\approx r2^{-n-1}$ terms in a single step
— a constant fraction only when $r\gtrsim2^n$. **That is `prop:efficiency`'s threshold, recovered by
pigeonhole in the dual polar space**, and it is a far more convincing way to tell the reader that the
one-term-per-step accounting is not laziness.

---

## 6. Honest assessment of the mathematics as mathematics

**The dichotomy itself is a triviality once phrased correctly.** "Distinct maximal isotropics are
incomparable" is not a lemma in my subject; it is a remark. The paper should stop calling `lem:sep`'s
proof "three lines" as though brevity were the achievement, because a mathematician reading those three
lines will say *yes, obviously*, and then look for the theorem. If §1 of the rebuilt paper sells the
dichotomy as the idea, a referee from my side will bounce off it.

**What is actually good is the framing, and it is good.** The genuinely useful move is:
*the reference Lagrangian is a free parameter, and choosing it is where the argument happens.* That is
recognisable to me — it is the same move as choosing a generic hyperplane to avoid a bad locus, or
choosing a splitting to make a cocycle vanish — and it is not what people in this subject appear to do
(everyone takes $L_Z$). Combined with §2a's sharp form, it yields a statement I would be happy to see:

> **Theorem (the form I would state).** Let $\psi\in\C^{2^n}$, let $B\subseteq\F_2^{2n}$ be a set of
> phase-space points, and suppose $\chi(\Pi_{\epsilon W_q}\psi)\ge\beta$ for every $q\notin B$ and every
> $\epsilon$. If either (i) $\lvert B\rvert<2^{n-1}$, or (ii) $B$ is isotropic, then there is a
> Lagrangian $L_0$ with $\chi(\psi)\ \ge\ \min\big(\lvert\supp_{L_0}\psi\rvert,\ 1+\beta\big)$.

with (i) the counting corollary and (ii) the hiding lemma. This is a clean statement with two genuinely
different hypotheses, it contains both applications in the paper, it gives a better theorem for
$\ket\phi^{\otimes n}$ than the paper proves, and its proof is still short. **That** is what I would put
at the front.

**What is not interesting on its own terms:** the $W_n$ accounting. `lem:xsparse` is a competent
computation about a specific sparse set; it is the reason the paper has a sharp theorem, and the theorem
$\chi(W_n)=\lceil n/2\rceil$ is a nice clean number, but nothing in its proof would be quoted by a
finite geometer. That is not a criticism of the paper's worth — it is a statement about which half of the
paper is *mathematics of general interest*, which is exactly the question the rebuild is asking.

**Verdict.** There is a clean mathematical statement here. It is not the one currently displayed. It is:
*a lower bound on a rank obtained by choosing a Lagrangian frame that avoids a prescribed bad set, where
the choice is possible either by counting in the dual polar space or by isotropy of the bad set.* Write
that, and the three-line dichotomy becomes the (trivial) engine of a (non-trivial) principle, which is
the correct relationship between them.

---

### Actionable, in priority order

1. **Adopt the sharp form of `lem:sep`** ($\max_{q\in L\setminus L_0}$). Free, and it subsumes
   `thm:otherphi` into `thm:universalphi` with the better odd-$n$ constant for all $\phi$, $n\ge3$.
   *This is a strengthening of a headline result of the paper.*
2. State the two-case "avoid the bad set" theorem of §6 as the paper's central lemma.
3. Replace `lem:ghzlag`'s case check by $\omega((1^n,0),(0,1^n))=n\bmod2$.
4. Replace `lem:ghzsupp` by the block/unbiasedness statement of §4.
5. Add §2's vocabulary to `sec:prelim`: $(L,\epsilon)$, $\widehat{L_0}\cong\F_2^{2n}/L_0$ acting simply
   transitively on the $L_0$-basis, $d(L,L')=\codim(L\cap L')$, projections move distance $\le1$.
6. Name the target-side hypothesis (5c). Without it "the mechanism is general, the accounting is not"
   is an apology; with it, it is a theorem with a hypothesis.
