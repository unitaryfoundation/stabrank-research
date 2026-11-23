# Round 48: ten non-numeric ideas

Coordinator brief, 2026-11-07. Pure reasoning: no Bash, no computation, and no web access unless your line says so.

**Goal.** A superquadratic lower bound $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ (S0023), or a Dicke analogue that transfers to it (S0302/S0303).

**Excluded.** No method may rest on coefficient control. That rules out:
- 2-adic depth (S1142/S1143 show depth proxies are the goal restated);
- norms, extent and conditioning of the coefficients.

## Read first

- `attacks/round47-certificates/REPORT.md`, including the Wave 2 section.
- `attacks/round47-certificates/00-brief.md`, for definitions: certificates, $\sigma_W$, $s^*(n)$, P1/P2.
- `attacks/round47-certificates/11-S6145-brief.md`, for the $\rho$-picture of symmetric forms.

## Known caps and facts

All are unrefereed unless they cite ledger cards.

**Witness caps.**
- Witnesses of stabilizer rank $\rho$ cap at $(\rho/2)n^2$ (`attacks/round2/18-certificate-barrier.md`).
- Stabilizer witnesses cap at $0.3155n^2$: a fixed stabilizer state is orthogonal to a $(D-1)/(3D)$ fraction of all stabilizer states.
- A linear witness space certifies exactly a projected rank (S6141, S6160).
- Balanced block-symmetric witnesses:
  - $\rho_3(T^{3b})\le\binom{b+2}2$ (S6242);
  - $\rho_m\le(b+1)^{m/2}$ for even $m$ (S6243);
  - $\rho_\pi\le\prod_jr_1(b_j)$ for any partition into blocks.
- Products of one-block witnesses cap at a linear bound (S6245).
- Cubic phase witnesses are defeated by $Kn^2$ states, conditional on LL3 (S6103, S6105).
- Mehraban–Tahmasbi-type arguments cap at about $m^2/(4\log^2m)$ (S6131).

**One-block rank $r(n)$ of S6145.**
- Proved: $r(n)\ge3$ for $n\ge3$ (S6221); $r(2m+1)\le2r(2m)$.
- Exact computation, verified exactly over $\mathbb Q(i)$: $r(3)=3$, $r(4)=3$, $r(5)=4$, $r(6)=3$.
- $O_4$ is a stabilizer form and $O_6$ is not.
- $n=7,8$ are not decided yet. If $r$ is bounded, every block-symmetric witness space with a constant number of blocks is capped at a constant.

**Tools in hand.**
- Magic-overlap theorem: $v_\pi(2^n\langle w,T^n\rangle)=n$ for full-support $w$.
- Cubic magic overlap on nondegenerate flats (S6111).
- Galois descent: a stabilizer span is defined over $\mathbb Q(i)$, so it contains $T^{\otimes n}$ iff it contains both the even-weight and the odd-weight part.

## Rules

- **Writing.** Write a skeleton file first, and keep every write at most 80 lines.
  - **Write after every sub-result:** a lemma, a case, or a failed idea. A previous agent died at the 128k output cap by reasoning too long before writing.
  - Put all math in `$...$`, with no Unicode math symbols.
  - Mark each claim PROVED, CHECKED-SMALL, HEURISTIC or OPEN.
- **Cards.** Do not edit `ledger/`. Put proposed cards in `cards-NN/`, using only your id block, in the format of `attacks/round47-certificates/cards-08/S6145-*.md`. Search `ledger/INDEX.md` before claiming novelty.
- **Kill criterion.** If your idea caps at $O(n^2)$, or restates the goal or depth, prove the cap and say so plainly. A clean negative is a good outcome.
- **Hand-back.** End your note with `## Hand-back` of at most 15 lines.

## Lines

Your note goes to `NN-<slug>.md` in this folder. Line $NN$ owns ids S6300+20(NN-1) through S6319+20(NN-1).

**01 Quartic witnesses: existence.** S6077 and S6192 say quartic phase witnesses on flats are not excluded by any counting.
- Show that for every family of $n^{2+\epsilon}$ stabilizer states there is a flat $F$ and a quartic phase $e(q)1_F$ orthogonal to the family with nonzero pairing with $T^n$. Use the polynomial method: Chevalley–Warning, Ax–Katz, the Combinatorial Nullstellensatz, or dimension counts on the variety of quartics. Extend S6111 to quartics for the pairing.
- Or build an adversary family that defeats all quartic witnesses.

**02 LL3.** Prove or refute S6103: exact balance in $f+\mathrm{RM}(2,m)$ has frequency at most $2^{-c\,\mathrm{PR}(T_f)}$. If LL3 is false, find the cubic witnesses that survive.

**03 Exact span versus partition rank.** $T^n=e(P)$ with $P$ a nonclassical cubic whose third derivative is the diagonal trilinear form, of partition rank $n$. Stabilizer states are nonclassical-quadratic phases on affine subspaces.
- If $e(P)$ lies in the span of $r$ such functions, bound $\mathrm{PR}(D^3P)$ by $f(r)$. Any $f(r)=o(r^{1/2})$ gives the goal.
- Or show why no $f$ of this kind exists. Test on CCZ products, hypergraph states and known small decompositions.

**04 Symmetric witness spaces.** Classify the subgroups $H$ of $S_n$, together with Clifford symmetries of $T^n$ such as $K^{\otimes n}$ (F5 of the round-47 brief), that have polynomially many orbits on $\mathbb F_2^n$. A Pyber-type theorem should make them block-like.
- Prove a collapse theorem: the projected rank is $O(n^2)$, or bounded if $r$ is bounded, using transversal tensor-power decompositions as in S6242.
- Either close the symmetric-witness avenue, or find the class that survives.

**05 Rank-$\rho$ witnesses, worst case.** Questions S6099, S6189 and S6092 are open; random families suggest about $\rho n^2/(4\log\rho)$.
- Prove certification against worst-case families with $\rho=n^\epsilon$, via a decorrelation lemma or structure-versus-randomness for the family.
- Or find a structured adversary.

**06 Nonlinear universal certificates.** Gross–Nezami–Walter: stabilizer states are cut out by quartic conditions such as $(R-I)\psi^{\otimes4}=0$, where $R$ is the anti-identity commutant operator.
- Seek low-degree polynomial equations of the secant union $\sigma_r(\mathrm{Stab}_n)=\bigcup\mathrm{span}$ that do not vanish at $T^n$. One such polynomial certifies $\chi>r$ against every family at once.
- Use prolongation (Landsberg–Manivel) and the commutant structure.
- Decide whether this is genuinely beyond linear witnesses, and find its cap.

**07 Asymptotic spectrum.** Set up stabilizer rank as a Strassen preordered semiring under $\oplus$ and $\otimes$.
- Check the axioms. Show that a monotone, multiplicative and additive point $f$ with $f(T)>1$ exists iff $\chi(T^n)$ is exponential.
- Look for constructions in the style of Christandl–Vrana–Zuiddam, and say what any spectral point must violate. Web access allowed, for the literature only.

**08 Restricted models.** Find a natural restricted decomposition model in which a superquadratic coefficient-free lower bound is provable, and identify exactly what breaks in general. Candidates:
- the real model: $H$-state targets $\lambda^{|x|}$, $\lambda=\sqrt2-1$, against $\pm1$ quadratic phases on affine subspaces;
- full-support terms only;
- terms with bounded quadratic rank;
- terms supported on subcubes.

**09 Rank-1 warm-up.** Decide whether $s^*(n)$ is linear or quadratic: the window is $\lfloor(3n-1)/2\rfloor\le s^*(n)\le0.3155n^2$.
- Attack the Lagrangian transversality number $m_T$ (S6046, S6047), the corrected common-corank conjecture S6002, and the $t=1$ numbers $m_G$ (S6011).
- Use finite geometry and the polynomial method.

**10 Algebraic-complexity literature.** Survey lower bounds for sums of exponentials of low-degree polynomials, with the rank measured in the number of terms: Wronskians, shifted partials, exponential-polynomial rank, sums of powers of quadratics. Test whether any of them transfers to Boolean phase functions on affine subspaces without coefficient control. Web access allowed.
