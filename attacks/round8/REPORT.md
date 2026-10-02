# Round 8 coordinator report --- rebuilding the W paper around its ideas

Labels: **Verified** (coordinator checked), **Plausible**, **Doubtful**, **Refuted**.

## W3 --- the student reading (`03-reader-student.md`): the framing is not merely buried, it is contradicted

The most useful finding of the round so far, and it is structural rather than cosmetic.

- **$\S1.2$ is titled "The idea of the proof" and never mentions the Lagrangian at all.** It hardcodes
  $L_Z$ and speaks of "Pauli symmetries involving bit flips". **The section named for the idea conceals
  the idea.**
- **"A decomposition is a family of Lagrangians" is never stated anywhere in the paper.** The reframing
  the whole method rests on is not in the text.
- **Idea (III) --- that the frame is a design parameter --- is not obtainable until L744, page 18 of 25.**
- **$\S1.1$ (Results) is written in the vocabulary of $\S2$**: Theorem 1.3 at L83 needs definitions that
  arrive at L157--162, ninety lines later. "Lagrangian" appears in the abstract undefined.
- **The load-bearing fact of the paper --- that the stabilizer states with a given Lagrangian form an
  orthonormal basis --- is delivered as a subordinate clause** at the end of a paragraph (L162). Both
  branches of the dichotomy depend on it.
- **One-sentence and three-sentence summaries come out as different papers** ("the exact rank of $W_n$"
  versus "a dichotomy lemma about choosing a stabilizer frame"), and the reader noticed unprompted.
- **$\S7$ is "a cleaner paper wearing the first one's title"** --- full notation reset at L416, its own
  subsection tree, its own literature comparison, its own conclusion, and it needs nothing from
  $\S\S3$--$6$ except the separation lemma.
- Attention failures located exactly: L291 (Witt, skipped), L325 (a 30-line single-paragraph proof),
  L411 (Remark 6.5 --- four arguments in one unstructured remark, never read, then cited three times as
  if read), L920. Of 12 missing prerequisites, 9 are one-sentence fixes.
- **The page the reader wanted** already exists, scattered across L138--144, L217--226, L527--534,
  L741--746: the separation lemma plus its three-line proof ("already perfect --- do not touch it"),
  the dichotomy in words, and a two-row table contrasting $L_Z$-on-$W_n$ (support branch does the work)
  with $L_{\mathrm{GHZ}}$-on-$\phi^{\otimes n}$ (amplitude branch does the work, bad Paulis hidden
  inside the frame).

> **The argument for the restructuring, and it came from the student rather than the architect:**
> **the method is easier than the results.** The separation lemma was understood on first reading by
> someone who has not read PSV; everything difficult in the paper is support material for results.
> **A results-ordered paper puts the hard bookkeeping in front of the easy idea.**


## W8 --- adversarial (`08-adversarial-framing.md`): **the frame-choice idea is Clifford invariance**

**Verified by the coordinator, step by step.** The Clifford group surjects onto $\mathrm{Sp}(2n,\F_2)$,
which acts transitively on Lagrangians (by Witt --- which the paper itself uses at L291). So for any
$L_0$ there is a Clifford $C$ with $CL_0C^{-1}=L_Z$, and then
$\lvert\supp_{L_0}\psi\rvert=\lvert\supp_{L_Z}C\psi\rvert$, $q\notin L_0\iff CqC^{-1}\notin L_Z$, and
$\chi(\Pi_{\epsilon W_q}\psi)=\chi(\Pi_{\epsilon W_{CqC^{-1}}}C\psi)$. **`lem:sep` at a general $L_0$
applied to $\psi$ is exactly `lem:sep` at $L_Z$ applied to $C\psi$.** The formal generality is vacuous:
"the frame is a free parameter" *is* "$\chi$ is Clifford-invariant, so prove it for any Clifford image".
**A referee who sees this disposes of the framing in one sentence.**

What survives is narrower and real: for $\phi^{\otimes n}$ the Clifford image is no longer a product
state, so the device (`thm:phistep`, entirely about the qubitwise $P_p$) is not *findable* in the rotated
picture. Moving the frame keeps the target in the presentation where its structure is visible. **That is
a gain in how the proof is found, not in what is provable** --- and it cannot carry a title.

Other attacks, outcomes: **the W half is zero evidence** for frame choice ($L_Z$ is the default and
$\supp_{L_Z}$ *is* the ordinary support --- nothing in $\S3$ changes if the lemma is stated only for
$L_Z$), so the paper has **one** instance, conditional on even $n$. The novelty exposure is asymmetric:
if W2 returns "folklore", a results-first paper changes one clause and an ideas-first paper changes
title, abstract, $\S1$ and every header. And a genuinely clever catch: **if the content is really a
method, why is the plan to split the two papers *by target*? Splitting by target is a results-first
act** --- the publication plan already contradicts the proposed framing.

## W5 --- hostile referee (`05-reader-referee.md`): reject at a selective venue, and the caveat that matters

Discarded after reading, as pre-empted and better handled than in most submissions: the record
calibration, the method's linear ceiling, the Lovitz--Steffan comparison in both directions.
Surviving grounds: **(A)** the only record is uniformity in $\phi$, an axis the paper never argues is
load-bearing, while it *regresses* on robustness, the axis it says matters; **(B)** the Discussion rests
on an unavailable companion --- grounds for return without review at most journals; **(C)** 52% magic
state under a W-state title; **(D)** no priority statement for `lem:sep`, so the default is
folklore-until-proven, and the freedom is exercised **once**; **(E)** the two places real work happens,
`prop:norestriction` and `prop:symobstruct`, are buried.

> **The critical caveat, and it converges exactly with W8.** *"If ideas-first means promoting `lem:sep`
> to Section 1, it makes things worse --- it invites the folklore objection directly. If it means
> leading with the dichotomy as a **design question**, with `prop:symobstruct` and `prop:efficiency` as
> the centrepieces and `lem:sep` as setup, that version I would read with interest. That execution
> difference is weak-accept versus fast-reject."*

Venue reading: ideas-first moves the paper **down** the conference ladder and **up** the journal ladder.
And objection **(H)**, which is uncomfortable and correct: the AI-use section explains the manuscript's
texture --- parallel agents optimising for *adding* correct propositions, with no deletion pressure ---
and the verification cost lands on the referee. **That is precisely the bloat the user diagnosed.**

## COORDINATOR: my brief named the wrong centrepiece

Two independent adversarial routes, reasoning differently, reached the same conclusion: **the idea worth
celebrating is not `lem:sep` and not "choose the frame".** W8: *"the load-bearing lemmas are
`lem:xsparse`, `lem:singlet`+`lem:pair`, and `prop:symobstruct`. None of these is `lem:sep`. An
ideas-first restructure around `lem:sep` elevates the least load-bearing component."* W5, independently:
`prop:symobstruct` and `prop:efficiency` as centrepieces, `lem:sep` as setup.

**I accept this. $\S2$ of the brief is amended:** the Lagrangian reformulation is the *lens* --- worth
stating plainly, since the paper never states it --- but the **contributions** are
(i) the **cost-free separator**: a two-qubit stabilizer state orthogonal to $\ket T^{\otimes2}$
separating two product terms at no rank cost, which no affine restriction can do (`prop:norestriction`);
(ii) **`prop:symobstruct`**, which is simultaneously why no arithmetic obstruction exists and why no
cost-free functional repairs the device --- and therefore *why the frame must move*;
(iii) **`prop:efficiency`**, a statement about every mechanism of the class, with the longest half-life
of anything in the paper and independent of W2's verdict.
The frame move is then **one worked instance of repairing an obstruction**, labelled as an instance, and
said outright to be Clifford invariance used deliberately.


## W4 --- expert reader (`04-reader-expert.md`): an overclaim, a tautology, and the deepest structural objection

**An outright overclaim, Verified.** $\S1.1$: *"Theorem 1.1 is the first explicit separation between the
two"* is **false as written**. The paper itself notes $\mathrm{sfc}\le n$ for every state, and with the
published $\chi(\ket T^{\otimes n})=\tilde\Omega(n^2)$ that separation is already in print. Correct
claim: *first exponential* separation, or *first where both are determined*. One word.

**A tautology sold as a theorem.** `cor:fidelity` --- the class is *by construction* a combination of
$m+1$ **orthonormal** stabilizer states, so $F\ge1/(m+1)$ needs no proof; the only content is
$\chi\ge m/2$. The abstract sells it as the fidelity--rank conjecture "holding there". Also: "matched
exactly" for the approximate bounds is true at $b=2,3$ only.

**The hardest technical objection.** *The support branch of `lem:sep` never does quantitative work
anywhere* --- $n+1$ against $\lfloor n/2\rfloor+1$ for $W_n$, $2^n$ for $\ket T$, $2^{n-1}$ for the
universal case. **It is a case exclusion, not a bound.** So `lem:sep` is (P1) plus pigeonhole, two
lines, with no attribution and no novelty statement --- "for a paper rebuilding itself on this lemma
that is disqualifying at a good venue."

> **The deepest structural finding of the round, and it converges with W8 and W5 from a third direction.**
> *The Lagrangian freedom cannot become the method, because the two branches of `lem:sep` pull against
> each other.* Hiding bad Paulis inside $L_0$ requires $\psi$ **symmetric** under them; keeping the
> support branch harmless requires $\psi$ **spread** in the $L_0$-basis. It works for $\phi^{\otimes n}$
> only because that state has $2^{n-1}$ support --- exponential slack. **So the freedom is demonstrated
> usable only on tensor powers, i.e. not on the $W$/Dicke targets that are the paper's reason for
> existing.** Constructive fix: state `lem:sep` as a **specification for $L_0$** (spread, and bad Paulis
> inside), not as a dichotomy whose interesting branch is never used.

**And the same nomination as W5 and W8, reached independently:** the heavy idea is demoted to "a device"
--- *the separating functional need not be a restriction* (`prop:norestriction` + `lem:overlap` +
`lem:singlet`). That parameter has real range, it is chosen by the target's arithmetic, and it is what
left the sparse-support world. **Three of three adversarial routes nominate the separator and
`prop:efficiency`, not `lem:sep`.**

Also: a citation error (QPG's "$\le4$" at $n=4$ is quoted where the exact value is certified in the
author's own Labib--Russo paper); `sec:linearity` is misnamed (it proves *pointwise* methods cap at
$O(\log n)$ for $W_n$); `prop:efficiency`'s scope should be narrowed (PSV and MT are not in its class)
and it is stated for a single $\Pi$ while every real argument is adaptive; five load-bearing loans to
the unavailable companion, three in prose.

### Coordinator: I ran W4's proposed experiment, and it is not the cheap win it looks like

W4 asks: a generic vector in a $d$-dimensional stabilizer-spanned subspace has $\chi=d$ exactly, so its
stabilizer fidelity upper-bounds $\delta_d$; if $F=o(1/d)$ for some such family then the linear form of
Mehraban--Tahmasbi's Conjecture 1.13 falls. I built the complete $36\,720$-ray $4$-qubit dictionary and
minimised $F$ over $400$ random generic vectors per $d$:

| $d$ | 2 | 4 | 8 | 12 | 16 |
|---|---|---|---|---|---|
| $\min F$ | $0.409$ | $0.430$ | $0.437$ | $0.427$ | $0.433$ |
| $F\cdot d$ | $0.82$ | $1.72$ | $3.50$ | $5.13$ | $6.93$ |

**$F$ does not decay at all; $F\cdot d$ grows linearly**, against the W states' $9/8$. **The experiment
is vacuous at $n=4$ for a structural reason:** $d\le2^n=16$, so "generic in a $d$-dimensional subspace"
runs into "generic in the whole space", where $36\,720$ rays are dense and every state has a large
overlap with one. The regime that matters is $d\sim n$ with $2^n\gg d$ --- exactly where $W_n$ lives
($k=n/2$ against dimension $2^n$) --- and testing it needs the *complete* dictionary at $n\ge5$
($2.4\cdot10^6$ rays) or $n=6$ ($3.2\cdot10^8$, out of reach), because showing $F$ *small* requires a
true maximum, not a sampled one. **So this is a two-data-point experiment at best, not a finite
computation at small $n$.** Worth recording: at the one size reachable, generic-subspace states are
*far from extremal* and pose no threat to $\delta_k=\Theta(1/k)$.


## W6 --- the mathematician (`06-reader-mathematician.md`): **the lemma is stated too weakly, and fixing it deletes the GHZ trick**

**Verified by the coordinator, and it is the round's most consequential finding.**

**(2a) The sharp form, same three lines.** The proof gets to *choose* $q\in L_{s_j}\setminus L_0$, so the
inner quantifier should be $\min_{L\ne L_0}\max_{q\in L\setminus L_0}$, not $\min_{q\notin L_0}$.
Strictly stronger. Its force: $L\ne L_0$ with both $n$-dimensional gives $\dim(L\cap L_0)\le n-1$, so
$$\lvert L\setminus L_0\rvert\ \ge\ 2^{n-1}:$$
**at least half of every competing Lagrangian is usable**, and a bad set $B$ defeats the lemma only if
$L\setminus L_0\subseteq B$ for some $L$.

**(2b) Therefore $\S7.6$ is unnecessary and the theorem improves.** For $\phi^{\otimes n}$ the bad set is
the four uniform Paulis, of which **only two lie off $L_Z$** --- $X^{\otimes n}=(1^n,0)$ and
$Y^{\otimes n}=(1^n,1^n)$, since $I$ and $Z^{\otimes n}$ are in $L_Z$. As $2<2^{n-1}$ for $n\ge3$, every
competing Lagrangian contains a usable $q$, **so $L_0=L_Z$ works for every non-stabilizer $\phi$ and
both parities**, giving $\lfloor n/2\rfloor+1$ at even $n$ and $\lfloor n/2\rfloor+2$ at **odd** $n$.
**I verified this by enumerating all Lagrangians: $135$ at $n=3$ and $2295$ at $n=4$, minimum
$\lvert L\setminus L_Z\rvert$ exactly $2^{n-1}$ in both, and zero Lagrangians whose off-$L_Z$ part is
entirely bad.** The edge case is exactly $n=2$, where $L_{\mathrm{GHZ}}$ genuinely is such a Lagrangian.

**Consequences.** It **merges `thm:otherphi` and `thm:universalphi` into one theorem**, **extends the
odd-$n$ improvement from twenty states to all non-stabilizer $\phi$**, and **deletes `lem:ghzlag`,
`lem:ghzsupp` and `lem:mono`**. That is a strengthening *and* a three-lemma deletion --- precisely the
deletion pressure W5 says the manuscript never had.

**It also retires the anecdote.** The GHZ-Lagrangian choice --- which I nominated to the user as the
round's most elegant idea, and which the whole ideas-first plan was to celebrate --- **is a workaround
for a lemma that was stated too weakly.** The elegant content survives one level up, as W6's hierarchy:
(i) $\lvert B\rvert<2^{n-1}$, any frame, no cost; (ii) $B$ isotropic, hide it, paying in the support
branch; (iii) $B$ large and non-isotropic, genuinely stuck --- which is what `prop:symobstruct` is about.

Other findings: the stabilizer states form an $\widehat L$-torsor bundle over the Lagrangian Grassmannian
$\mathrm{Sp}(2n,\F_2)/P_n$ (*that display is idea (I), and the paper never writes it*); the induction is a
walk on the **dual polar space** with $d(L,L')=\mathrm{codim}(L\cap L')$, and a Pauli projection **moves a
Lagrangian a distance at most 1**; `lem:ghzsupp` is the $k=1$ case of a **Donoho--Stark uncertainty
principle** for transverse frames; $E_n\cup\{0\}$ is a **Sidon set**, which is the missing name for
`lem:xsparse`'s hypothesis; and `prop:efficiency`'s threshold is re-derivable geometrically by pigeonhole
in the dual polar space --- "much more convincing than the current framing".

## W2 --- novelty (`02-method-novelty.md`): verdict **(c)**, and a better headline

**The lemma is new as a statement; its *shape* is a named technique; frame-choice is new inside
stabilizer rank but is not new mathematics.**

- **The shape is the substitution method** from tensor rank --- Alexeev--Forbes--Tsimerman (CCC 2011,
  Lemma B.1), Pan 1966, Landsberg $\S5.3$, restated in Wang--Seigal Thm 2.1, whose own gloss ("zeroing
  the summands in a rank decomposition by applying projection maps, keeping track of the number of
  summands zeroed") **describes `lem:sep` and `prop:efficiency` verbatim.** `prop:efficiency` is that
  method's standard accounting identity; what is new there is only the $\eta$-versus-$\epsilon$ calculus.
- **PSV differs on three axes**: their killing device is always $\Pi_{\pm Z^a}$, a Pauli *inside* $L_Z$;
  they kill in bulk rather than peeling, with no rank-drop bookkeeping; and they are coefficient-blind by
  design. **No one projects onto a Pauli eigenspace to kill one term.**
- **BSS is closer than the paper admits**: App. C already uses "Pauli measurement is free". What BSS lack
  is the **strict drop** $\chi(\Pi\psi)\le\chi(\psi)-1$ with $q$ chosen from a term's Lagrangian, plus the
  dichotomy saying when such a $q$ exists. **That, narrowly, is the new content.**
- Overclaims to fix: $\S$`sec:universal`'s *"every argument so far has taken $L_0=L_Z$ out of habit"* is
  **false** --- nobody had the lemma, so there was no habit; and **"coefficient-aware" is not
  distinguishing** (Lovitz--Steffan's subset-sum bound is entirely about coefficients), so narrow it to
  "simultaneously coefficient-aware *and* inductive". `prop:f2rank` remains uncleared and is the likeliest
  precedent risk.

> **W2's proposed headline, which survives every attack in this round:** *the first stabilizer-rank
> argument using a Pauli with nonzero $X$-part* --- with `prop:logcap` proving that the $Z$-only methods
> provably cannot reach $\chi(W_n)$. **A separation, not a slogan.**

## W9 --- exemplars (`09-exemplars.md`)

Measured: pages before the central lemma --- CLP 2, Ellenberg--Gijswijt 1, Maynard 3, Beame 2--3, Huang 3;
**ours $\approx5$, after seven numbered statements.** Beame's *Switching Lemma Primer* is 8% intro / **69%
tool** / 22% three applications --- the proposed shape, with evidence it works. Croot--Lev--Pach's lemma is
one page of six and still got the method named after it, **because the lemma contains no capsets:
decontextualisation, not length, makes a technique legible.** PSV puts its own barrier in $\S1.5$ of the
introduction --- precedent in the same subfield for promoting limits.

> **The failure mode is BSS, in our own bibliography.** Same framing as proposed, and it did not take: the
> unifying idea is never a numbered statement, the theorems are one per demonstration, and the reusable
> content sits in Appendix C --- which is exactly how we ourselves cite it, twice. **A method framing
> whose method is not a numbered, named, target-free statement gets mined, not adopted.**

Recommendations: `lem:sep` on page 2 with its proof, before any theorem; a $\S3$ "The method" mentioning
**no target state**; name the application sections after the *branch of the dichotomy* rather than the
state; title *Lagrangians and stabilizer rank* (object-shaped, no claim); and **do not add a fourth
application** --- BSS had four, Ellenberg--Gijswijt had one.


## W7 --- the user (`07-reader-user.md`): **there is a method, and it works cold on a new target**

The strongest evidence in the round, because it is empirical. W7 extracted a template **R0--R6** from the
paper alone, then ran it on targets the paper does not treat.

- **$D^n_2$: success.** Family $\{\mathbf 1_{\{1\le\lvert x\rvert\le2\}}+c\,\delta_0\}$, frame $L_Z$,
  device = affine restriction, with the $\lvert a\rvert=1$ case needing a genuinely *affine* (even-weight)
  restriction because the weight-two layer and the shifted weight-one layer sit in different parity
  cosets. Machine-checked at $n=5,6,7$ over all $a\ne0$, all $b$, both signs: **0 failures**. Output
  $\chi(D^n_2)\ge\lfloor(n-1)/3\rfloor+1$. **The recipe run cold gets about two-thirds of the bespoke
  constant** the companion obtains by a different route.
- **$W_a\otimes W_b$: mechanical, twenty minutes**, reproducing the paper's own remark exactly.
- **A cubic-phase state: informative failure** --- the cost-free device is *not even defined* there, since
  nothing factors and the contraction is a function rather than a scalar. **"The recipe told me in advance
  what to compute and where it would fail."**
- **$\ket u^{\otimes n}+\lambda\ket v^{\otimes n}$: dies at R0**, the family doubling per step, and closing
  it is impossible at every $k$ by `prop:symobstruct`.

**Verdict: yes, a method, for targets that are sparse, product across a bounded cut, or sparse after one
affine restriction.** Not three arguments sharing a lemma --- they share a lemma *and* a template.
**"What makes it look like three arguments is that the template's parameters are presented as narrative
beats rather than as choices."**

**What the paper is missing, in W7's priority order:** (i) **R0 is absent** --- the induction runs on a
*family*, not a state, and the free parameters exist to absorb coefficients the projection can zero;
(ii) **the device library is never named** --- D1 affine restriction (needs sparsity), D2 cost-free
stabilizer contraction (needs a product cut); "these are the two moves, and it is not written down";
(iii) **the domain is never stated**, so the step reads as general as `lem:sep`; (iv) **no worked
non-example** --- one paragraph on the cubic-phase state would define the domain better than any positive
exposition; (v) affine non-coordinate restrictions are absent from the toolbox although the $D^n_2$ bound
needs one; (vi) **promote `prop:symobstruct`** from a footnote on the uniform case to what it is, the
general limit theorem on device D2.

## W10 --- the one page (`10-one-page.md`)

Delivered, compiling against the paper's preamble, and it makes one structural improvement worth more
than the prose: **state the lemma as a *specification for $L_0$*** --- (i) $\psi$ spread in
$\mathcal B_{L_0}$ so the first branch never binds, (ii) every Pauli the mechanism cannot handle lying
*inside* $L_0$ so the quantifier never reaches it --- **with the table's two rows being those two
conditions.** That converts "the frame is a free parameter" from an assertion into a stated principle
with two instances, and it absorbs W4's objection that the support branch never does quantitative work.
It also says out loud that the two conditions **pull against each other**, and that the second column
meets both only because a tensor power has exponential support in every frame.

Chooses object-first over question-first, for a good reason: W4's sharpest objection is that `lem:sep` is
"(P1) plus pigeonhole", and a question-first opening walks into it. Flags that the page **replaces
$\S1.2$ outright** (the section currently titled "The idea of the proof", which never mentions the
Lagrangian), that $\ket T$ should not be named on it, and that **the page ships incomplete without an
attribution footnote for `lem:sep`** --- which W2 has now supplied.


## W1 --- architecture (`01-architecture.md`): the diagnosis was wrong, and the task is smaller than it looked

**Two measurements that change everything, both verified by the coordinator.**

1. **My "52% magic state" was a line-counting artifact.** By *characters* the magic-state section is
   **29.2%**. The real outlier is that **introduction plus discussion are 35%** --- **a third of the paper
   is already *about* the method**, scattered across the two places nobody reads.
   **The ideas are homeless, not absent. This is a relocation problem, not a rewrite.**
2. **The magic-state section proves its theorem twice.** `lem:Tproj` / `thm:Tproj-lower` / `lem:pair` /
   `cor:Tcheap` / `thm:T` are the $\phi=\ket T$ case of `lem:phiproj` / `thm:phistep` /
   `cor:phinonuniform` / `thm:otherphi`, which is *strictly stronger at odd $n$*. **Six numbered
   statements are a worked special case of four later ones.** Collapsing that and relocating two
   paragraphs frees $\approx10\%$ --- **enough to pay for all the new design material with nothing cut.**

**The spine, after two moves.** W8's deflation stands (frame choice *is* Clifford invariance) but stops
one step short. **What *decides* the frame is a theorem about the device**: `prop:symobstruct` computes
the device's **failure set** --- four Paulis, every block size, transcendental $c$ --- and that set
*commutes*, hence is excusable. So the spine is

> **a device has a failure set; compute it; then either repair it or excuse it by putting it inside your
> frame**

with **three genuine instances (empty / repaired / excused)** where the frame-choice spine had one.
W4 and W5 reached this independently; W5: *"that version I would read with interest --- the difference
between a weak accept and a fast reject."*

**A second correction to my brief.** I wrote that "$W_n$ is the case where the support branch carries the
argument". **False** --- W4 checked all three inductions and the support branch is never binding (slack
$2$, then exponential, then exponential). It is a **case exclusion, never consulted for a number.** So
the paper's central table cannot use the two branches as its columns; the columns must be **what makes
the projection cheap**. This also resolves a collision between W9 (name sections after the branch) and
W4 (the branches do not differ): **section names come from the disposal of the failure set.**

**One paper, not two**, with a test attached: W3's datum that $\S7$ needs nothing but `lem:sep` reads to
W8 as "split it"; W1 reads it as the defect the rebuild exists to fix --- *if, after the rebuild, $\S6$
can still be read without $\S\S4$--$5$, the rebuild failed.*

**Open decisions W1 flags:** whether `prop:symobstruct` belongs in the target-free method section (W5:
a section containing one three-line lemma is a fast reject); approximate rank as appendix versus moving
to the companion; and whether $W_n$ stays first given the record is at the end.

## COORDINATOR: the round's answer

**Restructure --- but it is relocation plus one deletion, not a rewrite.**
1. **Take W6's sharp lemma.** $\min_{L\ne L_0}\max_{q\in L\setminus L_0}$, giving $\lvert L\setminus L_0\rvert\ge2^{n-1}$.
   It merges two theorems, extends the odd-$n$ bound from twenty states to all $\phi$, and **deletes
   `lem:ghzlag`, `lem:ghzsupp`, `lem:mono`.** Verified over all Lagrangians at $n=3,4$.
2. **Collapse the duplicated magic-state development** (W1): six statements are a special case of four.
3. **Relocate the 35%** that is already about the method into a target-free method section on page 2,
   per W9's exemplar data (the number to beat is two pages; ours is five, after seven numbered statements).
4. **Spine = failure sets, not frame choice.** Three instances, not one.
5. **Centrepieces = the cost-free separator, `prop:symobstruct`, `prop:efficiency`** --- nominated
   independently by W4, W5 and W8; `lem:sep` is setup, with W2's attribution footnote.
6. **Add what W7 found missing**: the family-closure step, the two-device library with preconditions, the
   domain, and one worked non-example.
7. **Fix the overclaims**: "first explicit separation" (W4), "out of habit" and "coefficient-aware" (W2).
