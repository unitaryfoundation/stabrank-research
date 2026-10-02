# Route 54: referee of route 40, Parts 4–5 (Entries 16–21)

Pure reasoning, Read/Write/Edit only. Verdicts: **Correct** / **Gap-fixable** (with fix) / **Wrong** (with counterexample).

**Conventions.** R5 (route 23, as used in `40` Entry 9): no Pauli with nonzero $X$-part stabilizes two terms of the family with the **same** sign. A flat state on $a+D$ is an eigenvector of $\omega X^uZ^w$ ($u\in D$) iff its step ratio $\phi(x+u)/\phi(x)=\kappa(-1)^{\lambda_u(x)}$ has linear part $w\vert_D=\beta:=\lambda_u^{\rm lin}$. Squaring the step gives $\kappa^2=(-1)^{\beta(u)}$, the "type".

## 1. Lemma 16.1 (gluing): **Correct**

- A common $w$ exists iff the functionals $\beta_i$ on the $D_i$ agree on the kernel of $\bigoplus D_i\to\mathbb F_2^n$. This is standard duality.
- The kernel contains the forced elements "$u$ in slot $i$ plus $u$ in slot $j$". Consistency on them is $\beta_i(u)=\beta_j(u)$, i.e. equal types.
- Under the "in particular" hypotheses the kernel has dimension exactly $t-1$ and is spanned by those forced elements, so equal types suffice.
- The dimension hypothesis already implies the pairwise-intersection hypothesis.
- For $t\ge3$, among three $\pm1$ eigenvalues two coincide, so R5 fires. ✓

## 2. Ring-chain verification and Theorem 16.2: **Correct**, one imprecise step (fix given)

**Ideals.**
- $u_1=1+x^{pq}=\Phi_1\Phi_p\Phi_q\Phi_{pq}$, so $u_1R=(h_1)$ with $h_1=\Phi_1\Phi_p\Phi_q$, and $u_1R\cong\mathbb F_2[x]/(G/h_1)=\mathbb F_2[x]/(1+x^r)$. Likewise $u_2R\cong\mathbb F_2[x]/(1+x^p)$ and $u_3R\cong\mathbb F_2[x]/(1+x^q)$. ✓
- Pairwise intersections are $(\mathrm{lcm})=(t)$ with $t=\Phi_1\Phi_p\Phi_q\Phi_r$, a line since $G/t=\Phi_1$. ✓
- I also checked the sum. $\dim(I_1+I_2)=p+r-1$ and $\dim(I_1+I_2+I_3)=\deg G-1=p+q+r-2$. So the kernel of $I_1\oplus I_2\oplus I_3\to R$ has dimension 2 and equals $\{(at,bt,(a+b)t)\}$. **Every relation has all components in $\langle t\rangle$.** ✓

**Imprecise step.**
- The text says "$U$ is a monomial (weight 1)". But under $u_1R\cong\mathbb F_2[x]/(1+x^r)$ the element $u_1=h_1\Phi_{pq}$ maps to $\Phi_{pq}$, not to 1. So $U=x^ku_1\mapsto x^k\Phi_{pq}$, and $A_j\mapsto x^{e_j}\Phi_{qr}$ in $\mathbb F_2[x]/(1+x^p)$.
- **Fix.** $\varepsilon=\Phi_{pq}$ is a unit mod $1+x^r$, since $r\nmid pq$. The norm element $N=1+\dots+x^{\ell-1}$ satisfies $fN=f(1)N$. And $\Phi_{pq}(1)=1$, because $pq$ is not a prime power. Hence $\varepsilon\cdot g=N$ forces $g=\varepsilon^{-1}N=N$.
- So the argument goes through with "weight of $g$" in place of "weight of $\varepsilon g$": $\alpha x^k=N$ and $\sum\beta x^{e_j}=N$ (weight $\le3<\ell$) force all coefficients to vanish. ✓

**Genericity of three links.** $0,i,i'$ must be distinct mod $p$ and mod $q$ ($r$ is invertible mod $p,q$). The cap does not need $N<r\min(p,q)$ globally.
- If $N\ge4r+1$, some residue class mod $r$ has 5 links among the first $4r+1$.
- Their indices $i\le4<5\le p,q$ are automatically distinct, so 3 of them share a type and R5 fires.
- Hence R5-free implies $N\le4r$, and symmetrically $N\le4p$, $N\le4q$. ✓

**The type assumption is unnecessary.** Theorem 16.2's closing caveat ("constant-in-class phase types") is not needed: each link carries one type bit along $U$, and pigeonhole on 5 links works for arbitrary link-dependent phases. ✓

**The growth clause** (frozen-window Sketch) is superseded by Lemma 19.1; see §4. ✓

## 3. Prop 17.1: **Correct**. Cor 17.2: **Correct under its (strong) hypothesis.**

- 17.1: a subset of a $u$-generic set is $u$-generic. Three of equal type glue (16.1), so R5 applies. At most 2 per type. ✓
- 17.2: double counting $(F,u)$ is fine *if every* direction's flats are generic.
  - Prop 20.2 shows this hypothesis fails massively in natural families.
  - Entry 18(2), which leans on the direction count "reuse $\le4$ per direction", must therefore be re-read with **stabilizer** sharing (20.3) instead of direction sharing. As written, Entry 18(2) is a Sketch resting on a hypothesis that 20.2 shows to be unavailable in general. It is not wrong, since it says "generic", but it is weaker than its phrasing.

## 4. Lemma 19.1 (depth lemma): **Correct**, with two presentation fixes

**Proof check.**
- At the pivot $p_k$, only $t_k$ and earlier $t_l$ with $p_k\in A_l$ contribute, since $p_k\notin A_l$ for $l>k$. Those have $l\le k-g$.
- Amplitudes are exactly $2^{-d/2}$ times units, so
$$\lvert c_k\rvert\le2^{d_k/2}\lvert v(p_k)\rvert+\sum_l2^{(d_k-d_l)/2}\lvert c_l\rvert\le a+bM_{k-g},$$
with $a=2^{d_{\max}/2}\lVert v\rVert_\infty$ and $b=K2^{\Delta/2}$. ✓
- The blocks $k\le g$ have $\lvert c_k\rvert\le a$. Then $M_{jg}\le a+bM_{(j-1)g}$ (using $b\ge1$ when $K\ge1$; if $K=0$ the bound is just $a$). So
$$M\le a\sum_{i<J}b^i\le a(b+1)^J,\qquad J=\lceil M/g\rceil. ✓$$
- Then $\lVert c\rVert_2^2\le M\lVert c\rVert_\infty^2$ and $\lVert v\rVert_\infty\le\lVert v\rVert_2$ give the $\lambda_{\min}$ bound. Phases never enter. ✓

**Presentation fix (a): the exponent should be the incidence height.** The exponent $\lceil M/g\rceil$ is valid but can be very loose. The proof actually gives the exponent $h$ = the height of the incidence DAG (the longest chain $k_1<k_2<\dots$ with $p_{k_{i+1}}\in A_{k_i}$).
- This matters for the ring-chain application. The $w$ boundary point terms are pivots of themselves and feed no later term, so they add one level, not $w/a_{\min}$ levels.
- With the stated $\lceil(N+w)/a_{\min}\rceil$ one gets an extra factor $8^{2w/a_{\min}}$. That is fine for comparable primes, but for very unbalanced $p,q,r$ it is not polynomial.
- With the height version, the ring chain's exponent is $\le N/a_{\min}+1=O(1)$, giving $\lambda_{\min}\ge1/\mathrm{poly}$ as claimed. The claimed conclusion is right; the stated lemma should be quoted in its height form.

**Presentation fix (b):** state the case $K=0$ separately, or use $b+1$ throughout. This is cosmetic.

**Applications.**
- Ring chain: pivots $z_k$ lie in no later link (for $N<2pqr-w$), $g=a_{\min}$, $K\le7$, $\Delta=0$. The point terms have dimension 0 below the 3-flats, so $(d_k-d_l)_+=0$ on those incidences. ✓ Hence **Theorem 16.2's $\lambda_{\min}\ge1/\mathrm{poly}$ is Proved** (with fix (a)).
- Fibonacci: $g=1$, $K=2$, bound $3^{-2N}$ against the true growth $1.443^{\pm2N}$ (B) or $\varphi^{\pm2N}$ (A). ✓
- Localisation: fine as stated, given $d_{\max}=O(\sqrt m)$ in the cluster.

**Relevance to (PC).** A bound $\lambda_{\min}(\mathcal C)\ge1/\mathrm{poly}$ gives (PC) via
$$\lVert P_{\mathcal C}\hat s\rVert^2\le\lambda_{\min}^{-1}\sum_j\lvert\langle s_j,\hat s\rangle\rvert^2\le\lvert\mathcal C\rvert\theta^2/\lambda_{\min}.$$
- So the depth lemma proves (PC) for clusters admitting a triangular pivot order of **bounded height** with bounded $K2^{\Delta/2}$.
- It is genuine evidence, but only for pivoted, dimension-homogeneous clusters, as `40` says.
- It does **not** address pivot-free families, which are exactly the open type (iii).

## 5. Prop 20.1: **Correct**, and it holds under R5 alone

- **Non-orthogonal pair.** Let $\mathrm{Rad}$ be the set of $u\in M$ along which the relative phase $\rho$ has a constant step ratio $\kappa_u$. If $u\in\mathrm{Rad}$ is nonzero:
  - $\kappa_u=+1$ gives R5;
  - $\kappa_u=-1$ gives orthogonality, since the sum over the intersection vanishes;
  - $\kappa_u=\pm i$ also forces orthogonality: $\sum\rho=\sum\rho(\cdot+u)=\kappa_u\sum\rho$ with $\kappa_u\ne1$.
  - So a non-orthogonal pair has $\mathrm{Rad}=0$, i.e. a nondegenerate relative Hessian, and shares no stabilizer even up to sign. This is exactly `40`'s claim. ✓
- **Orthogonal pair, overlapping supports.** $u\mapsto\kappa_u$ is a homomorphism $\mathrm{Rad}\to U$, since the ratio is constant in $x$. The shared-stabilizer directions are $\kappa^{-1}(\{\pm1\})$, and R5 forbids $\kappa_u=+1$ for $u\ne0$. So $\kappa^{-1}(\{\pm1\})$ is a subgroup injecting into $\{\pm1\}$, of order $\le2$. **Shared stabilizers form at most one line $\langle u_0\rangle$, with $\kappa=-1$ (opposite signs).** This is the claim, proved here from R5 alone, without route 23's Lemma 16.2. ✓
- **Disjoint pair.** Supports $a+D$, $a'+D'$ are disjoint iff $a+a'\notin D+D'$. Then some $v\in(D+D')^\perp$ has $v\cdot(a+a')=1$, and multiplying a common Pauli by $Z^v$ flips the relative sign. So any shared stabilizer yields a same-sign one, and R5 fires. **Under R5, disjoint pairs share no stabilizer at all**, which is stronger than `40`'s "$\le1$". ✓

## 6. Prop 20.2 (Conjecture 17.3 FALSE as a count): **Correct**, with one care point

- A Kerdock set of $2^{n'-1}$ alternating forms with pairwise nondegenerate differences exists for even $n'$ (standard).
- The states $(-1)^{Q}$ are pairwise non-orthogonal with overlap $2^{-n'/2}$, share no stabilizer up to sign, and satisfy R5. ✓
- **Care point.** Gershgorin gives independence and good conditioning only for $\le2^{n'/2}$ of them. For a clean counterexample to 17.3 take a subfamily of size $2^{n'/2-1}$. It still exceeds $C\,\mathrm{poly}(n')$ and has $\lambda_{\min}\ge\tfrac12$. The conclusion is unchanged.

## 7. Prop 20.3: **Correct**

Pairwise sharing along $u$ gives, for each pair, a $w_{ij}$ agreeing with $\beta_i,\beta_j$ on all of $D_i\cap D_j$. So the $\beta$'s are consistent on every kernel element generated by pairwise intersections. With no further relations, Lemma 16.1 gives a common Pauli; three signs, R5. ✓

Wording: "no triple relations" should be "no relations among $\ge3$ direction spaces beyond those generated by pairwise intersections". The adversarial-phase paragraph is a correct description of the only escape: a higher relation with odd $\beta$-parity.

## 8. Entries 18 and 21 (interpretive)

- Entry 18 is labelled Sketch/Conjecture, and that is right. Its counting step uses direction multiplicity, which Prop 20.2 shows is not the right invariant (see §3).
- **Entry 21(ii) is inaccurate as stated.** "Pivoted transfer chains need private pivot points, hence private parts that cost $2^d$" is false. The **ring chain** is triangular with pivots $z_k$ (not in any later link) yet has **no private points**: every $z_k$ lies in up to 8 links. A pivot needs only to avoid *later* terms, not all others.
  - This actually **strengthens** the depth lemma's reach: it covers some no-private-part families.
  - The correct dichotomy is: pivoted (bounded by height) versus **pivot-free** (open), not private versus non-private.

## Verdict

- **Lemma 16.1 (gluing): Correct.**
- **Theorem 16.2 (ring-chain cap): Correct.**
  - Gap-fixable: the ideal images are $x^k\Phi_{pq}$ etc., not monomials. It is fixed by the unit/norm argument of §2.
  - The type assumption is unnecessary.
  - With Lemma 19.1 in height form, $\lambda_{\min}\ge1/\mathrm{poly}$ is fully Proved.
- **Prop 17.1: Correct. Cor 17.2: Correct under genericity**, a hypothesis that Prop 20.2 shows is typically false. So Entry 18's use of it remains a Sketch.
- **Lemma 19.1 (depth lemma): Correct.**
  - Presentation fixes: (a) the exponent should be the incidence-DAG height, not $\lceil M/g\rceil$. This is needed to justify the polynomial bound for unbalanced ring chains. (b) Handle the case $K=0$.
  - As evidence for (PC) it proves (PC) exactly for clusters with a bounded-height pivot order and bounded $K2^{\Delta/2}$. Pivot-free families remain open.
- **Prop 20.1: Correct.** It follows from R5 alone (homomorphism $\kappa:\mathrm{Rad}\to U$). Disjoint pairs share nothing, which is stronger than stated.
- **Prop 20.2: Correct.** Take a subfamily of size $2^{n'/2-1}$ for guaranteed independence.
- **Prop 20.3: Correct.** "Triple relations" should read "relations beyond pairwise-generated ones".
- **Entry 21(ii): Wrong as stated.** The ring chain is pivoted without private parts. The right split is pivoted versus pivot-free.
- **No error affects the conclusions.** (PC) remains open exactly for pivot-free, non-generic-sharing families.
