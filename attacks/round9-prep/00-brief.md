# Stage 2 --- the restructure. Shared brief.

Target structure: **Candidate E**, `attacks/round8/01-architecture.md` $\S6bis$. Read that table first.
Work order: tail of `attacks/round8/REPORT.md`. Do not re-derive either; they are settled.

## What stage 1 already did (the paper on disk is NOT the paper round 8 read)

`writeup/wstate/main.tex`, 26pp, compiles with 0 warnings. Changes:

- `lem:sep` is now **sharp**: $\chi(\psi)\ge\min(|\supp_{L_0}\psi|,\,1+\min_{L\ne L_0}\max_{q\in L\setminus L_0}\min_\epsilon\chi(\Pi_{\epsilon W_q}\psi))$. We choose $q$, the adversary chooses $L$.
- **New `cor:sepbad`**: if $|B\setminus L_0|<2^{n-1}$ and the per-step estimate holds off $L_0\cup B$, the bound goes through. Because $L\ne L_0\Rightarrow|L\setminus L_0|\ge2^{n-1}$.
- `thm:universalphi` is **merged and universal**: every non-stabilizer single-qubit $\phi$, every $n$, $\lfloor n/2\rfloor+1$ even and $\lfloor n/2\rfloor+2$ odd. `thm:otherphi`, `lem:ghzlag`, `lem:ghzsupp`, `lem:mono` are **deleted**.
- `thm:T` **strengthened** to the same two-parity form; tight at $n=1,2,3$.
- New `rem:n2` ($n=2$ is the one genuine edge case, verified by enumerating all Lagrangians at $n=2,3,4$) and `rem:ghz` (the isotropic-hiding principle, kept as a remark).
- Overclaims fixed: exponential (not first) separation; "out of habit" gone; "coefficient-aware" narrowed.

**Consequence for the spine.** The disposal hierarchy is now four-tiered, and it is already written out at the end of `rem:ghz`:

| failure set $B$ | disposal | instance |
|---|---|---|
| empty | nothing to do | $W_n$ (device D1), $\ket T^{\otimes n}$ (device D2) |
| $\abs{B\setminus L_0}<2^{n-1}$ | **free** --- the frame stays a free parameter | $\ket\phi^{\otimes n}$, via `cor:sepbad` |
| large but isotropic | hide it inside $L_0$; the frame is spent | GHZ Lagrangian, even $n$ (`rem:ghz`) |
| large, non-isotropic | genuine obstruction | `prop:symobstruct` |

That is **four instances where Candidate E had three**, and the fourth is the limit theorem. Use it.

## Rules

- **Nobody edits `writeup/wstate/main.tex`.** One integrator does that in wave 2. You write LaTeX into your own file in `attacks/round9-prep/`.
- LaTeX you hand over must **compile against the paper's preamble** (test it yourself in a scratch file; `pdflatex` is on PATH). Pure ASCII. Reuse the paper's macros (`\ket`, `\chi`, `\supp`, `\F`, `\bone`, `\abs`).
- Cite by existing label so the integrator can splice without renumbering.
- `uv run python` for Python; no GNU `timeout`; one background job at a time, under `scripts/run_capped.py`.
- Report in **under 100 lines**. Save your file before reporting --- the session can run out of tokens.
- If your piece turns out to be a bad idea, say so and say why. A refusal with a reason is worth more than filler.

---

## CORRECTION issued mid-stage (D4 reported; coordinator verified)

**Two of the four tiers are hollow, and the brief above oversold them.** After stage 1 all three
applications run at $L_0=L_Z$:

| target | frame | failure set |
|---|---|---|
| $W_n$ (`thm:main`) | $L_Z$ | $B=\varnothing$ |
| $\ket T^{\otimes n}$ (`thm:T`) | $L_Z$ | $B=\varnothing$ (`cor:Tcheap` covers every $q$ with $a\ne0$) |
| $\ket\phi^{\otimes n}$ (`thm:universalphi`) | $L_Z$ | $\abs{B\setminus L_Z}=2<2^{n-1}$ |

**Zero of three choose a Lagrangian.** Tier 2 (small $B$, disposed of by counting) is the only tier
ever consulted for a number; tier 3 survives only at $n=2$ (`rem:n2`) and in the route `rem:ghz`
itself calls superseded; tier 4 has no target, only `prop:symobstruct`.

Consequences, binding on every drafter and on the integrator:
1. The hierarchy is a **classification with two occupied rows**, not a four-fold escalation. Display it,
   but do not organise the paper as an escalation through it --- that is W5's padding attack and W8's
   deflation with the evidence now on their side.
2. The spine is the **calculus**: compute the device's failure set, then check $\abs{B\setminus L_0}<2^{n-1}$.
   One move, done three times. That is what `cor:sepbad` is for.
3. Candidate E's $\S6$ title, "A failure set that can only be excused", describes nothing in the paper.
   E's escalation is really empty / empty / small.
4. "Choosing the Lagrangian" should not be a section (D4's own verdict on its own deliverable): it becomes
   the first subsection of the limits section, *"The frame: when it is free and what it costs"*.
5. Say the last two rows are unexercised, in one sentence, rather than hiding it.

**Two new lemmas from D4, both verified by the coordinator**, which convert W4's "the two conditions pull
against each other" from a caution into an exchange rate:
- `lem:framecost`: if $S\subseteq L_0$ has dimension $d$ and $W_q\psi=\epsilon_q\psi$ on $S$, then
  $\abs{\supp_{L_0}\psi}\le2^{\,n-d}$ --- each hidden symmetry halves the support branch. Budget:
  $\log_2(\abs{\supp_{L_0}\psi}/c)$ independent symmetries; $n-3$ for $\ket\phi^{\otimes n}$, **one** for $g_n$.
- `lem:framefid`: $\abs{\supp_{L_0}\psi}\ge1/F(\psi)$ for *every* $L_0$ --- the rigorous form of
  "a tensor power has exponential support in every frame", and the reason $W_n$-type targets cannot
  afford a frame move at all.

---

## SECOND CORRECTION: the budget (D5 measured it; binding on everyone)

W1 promised the magic-state collapse would free $\approx10\%$ and pay for all new material. **It frees
2.7%.** D5's measurement: removed 6401 chars, added back 3544, net 2857 of a 104754-char body. The
*ceiling* --- deleting every $\ket T$-specific object --- is 5.49% and is unreachable, because
`prop:norestriction` consumes both `lem:singlet` and `lem:Tproj`'s explicit $d_p$, and it is the only
negative result about the restriction primitive. The rest of W1's 10% was relocation, which frees zero.

**The paper must not grow.** The complaint that started this restructure was bloat; a restructure that
adds pages answers it backwards. Budget: 26pp now, 26pp or fewer after.

**Where the missing 7% comes from --- the resolution, and the test of the whole rebuild.**
D1's `prop:master` (verified by the coordinator) states the induction once, in general: given a family,
a library of cost $\le c$, a frame and a failure set, the three conditions (i) counting
$\abs{B_n\setminus L_0}<2^{n-1}$, (ii) $L_0$-spread at rate $m(n)$, (iii) a base, give
$\chi_{\mathcal F}(n)\ge\lfloor(n-n_0)/c\rfloor+b$.

> **Each application must become a call to `prop:master`, not a re-derivation of it.**

That is W1's test ("if $\S6$ can still be read without $\S\S4$--5, the rebuild failed") in operational
form, and it is where the characters come from: three inductions collapse into three verifications of
(i)--(iii). **The method section pays for itself out of the applications, not out of the $\ket T$
collapse.** If an application cannot be phrased as such a call, that is a finding to be named, not
forced.

## D5's verdict on the $\ket T$ development

Stage 1's defence was half wrong. **Empty vs. small failure set is a size difference inside one tier,
not a kind difference** --- $\ket T$'s Bloch vector is an edge direction, so $H_T$ has order 2, and the
paper's own unnumbered paragraph already proves $\eqref{eq:star}$ at the uniform Paulis for all twenty
symmetry-axis states; `lem:pair` + `cor:Tcheap` reprove by hand, for one state, what
`cor:phinonuniform` proves for twenty. This independently confirms D4. What survives is the second
ground only: `lem:Tproj` and `lem:singlet` are **load-bearing for `prop:norestriction`** (3145 chars,
wholly $\ket T$-specific, no general analogue). Verdict: **keep them as examples, never as lemmas**
(1290 chars instead of 1944); `thm:T` becomes a corollary; `thm:Tproj-lower`, `lem:pair`, `cor:Tcheap`
die; the twenty-states paragraph is promoted to a numbered `cor:symphi`.

---

## NEW THEOREM (D6; verified independently by the coordinator)

**$\chi(\ket\phi^{\otimes2})\le2\iff H_\phi\ne\{1\}$**, i.e. iff the Bloch vector of $\ket\phi$ lies on a
symmetry axis of the octahedron. Exactly 26 projective points in three Clifford orbits: 6 vertices
(stabilizer, $\chi=1$), 12 edge midpoints ($\chi=2$; the Clifford orbit of $\ket T$), 8 face centres
($\chi=2$; the orbit of $\ket F=\ket0+\tfrac{\sqrt3-1}2(1+i)\ket1$). Everywhere else
$\chi(\ket\phi^{\otimes2})=3$ exactly.

**Proof** (no computer needed): identify $\C^2\otimes\C^2$ with $2\times2$ matrices, $\ket\phi^{\otimes2}\mapsto\phi\phi^\top$
(symmetric, rank one). By the paper's own `lem:twoqubit` the 60 stabilizer states are the 36 rank-one
$uv^\top$ and the 24 Cliffords. Splitting $\phi\phi^\top=c_1M_1+c_2M_2$ into three cases gives $\phi$
stabilizer, or $\phi$ stabilizer, or $\phi\propto C_1v$ with $v$ an eigenvector of a non-scalar Clifford
--- i.e. $H_\phi\ne\{1\}$. Converse by the two displayed decompositions plus Clifford invariance of $\chi$.

**Coordinator's verification.** $\ket F$'s Bloch vector is $(1,1,1)/\sqrt3$ to machine precision; both
brackets of the displayed $\ket F^{\otimes2}$ decomposition have stabilizer group of order 4, hence are
stabilizer states; the reconstruction is exact to $1.7\times10^{-16}$; and the coefficients check by hand
($c^2=(2-\sqrt3)i$). D6's own exact $\Q(i)$ enumeration over all $\binom{60}2$ pairs found 0 lines
containing the conic, 25 affine roots $+\infty=26$ points, orbit sizes $6+12+8$, and 0 Clifford-invariance
violations. Note only 7 of the 25 affine roots are real --- **the real slice misses all 8 face states**,
which is why my own spot-check saw only $\ket T$.

**Upgraded `thm:universalphi`.** For non-stabilizer $\ket\phi$: $\chi(\ket\phi^{\otimes n})\ge\lfloor n/2\rfloor+2$
for every $n\ge1$, except $n$ even with $H_\phi\ne\{1\}$, where it is $\lfloor n/2\rfloor+1$. The exception
is exactly 20 states. Induction step, `cor:sepbad`, `thm:phistep`, `cor:phinonuniform` all untouched --- only
the base changes.

**The coincidence worth celebrating.** Those 20 states are *the same 20* the paper already isolates after
`cor:phinonuniform` --- the ones whose induction step survives the uniform Paulis. **The states of large
Clifford symmetry pay at the base exactly what they save at the step.**

**Knock-on:** the abstract and `thm:Tintro` state the old two-parity form and must change; $\ket T$ is one
of the exceptions, so the magic state is now a distinguished special case, not the general one.
**What blocks a fully uniform bound:** $\chi(\ket T^{\otimes2})=2$ exactly, so no sharpening of the base
lifts the 20; that would need $\chi(\ket T^{\otimes4})\ge4$ (literature has only $\le4$) or a device that
gains at the step.

---

## ERROR FOUND IN THE PAPER AND FIXED (D2 flagged; coordinator verified and patched)

The unnumbered paragraph in `sec:otherphi` claimed that for **all twenty** states with $H_\phi\ne\{1\}$
the induction step is available at both uniform points. **It is 12 of the 20, not 20.**

The argument said conjugation by $X$ or $Y$ "moves every edge direction". True as a vector, false
*up to sign* --- and up to sign is what matters, since a rotation by $\pi$ about $-\hat n$ is the same
rotation (and one by $2\pi/3$ about $-\hat n$ is its inverse), so $P\in N_G(H_\phi)$ exactly when
$P\hat n=\pm\hat n$. An edge axis orthogonal to the rotation axis --- $(0,1,1)/\sqrt2$ under $X$ ---
goes to $-\hat n$, so $X$ normalises $H_\phi$ and the step genuinely fails there.

Verified by computing $N_G(H_\phi)$ over the 24 octahedral rotations for all 10 axes:

| axis class | states | both uniform points usable at $L_Z$ |
|---|---|---|
| three-fold $(\pm1,\pm1,\pm1)/\sqrt3$ | 8 | yes |
| edge, axis in the $xy$-plane $(\pm1,\pm1,0)/\sqrt2$ --- includes $\ket T$ | 4 | yes |
| edge, axis in the $xz$- or $yz$-plane | 8 | **no** --- exactly one of the two fails |

**Nothing breaks.** $\ket T$ is in the good class, so `cor:Tcheap` and `thm:T` stand; `thm:universalphi`
avoids both points via `cor:sepbad` regardless; `prop:uniformfail` and `prop:symobstruct` are untouched.

**And it hands the paper the one thing D4 said it lacked.** The twelve edge states are a single Clifford
orbit, so the eight bad ones are not different in kind: conjugating by a Clifford that rotates the axis
into the $xy$-plane restores both points, at the cost of replacing $L_Z$ by its image. **This is the one
place in the paper where the freedom in $L_0$ does visible work** --- and it is honest, because no
theorem needs it. Patched into `main.tex`; rebuilds clean.

**Cost: the paper is now 27pp.** One page over budget. The integrator must reclaim it.

**Consequence for D2's coincidence sentence:** it needs the frame qualifier. The clean form is that
$H_\phi\ne\{1\}$ is exactly the condition under which *some* frame disposes of the uniform Paulis, and
exactly the condition under which $\chi(\ket\phi^{\otimes2})=2$ --- both Clifford-invariant statements;
the 12-versus-8 split is an artefact of fixing $L_Z$.

## D3 (domain, non-example, toolbox) --- delivered

`def:admissible` + `prop:machine`. Two structural results worth more than the transcription:
- **`rem:budget`**: each bit-flip pattern $a$ carries $2^m$ points $(a,b)$, and $2^m>2^{m-1}$, so **a
  failure criterion depending on $a$ alone is never affordable**. The budget permits under half a point
  per $a$ on average. This is exactly why `cor:sepbad` rescues $\ket\phi^{\otimes n}$ (two points, one
  $b$ apiece) and can rescue nothing whose device fails on a whole $b$-fibre.
- **`lem:nodescent`**: a family closed under the step at cost 0 contains a stabilizer state, so its floor
  is 1. Descent is mandatory; closure pulls against the floor; `lem:reduce`'s free $\gamma$ is the
  mildest form of that trade.

**Non-example (cubic phase state):** fails clause (iii) at the quantifier $\max_{q\in L\setminus L_0}$.
Take $L_1=\langle X_1,Z_2,\dots,Z_n\rangle$, whose $L_1\setminus L_Z$ is **exactly $2^{n-1}$ points**;
the adversary puts a term as harmless as $\ket+\ket{0^{n-1}}$ there, every usable Pauli then has
bit-flip pattern $e_1$, and the return to a full-support unimodular family costs
$c\ge\lfloor(n-1)/2\rfloor$ (verified exhaustively over all affine subspaces for $n\le7$).
**`cor:sepbad` misses by one phase-space point.**

**Two corrections to W7**, both checked: (a) D2 *is* defined against a non-product target --- $H_n$ is
symmetric so annihilation is four equations, not $2^{n-k}$, and such $\lambda$ exist; what fails is that
the $\Z_8$ degree is not preserved, so the cubic family is not closed under D2 either; (b) W7's
$\mathrm{rank}(D_ae_3)=\Theta(n)$ is true at $a=e_1$ but false at $a=1^n$ (rank 0, even $n$) --- which is
why the non-example must be stated at a Lagrangian, not "for all $a$".

**Did stage 1 widen the domain?** In shape, yes; in size, barely. Any shape of $B$ is now allowed with
$\abs{B\setminus L_0}<2^{n-1}$, but that is under half a point per bit-flip pattern, so the gain is
$\ket\phi^{\otimes n}$ with the frame left free **and nothing else**. W7's domain stands as a list of
shapes; what changed is the disposal, not the class of targets.

**Interface demand on D1:** the non-example attaches to the *family*, not the device --- if `def:family`
does not carry the floor $\mu_{\mathcal F}$, `lem:nodescent` and the non-example have nothing to attach to.
