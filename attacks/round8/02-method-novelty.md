# W2 — is the method actually new? (12 Sept 2026)

**Verdict: (c), in a precise form.** The *statement* of Lemma `lem:sep` is new — I find nothing like
it in the stabilizer-rank literature. Its *shape* is not: it is an instance of the **substitution
method** of algebraic complexity, a named technique with a forty-year literature. The *"frame is a
free parameter"* move is new **within stabilizer rank** but is not a new idea in mathematics; it is
the standard "choose good coordinates" step of the substitution method, transplanted onto the
Lagrangian Grassmannian. An ideas-first paper survives this — the transplant is the contribution
and it is a real one — **but only if it says so in the first paragraph**. Claiming the dichotomy as
unprecedented would be an overclaim a referee in algebraic complexity would catch on sight.

Labels below: **Proved** = I verified the source text; **Sketch** = inferred from abstract/summary.

---

## 1. The lemma's ingredients are each folklore (Proved)

| ingredient | where it already is |
|---|---|
| Lagrangian $L_s\subset\F_2^{2n}$ $\leftrightarrow$ stabilizer state; $L_s^\perp=L_s$ | Dehaene–De Moor 2003, van den Nest 2005, Gross 2006. Textbook. Paper already cites `DDM,vdN`. |
| stabilizer states with a common $L$ form an orthonormal basis (MUB structure) | standard; $\lvert LG(n,2n)(\F_2)\rvert=\prod_{k\le n}(2^k+1)$ maximal commuting classes |
| $\Pi_{\epsilon Q}s$ is a stabilizer state or $0$; Cliffords + postselected Pauli measurements do not increase $\chi$ | BSS App. C (**asserted, not proved**: *"Since the latter do not increase stabilizer rank"*); operationalised in Bravyi–Gosset 1601.07601 App. E and BBCCGH 1808.00128 |
| using that monotonicity to *transfer* a lower bound | **BSS App. C already does this** — $\chi_{\tau(\phi)}\ge\chi(\phi)$ is exactly "Pauli measurement is free, so push the bound along" |

So the atoms are all present in BSS. **What BSS do not have is the drop.** They use
$\chi(\Pi\psi)\le\chi(\psi)$; `lem:sep` uses $\chi(\Pi_{\epsilon W_q}\psi)\le\chi(\psi)-1$ for a
$q$ *chosen from the Lagrangian of a term*. That strict drop, plus the dichotomy that says when such
a $q$ exists, is the new content. **This is the sentence the rewrite should be built on**, and it is
narrower than "the lemma is new".

## 2. The shape is the substitution method (Proved)

Alexeev–Forbes–Tsimerman, *Tensor Rank: Some Lower and Upper Bounds*, CCC 2011 (arXiv:1102.0072),
Lemma B.1; restated e.g. in Wang–Seigal arXiv:2202.11740 Thm. 2.1 (also Seigal 2020 Thm. 4.4, Shitov
2020 Lem. 4.6); origin Pan 1966; exposition in Landsberg, *Tensors: Geometry and Applications* §5.3;
border version Landsberg–Michałek. Statement:

$$\mathrm{rk}\,\mathcal T\ \ge\ 1+\min_{c_1,\dots,c_{n-1}}\mathrm{rk}\big(\mathcal T^j_1+c_1\mathcal T^j_n\ \lvert\ \cdots\big).$$

Compare `lem:sep`: $\chi(\psi)\ge 1+\min_{q\notin L_0,\epsilon}\chi(\Pi_{\epsilon W_q}\psi)$. Same
object: *"$1+\min$ over a free parameter of the rank of a reduced target"*. Wang–Seigal's own gloss
of the method — "zeroing the summands in a rank decomposition by applying appropriate projection
maps, with a lower bound obtained by keeping track of the number of summands zeroed" — is a
verbatim description of `lem:sep` **and** of `prop:efficiency` (terms lost $\le$ rank drop). The
efficiency principle is the substitution method's own accounting identity; what is new there is the
quantitative $\eta$ vs $\epsilon$ trade-off and its consequence, not the identity.

The degenerate branch also has a counterpart: in the substitution method the argument stalls when
the slices fail to be "concise"/independent; here it stalls when all $L_{s_j}=L_0$, and the paper
turns the stall into the $\lvert\mathrm{supp}_{L_0}\psi\rvert$ branch. That is a genuinely nice move
— substitution-method papers usually just assume conciseness — but it is a refinement of a known
pattern, not a new pattern.

**Consequence for the rewrite: situate, don't claim.** "This is the substitution method of algebraic
complexity, run on the Lagrangian Grassmannian instead of on tensor slices" is a *stronger* opening
than "we introduce a new lemma", because it tells the reader in one line what the object is, and it
is unfalsifiable.

## 3. Closest prior art *inside* stabilizer rank: PSV — and how it differs (Proved)

PSV arXiv:2106.03214 §3 (Lemma 3.1, Claims 3.3–3.4). Three differences, all load-bearing:

1. **Their killing device is always $Z$-type.** Restriction to $\{x:a\cdot x=\beta\}$ is
   $\Pi_{\pm Z^a}$, i.e. a Pauli *inside* $L_Z$. They never apply a Pauli with nonzero $X$-part.
   In the paper's language: PSV have only the $L_0=L_Z$ frame **and only the projections that the
   frame forbids you from using productively**. `prop:logcap` is the theorem that this is fatal for
   $W_n$.
2. **They do not peel.** Claim 3.3 kills terms *in bulk* — one restriction to codimension $3r$ makes
   every $1_{A_j}$ constant, killing all $j\notin S$ at once — and then the actual argument is a
   **common-symmetry** argument: find $v$ with $\Delta_v q_j=0$ for all surviving $j$ (Claim 3.4),
   so $F(y)=F(y+v)$. They exploit what the *surviving* terms share; the paper exploits what removing
   *one* term costs. No induction, no rank-drop bookkeeping, no recursion on the target.
3. **They are coefficient-blind by design** — PSV say so (§1.5: the argument "extend[s] to any
   representation of $H_n$ as an arbitrary function of $r$ stabilizer functions"). The paper's method
   is not. This is the sharpest true contrast and the paper already makes it.

Other methods, checked, all disjoint from this one (Proved):
* **Labib 2107.10551** — $U^3$/higher-order Fourier, global inverse-theorem argument, no peeling.
* **Lovitz–Steffan 2110.07781** §3 — Moulton subset-sum on the *amplitudes*; §5 generic rank via
  algebraic geometry. No projection, no frame, no induction on the target.
* **Mehraban–Tahmasbi 2305.10277** — Haar/t-design counting against $T$-count upper bounds. Their
  App. A.3 ($F$ vs $\chi$) follows Labib. Nothing peeling-shaped.
* **Gosset–Kothari–Wu 2411.04790** — $T$-count of state preparation; Pauli postselection appears
  only as a circuit primitive (Def. 4.4), never as a rank-reduction step.
* **BCHK 1904.01124** — stabilizer nullity/dyadic monotone; monotones under stabilizer operations,
  not decomposition surgery. (They do compute $\tau(W_n)=n+1$, Lem. A.5 — worth citing in the W
  section.)
* **Kalra–Sinha 2503.04101** — Barnes–Wall lattices, fidelity-vs-rank. Different machinery.
* **Lovett's $n/2$ bound for the quadratic uncertainty principle** (Williams arXiv:1802.09121
  App. A, Thm. A.1) — Chevalley–Warning common-root counting. Unrelated mechanism; worth citing
  anyway since it is the closest classical analogue of a "$n/2$ from quadratic phases" statement.

**Nobody projects onto a Pauli eigenspace to kill one term of a stabilizer decomposition.** The
*operation* is completely standard (it is the inner loop of every Bravyi–Gosset-style simulator);
the *use in the lower-bound direction, with a guaranteed drop* is, as far as I can find, new.

## 4. The frame-choice move (Proved for the negative; Sketch for the neighbours)

Searched: stabilizer-rank corpus (the word *Lagrangian* does not occur in PSV, Labib, LS, MT, GKW,
BSS, BG, BBCCGH, Kalra–Sinha); Clifford/symplectic literature; MUB and discrete-Wigner literature.

* The **dictionary** (Lagrangian = stabilizer basis, $\mathrm{Sp}_{2n}(\F_2)$ acts on $LG(n,2n)$)
  is standard and must be presented as standard.
* **Varying the frame** is routine in neighbouring fields but never as a rank-lower-bound device:
  Gross's discrete Wigner function sums over *all* Lagrangians; stabilizer fidelity
  $F(\psi)=\max_s\lvert\braket s\psi\rvert^2$ is a maximisation over frames but is a *definition*;
  Bell-difference-sampling / stabilizer-learning algorithms (Gross–Nezami–Walter;
  Grewal–Iyer–Kretschmer–Liang) *search* for a good Lagrangian for a given state, but to learn it,
  not to bound a rank. (Sketch: I did not read these in full.)
* In the substitution method itself, choosing the coordinates in which to substitute is exactly
  where the work goes, and everyone knows it. So the **meta-principle is folklore**; the
  **instance** — $L_{\mathrm{GHZ}}$ chosen so that the four Paulis on which `lem:singlet` fails
  become unreachable, giving a bound uniform over all non-stabilizer $\ket\phi$ — is new, is
  checkable in half a page, and is the single most persuasive artefact in the paper.

So: do not sell "the Lagrangian is a free parameter" as an insight. Sell **the $L_{\mathrm{GHZ}}$
computation** as the proof that the parameter is worth varying, and let the principle follow from
the example. An expert reader will accept an example and resent a slogan.

## 5. Cost-free separation (`lem:overlap`, `lem:singlet`) — attribution check (Proved)

* The attribution to BSS App. C is **correct but incomplete, and the source is weaker than the
  citation suggests**: BSS assert the fact in one subordinate clause, with no proof. `lem:overlap`
  supplies the proof and generalises to non-stabilizer $\ket\lambda$ ($\chi(\Lambda_\lambda\psi)\le
  \chi(\lambda)\chi(\psi)$). Say that: *"asserted without proof in [BSS, App. C]; we prove the form
  we need."* Add Bravyi–Gosset 1601.07601 (App. E) and BBCCGH 1808.00128 to the citation.
* The **use** — a two-qubit stabilizer state orthogonal to $\ket T^{\otimes2}$ separating two product
  terms at zero rank cost — I find no precedent for. The existence of such a $\ket\lambda$ is a
  one-line computation and follows from $\chi(\ket H^{\otimes2})=2$ (BSS p. 3) being $<4$; the
  observation with content is the minimality (no single-qubit stabilizer state is orthogonal to
  $\ket T$), and `prop:norestriction` (no affine restriction does this). Both new, both small.
  Frame them as *the* mechanism, not as *a* novelty.

## 6. Places the current language already overclaims (an ideas-first rewrite will amplify each)

1. **`sec:universal`, "every argument so far has taken $L_0=L_Z$ out of habit."** False as written —
   nobody had `lem:sep`, so there was no habit. Fix: "every argument in this paper has so far taken
   $L_0=L_Z$; nothing forces that choice."
2. **"coefficient-aware" as the distinguishing feature** (abstract, intro ¶ after `thm:Tintro`,
   discussion). Lovitz–Steffan's subset-sum bound is *entirely* about coefficients, and BSS App. C's
   $\Omega(n)$ for $\ket{\phi_n}$ is a distinct-amplitudes count. The honest claim is narrower:
   *the first method that is simultaneously coefficient-aware and inductive/structural*, or *the
   first in which the support branch is vacuous and the bound comes entirely from the amplitudes of
   a term being killed*. As written a referee will read "first coefficient-aware method" and object.
3. **"the mechanism is general"** (`sec:idea`, last ¶) — true but reads as a novelty claim. With
   §2 above it should read "the mechanism is the substitution method; the accounting is the content."
4. **`prop:effintro` framed as a barrier result.** The loss-count inequality is the substitution
   method's standard accounting. New: the $\alpha=\ln(1-\eta)/\ln(1-\epsilon)$ calculus and the
   "$\eta>\epsilon$ or nothing" dichotomy. Say which half is which.
5. **`rem:cert` ("in contrast to what is possible for generic targets")** — an unsourced comparative.
   Either cite something for the generic case or drop the clause.
6. **Prop `prop:f2rank`** (min number of affine subspaces summing over $\F_2$ to $\bone_{E_n}$ is
   $\lceil n/2\rceil$) — this is a purely classical $\F_2$ statement in a well-populated area
   (affine covers/$\Sigma\wedge$ sparsity, Alon–Füredi, Jamison). **I did not clear it** and it is
   the most likely place in the paper for an unknown-to-us precedent. Someone should.

## 7. What an ideas-first framing may and may not claim

**May:**
* the first *peeling* / substitution-method lower bound for stabilizer rank — one term per step,
  with an explicit cost accounting (`lem:sep` + `prop:efficiency`);
* the first stabilizer-rank argument that uses a Pauli with **nonzero $X$-part**, together with
  `prop:logcap` proving that the $Z$-only methods provably cannot reach $\chi(W_n)$ — this is the
  strongest honest headline in the paper and it is a *separation*, not a slogan;
* the reference Lagrangian as a tunable parameter, **evidenced by** $L_Z$ and $L_{\mathrm{GHZ}}$
  giving two different theorems from one lemma;
* cost-free separation by a stabilizer overlap, with `prop:norestriction` showing restrictions
  cannot do it and `prop:symobstruct` showing why the frame must move instead;
* $\chi(W_n)=\lceil n/2\rceil$ and the uniform-$\phi$ bound as records (already audited, round 6).

**May not:** that the dichotomy is unprecedented; that the Lagrangian dictionary is new; that
postselected-Pauli monotonicity is new; that "vary the frame" is a new idea; that this is the first
coefficient-aware method; that anyone was previously *stuck* on $L_0=L_Z$.

**One-sentence framing I would defend to a hostile referee:**
> The substitution method of algebraic complexity — peel one summand, pay a little, recurse — has no
> stabilizer analogue, because "peel one stabilizer state" has no obvious meaning. It has one: the
> Lagrangian of a term tells you which Pauli eigenprojection annihilates it, the class is closed
> under that projection, and the reference Lagrangian you compare against is yours to choose.
