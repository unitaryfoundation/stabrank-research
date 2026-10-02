# Round 8 (12 Sept 2026): rebuild the W paper around its *ideas*

## 0. The instruction

> *"What I really would like is that the paper really focusses on the ideas behind the proofs
> (Lagrangians and separation lemma). The results are nice to have, but the ideas are what people are
> interested in. Think hard about restructuring the paper so the ideas are celebrated. Use adversarial
> reviews, role plays (what if someone of this profile reads the paper, profiles being researchers at
> different levels)."*

The paper is `writeup/wstate/main.tex` (25pp, compiles clean). **Do not edit it** unless you are W10;
everyone else writes to their own route file in `attacks/round8/`.

## 1. The diagnosis that prompted this

Measured over the body of the paper:

| section | lines | share |
|---|---|---|
| The rank of the W state | 95 | 10% |
| Weighted states and Clifford orbits | 44 | 5% |
| Linearity is necessary | 24 | 3% |
| Preliminaries | 25 | 3% |
| Approximate rank | 76 | 8% |
| **The magic state** | **487** | **52%** |
| Discussion | 90 | 10% |

**The result the paper is named for is 20% of it.** The abstract still says "the same method applies to
the magic state", but the balance is the other way round: $W_n$ has become the warm-up example for a
method whose best output is elsewhere. That is a symptom; the disease is that the paper is organised
around *results* when its real content is a *method*.

## 2. What the ideas actually are (read this before proposing anything)

**(I) A decomposition is a family of Lagrangians.** A stabilizer state $s$ has Lagrangian
$L_s=\{q\in\F_2^{2n}:W_qs=\pm s\}$. So a decomposition $\psi=\sum_{l\le r}c_ls_l$ is $r$ Lagrangians
plus coefficients. That reframing is the whole paper.

**(II) The projection--separation lemma** (`lem:sep`), and it holds for **every** Lagrangian $L_0$:
$$\chi(\psi)\ \ge\ \min\Big(\lvert\supp_{L_0}\psi\rvert,\ \ 1+\min_{q\notin L_0,\ \epsilon=\pm1}\chi\big(\Pi_{\epsilon W_q}\psi\big)\Big).$$
Three lines: take an optimal decomposition. Either every $L_{s_l}=L_0$ --- then the $s_l$ are members of
one orthonormal basis and you are counting support --- or some $L_{s_j}\ne L_0$, and since both are
$n$-dimensional there is $q\in L_{s_j}\setminus L_0$; projecting onto an eigenspace of $W_q$ annihilates
$s_j$ and maps stabilizer states to stabilizer states or $0$, so the rank drops.
**Read it as a dichotomy: pick a reference frame; either the decomposition lives in your frame, in which
case the problem is combinatorial, or it does not, in which case you get a free move.**

**(III) The frame is a design parameter.** Everyone takes $L_0=L_Z$. It is a *choice*, and choosing it
is where the mathematics happens. Two instances in the paper:
* $L_0=L_Z$ for $W_n$: the support branch is cheap because $W_n$ is sparse, and $X$-sparsity makes each
  projection cost two qubits. Output: $\chi(W_n)=\lceil n/2\rceil$, exactly.
* $L_0=L_{\mathrm{GHZ}}=\langle Z_1Z_2,\dots,Z_{n-1}Z_n,X^{\otimes n}\rangle$ for $\phi^{\otimes n}$: the
  four Paulis on which the separating device fails are exactly the uniform ones
  $\pm I,\pm X^{\otimes n},\pm Y^{\otimes n},\pm Z^{\otimes n}$, and for even $n$ **all four lie in
  $L_{\mathrm{GHZ}}$**, so the bad case is unreachable. Output: $\chi(\phi^{\otimes n})\ge\lfloor n/2\rfloor+1$
  for **every** non-stabilizer single-qubit $\phi$. *The obstruction is not solved, it is hidden.*

**(IV) Cost-free separation.** Overlapping with a stabilizer state on $k$ qubits never increases $\chi$
(\cite{BSS} App. C). So two product terms can be separated by a two-qubit stabilizer state orthogonal to
$\ket T^{\otimes2}$ --- cost two qubits, **no rank loss**. No affine restriction can do this
(`prop:norestriction`). This is what makes the argument *coefficient-aware*: $\ket T^{\otimes n}$ has
full support, so the support branch is vacuous and the entire bound comes from the amplitudes.

**(V) The obstruction is symmetry, not arithmetic** (`prop:symobstruct`). A $k$-qubit stabilizer state
pairs with a symmetric product state only through its symmetric part $f_\lambda(t)=\sum_jA_jt^j$: either
$f_\lambda\equiv0$ and it kills *both* terms (the singlet), or the amplitude ratio is a root of
$f_\lambda$, hence algebraic of degree $\le k$. **So for transcendental $\phi$ no block size works at
all** --- which is *why* the frame must move rather than the device improve.

**(VI) The method's own limits.** Linearity is necessary (`sec:linearity`): $\mathbf 1_{E_n}$ is a
function of $2\lceil\log_2n\rceil$ stabilizer functions, so restriction-type methods cap at $O(\log n)$
for $W_n$. And the efficiency principle (`prop:efficiency`): the terms an operation *loses* --- killed,
or merged onto a common ray --- are at most the rank drop, so a mechanism losing a constant fraction at
constant qubit cost exists only where the rank is already exponential. The method is linear **by
design**, and the paper should say so as a feature of the analysis, not an apology.

## 3. Rules

* **Label every claim** Proved / Sketch / Conjecture / Refuted, and never upgrade someone else's label.
* **Write into your own file continuously**; the session can die and only the file survives.
* Math in `$...$`, no Unicode symbols (Obsidian vault). Final message **at most 100 lines**.
* If you run anything, go through `scripts/run_capped.py --gib 2 --floor 10`, one job at a time.
* **You are reviewing a draft, not defending it.** The most useful thing you can produce is the
  objection nobody else will make.

## 4. Routes

* **W1** `01-architecture.md` --- candidate ideas-first structures, with a recommendation.
* **W2** `02-method-novelty.md` --- **is the method actually new?** The make-or-break question.
* **W3** `03-reader-student.md` --- role-play: second-year PhD student.
* **W4** `04-reader-expert.md` --- role-play: stabilizer-rank expert.
* **W5** `05-reader-referee.md` --- role-play: hostile referee at a top venue.
* **W6** `06-reader-mathematician.md` --- role-play: symplectic/finite-geometry mathematician.
* **W7** `07-reader-user.md` --- role-play: someone who wants to *use* the method on a new target.
* **W8** `08-adversarial-framing.md` --- kill the ideas-first framing.
* **W9** `09-exemplars.md` --- how do celebrated method papers do this?
* **W10** `10-one-page.md` --- write *the* one page that explains the idea.
