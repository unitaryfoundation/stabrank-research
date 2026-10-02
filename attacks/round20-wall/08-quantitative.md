# Round 20, angle 08: quantitative (coefficient-sensitive) invariants

*2026-09-19. Pure math, no computation.*

## Plan
1. Set up: what a term $F_j(T^{\otimes m_j})$ looks like (stabilizer map = Clifford + Pauli projections/postselections + ancillas), and which norms it controls.
2. Extent budget: can $\xi$, the $\ell_1$ stabilizer norm, or fidelity give $\sum_j w(d_j)\ge 1$?
3. Test any candidate on QPG $\{4,4,4\}$ (tight?) and on $\{4,5,6,6\}$, $\{5,5,5,6\}$.
4. 2-adic valuations: per-term budget from $\langle s|T^{\otimes n}\rangle$ valuations.
5. Gram / determinant ideas.
6. Verdict.

## Entry 1 (2026-09-19): set-up, linear independence, heterogeneous amplitude accounting

**Conventions.** $t=(\ket0+\omega\ket1)/\sqrt2$ is the *normalised* $T$ state. $F=\cos^2(\pi/8)=(2+\sqrt2)/4\approx0.8536$ is its stabilizer fidelity, and $\xi(t)=1/F$. Stabilizer extent is multiplicative on $t$-powers (Bravyi–Browne–Calpin–Campbell–Gosset–Howard 2019, products of 1-qubit states): $\xi(t^{\otimes n})=F^{-n}$. An identity is $t^{\otimes n}=\sum_{j=1}^kA_j$ with $A_j=F_j(t^{\otimes m_j})\neq0$, where $F_j$ is a stabilizer map and $d_j=n-m_j$.

Normal form: $F_j=\kappa_jV_j$ with $\kappa_j=\lVert F_j\rVert_{\rm op}$ and $V_j=C_{\rm out}\big((\bra{0^{k_j}}C_{\rm in}\,\cdot)\otimes\ket{0^{a_j}}\big)$ a partial isometry. Here $k_j$ is the number of postselections. Put
$$p_j=\lVert V_jt^{\otimes m_j}\rVert=\lVert\Pi_{G_j}t^{\otimes m_j}\rVert\le1,$$
the postselection amplitude, where $G_j$ is the rank-$k_j$ Pauli group measured. Then $\lVert A_j\rVert=\kappa_jp_j$.

**Lemma 1.1 (linear independence in a minimal winner; Proved).** In any identity with pattern $\{4,5,6,6\}$ or $\{5,5,5,6\}$, the four vectors $A_j$ are linearly independent. Equivalently, $t^{\otimes n}$ lies in the span of no three of them. So the coefficients are uniquely determined by the four rays, and the Gram matrix $G$ of the unit vectors $\hat A_j=A_j/\lVert A_j\rVert$ has $\lambda_{\min}(G)>0$.

*Proof.* Suppose $\sum_j\beta_jA_j=0$ with $\beta_i\ne0$. Then $t^{\otimes n}=\sum_{j\ne i}(1-\beta_j/\beta_i)A_j$. A scalar multiple of an image of $t^{\otimes m}$ is again one, so this is an identity whose pattern is a sub-multiset of size $\le3$. The size-3 sub-multisets are $\{4,5,6\}$, $\{4,6,6\}$, $\{5,6,6\}$, $\{5,5,5\}$ and $\{5,5,6\}$. All have $d_{(2)}\ge3$ and $d_{(3)}\ge5$, so they are dead by route 09's Theorem 3.1. Smaller sub-multisets are dead by the 2-term classification and the base case. $\square$

**Theorem 1.2 (heterogeneous amplitude accounting; Proved).** For every identity with linearly independent terms,
$$\sum_j\frac{F^{d_j}}{p_j^2}\ \ge\ \lambda_{\min}(G).$$
*Proof.* This is round 7 R23's Theorem 1 with images of $t$-powers in place of stabilizer states. Write $t^{\otimes n}=\sum_j\lVert A_j\rVert\hat A_j$.
- Since $1=\lVert t^{\otimes n}\rVert^2\ge\lambda_{\min}\sum_j\lVert A_j\rVert^2$, we get $\sum_j\lVert A_j\rVert^2\le\lambda_{\min}^{-1}$.
- Subadditivity of $\sqrt\xi$ and Cauchy–Schwarz give
$$F^{-n/2}=\sqrt{\xi(t^{\otimes n})}\le\sum_j\lVert A_j\rVert\sqrt{\xi(\hat A_j)}\le\lambda_{\min}^{-1/2}\Big(\sum_j\xi(\hat A_j)\Big)^{1/2}.$$
- A stabilizer map sends a unit stabilizer state to a stabilizer vector of norm $\le\lVert F_j\rVert$. Hence $\sqrt{\xi(F_jv)}\le\lVert F_j\rVert\sqrt{\xi(v)}$, and so
$$\xi(\hat A_j)\le\frac{\kappa_j^2\,\xi(t^{\otimes m_j})}{\kappa_j^2p_j^2}=\frac{F^{-m_j}}{p_j^2}.$$

Divide by $F^{-n}$. $\square$

There is also a cruder, conditioning-free form, from the triangle inequality alone (Proved):
$$\textstyle\sum_j\kappa_j\,F^{d_j/2}\ \ge\ 1\qquad(\text{E})$$

## Entry 2 (2026-09-19): the archimedean budget is capped at the extent rate, below QPG

**Proposition 2.1 (Theorem 1.2 kills nothing at the wall; Proved).** $p_j\le1$ and $\lambda_{\min}\le1$, the latter because $G$ has unit diagonal. So Theorem 1.2 can exclude a pattern only if $\sum_jF^{d_j}<1$. Values ($F^4=0.5308$, $F^5=0.4531$, $F^6=0.3867$):

| pattern | $\sum_jF^{d_j}$ | $\sum_j3^{-d_j/4}$ |
|---|---|---|
| $\{4,4,4\}$ (QPG) | $1.592$ | $1$ |
| $\{4,5,6,6\}$ | $1.757$ | $0.971$ |
| $\{5,5,5,6\}$ | $1.746$ | $0.952$ |
| $\{6,6,6,6\}$ | $1.547$ | $0.770$ |
| $\{6^5\}$ | $1.934$ | $0.962$ |

Every 4-term pattern with all savings $\le6$ has $\sum_jF^{d_j}\ge4F^6=1.547>1$. So even under the most favourable assumptions, which are orthogonal terms and no postselection, the budget is slack by more than 50% on every pattern of interest.

**Where the base comes from (Proved).** $\sqrt\xi$ is the largest norm with value $\le1$ on every unit stabilizer state: for any such norm $N$, $N(\psi)\le\sum_l\lvert c_l\rvert N(s_l)\le\sum_l\lvert c_l\rvert$, and taking the infimum gives $N\le\sqrt\xi$. So every subadditive, degree-1 "extent budget" is dominated by $\sqrt\xi$. The multiplicativity of $\xi$ on $t$-powers then fixes the per-saving factor at $F^{1/2}$ in (E), and at $F$ in the squared form of Theorem 1.2. The resulting rate is $\log_2(1/F)=0.2284$, the Bravyi–Gosset extent rate. QPG's per-saving factor is $3^{-1/4}=0.7598<F=0.8536$.

**Corollary 2.2 (Proved).** Neither (E) nor Theorem 1.2 can be tight at $\{4,4,4\}$. A per-saving weight $\beta^{d}$ is tight at QPG iff $\beta=3^{-1/4}$. But norm budgets only produce $\beta\ge F^{1/2}$ (or $\beta\ge F$ in squared form), and neither $F^2=(6+4\sqrt2)/16$ nor $F^4=(68+48\sqrt2)/256$ is rational, so neither equals $1/3$ even formally. (Both are also numerically far from it: $0.729$ and $0.531$ against $0.333$.)

**Sanity check on QPG itself (Proved, by hand).** QPG's decomposition is $\mathrm{cat}_6=aE_6+bK_6+2(\ket{0^6}-i\ket{1^6})$ with $a,b=(-1\pm i)/2$. Glue it by $\bra{00}-i\bra{11}$ to the unnormalised $T=\ket0+\omega\ket1$. This gives $T^{\otimes5}=\sum_{j\le3}\kappa'_jF'_j(T)$ with:
- $F'_E\ket0=E_5$ and $F'_E\ket1=-iO_5$. These are orthogonal with norm 4, so $\lVert F'_E\rVert=4$, and likewise $\lVert F'_K\rVert=4$;
- $F'_G\ket0=\ket{0^5}$ and $F'_G\ket1=-\ket{1^5}$, so $\lVert F'_G\rVert=1$.

The weights of (E) are $\lvert\kappa'_j\rvert\lVert F'_j\rVert/(\sqrt{2\xi(t)})^{4}=2.828/5.490$, $2.828/5.490$ and $2/5.490$, that is $0.515,\,0.515,\,0.364$, which sum to $1.39$. The QPG terms are neither equal-weight nor tight under this budget.

Also, QPG has genuine cancellation: the sum of the term norms is $4+4+2\sqrt2=10.83$, against $\lVert\mathrm{cat}_6\rVert=4\sqrt2=5.66$.

**Remark 2.3 (why conditioning does not rescue it; Heuristic, fairly solid).** Theorem 1.2 needs $\lambda_{\min}$ bounded below uniformly in $n$. By upward closure, a winner at $n_0$ gives winners at all $n\ge n_0$ with the *same* Gram matrix, because tensoring with $t^{\otimes N}$ preserves inner products. So conditioning is an $n_0$-constant, which is harmless for the adversary. And by Proposition 2.1, even $\lambda_{\min}=1$ does not suffice. An arithmetic lower bound on $\det G$ (entries in $\mathbb Q(\sqrt2)$ with $2$-power denominators) gives at best $\lambda_{\min}\ge2^{-O(n_0)}$, which only weakens things.

**Verdict on archimedean invariants (Proved barrier).** Extent, fidelity, operator norms, postselection amplitudes and Gram conditioning all enter through $F^{d_j}$ weights. They cannot see any 4-term pattern with savings $\le6$.

## Entry 3 (2026-09-19): 2-adic (π-adic) budgets are ultrametric, hence term-count blind

Work integrally: $T=\ket0+\omega\ket1$, $\pi=1-\omega$, $v_\pi(2)=4$, $\lvert\pi\rvert_2=2^{-1/4}$. Let $w$ be a full-support stabilizer bra with unit entries. By writeup Thm `thm:magicoverlap`, $v_\pi\langle w\vert T^{\otimes n}\rangle=n$ exactly.

For each term, $F_j^\dagger w=c_j(w)\,u_j$, where $u_j$ is a primitive stabilizer vector on $m_j$ qubits (unit entries on a support of dimension $s_j$) and $c_j(w)\in\mathbb Q(\omega)$. The coverage-cost expansion gives $v_\pi\langle u_j\vert T^{\otimes m_j}\rangle\ge2m_j-s_j\ge m_j$.

**Proposition 3.1 (π-adic per-term budget; Proved).** For every identity and every full-support $w$, there is a $j$ with
$$v_\pi\big(c_j(w)\big)\ \le\ d_j-(m_j-s_j)\ \le\ d_j .$$
In $2$-adic absolute value this reads $\max_j\lvert c_j(w)\rvert_2\,2^{d_j/4}\ge1$.

*Proof.* Use the ultrametric inequality: $n=v_\pi\big(\sum_j\langle w\vert A_j\rangle\big)\ge\min_j\big(v_\pi(c_j(w))+2m_j-s_j\big)$. $\square$

**Three reasons it cannot touch the wall.**
1. **Max, not sum (Proved).** The budget is $\max_j(\cdot)\ge1$. Splitting a term as $A=\omega A+(1-\omega)A$, with $\lvert\omega\rvert_2=1$ and $\lvert1-\omega\rvert_2<1$, does not lower the maximum. So a condition of this form that $\{4,4,4\}$ satisfies is satisfied by any pattern whose terms can reproduce QPG's minimal-valuation terms. The number of terms enters only through cancellation of residues at the minimal valuation. That is precisely the graded rank $r_k$ of route 19/13, and $r_k$ is at most polynomial at every fixed depth ($r_k\le4$ for $k\le4$). So the "count" part of any π-adic argument is cheap. (The first sentence is Proved; the reduction of the counting part to $r_k$ is a Sketch.)
2. **Coefficients are unconstrained π-adically (Proved).** The $c_j(w)$ may have π-denominators, so the inequality is automatically satisfiable. QPG itself has them: the coefficients $(-1\pm i)/2$ have $v_\pi=2-4=-2$, and the two terms $aE_6+bK_6$ carry, meaning their sum is integral while each term has a $\pi^{-2}$. Round 19 route 13 shows that carries are forced in general. So a "carry-free" budget is never tight at QPG either.
3. **Per-saving base (Proved).** Even with integral coefficients, the best per-term statement is "one $\pi$ per saved qubit". That is base $\lvert\pi\rvert_2=2^{-1/4}$, rate $1/4<0.396$. Tightness at QPG would again need base $3^{-1/4}$, and a power of $2$ is never $1/3$.

**Adelic combination (Heuristic → negative).** The product formula $\prod_v\lvert\kappa\rvert_v=1$ ties the sizes of the coefficients at the two archimedean places, at $\pi$, and at the odd primes. Here the two archimedean places are $\sigma_1$ and $\sigma_3:\omega\mapsto\omega^3$, and $\sigma_3$ turns the identity into an identity of the *same pattern* for $S^{\otimes n}T^{\otimes n}$. Entries 2 and 3 give only *lower* bounds at each place, of sum type at $\infty$ and max type at $\pi$. Lower bounds at every place are consistent with the product formula as long as the odd places absorb the excess: $\kappa$ has an odd numerator, i.e. height. In the paper's Theorem `thm:height` (writeup/paper, for representations of $\delta_0$) this trade-off *does* bite, giving $s\cdot H\ge2^{n/2}$, but only for coefficient-bounded (height $2^{o(n)}$) representations. Here nothing bounds the height of the $\kappa_j$, which are determined by four rays via Cramer's rule. So no contradiction is available without an extra height hypothesis, and no such hypothesis follows from the pattern.


## Entry 4 (2026-09-19): why no coefficient budget can be tight at QPG, and what is left

**Proposition 4.1 (reduction of coefficient budgets; Proved, elementary).** Consider any valid inequality $\sum_jw(A_j)\ge1$ over (at most 4-term) identities, where $w\ge0$ may depend on anything about the term. It can kill a pattern $P$ only through $w^*(d)=\sup\{w(A):A\text{ a possible term of saving }d\}$, and then only if $\sum_{d\in P}w^*(d)<1$. If $w^*$ is finite, the inequality implies the **pure pattern inequality** $\sum_jw^*(d_j)\ge1$ for all realized patterns. So a coefficient-sensitive budget is useful exactly when its dependence on the coefficient is *bounded* over each saving class.

**Consequence.** Terms are scale-covariant. The sizes $\kappa_j$, $\lvert\kappa_j\rvert_v$ and $\lVert A_j\rVert$ are unbounded on each class, and so are the Gram data, which is covariant after normalising. So they can enter only through a normalisation identity:
- $\lVert t^{\otimes n}\rVert=1$ (archimedean), or
- $v_\pi\langle w\vert T^{\otimes n}\rangle=n$ (π-adic).

The first is quadratic, so it gives Cauchy–Schwarz and Gram conditioning (Entry 2). The second is ultrametric, so it gives a max (Entry 3). In both cases the per-saving factor is a single-qubit constant of $T$: $F$, $F^{1/2}$ or $2^{-1/4}$. Neither is $3^{-1/4}$.

**Heuristic principle.** A budget tight at $\{4,4,4\}$ must "know" the integer 3, the number of QPG terms. Multiplicative invariants of $T$ produce only numbers in $\mathbb Q(\sqrt2)$ and powers of $2$. The number 3 appears only in *counting* invariants: stabilizer ranks, the 3 symmetric classes behind the mod-4 wall (round 15), and dimensions of spans. That is descent's territory, and route 09 proved descent is exhausted at exactly these patterns. So quantitative invariants cannot replace counting here. At best they can *restrict* the structure of a winner (Lemma 1.1).

**What survives (Proved facts usable elsewhere).**
1. Lemma 1.1: in a $\{4,5,6,6\}$ or $\{5,5,5,6\}$ identity the four terms are linearly independent, the coefficients are unique (Cramer), and $t^{\otimes n}\notin$ the span of any three terms. The same argument gives this for $\{6,6,6,6\}$. It does **not** give it for $\{6^5\}$, because $\{6,6,6,6\}$ is not known to be dead.
2. The Galois conjugate $\sigma_3$ of a minimal-winner identity is, after $S^{\dagger\otimes n}$, again an identity of the same pattern. By uniqueness, the four rays and their $\sigma_3$-conjugates determine each other. This is compatible with route 03's labels, and adds nothing quantitative.
3. **Code-sum relaxation (Sketch).** $A_j$ lies in the image code $C_j=\mathrm{im}\,F_j$, of dimension $\le2^{n-d_j}$. So a winner gives $t^{\otimes n}\in C_1+\dots+C_4$ with $\dim C_j\le2^{n-d_j}$.
   - Descent goes through verbatim in this relaxation. For a check $Q$ of $C_i$, the gadget $\Gamma_Q\Pi_{-\sigma Q}$ kills $C_i$ and sends each $C_j$ into a code of dimension $\le2^{(n-2)-(d_j-2)}$.
   - So the relaxation has the same descent reach. Whether it realises $\{4,5,6,6\}$ is a pure Pauli/dimension question, which might be attackable by the Pauli spectrum of $t^{\otimes n}$: $\langle t^{\otimes n}\vert P\vert t^{\otimes n}\rangle=\pm2^{-\lvert P\rvert/2}$ if $P$ has no $Z$, and $0$ otherwise.
   - Caveat: I expect the relaxation *is* realisable, since it forgets that terms are $T$-images, which is the property behind every sharp count. So I rate it below 10% as a route.

## Verdict

- **Proved:**
  - Lemma 1.1 (linear independence and uniqueness in minimal winners).
  - Theorem 1.2 (heterogeneous amplitude accounting $\sum_jF^{d_j}/p_j^2\ge\lambda_{\min}$) and its triangle form (E).
  - Proposition 3.1 (π-adic per-term budget).
  - The barriers: archimedean budgets have per-saving factor $\ge F$ (rate $\le0.2284$) and cannot exclude any 4-term pattern with savings $\le6$, even for orthogonal terms, since $\sum F^{d_j}\ge1.547$. π-adic budgets are max-type (split-invariant), with factor $2^{-1/4}$. No budget of either kind is tight at QPG.
- **Heuristic:** a budget tight at $\{4,4,4\}$ must encode the count 3, i.e. be a counting invariant; so coefficient sensitivity adds nothing at the wall.
- **Did not find** an inequality killing $\{4,5,6,6\}$ or $\{5,5,5,6\}$. Confidence that the quantitative angle can do it: under 5%. Confidence in the barrier statements: about 90%.
