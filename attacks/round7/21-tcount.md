# R21 — the $T$-count of generic state preparation (12 Sept 2026)

## Summary

**The route is capped, and the cap is a theorem, not a guess.** The "dial" of the brief
($\tau(n)=\tilde O(2^{\alpha n})\Rightarrow\chi_\delta(\ket T^{\otimes m})=\tilde\Omega(m^{1/\alpha})$)
is correct — I re-derive it below with the accuracy bookkeeping done properly, and the accuracy
requirement is far weaker than Mehraban–Tahmasbi's $4^{-n}$: **any constant $\epsilon<1-\delta$
suffices** (Theorem A). But $\alpha$ cannot be turned below $1/2$:

> **Gosset–Kothari–Wu, arXiv:2411.04790v3, Quantum 2026-07-22, Theorems 1.1 and 4.1.**
> The $T$-count of $\epsilon$-approximate $n$-qubit state preparation, *with unlimited ancillas,
> mid-circuit measurement and adaptivity*, is $\Theta\big(\sqrt{2^n\log(1/\epsilon)}+\log(1/\epsilon)\big)$.

Upper and lower bounds **match**. So $\alpha=1/2$ exactly; $\alpha=1/3$ is impossible; a cubic bound
on $\chi_\delta(\ket T^{\otimes m})$ cannot be reached through this door, at any accuracy
(Theorem C). The lower half of that statement is *older than Mehraban–Tahmasbi*: it is the last
paragraph of §5 of Low–Kliuchnikov–Schaeffer itself (arXiv:1812.00954, already in v1 of Dec 2018 —
the very paper MT import H2 from), sharpened and extended to the adaptive model by GKW. MT cite
[LKS18] only for the upper bound.

Four further outputs, in decreasing order of size.

1. **The brief's counting heuristic (Task 3c) is Refuted**, and its refutation is the mechanism of
   the cap. "A Clifford$+k$-$T$ circuit on $N=n+\lambda$ qubits is $O(kN^2)$ bits, so with $\lambda$
   unbounded counting says nothing about $k$" is **wrong**: after Pauli-based compilation the
   ancillas disappear, and the number of $n$-qubit states reachable with $k$ $T$ gates, *any* number
   of stabilizer ancillas and postselected Pauli measurements is at most $2^{2k(k+n)+O(k)}$,
   **independent of $\lambda$** (Theorem D; Beverland–Campbell–Howard–Kliuchnikov Thm 5.3,
   arXiv:1904.01124). Hence $k=\tilde O(2^{n/3})$ with $\tilde O(2^{n/3})$ ancillas is *excluded*
   by counting, not "exactly at the counting boundary". Ancillas are free for stabilizer rank
   (Efficiency Principle) but **not** free for information.
2. **The record is not $\tilde\Omega(m^2)$ but $\Omega(m^2/\log^2 m)$** — GKW footnote 8. The round-7
   brief and `attacks/round6/14` are out of date on this point. Moreover the *absolute ceiling* of
   the MT method is $O(m^2)$ with no log loss (Theorem C), so exactly $\log^2 m$ is left on the
   table, and it is left there by ingredient H1 alone: closing it is precisely
   **Question R21.1: is $\chi_\delta$ of a Haar-random $n$-qubit state $\Omega(2^n)$, not just $\Omega(2^n/n^2)$?**
3. **Task 4's "equivalence" is an identity, and it points the programme the other way.**
   $\chi_\delta(\ket T^{\otimes m})=\max\{\chi_\delta(\phi):\phi$ exactly preparable by
   Clifford $+m$ $T$ gates with stabilizer ancillas$\}$ (Theorem B): $\ket T^{\otimes m}$ *is* the
   hardest $m$-$T$-gate state, with no slack at all. So "find a family with small $T$-count and large
   rank" is not a strategy, it is the conjecture. But read as a **transfer principle** it is the most
   valuable thing in this file: *any* explicit family with $T$-count $\tilde O(n)$ and a robust
   super-quadratic rank lower bound transfers verbatim to $\ket T$. Concretely (Theorem E):
   **Dicke states $D^n_k$ have $T$-count $O(kn\log(kn/\epsilon))$ (Bärtschi–Eidenbenz), so a robust
   $\chi_\delta(D^n_3)=\Omega(n^3)$ gives $\chi_\delta(\ket T^{\otimes m})=\tilde\Omega(m^3)$.**
   This *reverses* round 6's R14 verdict: MT's *hardness engine* does not transplant to Dicke states,
   but MT's *reduction* runs from Dicke states to $\ket T$, not the other way. R15/R18 are therefore
   routes to the Bravyi–Gosset conjecture, conditional only on making their bounds $\delta$-robust.
4. **Why a direct counting argument on a low-$T$ ensemble fails, quantified** (§7): the union bound
   over $\binom{|\mathrm{Stab}_n|}{M}$ subsets costs $\tfrac12Mn^2$ bits, Haar supplies $\Theta(2^n)$,
   a $k$-$T$-gate ensemble supplies at most $2k(k+n)$; the two coincide exactly at
   $k=\Theta(2^{n/2})$, which is why MT's $M=\Theta(2^n/n^2)$ is simultaneously tight in both
   ingredients. At $k=O(n)$ the budget gives $M=O(1)$.

No computations were needed; this route is literature $+$ theory, as the brief anticipated. New
sources saved: `literature/sources/txt/1812.00954v2.txt` (LKS, Quantum 2024 version),
`literature/sources/txt/2411.04790.txt` (GKW), `literature/sources/txt/2509.25702.txt` (Tan).

**Labels.** Proved / Sketch / Conjecture / Refuted.

---

## 1. Notation and the exact form of the reduction

$\tau_\epsilon(\psi)$ = least $k$ such that some Clifford$+k$-$T$ unitary $V$ on $n+\lambda$ qubits,
$\lambda$ arbitrary, satisfies $\lVert V\ket{0^{n+\lambda}}-\ket\psi\ket{0^\lambda}\rVert\le\epsilon$.
$\tau_\epsilon(n)=\max_\psi\tau_\epsilon(\psi)$ over $n$-qubit $\psi$.
$\chi_\delta(\psi)=\min\{r:\exists\tilde\psi,\ \chi(\tilde\psi)\le r,\ \lVert\psi-\tilde\psi\rVert\le\delta\}$
(MT Definition; equivalently fidelity $\ge1-\delta^2$).

**Theorem A (the dial, with exact hypotheses; Proved).**
*Let $0<\delta<1$ and $0<\epsilon<1-\delta$. Suppose every $n$-qubit state $\psi$ has
$\tau_\epsilon(\psi)\le m$. Then*
$$\chi_\delta(\ket T^{\otimes m})\ \ge\ C\,\frac{(1-(\delta+\epsilon)^2)^2\,2^n}{n^2},\qquad C\ge\tfrac1{1000},$$
*provided $n\ge2\log\frac1{1-(\delta+\epsilon)^2}+9$.*

*Proof.* Four links, each already in the literature.
(i) By MT Lemma 3.2 (arXiv:2305.10277) there is an $n$-qubit $\phi$ with
$\chi_{\delta+\epsilon}(\phi)\ge C(1-(\delta+\epsilon)^2)^22^n/n^2$.
(ii) By hypothesis there is a Clifford$+m$-$T$ unitary $V$ on $n+\lambda$ qubits with
$\lVert V\ket{0}-\ket\phi\ket{0^\lambda}\rVert\le\epsilon$; by the triangle inequality in the
$\ell_2$ metric that defines $\chi_\delta$,
$\chi_\delta(V\ket0)\ge\chi_{\delta+\epsilon}(\ket\phi\ket{0^\lambda})$.
(iii) $\chi_{\delta'}(\ket\phi\ket{0^\lambda})\ge\chi_{\delta'}(\ket\phi)$, because
$I\otimes\ket{0^\lambda}\bra{0^\lambda}$ maps stabilizer states to scalar multiples of stabilizer
states or to $0$ (MT §3.4 step (a); = R2's Efficiency Principle = R1's Lemma 9.1).
(iv) $\chi_\delta(V\ket0)\le\chi_\delta(\ket T^{\otimes m})$ by gate teleportation (MT Lemma 3.6,
using Lemmas 3.7–3.8). $\square$

**Remark A.1 (the accuracy is nearly free; Proved).** MT instantiate (ii) with $\epsilon=4^{-n}$
because that is what they quote from [LKS18]; the proof only ever uses $\delta+\epsilon<1$. **Any
constant $\epsilon$ bounded away from $1-\delta$ works**, at the cost of a constant factor in the
conclusion. This was the brief's main hope — "a weaker accuracy requirement makes better synthesis
protocols available" — and it is *correct as stated but useless*, because (Theorem C) the
$\epsilon$-dependence of $\tau_\epsilon(n)$ is only $\sqrt{\log(1/\epsilon)}$: relaxing $\epsilon$
from $4^{-n}$ to a constant saves a factor $\sqrt n$ in $m$, i.e. a $\log$ factor in the final bound,
and nothing more.

**Corollary A.2 (the dial; Proved).** If $\tau_\epsilon(n)=\tilde O(2^{\alpha n})$ for some constant
$\epsilon<1-\delta$, then $\chi_\delta(\ket T^{\otimes m})=\tilde\Omega(m^{1/\alpha})$; if
$\tau_\epsilon(n)=O(n^c)$ then $\chi_\delta(\ket T^{\otimes m})=2^{\tilde\Omega(m^{1/c})}$.
*Proof.* Put $m=\tau_\epsilon(n)$ and read Theorem A backwards. $\square$

---

## 2. The reduction is an identity

**Theorem B (Proved).** *For every $m\ge1$ and every $\delta\in[0,1)$,*
$$\chi_\delta(\ket T^{\otimes m})\ =\ \max\big\{\chi_\delta(\phi)\ :\ \phi\ \text{is exactly preparable by a Clifford}+m\text{-}T\ \text{unitary with}\ \ket{0^\lambda}\ \text{ancillas}\big\}.$$
*The same holds for $\delta=0$, i.e. for the exact rank $\chi$.*

*Proof.* $\ge$: links (iii)+(iv) of Theorem A. $\le$: $\ket T^{\otimes m}=T^{\otimes m}H^{\otimes m}\ket{0^m}$
is itself a Clifford$+m$-$T$ circuit output with $\lambda=0$, so it belongs to the set. For $\delta=0$
replace (iv) by: teleportation is a Clifford circuit followed by a computational measurement whose
outcome branches are related by Clifford corrections, and each branch projector maps stabilizer
states to stabilizer states or $0$, so it cannot increase $\chi$ (Efficiency Principle). $\square$

**Corollary B.1 (Task 4; Proved).** The Bravyi–Gosset conjecture $\chi_\delta(\ket T^{\otimes m})=2^{\Omega(m)}$
is equivalent to: *there is a family of states with $T$-count $O(n)$ and approximate stabilizer rank
$2^{\Omega(n)}$.* **But the equivalence is a tautology**: by Theorem B the optimal witness is
$\ket T^{\otimes m}$ itself, and no other family can do better. The brief's suggestion "look for a
family with small $T$-count and provably large rank that is better than Haar" therefore cannot
*beat* the conjecture; it can only *prove* it. What it can do is make the conjecture accessible on a
family where our tools work — see §6.

**Remark B.2 (why Haar is the wrong witness, quantitatively).** A Haar state on $n$ qubits has
$\chi_\delta=\Omega(2^n/n^2)$ and, by Theorem C below, $T$-count $\Theta(2^{n/2})$ — so as a witness
in Theorem B it certifies $\chi_\delta(\ket T^{\otimes m})=\Omega(m^2/\log^2m)$ and nothing more.
The witness we want has rank exponential in its $T$-count, not quadratic in it.

---

## 3. The true state of the art for $\tau_\epsilon(n)$ (Task 2)

I searched the literature as instructed. The answer is complete and recent.

**Theorem C0 (imported; Proved).**
*(Upper bound: GKW Theorem 1.1, arXiv:2411.04790v3, Quantum 2026-07-22.) Any $n$-qubit state can be
prepared to $\ell_2$-error $\epsilon$ by a Clifford$+T$ unitary starting from $\ket{0}$, using
$O(\sqrt{2^n\log(1/\epsilon)}+\log(1/\epsilon))$ $T$ gates and that many ancillas (returned to
$\ket0$).*
*(Lower bound: GKW Theorem 4.1.) There is an $n$-qubit state $\psi$ such that every **adaptive**
Clifford$+T$ circuit — mid-circuit measurements, classically controlled future gates, arbitrarily
many ancillas — preparing $\psi$ to trace-distance error $\epsilon$ (for $\epsilon$ below an absolute
constant) has expected $T$-count $\Omega(\sqrt{2^n\log(1/\epsilon)}+\log(1/\epsilon))$.*
Hence $\tau_\epsilon(n)=\Theta(\sqrt{2^n\log(1/\epsilon)}+\log(1/\epsilon))$.

History and provenance, all verified against the sources:

* **Knill 1995** (quant-ph/9508006, Thm 3.3): $\tilde O(2^n)$ without ancillas. MT's baseline.
* **Low–Kliuchnikov–Schaeffer**, arXiv:1812.00954 (Quantum **8**, 1375 (2024)). Upper bound
  $O(N/\lambda+\lambda\log\frac N\epsilon\log\frac{\log N}\epsilon)$ with $\lambda$ *dirty* qubits
  via the SelectSwap network; at $\lambda=\Theta(\sqrt N)$ this is $\tilde O(2^{n/2})$, which is
  MT's Lemma 3.5. Note the ancillas may be **dirty**, a point MT do not use but which matters for
  H4. LKS §5 already contains the matching lower bound **with arbitrary ancillas and postselected
  Pauli measurements**, stated there as $\Omega(\sqrt{N\log N\log(1/\epsilon)})$. That paragraph is
  present in v1 (3 Dec 2018), citing Beverland–Campbell–Howard–Kliuchnikov (then "in preparation",
  now arXiv:1904.01124, QST **5**, 035009 (2020), **Theorem 5.3**).
* **Correction (Proved).** LKS's exponent is wrong: their own $\epsilon$-net count
  $\Omega(\sqrt N\,\epsilon^{-(N-1)})$ gives $\Gamma(\Gamma+n)=\Omega(N\log(1/\epsilon))$, i.e.
  $\Omega(\sqrt{N\log(1/\epsilon)})$, not $\Omega(\sqrt{N\log N\log(1/\epsilon)})$. I derived this
  independently before finding that GKW record the identical correction in their footnote 6
  ("We thank Luke Schaeffer for confirming that their $\Omega(\sqrt{n2^n\log(1/\epsilon)})$ lower
  bound ... should actually be $\Omega(\sqrt{2^n\log(1/\epsilon)})$"). So at $\epsilon=4^{-n}$ the
  LKS pair was $\Omega(2^{n/2}\sqrt n)$ vs $O(2^{n/2}n)$; GKW close the gap from both sides.
* **Gosset–Kothari–Wu**, arXiv:2411.04790, Quantum 2026-07-22: the matching pair above. Their upper
  bound removes the Grover–Rudolph $\sqrt n$ overhead using a coarse-then-refine construction
  ($\ket{\phi}=B_2H^{\otimes n}B_1H^{\otimes n}\ket{0^n}$ with Boolean diagonal $B_i$, iterated à la
  Rosenthal, assembled by LCU $+$ exact amplitude amplification) and removes the $\log^2$ overhead
  with an optimal diagonal-unitary synthesis (their Theorem 1.2). Their lower bound combines
  BCHK's $\Omega(\log(1/\epsilon))$ with the corrected LKS counting bound, extended to the adaptive
  model.
* **Also checked and not competitive for this purpose**: Rosenthal, arXiv:2111.07992 (query/depth
  $\tilde O(2^{n/2})$, no $T$-count claim; GKW use his refinement idea, not his bound);
  Sun–Tian–Yang–Yuan–Zhang (IEEE TCAD 42, 3301 (2023)) and the Gui et al. spacetime-volume line —
  depth/size optimal, "minimizing non-Clifford gates is rarely a priority in these results ...
  almost all exhibit the same scaling for the number of Clifford and non-Clifford gates"
  (LKS v2 §7); Häner–Kliuchnikov–Roetteler–Soeken arXiv:2211.01133 (constant factors);
  Tan, arXiv:2509.25702 ($T$-count $O(2^{4n/3}n^{2/3})$ for *full unitary* synthesis, irrelevant
  to state preparation). LKS v2 §7 states flatly that "SelectSwap remains state of the art ... all
  methods with an asymptotic advantage in non-Clifford gate cost for state preparation or unitary
  synthesis do so by reduction to SelectSwap"; GKW is the exception and it is optimal.
* **With only $O(1)$ ancillas** the counting bound is $\Omega(2^n/n)$ (LKS §5, restated in
  arXiv:2509.25702 §1). The ancilla trick is what buys the square root; it is worth exactly one
  square root and no more.

**Answer to the brief's Task-2 question.** *Yes.* There is a published $\Omega(2^{n/2})$ lower bound
on the $T$-count of state preparation with unbounded ancillas: LKS §5 (2018, corrected), GKW
Theorem 4.1 (2026, adaptive model, tight). **The route is capped.**

---

## 4. The cap

**Theorem C (the cap; Proved).** *Let $\delta\in(0,1)$ be fixed. Run the chain of Theorem A with any
accuracy $\epsilon\in(0,1-\delta)$ and any state-preparation protocol whatsoever (unitary or
adaptive, any number of clean or dirty ancillas, postselected Pauli measurements allowed). Then the
conclusion it produces is*
$$\chi_\delta(\ket T^{\otimes m})\ \ge\ B\qquad\text{with}\qquad B\ \le\ 2^n\ \le\ \frac{m^2}{c^2\log(1/\epsilon)}\ =\ O_\epsilon(m^2).$$
*In particular no improvement of H1 (the hardness certificate), no improvement of H2 (the synthesis
protocol), and no choice of accuracy can make this reduction prove $\omega(m^2)$.*

*Proof.* $B\le\chi_{\delta+\epsilon}(\phi)\le\chi(\phi)\le2^n$ for any $n$-qubit $\phi$. By
Theorem C0 (lower bound), $m\ge\tau_\epsilon(n)\ge c\sqrt{2^n\log(1/\epsilon)}$, so
$2^n\le m^2/(c^2\log(1/\epsilon))$. $\square$

**Corollary C.1 (Refuted: the brief's $\alpha=1/3$; Proved).** $\tau_\epsilon(n)=\tilde O(2^{n/3})$
is false for every $\epsilon$ below an absolute constant. There is no cubic lower bound on
$\chi_\delta(\ket T^{\otimes m})$ obtainable from Theorem A, and no superpolynomial one.

**Corollary C.2 (both of MT's ingredients are simultaneously tight; Proved).** With
$\epsilon=\Theta(1)$, $m=\Theta(2^{n/2})$ and H1 gives $B=\Theta(2^n/n^2)=\Theta(m^2/\log^2m)$. The
$m^2$ is forced by Theorem C; the $\log^{-2}m$ is forced by
$\log_2|\mathrm{Stab}_n|=\tfrac12n^2(1+o(1))$ inside the union bound. **MT's theorem is the exact
optimum of its own method up to a $\log^2$, and GKW's footnote 8 already collects that $\log^2$:**
$$\boxed{\ \chi_\delta(\ket T^{\otimes m})=\Omega\big(m^2/\log^2m\big)\ \text{for}\ \delta=\Omega(1)\quad\text{(GKW, arXiv:2411.04790, fn. 8)}.}$$
This supersedes the "$\tilde\Omega(m^2)$" recorded in `attacks/round7/00-brief.md` §2 and
`attacks/round6/14-counting-method.md`.

**Question R21.1 (Open; the last $\log^2$).** Is $\chi_\delta(\phi)=\Omega(2^n)$, rather than
$\Omega(2^n/n^2)$, for a Haar-random $n$-qubit $\phi$ and constant $\delta$? A yes would give
$\chi_\delta(\ket T^{\otimes m})=\Omega(m^2)$ with no log loss, which by Theorem C is the **final
word** for this method. Note $\chi(\phi)=2^n$ almost surely (MT Remark 3.3), so only the robustness
is at issue; the $n^{-2}$ is an artifact of the union bound over stabilizer subsets, not of any known
upper bound. Worth one round of a later programme; it cannot be beaten and cannot be extended.

---

## 5. Why the ancillas do not buy information (Task 3c, Refuted)

The brief proposes: "a Clifford$+k$-$T$ circuit on $N=n+\lambda$ qubits is described by $O(kN^2)$
bits, and an $\epsilon$-net of $n$-qubit states needs $2^{\Omega(2^n\log(1/\epsilon))}$ points, so
$kN^2=\Omega(2^n\log(1/\epsilon))$ — with $\lambda$ unbounded this gives **no** lower bound on $k$
alone. Confirm that, and confirm that $k=\tilde O(2^{n/3})$ with $\lambda=\tilde O(2^{n/3})$ sits
exactly at the counting boundary."

**This is Refuted.** The description-length accounting is not the right one, because the ancillas can
be compiled away.

**Theorem D (imported; Proved).** *Let $\mathcal R_{k,n}$ be the set of $n$-qubit pure states (up to
global phase) obtainable from $\ket{0}$ by a circuit of Clifford gates, $k$ $T$ gates, arbitrarily
many stabilizer ancillas and postselected Pauli measurements. Then*
$$\log_2\lvert\mathcal R_{k,n}\rvert\ \le\ 2k(k+n)+O(k+n)\qquad\text{for }k\ge n,$$
*independently of the number of ancillas.*

*Proof (LKS §5; the canonical form is BCHK Thm 5.3, arXiv:1904.01124, and GKW Appendix A/A.1).*
Gadgetise each $T$ gate, so the computation is a postselected stabilizer circuit with input
$\ket T^{\otimes k}$; appending stabilizer ancillas is itself a free stabilizer operation, so
BCHK Theorem 5.3 applies with $\nu(\psi_{\mathrm{in}})=k$ and yields $k-n$ independent commuting
Pauli operators $P_1,\dots,P_{k-n}$ on $k$ qubits and a Clifford $C$ on $k$ qubits with
$\ket\phi\otimes\ket S\propto C\,M_{P_1}\cdots M_{P_{k-n}}\ket T^{\otimes k}$. There are at most
$(2\cdot4^k)^{k-n}$ choices of the Pauli tuple; and $\phi$ is determined by the $4^n$ numbers
$\alpha_P=\mathrm{tr}(\rho\,P)$, which depend on $C$ only through its action on the $2n$ Paulis
$X_{k-n+j},Z_{k-n+j}$, i.e. through at most $(2\cdot4^k)^{2n}$ data. Multiply. $\square$

**Consequences (Proved).**
* $\lambda$ has *vanished*. The correct statement of "ancillas are free" is: free for stabilizer rank
  (Efficiency Principle), free for Clifford count, but **worth nothing at all** in the information
  budget, which is governed by $k$ and $n$ only.
* $\epsilon$-covering all of $\mathbb{CP}^{2^n-1}$ (real dimension $2\cdot2^n-2$, packing number at
  separation $2\epsilon$ at least $(c/\epsilon)^{2\cdot2^n-2}$) forces
  $2k(k+n)\ge(2\cdot2^n-2)\log_2(c/\epsilon)$, i.e. $k=\Omega(\sqrt{2^n\log(1/\epsilon)})$ — the
  LKS/GKW bound, re-derived.
* Therefore $k=\tilde O(2^{n/3})$ with $\lambda=\tilde O(2^{n/3})$ is **not** at the counting
  boundary: it is a factor $2^{n/6}$ inside the forbidden region. Any "three-way SELECT-SWAP" or
  "recursive lookup with $N^{1/3}$ blocks" is dead on arrival, and no search for one is warranted.
* The same theorem is why *dirty* ancillas do not help either: BCHK's canonical form does not care
  whether the ancillas started in $\ket0$ or in an unknown stabilizer state.

---

## 6. Where the leverage actually is: the transfer principle

Theorem B says $\ket T^{\otimes m}$ is the hardest state of $T$-count $m$. Read as a *transfer
principle* it is a tool the programme should be using.

**Theorem E (transfer; Proved).** *Let $\psi_n$ be any family of states with
$\tau_\epsilon(\psi_n)\le m(n)$ for some $\epsilon<1-\delta$. Then*
$$\chi_\delta(\ket T^{\otimes m(n)})\ \ge\ \chi_{\delta+\epsilon}(\psi_n).$$
*Proof:* links (ii)–(iv) of Theorem A with $\phi=\psi_n$. $\square$

**Corollary E.1 (Dicke; Proved, conditional on a robust rank bound).** Bärtschi–Eidenbenz
(arXiv:1904.07358, FCT 2019) prepare $D^n_k$ deterministically with $O(kn)$ gates, depth $O(n)$ and
**no ancillas**; the non-Clifford content is $O(kn)$ single-qubit $R_y$ rotations, each synthesised
to error $\epsilon/O(kn)$ by Ross–Selinger (arXiv:1403.2975) with $O(\log(kn/\epsilon))$ $T$ gates.
Hence
$$\tau_\epsilon(D^n_k)=O\big(kn\log(kn/\epsilon)\big)=\tilde O(kn).$$
Therefore, **if** $\chi_{\delta'}(D^n_k)=\Omega_k(n^k)$ for some constant $\delta'>0$, **then**
$$\chi_\delta(\ket T^{\otimes m})\ =\ \tilde\Omega\big(m^{k}/k^{k}\big),\qquad m=\tilde\Theta(kn).$$
For $k=3$ this is a **cubic** lower bound on the approximate stabilizer rank of the magic state — the
exact headline the brief was hunting, reached through a door the cap of §4 does not block, because
$D^n_3$ is an *explicit* state and the hardness certificate need not be a measure argument.
Similarly a robust $\chi_{\delta'}(D^n_{n/2})=2^{\Omega(n)}$ with $\tau=\tilde O(n^2)$ would give
$\chi_\delta(\ket T^{\otimes m})=2^{\tilde\Omega(\sqrt m)}$, superpolynomial.

**This reverses R14's verdict, and the reversal is the point.** `attacks/round6/14` proved that MT's
*hardness engine* (Lemma 3.2 $+$ Lemma 3.6) does not transplant to $D^n_k$, because H3 needs the
target to be a tensor power of an injectable magic state. Correct — but the arrow runs the other
way. One does not need to *reach* $D^n_2$ from $\ket T$; one needs to reach $\ket T^{\otimes m}$'s
bound *from* $D^n_k$, and for that $D^n_k$ needs only a small $T$-count, which it has. R14's
Theorem 5 (the fidelity cap $F(\psi)\le\tilde O(1/B)$) is likewise a constraint on the direction
"$\ket T\to$ target", not on this one; indeed $F(D^n_k)=\Theta_k(\binom nk^{-1})$ and
$F(\ket T^{\otimes m})=2^{-0.2284m}$ with $m=\tilde\Theta(kn)$, so
$F(\ket T^{\otimes m})\ll F(D^n_k)$ and Proposition 3 of R14 is satisfied with room to spare.

**What is needed (the precise open problem this route hands back).**
> **Problem R21.2.** Make one super-quadratic stabilizer-rank lower bound on an explicit family
> $\delta$-robust. Concretely: prove $\chi_\delta(D^n_3)=\Omega(n^3)$, or
> $\chi_\delta(\Psi_G)=\Omega(|E(G)|)$ with the implied constant surviving a constant $\delta$, for
> a constant $\delta>0$. Every lower-bound mechanism the programme owns (projection–separation,
> $X$-type codes, fibre counting, cost-free contractions) is currently an **exact**-rank argument;
> R14 Theorem 5/6 already noted that transcendence-type certificates die at $\delta>0$, but the
> combinatorial/projection certificates do not obviously die — a projector $\Pi$ with
> $\Pi(\mathrm{STAB})\subseteq\mathrm{STAB}\cup\{0\}$ satisfies $\chi_\delta(\Pi\psi)\le\chi_{\delta'}(\psi)$
> with $\delta'=\delta\lVert\Pi\psi\rVert^{-1}$, so robustness costs a factor
> $\lVert\Pi\psi\rVert^{-1}$ per step and the question is whether the mechanism's $\eta/\epsilon$
> accounting survives it. **This is the single most valuable thing R15/R18/R19 could add.**

Note the cost is real and may be prohibitive: an $n$-step mechanism each of whose projections keeps a
constant fraction of the norm amplifies $\delta$ exponentially. A mechanism proving $\Omega(n^3)$ for
$D^n_3$ will need either $O(\log n)$ rounds or norm-preserving steps. Recorded as a warning, not a
refutation.

---

## 7. Dead ends, recorded precisely

**(D1) Beating the $2^{n/2}$ synthesis barrier.** Refuted unconditionally (Theorem C0 lower bound,
GKW Thm 4.1). Sub-items: (a) Rosenthal's Grover-based synthesis — its $\tilde O(2^{n/2})$ query
bound is not a $T$-count bound, and GKW's optimal construction already absorbs its refinement idea;
its $T$-count cannot be below $\Omega(2^{n/2})$. (b) "You only need accuracy $\epsilon$, so
approximate by a sparse superposition first" — the $\epsilon$-dependence of $\tau$ is
$\sqrt{\log(1/\epsilon)}$, so constant accuracy saves a $\sqrt{n}$ and nothing more (Remark A.1).
(c) The three-way SELECT-SWAP: Refuted by Theorem D.

**(D2) A direct counting/union bound on a low-$T$-count ensemble (the brief's Task 4b).** MT's
Lemma 3.2 union-bounds over $\binom{|\mathrm{Stab}_n|}M$ subsets of size $M$, which costs
$\log_2\binom{|\mathrm{Stab}_n|}M\approx\tfrac12Mn^2$ bits; the Lévy concentration exponent supplies
$\Theta(2^n)$ bits, giving $M=\Theta(2^n/n^2)$. Replace Haar by the uniform distribution on
$\mathcal R_{k,n}$: the best per-subset probability bound available without further structure is
$1/\lvert\mathcal R_{k,n}\rvert$, so the union bound needs
$\log_2\lvert\mathcal R_{k,n}\rvert\ge\tfrac12Mn^2$, i.e. by Theorem D
$$M\ \le\ \frac{4k(k+n)}{n^2}+O(1).$$
*(Sketch — the per-subset bound is the honest worst case, not a theorem about every ensemble.)*
Two endpoints are exact and instructive. At $k=\Theta(2^{n/2})$ this reads $M=O(2^n/n^2)$: **the
counting budget of the $k$-$T$-gate ensemble coincides with Haar's exactly at the point where the
ensemble becomes everything** — which is why MT's two ingredients are tight simultaneously
(Cor. C.2). At $k=Cn$, the ensemble the brief proposes, it reads $M=O(1)$: a random Clifford$+Cn$-$T$
circuit output carries only $O(n^2)$ bits, and $O(n^2)$ bits buy $O(1)$ stabilizer states' worth of
hardness. **The union bound on that ensemble fails by an exponential factor, and the failure is
information-theoretic, not technical.** IQP / random quadratic-phase states are worse still: they
form an ensemble of size $2^{O(n^2)}$ (a quadratic form over $\mathbb F_2$ has $\binom n2+n$
coefficients), so the identical budget gives $M=O(1)$. Expander-based constructions with
$\mathrm{poly}(n)$ description length: same, $M=O(1)$.

**(D3) "Ancillas are free, so counting says nothing."** Refuted (Theorem D, §5).

**(D4) Improving MT by a better choice of the intermediate state $\phi$.** Refuted by Theorem B: the
optimum over all choices of $\phi$ *is* $\chi_\delta(\ket T^{\otimes m})$, so there is no slack to
recover; any improvement must come from a better lower bound on some specific $\phi$ (§6), i.e. from
the original problem restricted to a family we can handle.

---

## 8. Corrections to the programme's literature record

* **C14.** `00-brief.md` §2 and `round6/14` record the record as "$\tilde\Omega(m^2)$ by
  Mehraban–Tahmasbi". The current record is $\Omega(m^2/\log^2m)$ for $\delta=\Omega(1)$,
  Gosset–Kothari–Wu arXiv:2411.04790 footnote 8 (Quantum, 22 July 2026). Both papers should be cited
  in `writeup/wstate/main.tex`.
* **C15.** "H2: Low–Kim–Sanders" in `00-brief.md` §2 and `round6/14` §1: the authors are
  **Low, Kliuchnikov and Schaeffer**, arXiv:1812.00954, Quantum **8**, 1375 (2024).
* **C16.** H2 is not merely an upper bound to be improved: the same paper (§5, present already in
  v1, Dec 2018) contains the matching lower bound with unbounded ancillas. Any future text should
  state H2 as $\tau_\epsilon(n)=\Theta(\sqrt{2^n\log(1/\epsilon)}+\log(1/\epsilon))$ and say that the
  MT method is therefore pinned at $m^2$.
* **C17.** LKS's printed lower bound $\Omega(\sqrt{N\log N\log(1/\epsilon)})$ is an overstatement;
  the correct exponent is $\Omega(\sqrt{N\log(1/\epsilon)})$ (GKW fn. 6; independently re-derived
  here in §3).
