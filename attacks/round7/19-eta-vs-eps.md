# R19 — $\eta$ versus $\epsilon$: merging, adaptivity, and a unified barrier

> ## ERRATUM (12 Sept 2026, second pass)
>
> **Theorem R5(ii) of the first pass was FALSE and has been replaced.** It asserted that the only
> Paulis $W_q$ with $\langle D^n_k,W_qD^n_k\rangle\ne0$ are $I$ and $Z^{\otimes n}$, whence
> $\nu^2\le2^{1-t}$ for every stabilizer-code projection. Both clauses are wrong.
> *Counterexample* (R23, verified here): $\langle W_2,X_1X_2W_2\rangle=2\ne0$; in general
> $\langle D^n_k,X^aZ^bD^n_k\rangle=\sum_{y\in S_k\cap(S_k+a)}(-1)^{b\cdot y}$ and
> $S_k\cap(S_k+a)\ne\emptyset$ whenever $\lvert a\rvert$ is even and $\le2\min(k,n-k)$. And the
> *conclusion* is false too, for a reason I should have seen: **restrictions to affine subspaces are
> themselves stabilizer-code projections** ($M\le L_Z$), and they have $\nu^2=(1-\epsilon)^k$, not
> $2^{1-t}$ — so R5(i) and the old R5(ii) contradicted each other.
>
> **Replacement: Theorem R5′ (§10.4), Proved**, with a *stronger and structural* conclusion:
> $$\nu^2\ \le\ 2^{\,d_Z-t}+\frac{c_k}{n},\qquad d_Z=\dim(M\cap L_Z),$$
> so a mechanism with $s:=t-d_Z\ge\log_2n$ non-$Z$ generators has $\nu^2=O(1/n)$ and
> $\beta=\Theta(\log n)$ (total amplification $n^{\Theta(\log n)}$), while $\beta=O(1)$ **forces
> $s=O(1)$**: up to $O(1)$ generators the mechanism must be a Clifford image of an affine
> restriction. This is what Corollary R6.1 needed, and it now has a correct proof.
> *Scope of the damage:* the old claim "$\beta=\Theta(n)$ for Pauli-code projections" is
> **withdrawn** — it is false as a universal statement; the true dichotomy is $\beta=\Theta(\log n)$
> versus $\beta=O(1)$, with the $O(1)$ side exactly the restrictions.
> *Unaffected:* R5(i), $\beta=k/2$ for affine restrictions (re-confirmed, §10.4, and measured at
> $1.505$ for $k=3$); and the $\ket+$-contraction computation $\beta=\Theta(n)$, whose formula
> $\nu^2=2^{-t}\sum_j\binom t{k-j}^2\binom{n-t}j/\binom nk$ is independent of the broken proof and is
> re-derived below. The `nu_pauli` column of `scripts/r19_robust.py` merely plotted the false bound
> $2^{(1-t)/2}$ and has been **removed**; it verified nothing.
> Everything in §§1--9 and §§10.1--10.3, 10.5 is untouched.
>
> **New material (second pass): §12**, answering the coordinator's question about the R19$\times$R23
> alternation. **It does not close (Theorem 12.3, Proved).**

**Summary (final).** Three outputs.

**(A) The Efficiency Principle has been used at half strength for six rounds.** What it bounds is
not the number of *annihilated* terms but the number of *lost* terms, and terms are lost in two
ways: they are killed, or several of them **merge** onto one ray of the image (Theorem 1, Proved —
a one-line strengthening of R2's Theorem 1 that nobody in rounds 1--6 used). Merging is a real new
degree of freedom and it is strong: the cheapest map that exists, the coordinate deletion
$\pi_S=\bra{+}^{\otimes\epsilon n}_S\otimes I$, **kills nothing at all** and yet has
$\eta_{\mathrm{merge}}=1-(1-\epsilon)^k+o(1)$ on the one-point decomposition of $D^n_k$, i.e.
$\alpha=\ln(1-\eta)/\ln(1-\epsilon)=k$ — the conjectured truth (Prop. 6). On
$W_m\otimes W_m$ it gives $\alpha=2$ *unconditionally* (Prop. 6', Proved: the cost side is R8's
odd-weight restriction, so this is a fully proved instance of $\eta>\epsilon$ against an
optimal-length decomposition), and on $W_n$ it gives $\eta=\epsilon-1/n$, i.e. $\alpha<1$, refusing
to over-claim. Round 6's killing mechanisms returned $\alpha=0.176$ on the same targets. So the
merge-augmented mechanism is the first in the programme calibrated to the conjectured truth on the
natural decomposition of every target at once.

**(B) The barrier, unified.** Define $\eta^\ast(\epsilon,r,n)$ as in the mandate: the min over
configurations $\{(L_l,\phi_l)\}_{l\le r}$ of the max over stabilizer-code mechanisms $\Pi$ of cost
$\epsilon n$ of $\mathrm{loss}(\Pi)/r$. Then

> **Theorem 4 (Proved).** $\dfrac{\epsilon n}{r}\le\eta^\ast(\epsilon,r,n)\le
> \dfrac{2\epsilon n}{(1-\epsilon)r}(1+o(1))$ for $\epsilon\le1/6$, $\log_2r=o(n)$; hence
> $\eta^\ast=\Theta(\epsilon n/r)$ and $\boxed{\eta^\ast>\epsilon\iff r=\Theta(n)}$.

The **lower** bound is a genuinely *adaptive* greedy construction (Theorem 3): for **any** $r$
Lagrangians there is an isotropic $M$ of dimension $t\le\lceil n/2\rceil$ and a sign pattern killing
$t$ of them. So the quantifier order *does* matter — round 6's Fact 5 ($2^{t-n}$) is an
obliviousness artefact and adaptivity beats it by a factor $2^{(1-\epsilon)n}$ — but it buys exactly
the factor $n/r$ and no more. The **upper** bound is a description-length argument (Theorem 5): a
random configuration defeats every mechanism in a family $\mathcal F$ unless
$\log_2|\mathcal F|\ge\epsilon r\log_2(1/p_0)$, where $p_0$ is the per-term loss probability; in the
generic regime $p_0<2^{-(1-\epsilon)n}$ and the family of *all* cost-$\epsilon n$ mechanisms has
only $2\epsilon n^2+\epsilon n$ bits. Merges are covered by the same count and are *rarer* than
kills by $2^{-\Theta(n^2)}$ (Lemma 5.2). Corollary 5.3 re-derives R2 Cor. 8.3, R3 Prop. B, R7 B2/B3
and R8 Thm 12.3 as five instances of one inequality: **every mechanism family of rounds 1--6 has
$\le O(n\log n)$ bits of adaptivity against a requirement of $\Omega(n^2)$.** Theorem 2 (bootstrap)
shows a length threshold is not by itself fatal — $\eta>\epsilon$ for $r\le\Phi(n)$ still proves
$\chi\ge\Phi(n)$ when $\Phi(n)\le n^\alpha$ — so Theorem 4's threshold $r=\Theta(n)$ is exactly the
reason every elementary bound in the literature sits at $n/2$.

**(C) The structured regime, and a target where $\chi$ is known and the method still fails.**
Theorem 5 is sharp for generic configurations but becomes vacuous for sparse targets, where all
Lagrangians share a large piece of $L_Z$ and $p_0$ is polynomial in $\epsilon$ rather than
$2^{-\Theta(n)}$. §7 supplies the matching structured barrier (Lemma 9, *capture degree*: if a term
is lost only when $S$ swallows a fixed $w$-set, and the $w$-sets are spread, then
$\eta=O(\epsilon^w)$, and $\epsilon^w<\epsilon$ for $w\ge2$) and then a decisive calibration:
**Proposition 7 (Proved)** — a *generic* state on the Hamming ball of radius $2$ has
$\chi=\binom n2+n+1=\Theta(n^2)$, exactly, and **every optimal decomposition of it consists of
stabilizer states supported inside the ball** (affine dimension $\le2$, support $\le4$). This is the
most rigid target the programme has ever had, with a *known quadratic* rank. And even there the
merge mechanism fails: the $\pm$-pairing adversary (Prop. 8, Proved) has $\eta=O(\epsilon^4)<\epsilon$.
**So the failure of $\eta>\epsilon$ is not caused by our ignorance of $\chi$, and not by the
Lagrangians being generic. It is caused by capture degree $\ge2$**, and no target whose optimal
terms have support $\ge2$ points can have capture degree $1$.

**(D) The approximate category (§10, added after R21's reversal).** The Efficiency Principle is
redone for $\chi_\delta$ (Theorems R1--R6, Proved). Two exponents govern a mechanism:
$\alpha=\ln(1-\eta)/\ln(1-\epsilon)$ as before, and the **norm exponent**
$\beta=\ln\nu/\ln(1-\epsilon)$ where $\nu=\lVert\Pi\psi\rVert/(\lVert\Pi\rVert_{\mathrm{op}}\lVert\psi\rVert)$.
The total error amplification telescopes to exactly $(n/n_0)^\beta$, and
$$\chi_\delta(\psi_n)\ \ge\ c\cdot\min\big(n^\alpha,\ (\delta_0/\delta)^{\alpha/\beta}\big):$$
the bound $\Omega(n^\alpha)$ holds **exactly in the window $\delta\le\delta_0n^{-\beta}$**. A
constant-$\delta$ conclusion needs $\beta=0$, i.e. $\nu=1$; and **Theorem R4 (Proved): $\nu=1$
forces $\eta=0$** ($\nu=1$ means $\psi$ is a product $\ket\lambda_S\otimes\phi$ across the cut, in
which case $\chi(\Pi\psi)=\chi(\psi)$). *So no Efficiency-Principle mechanism ever gives a
constant-$\delta$ bound* — the coordinator's target as literally stated is unattainable.
**But it is also unnecessary:** R21's $\tau_\epsilon(D^n_k)=O(kn\log(kn/\epsilon))$ is only
logarithmic in $1/\epsilon$, so taking $\epsilon_{\mathrm{synth}}=\delta=\Theta(n^{-\beta})$ costs
only a $\log n$ factor in $m$, and Theorem R6 gives
$\chi(\ket T^{\otimes m})=\tilde\Omega(m^k)$ for the **exact** rank, cubic at $k=3$. The real
requirement is therefore $\nu=\Omega(1)$, i.e. $\beta=O(1)$, and **Theorem R5′** (the corrected form,
see the ERRATUM) says exactly which mechanisms have it: writing $s$ for the number of non-$Z$
generators of $M$, $\nu^2\le2^{-s}+c_k/n$, so $\beta=O(1)$ **forces $s=O(1)$** —
*up to $O(1)$ generators the mechanism must be a Clifford image of a restriction to an affine
subspace* ($\beta=k/2$, optimal). Mechanisms with $s\ge\log_2n$ have $\beta=\Theta(\log n)$ and
amplification $n^{\Theta(\log n)}$; $\ket+$-contractions have $\beta=\Theta(n)$. That is a concrete
instruction for R15/R18/R21 and it excludes most of what rounds 2 and 6 were built from.
(It also corrects the coordinator's note that merging has $\nu=1$: $\nu$ does not see the difference
between kills and merges, and the marginalisation $\pi_S$ that produces §3's merges has
$\beta=\Theta(n)$. The fix is that on the one-point decomposition the *restriction* $\bra{0^t}_S$
kills exactly what $\pi_S$ merges, with the same $\eta$ and the optimal $\beta$.) Finally: at $k=3$
the barrier of §7 is *worse*, not better (capture degree $6$ against spread pairings of the weight-3
shell), so on $D^n_3$ it is the barrier, not robustness, that binds.

**Verdict.** The $\eta>\epsilon$ programme is closed for every configuration-universal mechanism,
now by a single theorem plus a single structured lemma rather than four ad hoc barriers. The one
surviving escape is stated as L19.1: a mechanism whose *accounting* (not just whose choice of
$\Pi$) uses the amplitudes $c_l$, so that the bound is not of the form
"$\max_\Pi\#\{\text{lost}\}$".

**Labels.** Thm 1, Cor 1.1, Thm 2, Prop 6, Prop 6', Thm 3, Lem 5.1, Lem 5.2, Thm 5, Cor 5.3,
Thm 4, Lem 8, Lem 9, Prop 7, Prop 8: **Proved**. Thm R1, R2, R3, Cor R3.1, Thm R4, Cor R4.1,
Thm R6, Cor R6.1: **Proved modulo R21's Theorem E**; Thm R5′, Cor R5′.1, Prop 12.1, Prop 12.2,
Thm 12.3: **Proved**. "Merging has $\nu=1$": **Refuted**. **First-pass Thm R5(ii): Refuted, see the
ERRATUM; replaced by Thm R5′.** §3 table entries for $D^n_k$, $k\ge2$: cost side **conditional on round-6 Open Lemma
L1**. L19.1, L19.2, L19.3, L19.4: open.

---

## 1. The Efficiency Principle, at full strength

R2's Theorem 1: if $\Pi$ sends stabilizer states to stabilizer states or $0$, an optimal
decomposition loses at most $\chi(\psi)-\chi(\Pi\psi)$ terms to annihilation. The proof is that the
survivors form a decomposition of $\Pi\psi$. But that decomposition may have *repeated* terms, and
repeated terms may be summed.

> **Theorem 1 (merge-augmented Efficiency Principle; Proved).** Let $\Pi$ be any linear map sending
> every stabilizer state to a scalar multiple of a stabilizer state or to $0$, let
> $\psi=\sum_{l\le r}c_ls_l$ be any stabilizer decomposition, and put
> $$\mathrm{loss}(\Pi):=r-\#\big\{\text{distinct rays among }\{\Pi s_l:\Pi s_l\ne0\}\big\}.$$
> Then $\chi(\Pi\psi)\le r-\mathrm{loss}(\Pi)$; in particular, for an optimal decomposition,
> $\mathrm{loss}(\Pi)\le\chi(\psi)-\chi(\Pi\psi)$.
>
> *Proof.* Group the survivors by the ray of $\Pi s_l$; pick one representative $\hat s_j$ per ray
> $j$, with $\Pi s_l=\kappa_l\hat s_{j(l)}$. Then
> $\Pi\psi=\sum_j\big(\sum_{l:j(l)=j}c_l\kappa_l\big)\hat s_j$ is a stabilizer decomposition of
> $\Pi\psi$ of length $\#\text{rays}=r-\mathrm{loss}(\Pi)$. $\square$

So $\mathrm{loss}=\mathrm{kills}+\text{merge excess}$, the merge excess being
$\sum_{\text{rays}}(\text{multiplicity}-1)$. Everything downstream of R2 (its Theorems 3 and 8,
Corollary 8.1) holds verbatim with $\eta:=\mathrm{loss}/r$:

> **Corollary 1.1 (Proved).** A family of fractional cost $\epsilon$ and loss fraction $\eta$ proves
> $\chi(\psi_n)=\Omega(n^\alpha)$, $\alpha=\ln(1-\eta)/\ln(1-\epsilon)$; it beats linear iff
> $\eta>\epsilon$.

**Why this is not a triviality.** A merge needs no annihilation at all, and a merged class of size
$m$ removes $m-1$ terms at once. $\Pi$ is enormously non-injective on stabilizer states: the source
has $\approx2^{n^2/2}$ rays and the image only $\approx2^{(1-\epsilon)^2n^2/2}$, so the typical
fibre has $2^{(2\epsilon-\epsilon^2)n^2/2}$ elements. Whether $r$ particular terms fall into one
fibre is a birthday question — which is why §8 will show merging is defeated by spread
decompositions, exactly like killing. But on the *natural* decompositions it is dramatically
stronger (§3). *Consistency:* Theorem 1 does not create a free lunch — R2's Corollary 2 applies
verbatim, so $\mathrm{loss}=\Omega(r)$ at $O(1)$ qubits still forces exponential rank.

## 2. Bootstrapping from a length threshold

Adaptive mechanisms (§4) are length-sensitive: they beat $\epsilon$ only for small $r$. That is not
automatically fatal.

> **Theorem 2 (threshold bootstrap; Proved).** Let $\epsilon<\eta$, $\alpha=\ln(1-\eta)/\ln(1-\epsilon)>1$,
> and let $\Phi$ be increasing with $(1-\eta)\Phi(n)\le\Phi((1-\epsilon)n)$ (true for
> $\Phi(n)=cn^\beta$ iff $\beta\le\alpha$). Suppose that for every $n$ and every decomposition
> $\psi_n=\sum_{l\le r}c_ls_l$ **with $r\le\Phi(n)$** there is $\Pi$ with
> $\chi(\Pi\psi_n)\ge\chi(\psi_{(1-\epsilon)n})$ and $\mathrm{loss}(\Pi)\ge\eta r$. If moreover
> $\Phi(n)=o(n^\alpha)$, then $\chi(\psi_n)>\Phi(n)$ for all large $n$.
>
> *Proof.* Suppose $r:=\chi(\psi_n)\le\Phi(n)$. Theorem 1 on an optimal decomposition gives
> $\chi(\psi_{(1-\epsilon)n})\le(1-\eta)r$. The hypothesis then **propagates downward by itself**:
> $(1-\eta)r\le(1-\eta)\Phi(n)\le\Phi((1-\epsilon)n)$, so the step may be iterated. After $j$ steps
> $\chi(\psi_{(1-\epsilon)^jn})\le(1-\eta)^jr$; stopping at the least $j$ with
> $(1-\epsilon)^jn\le n_0$ gives $r\ge\chi(\psi_{n_0})(n/n_0)^\alpha$, contradicting
> $r\le\Phi(n)=o(n^\alpha)$. $\square$

Two readings. *Good:* a mechanism working only for $r\le cn$ ($c<1$) still proves $\chi(\psi_n)>cn$.
*The cap:* to reach $\omega(n)$ the mechanism must keep $\eta>\epsilon$ against decompositions of
length $\omega(n)$ — and Theorem 4 forbids that. **This is the precise sense in which the answer to
sub-target 1 is "adaptivity is worth a constant factor, never an exponent".**

## 3. Merging: the mechanism and its calibration

The cheapest nontrivial map on any target is the **coordinate deletion**
$\pi_S=\bra{+}^{\otimes t}_S\otimes I$, $|S|=t=\epsilon n$. On the function picture
$(\pi_S\psi)(y)=\sum_{x|_{S^c}=y}\psi(x)$: marginalisation. It is a tensor of stabilizer states, so
it is a cost-free contraction in R1's sense and Theorem 1 applies. It **never kills** a term with
nonnegative support, and it merges.

> **Proposition 6 (Proved; cost conditional for $k\ge2$).** For $\psi_n=D^n_k$ and the one-point
> decomposition ($r=\binom nk$),
> $$\pi_SD^n_k=\sum_{j\le k}\binom t{k-j}D^{n-t}_j,\qquad
> \#\{\text{rays}\}=\sum_{j\le k}\binom{n-t}j,$$
> so $\eta=1-\big(\sum_{j\le k}\binom{n-t}j\big)/\binom nk=1-(1-\epsilon)^k+o(1)$ and
> $\alpha=k+o(1)$.
> *Proof.* $\pi_S\delta_x=\delta_{x|_{S^c}}$; a weight-$k$ string restricts to weight $j$ for
> $\binom t{k-j}\binom{n-t}j$ choices, all with the same image. Every $\delta_y$, $|y|\le k$, is hit,
> with coefficient $\binom t{k-j}\ne0$. $\square$
> The **cost** side ("$\chi(\pi_SD^n_k)\ge\chi(D^{n-t}_k)-O(1)$") is exactly round 6's **Open Lemma
> L1** for $k=2$ and its analogue for general $k$; for $k=1$ it is proved
> ($\pi_SW_n=W_{n-t}+t\delta_0$, whose $\chi$ is $\lfloor(n-t)/2\rfloor+1\ge\chi(W_{n-t})$).

> **Proposition 6' (Proved, unconditionally).** For $\psi=W_m\otimes W_m$ on $n=2m$ qubits and the
> one-point grid decomposition ($r=m^2$), take $S$ with $t_A$ qubits in block $A$ and $t_B$ in $B$,
> $t=t_A+t_B=\epsilon n$. Then $\pi_S\psi=(W_{m-t_A}+t_A\delta_0)\otimes(W_{m-t_B}+t_B\delta_0)$,
> the number of rays is $(m-t_A+1)(m-t_B+1)$, so
> $\eta=1-(1-\epsilon)^2+O(1/m)$; and restricting $\pi_S\psi$ to $\{|x_A|,|x_B|\text{ odd}\}$
> (a stabilizer-preserving map) leaves $W_{m-t_A}\otimes W_{m-t_B}$, so the cost is exactly
> $\epsilon$. Hence $\alpha=2+o(1)$: **a fully proved instance of $\eta>\epsilon$ against an
> optimal-length decomposition.** (Optimality: $r=m^2$ is the one-point length, not the record
> $\lceil m/2\rceil^2$; see §8(b) for what happens at the record length.)

Comparison with round 6, same targets:

| target | decomposition | mechanism | $\eta$ | $\alpha$ |
|---|---|---|---|---|
| $D^n_2$ | one-point, $r=\binom n2$ | $X$-type code kills (R2 Prop. 7) | $\tfrac12\epsilon^4$ | $0.176$ |
| $D^n_2$ | one-point | **coordinate-deletion merges** | $1-(1-\epsilon)^2$ | $\mathbf 2$ |
| $D^n_k$ | one-point | coordinate-deletion merges | $1-(1-\epsilon)^k$ | $\mathbf k$ |
| $W_n$ | one-point, $r=n$ | coordinate-deletion merges | $\epsilon-1/n$ | $<1$ |
| $W_m\!\otimes\!W_m$ | one-point grid, $r=m^2$ | coordinate-deletion merges | $1-(1-\epsilon)^2$ | $\mathbf 2$ |

Every entry is the conjectured truth. $W_n$ is the sharpest calibration: $\eta$ falls short of
$\epsilon$ **by exactly one term**, which is why $\chi(W_n)$ is linear and the mechanism correctly
refuses to prove more. Numerically confirmed in §9.

## 4. Adaptivity: the greedy mechanism (lower bound on $\eta^\ast$)

Fix a configuration: terms $s_l$ with Lagrangians $L_l\le\mathbb F_2^{2n}$ and characters
$\phi_l\in\mathrm{Hom}(L_l,\mathbb F_2)$. A *stabilizer-code mechanism* is $(M,\varepsilon)$ with $M$
isotropic, $\dim M=t$, $\varepsilon\in\mathrm{Hom}(M,\mathbb F_2)$; by R2 Lemma 4,
$\Pi^M_\varepsilon s_l=0\iff\phi_l|_{M\cap L_l}\ne\varepsilon|_{M\cap L_l}$.

> **Theorem 3 (greedy adaptive mechanism; Proved).** For **any** Lagrangians $L_1,\dots,L_r$ and any
> $t\le\min(r,\lceil n/2\rceil)$ there are an isotropic $M$ with $\dim M=t$ and a character
> $\varepsilon$ such that $\Pi^M_\varepsilon$ annihilates at least $t$ of the $s_l$. Hence
> $$\eta^\ast(\epsilon,r,n)\ \ge\ \frac{\epsilon n}{r}\qquad(\epsilon\le1/2).$$
> *Proof.* Inductively pick $q_i\in V_i:=L_i\cap q_1^\perp\cap\dots\cap q_{i-1}^\perp$ with
> $q_i\notin\langle q_1,\dots,q_{i-1}\rangle$; possible because each $q_j^\perp$ has codimension
> $\le1$, so $\dim V_i\ge n-(i-1)>i-1$ for $i\le\lceil n/2\rceil$. Set
> $M=\langle q_1,\dots,q_t\rangle$: isotropic, of dimension $t$, with $q_i\in M\cap L_i\ne0$. As
> $q_1,\dots,q_t$ is a **basis** of $M$, $\varepsilon$ may be prescribed freely on it: take
> $\varepsilon(q_i)=1+\phi_i(q_i)$. Then $\varepsilon\ne\phi_i$ at $q_i\in M\cap L_i$, so $s_i$ dies,
> for every $i\le t$. $\square$

*Comments.* (i) This is strictly adaptive. Round 6's Fact 5 says a *fixed* $M$ meets a *random*
Lagrangian with probability $<2^{t-n}$, so an oblivious mechanism gets
$\eta\approx2^{-(1-\epsilon)n}$; Theorem 3 gets $\eta\ge t/r$, better by $2^{(1-\epsilon)n}$.
**Fact 5 is not the obstruction** — the mandate's suspicion is confirmed. (ii) But
$\eta/\epsilon=n/r$: the criterion is met iff $r<n$. (iii) R2's Lemma 4 extracted only $|J_+|/2$
kills by averaging; when the hits are carried by *independent* generators one can kill **all** of
them, which moves the threshold from $r<n/2$ to $r<n$.

## 5. The barrier: description length

> **Lemma 5.1 (kill probability; Proved).** For any subspace $M$ with $\dim M=t$ and a uniformly
> random Lagrangian $L$, $\Pr[L\cap M\ne0]\le(2^t-1)/(2^n+1)<2^{t-n}$; a kill requires
> $M\cap L\ne0$, so $\Pr[\Pi^M_\varepsilon s=0]<2^{t-n}$ for a uniformly random term.
> *Proof.* R2 Fact 5 (Lagrangians through a fixed $q\ne0$ are a fraction $1/(2^n+1)$) and a union
> bound over the $2^t-1$ nonzero $q\in M$. $\square$

> **Lemma 5.2 (merge probability; Proved).** Let $M$ be isotropic of dimension $t$. If
> $\Pi^M_\varepsilon s\ne0$ the image is a stabilizer state of the code $M^\perp/M\cong
> \mathbb F_2^{2(n-t)}$ with Lagrangian $\bar L=((L\cap M^\perp)+M)/M$. The pushforward of the
> uniform measure on Lagrangians under $L\mapsto\bar L$ is uniform, so for independent uniform
> $L,L'$,
> $$\Pr[\bar L=\bar L']=1/N_{n-t}\le2^{-(n-t)^2/2},\qquad N_m=\textstyle\prod_{k\le m}(2^k+1).$$
> *Proof.* $L^\perp=L$ gives $\dim(L\cap M^\perp)=2n-\dim(L+M)=n-t+\dim(L\cap M)$, so
> $\dim\bar L=n-t$ and $\bar L$ is isotropic, hence Lagrangian. The stabiliser of $M$ in
> $\mathrm{Sp}_{2n}(\mathbb F_2)$ surjects onto $\mathrm{Sp}_{2(n-t)}(\mathbb F_2)$ (Witt), which is
> transitive on Lagrangians; an $\mathrm{Sp}$-invariant measure pushes to an invariant, hence
> uniform, measure. Merging requires $\bar L=\bar L'$. $\square$

**Note the contrast:** for a random pair a merge is $2^{-\Theta(n^2)}$-unlikely, a kill only
$2^{-\Theta(n)}$-unlikely. *In the generic regime merging is far weaker than killing;* it is strong
only on the degenerate natural decompositions of §3.

> **Theorem 5 (description-length barrier; Proved).** Let $\mathcal F$ be any family of mechanisms
> of cost $\le t=\epsilon n$, $\epsilon\le1/6$; let $s_1,\dots,s_r$ be independent uniformly random
> stabilizer states with $\log_2r\le n/4$. Put
> $$k^\ast=\Big\lceil\frac{\log_2|\mathcal F|+n}{\,n-t-\log_2(er)\,}\Big\rceil .$$
> With probability $\ge1-2^{-n+1}$, **every** $\Pi\in\mathcal F$ has $\mathrm{loss}(\Pi)\le k^\ast$.
> Since $\#\{M\text{ isotropic},\dim M=t\}\le2^{2nt}$ and there are $2^t$ characters, the family of
> **all** cost-$\epsilon n$ mechanisms has $\log_2|\mathcal F|\le2nt+t$ and
> $$\mathrm{loss}\ \le\ \frac{2nt+t+n}{n-t-\log_2(er)}=\frac{2\epsilon n}{1-\epsilon}(1+o(1)).$$
> *Proof.* **Kills.** For fixed $\Pi$ the events are independent with probability $<p_0=2^{t-n}$, so
> $\Pr[\#\text{kills}\ge k]\le\binom rkp_0^k\le2^{k(\log_2r+t-n)}$; union over $\mathcal F$ gives
> failure probability $\le2^{\log_2|\mathcal F|+k(\log_2 r+t-n)}\le2^{-n}$ once $k\ge k^\ast$.
> **Merges.** $\Pr[\exists\,\Pi,\ l\ne l'\ \text{merging}]\le|\mathcal F|\binom r22^{-(n-t)^2/2}
> \le2^{2nt+t+2\log_2r-(n-t)^2/2}\le2^{-n}$, because $(1-\epsilon)^2/2>2\epsilon$ for
> $\epsilon<3-2\sqrt2=0.1716$. So the merge excess is $0$ and $\mathrm{loss}=\#\text{kills}$.
> $\square$

> **Corollary 5.3 (Proved).** A family $\mathcal F$ can have $\eta>\epsilon$ against **every**
> configuration of $r$ terms only if
> $$\log_2|\mathcal F|\ \ge\ \epsilon\,r\,\big(\log_2(1/p_0)-\log_2(er)\big)
> \ \stackrel{\text{generic}}{=}\ \epsilon(1-\epsilon)\,n\,r\,(1-o(1)).$$
> With $r\ge Cn$ this needs $\log_2|\mathcal F|\ge C\epsilon(1-\epsilon)n^2$; for
> $C>2/(1-\epsilon)$ **no family whatsoever is large enough.**

This is the single unified barrier asked for in sub-target 5. It subsumes round 6's four ad hoc
results — for one reason, description length:

| barrier | family $\mathcal F$ | $\log_2\lvert\mathcal F\rvert$ | verdict |
|---|---|---|---|
| R2 Cor. 8.3 ($X$-type coordinate codes, $D^n_2$) | $\binom nt$ subsets $\times\,2^t$ signs | $O(n\log n)$ | dead once $r\gg\log n/\epsilon$ |
| R3 Prop. B (projection--separation) | $O(n^2)$ qubit pairs | $O(\log n)$ | dead |
| R7 B2/B3 (fibre counting) | $\lambda$ on $k=O(1)$ qubits | $O(\log n)$ | dead |
| R8 Thm 12.3 (bounded-$k$ contractions) | $\binom nk\times$ stab states on $k$ | $O(n\log n)$ | dead |
| R19 §3 (coordinate-deletion merges) | $\binom nt$ | $O(n\log n)$ | dead |

None has more than $O(n\log n)$ bits of adaptivity against a requirement of $\Omega(n^2)$. The four
separate adversaries of round 6 (spread pairings, grid partitions, flat partitions, full-support
cancellation) are four instances of **one** random-configuration argument.

> **Theorem 4 (Proved).** Theorems 3 and 5 together: for $\epsilon\le1/6$ and $\log_2r=o(n)$,
> $$\frac{\epsilon n}{r}\le\eta^\ast(\epsilon,r,n)\le\frac{2\epsilon n}{(1-\epsilon)r}(1+o(1)),$$
> so $\eta^\ast=\Theta(\epsilon n/r)$ and $\eta^\ast>\epsilon$ iff $r=\Theta(n)$ (with the constant
> between $1$ and $2/(1-\epsilon)$). By Theorem 2 no configuration-universal mechanism proves
> $\chi(\psi_n)=\omega(n)$.

**Why the state of the art sits at $n/2$.** $\chi(W_n)=\lceil n/2\rceil$,
$\chi(\ket T^{\otimes n})\ge\lfloor n/2\rfloor+1$, $\chi(D^n_k)\ge\lceil(n-k+1)/2\rceil$, and the
$\Omega(n)$ bounds of PSV, Labib and Lovitz--Steffan all stop at $\approx n/2$. Theorem 4 says this
is the exact saturation point of the whole projection method, not a coincidence.

## 6. The class of admissible maps is exactly the stabilizer-code class

> **Lemma 8 (Proved).** A stabilizer-code projection $\Pi^M_\varepsilon$ ($\dim M=t$) followed by
> decoding onto $n-t$ logical qubits equals $U(\bra\lambda_S\otimes I)V$ with $U,V$ Clifford,
> $|S|=t$, $\ket\lambda$ a stabilizer state on $S$; and conversely.
> *Proof.* The code is $V^\dagger$ applied to $\{x_S=0\}$ for some Clifford $V$, so
> $\Pi^M_\varepsilon=V^\dagger(\ket{0^t}\bra{0^t}_S\otimes I)V$ and the decoded map is
> $(\bra{0^t}_S\otimes I)V$. Conversely $\ket\lambda=W\ket{0^t}$ for a Clifford $W$ on $S$, and
> $\bra\lambda_S\otimes I=(\bra{0^t}_S\otimes I)(W^\dagger\otimes I)$; absorb $W^\dagger$ into $V$.
> A post-composed $U$ changes neither kills nor merges. $\square$

So Theorems 3--5 cover: all Pauli projections and products of them, all restrictions to affine
subspaces, all Cliffords, all cost-free contractions $\bra\lambda_S\otimes I$ (R1 Lemma 9.1, R7,
R8), all coordinate deletions $\pi_S$ (§3), and all compositions — every map the programme has used.

> **Open Lemma L19.2 (classification).** Is *every* linear $\mathbb C^{2^n}\to\mathbb C^{2^m}$
> sending each stabilizer state to a multiple of a stabilizer state or to $0$ of the form of
> Lemma 8? If so, Theorem 4 covers the entire class admitted by the Efficiency Principle.

## 7. The structured regime: capture degree, and a target with known quadratic rank

Theorem 5 uses $p_0=2^{t-n}$, valid for *generic* Lagrangians. Sparse targets are not generic: if
every $s_l$ has small support then every $L_l$ contains a large subspace of $L_Z$, and $p_0$ is
polynomial in $\epsilon$, which makes Corollary 5.3 vacuous. The structured regime needs its own
lemma, and it has one:

> **Lemma 9 (capture-degree barrier; Proved).** Suppose each term $l$ of a decomposition is lost
> under $\pi_S$ only if $S\supseteq T$ for some $T$ in a family $\mathcal T_l$ of sets of size
> $\ge w$, and suppose the system is $D$-*spread*: every $w$-set of $[n]$ lies in $\mathcal T_l$ for
> at most $D$ indices $l$. Then for $|S|=t=\epsilon n$,
> $$\eta\ \le\ \frac{D}{r}\binom tw\ \le\ \frac{D\,\epsilon^wn^w}{w!\;r}.$$
> With $D=O(1)$ and $r=\Theta(n^w)$ this is $\eta=O(\epsilon^w)$, hence $\eta<\epsilon$ for all
> $w\ge2$ and all small $\epsilon$.
> *Proof.* Count the $w$-subsets of $S$ and the terms each can capture. $\square$

Lemma 9 is the structured twin of Corollary 5.3, and it recovers, in one line each: R2 Cor. 8.3
($w=2$ and $w=4$ for $D^n_2$), R8 Thm 12.3 ($w=2$ row/column pairs), §8(a) below ($w=4$) and §8(b)
($w=2$). **Capture degree $w=1$ is the only way to reach $\eta\approx\epsilon$** — that is the
one-point decomposition of $W_n$ ($\delta_{e_i}$ is captured by $\{i\}$), where indeed
$\eta=\epsilon-1/n$, just short. **Capture degree $<1$ is what $\eta>\epsilon$ demands, and no term
of support $\ge2$ has it**: losing a term under $\pi_S$ requires $S$ to swallow a *difference*
inside the term, which is at least one coordinate per point beyond the first.

The decisive calibration is a target where $\chi$ is *known* to be quadratic and the terms are
*forced* to be tiny — so neither ignorance nor genericity can be blamed.

> **Proposition 7 (Proved).** Let $\mathcal V\le\mathbb C^{2^n}$ be spanned by stabilizer states,
> $d=\dim\mathcal V$. For all $v$ in $\mathcal V$ outside a finite union of proper subspaces:
> (i) $\chi(v)=d$; and (ii) **every** optimal decomposition $v=\sum_{l\le d}\gamma_ls_l$ has
> $\mathrm{span}\{s_l\}=\mathcal V$, so every term is a stabilizer state lying in $\mathcal V$.
> *Proof.* (i) $\le$: $\mathcal V$ has a basis of $d$ stabilizer states. $\ge$: for $r<d$,
> $\{v\in\mathcal V:\chi(v)\le r\}=\bigcup_S(\mathcal V\cap\mathrm{span}\,S)$ over the finitely many
> $r$-subsets $S$ of stabilizer states, and each piece is proper since
> $\dim\mathrm{span}\,S\le r<d$; a $\mathbb C$-vector space is not a finite union of proper
> subspaces. (ii) With $\mathcal W=\mathrm{span}\{s_l\}$, $\dim\mathcal W\le d$: either
> $\mathcal W=\mathcal V$, or $\mathcal V\cap\mathcal W$ is a proper subspace of $\mathcal V$, which
> generic $v$ avoids. $\square$

> **Corollary 7.1 (Proved).** Let $B=\{x:|x|\le2\}$ and $\mathcal V_n=\mathrm{span}\{\delta_x:x\in B\}$,
> $d_n=\binom n2+n+1$. A generic $\psi\in\mathcal V_n$ has $\chi(\psi)=d_n=\Theta(n^2)$ **exactly**,
> and every optimal decomposition consists of stabilizer states whose support is an affine subspace
> inside $B$. Those have $\le4$ active coordinates (if $A=a+V$, $\dim V=\delta$, then
> $\sum_{x\in A}|x|\le2\cdot2^\delta$ while each active coordinate contributes $\ge2^{\delta-1}$),
> and affine dimension $\le2$ (verified exhaustively for $n\le8$), i.e. support $\le4$ points.
> Moreover $\pi_S\psi$ is generic in $\mathcal V_{n-t}$ for every $S$, so
> $\chi(\pi_S\psi)=d_{n-t}$ and **the Efficiency-Principle ceiling is
> $\eta_{\max}=1-d_{n-t}/d_n=1-(1-\epsilon)^2+o(1)>\epsilon$**: nothing in the Efficiency Principle
> forbids $\eta>\epsilon$, and the one-point decomposition attains it.

So on this target the $\eta>\epsilon$ regime is provably non-empty, the rank is provably quadratic,
and the terms are provably confined to $\le4$-point supports. And the mechanism still fails:

> **Proposition 8 (the $\pm$-pairing adversary; Proved).** Pair up $B$ into $\lfloor d_n/2\rfloor$
> pairs $\{x,y\}$ and take as terms $\mathbf 1_{\{x,y\}}$ and $\delta_x-\delta_y$ (both stabilizer
> states, supports of size $2$). These $d_n$ terms are a basis of $\mathcal V_n$, hence an optimal
> decomposition of $\psi$ for generic $\psi$. Under $\pi_S$ a pair-term is lost only if
> $\pi_Sx=\pi_Sy$ (then $\mathbf 1_{\{x,y\}}\mapsto2\delta$, $\delta_x-\delta_y\mapsto0$: one kill
> plus one collapse) or by a coincidence with another pair. For a uniformly random pairing the
> expected number of within-fibre pairs is
> $$\frac{\binom{1+t+\binom t2}2+(n-t)\binom{1+t}2}{|B|}
> \ =\ \tfrac14\epsilon^4n^2+O(\epsilon^2n),$$
> and cross-pair coincidences are $O(1)$ in expectation (the image pairs range over
> $\Theta(n^4)$ possibilities while $r=\Theta(n^2)$). Hence $\eta=O(\epsilon^4)<\epsilon$: capture
> degree $w=4$, Lemma 9. $\square$

> **Reading.** *The failure of $\eta>\epsilon$ is not caused by our ignorance of $\chi$, nor by the
> Lagrangians of a decomposition being generic.* Even with $\chi$ known and quadratic, and with the
> terms rigidly confined to $\le4$-point supports inside the ball, the adversary only has to spread
> the *pairing*, and capture degree jumps from $1$ to $4$. This is the sharpest negative
> calibration the programme has, and it is the honest answer to sub-target 4: an artificial target
> designed to make $\eta>\epsilon$ *possible* is easy; one that makes it *forced* is not, and the
> obstruction is Lemma 9, not the choice of target.

> **Open Lemma L19.1 (the only surviving escape).** Every mechanism considered here bounds
> $\chi(\psi)$ by $\max_\Pi\#\{\text{terms lost}\}$, a quantity depending on the configuration
> $\{(L_l,\phi_l)\}$ alone. Is there a bound of the form
> $\chi(\psi)\ge F\big(\{(L_l,\phi_l,c_l)\}\big)$ whose *accounting* uses the amplitudes $c_l$ —
> e.g. a weighted or second-moment version of Theorem 1 in which a term that survives $\Pi$ but with
> a small coefficient is charged a fractional cost? By Corollary 5.3 and Lemma 9 nothing
> configuration-universal can work, and by R7 §6.3 (L7.2 is false as stated) nothing support-only
> can work. This is exactly the intersection of the two known obstructions and is where the
> programme's lower-bound side must now go.

**On sub-target 3 (set systems).** The survivor sets $\mathrm{Surv}(\Pi)\subseteq[r]$ form a set
system of size $\le|\mathcal F|$, and Theorem 5 says all its complements have size $\le k^\ast$.
Sauer--Shelah, sunflower and Kruskal--Katona statements bound a system by its *shatter function* or
by its *member sizes*; here both are already controlled by $|\mathcal F|$, and the binding
constraint is the number of mechanisms, not the combinatorics of the sets. Concretely: a sunflower
with $p$ petals among the kill sets would require $p$ distinct mechanisms, so the sunflower lemma
returns at most $\log|\mathcal F|$, which is Corollary 5.3 again. **The set-system formulation
exists but adds nothing to the description-length count**; that is why I did not pursue it further.

## 8. Adversaries against the merge mechanism

**(a) Spread pairings of $D^n_2$ (Proved, verified in §9).** Terms $\mathbf 1_{\{p,p'\}}$ from a
random perfect matching of the weight-2 shell, $r=\tfrac12\binom n2$. $\pi_S$ merges two terms only
if their image pairs coincide; capture degree $4$, so $\eta=O(\epsilon^4)$. Measured
$\eta/\epsilon\le0.46$ for $n\le12$, $t\le4$. *(Caveat, as in R8 §8.1: this pairing has length
$\binom n2/2$, above the record upper bound $\chi(D^n_2)\le\tfrac3{32}n^2$, so it is not literally
optimal. Prop. 8 is the version without that caveat.)*

**(b) Flat and spread grid partitions of $W_m\otimes W_m$ (Proved, verified in §9).** For R8's
$2\times2$ grid-rectangle partitions, $\pi_S$ merges the $\{p,j\}$- and $\{q,j\}$-rectangles only if
their column pairs agree — which flatness forbids. Capture degree $2$. Measured: $\eta=0$ for
$t\le3$ and $\eta/\epsilon=1.00$ exactly at $t=4$, at $m=8$ (tiling and spread) and $m=12$ (tiling).
**The merge mechanism dies on exactly the decomposition that killed R8's contraction mechanism**,
confirming that merging and killing fail for the same reason.

## 9. Computations

**(1) `scripts/r19_eta_star.py`, log `attacks/round7/logs/r19_eta_star.log`.** Exact evaluation of
$\max_{(M,\varepsilon)}\mathrm{loss}$ over **all** isotropic $M$ of dimension $t$ and all $2^t$
characters, for random configurations of $r$ terms (random Lagrangian + random linear character),
with both kills and (potential) merges counted.

| $n$ | $t$ | $r$ | # isotropic $M$ | mean max-hits | mean max-loss | loss$/t$ | $\eta/\epsilon$ |
|---|---|---|---|---|---|---|---|
| $3$ | $1$ | $4$ | $63$ | $2.00$ | $2.00$ | $2.0$ | $1.50$ |
| $3$ | $2$ | $4$ | $315$ | $3.67$ | $3.00$ | $1.5$ | $1.13$ |
| $4$ | $1$ | $8$ | $255$ | $2.33$ | $2.67$ | $2.7$ | $1.33$ |
| $4$ | $2$ | $8$ | $5355$ | $6.00$ | $6.00$ | $3.0$ | $1.50$ |
| $4$ | $3$ | $8$ | $11475$ | $8.00$ | $7.50$ | $2.5$ | $1.25$ |
| $5$ | $1$ | $12$ | $1023$ | $3.33$ | $3.00$ | $3.0$ | $1.25$ |
| $5$ | $2$ | $12$ | $86955$ | $6.00$ | $6.00$ | $3.0$ | $1.25$ |

Readings. (i) **max-loss $\approx$ max-hits**: merges contribute essentially nothing even at $n\le5$,
as Lemma 5.2 predicts. (ii) **max-loss $=\Theta(t)$, not $\Theta(r)$**: the loss is $2.5t$--$3t$,
between Theorem 3's $t$ and Theorem 5's $2t/(1-\epsilon)$ (the asymptotic form of Theorem 5 is
vacuous at these sizes, where $\log_2(er)>n-t$; the measured constant $\approx2.5$--$3$ is the
finite-$n$ value). (iii) Consequently $\eta^\ast r/(\epsilon n)\approx2.5$--$3$, i.e.
$\eta^\ast>\epsilon$ up to $r\approx3n$ — Theorem 4's shape and threshold, confirmed.

**(2) `scripts/r19_merge.py`, log `attacks/round7/logs/r19_merge.log`.** Loss of the coordinate
deletion $\pi_S$, maximised over all $\binom nt$ sets $S$, on real decompositions.

| decomposition | $n$ | $r$ | $\eta/\epsilon$ at $t=1,2,3,4$ |
|---|---|---|---|
| $D^n_2$ one-point | $12$ | $66$ | $0,\ 0.91,\ \mathbf{1.21},\ \mathbf{1.32}$ |
| $D^n_2$ random pairing | $12$ | $33$ | $0,\ 0.18,\ 0.24,\ 0.36$ |
| $D^n_2$ random pairing | $10$ | $23$ | $0,\ 0.22,\ 0.15,\ 0.44$ |
| $W_8\!\otimes\!W_8$ one-point grid | $16$ | $64$ | $0,\ 1.00,\ \mathbf{1.33},\ \mathbf{1.50}$ |
| $W_{12}\!\otimes\!W_{12}$ one-point grid | $24$ | $144$ | $0,\ 1.00,\ \mathbf{1.33},\ \mathbf{1.50}$ |
| $W_8\!\otimes\!W_8$ tiling | $16$ | $16$ | $0,\ 0,\ 0,\ 1.00$ |
| $W_8\!\otimes\!W_8$ spread partition (R8 Constr. 12.2) | $16$ | $16$ | $0,\ 0,\ 0,\ 1.00$ |
| $W_{12}\!\otimes\!W_{12}$ tiling | $24$ | $36$ | $0,\ 0,\ 0,\ 1.00$ |

Readings. (i) One-point decompositions **beat $\epsilon$**, with $\eta/\epsilon\to2-\epsilon$ as
predicted by $\eta=1-(1-\epsilon)^2$ (the finite-$n$ values $1.32$, $1.50$ against the asymptotic
$1.67$ at $\epsilon=1/3$ reflect the $+n+1$ corrections). (ii) Spread pairings of $D^n_2$ fail by a
factor $\ge2$. (iii) Grid-rectangle partitions of $W_m\otimes W_m$ — tiling **and** R8's spread
partition — give exactly $\eta\le\epsilon$, never more. §8(a),(b) are thus verified, not merely
argued.

## 10. The Efficiency Principle in the approximate category (R21's Problem R21.2)

*Added after the coordinator's R21 update. This section is self-contained and is, I think, the piece
the programme needs regardless of which mechanism wins.* Throughout
$\chi_\delta(\psi)=\min\{r:\exists\phi,\ \chi(\phi)\le r,\ \lVert\phi-\psi\rVert\le\delta\lVert\psi\rVert\}$.

### 10.1 The robust Efficiency Principle

> **Theorem R1 (Proved).** Let $\Pi$ be linear with $\Pi(\mathrm{STAB})\subseteq\mathrm{STAB}\cup\{0\}$,
> let $\psi\ne0$ with $\Pi\psi\ne0$, and set the **norm ratio**
> $$\nu(\Pi,\psi):=\frac{\lVert\Pi\psi\rVert}{\lVert\Pi\rVert_{\mathrm{op}}\lVert\psi\rVert}\in(0,1].$$
> If $\psi=\sum_{l\le r}c_ls_l+e$ with $\lVert e\rVert\le\delta\lVert\psi\rVert$ and
> $\mathrm{loss}(\Pi)$ is computed for $\{s_l\}$ as in Theorem 1, then
> $$\chi_{\delta/\nu}\big(\Pi\psi\big)\ \le\ r-\mathrm{loss}(\Pi).$$
> *Proof.* $\Pi\psi=\sum_lc_l\Pi s_l+\Pi e$. Grouping the surviving $\Pi s_l$ by ray (Theorem 1)
> writes $\Pi\psi-\Pi e$ as a combination of $r-\mathrm{loss}$ stabilizer states, and
> $\lVert\Pi e\rVert\le\lVert\Pi\rVert_{\mathrm{op}}\delta\lVert\psi\rVert
> =(\delta/\nu)\lVert\Pi\psi\rVert$. $\square$

> **Theorem R2 (telescoping; Proved).** Let $\Pi_1,\dots,\Pi_N$ be such maps, $\Pi_{1:N}=\Pi_N\cdots\Pi_1$,
> with $\Pi_{1:N}\psi_n=\kappa\,U\psi_{n_N}$ ($U$ Clifford). The **total error amplification** is
> exactly
> $$A_N\ =\ \prod_{j\le N}\nu_j^{-1}\ =\ \frac{\prod_j\lVert\Pi_j\rVert_{\mathrm{op}}\cdot\lVert\psi_n\rVert}
> {\lvert\kappa\rvert\,\lVert\psi_{n_N}\rVert},$$
> and $\chi_{\delta A_N}(\psi_{n_N})\le(1-\eta)^N\chi_\delta(\psi_n)$. The product telescopes, so
> $A_N$ depends only on the composite: **there is nothing to be gained by re-optimising the
> approximation between steps** (the adversary's error $e$ is fixed at the start and only
> $\lVert\Pi_{1:N}e\rVert\le\prod\lVert\Pi_j\rVert_{\mathrm{op}}\lVert e\rVert$ is available).

### 10.2 The robust exponent: $\alpha$, $\beta$, and the $\delta$-window

For a scale-free mechanism ($\epsilon,\eta,\nu$ constant per step), put
$$\alpha:=\frac{\ln(1-\eta)}{\ln(1-\epsilon)}\ \ \text{(the rank exponent)},\qquad
\beta:=\frac{\ln\nu}{\ln(1-\epsilon)}\ \ge0\ \ \text{(the \emph{norm} exponent)} .$$
Then $N=\log_{1/(1-\epsilon)}(n/n_0)$ steps give $A_N=(n/n_0)^{\beta}$, and:

> **Theorem R3 (robust calibration; Proved).** Such a mechanism proves
> $$\chi_\delta(\psi_n)\ \ge\ c\cdot\min\Big(n^{\alpha},\ (\delta_0/\delta)^{\alpha/\beta}\Big),$$
> equivalently: the full bound $\chi_\delta(\psi_n)=\Omega(n^\alpha)$ holds **exactly in the window**
> $$\delta\ \le\ \delta_0\,n^{-\beta},$$
> and at any larger $\delta$ the induction must be stopped after
> $N^\ast=\ln(\delta_0/\delta)/\ln(1/\nu)$ steps, yielding only $(1-\eta)^{-N^\ast}$.
> *Proof.* Iterate Theorem R2 while $\delta A_N<\delta_0$, where $\delta_0$ is any constant with
> $\chi_{\delta_0}(\psi_{n_0})\ge1$. $\square$

> **Corollary R3.1 (Proved).** A **constant**-$\delta$ conclusion $\chi_\delta(\psi_n)=\Omega(n^\alpha)$
> requires $\beta=0$, i.e. $\nu=1-o(1/\log n)$ (equivalently $\nu^{N}=\Omega(1)$ over the
> $N=\Theta(\log n)$ steps of a constant-$\epsilon$ mechanism, or over the $N=\Theta(n)$ steps of an
> $O(1)$-qubit one — the telescoped product is the same).

**This is the coordinator's guessed shape, made exact, and the guess was right in form.** But the
next theorem says $\beta=0$ is unattainable.

### 10.3 $\nu=1$ is vacuous

> **Theorem R4 (Proved).** Let $\Pi=U(\bra\lambda_S\otimes I)V$ be as in Lemma 8 (so
> $\lVert\Pi\rVert_{\mathrm{op}}=1$; by Lemma 8 this is every stabilizer-code projection, contraction,
> restriction and Clifford, and every composition of them). Then
> $$\nu(\Pi,\psi)^2=\bra\lambda\rho_S\ket\lambda,\qquad
> \rho_S=\mathrm{tr}_{S^c}\big(V\hat\psi\hat\psi^\dagger V^\dagger\big),$$
> so $\nu=1$ iff $\rho_S=\ket\lambda\bra\lambda$, i.e. iff $V\psi=\ket\lambda_S\otimes\phi$. In that
> case $\Pi\psi=U\phi$ and $\chi(\psi)=\chi(\phi)=\chi(\Pi\psi)$, so by Theorem 1
> $\mathrm{loss}(\Pi)=0$: **$\nu=1\Rightarrow\eta=0$.**
> *Proof.* $\lVert(\bra\lambda_S\otimes I)V\hat\psi\rVert^2=\bra\lambda\rho_S\ket\lambda$ by
> definition of the partial trace; $\bra\lambda\rho_S\ket\lambda=1$ with $\mathrm{tr}\rho_S=1$,
> $\rho_S\ge0$ forces $\rho_S=\ket\lambda\bra\lambda$, hence purity across $S$, hence the product
> form. $\square$

> **Corollary R4.1 (Proved).** Every mechanism with $\eta>0$ has $\nu<1$ and $\beta>0$: **no
> Efficiency-Principle mechanism gives a lower bound at constant $\delta$ that grows with $n$.** The
> honest output of the whole class is always a *shrinking-$\delta$* statement.

### 10.4 How big is $\beta$? Restrictions are good, Pauli codes are catastrophic

> **Theorem R5 (Proved).** Let $\psi_n=D^n_k$, $k$ fixed, $t=\epsilon n$.
> **(i) Contractions.** For $\Pi=\bra\lambda_S\otimes I$ with $\lvert S\rvert=t$ and no Clifford,
> $\rho_S$ is diagonal with $\rho_S(u,u)=\binom{n-t}{k-\lvert u\rvert}/\binom nk$, so
> $$\nu^2\ \le\ \lambda_{\max}(\rho_S)=\binom{n-t}k\Big/\binom nk=(1-\epsilon)^k(1+o(1)),$$
> with **equality for $\lambda=\ket{0^t}$, i.e. for the restriction to $\{x_S=0\}$**. Hence
> $\beta\ge k/2$, with $\beta=k/2$ attained by restrictions.
> **(ii)** *[The first-pass clause (ii) was false; see the ERRATUM. Replaced by Theorem R5′.]*
> **(iii) $\ket+$-contractions (the merging mechanism of §3).** $\lambda=\ket{+^t}$ gives
> $\Pi D^n_k=2^{-t/2}\sum_j\binom t{k-j}D^{n-t}_j$, hence
> $\nu^2=2^{-t}\sum_j\binom t{k-j}^2\binom{n-t}j/\binom nk$, dominated by $j=0$:
> $\nu^2=2^{-\epsilon n}\epsilon^{2k}n^k/k!\,(1+o(1))$ — exponentially small, $\beta=\Theta(n)$.
> (This clause is independent of the erratum: it is a direct computation of $\lVert\Pi\psi\rVert$,
> not a Pauli-expectation argument.)

**The replacement for the false clause (ii).** Write $L_Z=\{(0,b)\}$ for the $Z$-type Lagrangian, so
that $M\le L_Z$ is exactly the case "$\Pi^M_\varepsilon$ is a restriction to an affine subspace".
For a normalised state $\hat\psi$ put $\widehat{\psi}(q)=\langle\hat\psi,W_q\hat\psi\rangle$.

> **Theorem R5′ (Proved; replaces R5(ii)).** Let $\psi=D^n_k$ with $k$ fixed and $n$ large, and let
> $\Pi^M_\varepsilon$ be any stabilizer-code projection with $M$ isotropic, $\dim M=t$, and
> $d_Z:=\dim(M\cap L_Z)$, $s:=t-d_Z$. Then
> $$\nu^2\ =\ 2^{-t}\!\!\sum_{q\in M}\varepsilon(q)\widehat\psi(q)\ \le\ 2^{\,d_Z-t}\ +\ \frac{c_k}{n},
> \qquad c_k:=n\max_{1\le m\le k}\binom{2m}{m}\binom{n-2m}{k-m}\Big/\binom nk\ \xrightarrow[n\to\infty]{}2k .$$
> *Proof.* $\Pi^M_\varepsilon=2^{-t}\sum_{q\in M}\varepsilon(q)W_q$, so
> $\nu^2=\langle\hat\psi,\Pi\hat\psi\rangle=2^{-t}\sum_{q\in M}\varepsilon(q)\widehat\psi(q)$ and
> $\nu^2\le2^{-t}\sum_{q\in M}\lvert\widehat\psi(q)\rvert$. Split $M=(M\cap L_Z)\sqcup(M\setminus L_Z)$.
> For $q\in L_Z$ use the trivial $\lvert\widehat\psi(q)\rvert\le1$, giving $2^{d_Z}$.
> For $q=(a,b)$ with $a\ne0$,
> $$\lvert\widehat\psi(q)\rvert=\binom nk^{-1}\Big\lvert\!\!\sum_{y\in S_k\cap(S_k+a)}\!\!(-1)^{b\cdot y}\Big\rvert
> \ \le\ \frac{\lvert S_k\cap(S_k+a)\rvert}{\binom nk}
> =\frac{\binom{\lvert a\rvert}{\lvert a\rvert/2}\binom{n-\lvert a\rvert}{k-\lvert a\rvert/2}}{\binom nk}\le\frac{c_k}{n},$$
> because $\lvert y+a\rvert=\lvert y\rvert$ forces $\lvert y\wedge a\rvert=\lvert a\rvert/2$ (so
> $\lvert a\rvert=2m$ is even and $m\le k$), and for fixed $k,m$ the ratio is
> $\binom{2m}m\frac{k!}{(k-m)!}n^{-m}(1+o(1))$, maximised at $m=1$ with value $2k/n$. There are at
> most $2^t$ such $q$, contributing $\le c_k/n$ after the $2^{-t}$. $\square$

> **Corollary R5′.1 (the structure theorem; Proved).** For $D^n_k$, $k$ fixed:
> * if $s=t-d_Z\ge\log_2n$ then $\nu^2\le(c_k+1)/n$, so
>   $\beta=\dfrac{\ln(1/\nu)}{\ln(1/(1-\epsilon))}\ \ge\ \dfrac{\ln n-O(1)}{2\ln(1/(1-\epsilon))}=\Theta(\log n)$,
>   and the total error amplification is $(n/n_0)^{\Theta(\log n)}=n^{\Theta(\log n)}$: **quasi-polynomial,
>   and Corollary R6.1 ($\beta=O(1)$) fails.**
> * conversely $\beta=O(1)$ forces $\nu=\Omega(1)$, hence $2^{d_Z-t}=\Omega(1)$, hence $s=O(1)$:
>   **up to $O(1)$ generators $M\le L_Z$, i.e. $\Pi$ is (a Clifford image of) a restriction to an
>   affine subspace.**
> * $M\le L_Z$ with the $0$ sign pattern is exactly the restriction of R5(i), with
>   $\nu^2=\binom{n-t}k/\binom nk=(1-\epsilon)^k$ and $\beta=k/2$ — consistent with, and the extreme
>   case of, R5′.
>
> This is a *stronger* statement than the false R5(ii) claimed to be: it does not merely say that
> most mechanisms are robustly worthless, it says which ones are not, and they are exactly the
> restrictions.

*Numerical check* (`scripts/r19_robust.py`, log `attacks/round7/logs/r19_robust.log`): for
$D^n_3$ at $n=400$ and every $t\le n/2$, $\beta_{\mathrm{restriction}}=1.505$ — **flat in $t$ and
equal to $k/2=1.5$** — while $\beta_{\ket+}$ runs from $92$ to $96$, i.e. $\Theta(n)$. Same picture
at $k=1,2$ ($\beta_{\mathrm{restr}}=k/2$ to three digits). *(The third column of the first-pass run,
labelled `nu_pauli`, was plotting the false bound $2^{(1-t)/2}$ and has been removed; Theorem R5′
replaces it with a proof.)*

> **Correction to the coordinator's note (Refuted).** "Merging loses no norm, so $\nu=1$" conflates
> two things. $\nu$ is a property of $(\Pi,\psi)$ alone; it does not care whether the terms are
> killed or merged. The map that *produces* the merges of §3, the marginalisation $\pi_S$, is very
> far from isometric on $D^n_k$ (Theorem R5(iii)): $\beta=\Theta(n)$. **But the conclusion survives
> in a better form:** on the one-point decomposition the restriction $\bra{0^t}_S$ *kills* exactly
> the same terms that $\pi_S$ merges — $\eta=1-(1-\epsilon)^k$ in both cases — while having the
> optimal $\beta=k/2$. So for robustness one should use restrictions and read §3's table as a
> statement about restrictions; merging is needed only against decompositions whose terms have full
> support, where restrictions kill nothing.

### 10.5 What this means for R21's transfer principle: constant $\delta$ is **not** needed

The coordinator asks for constant $\delta'$ in $\chi_{\delta'}(D^n_k)=\Omega(n^k)$. By
Corollary R4.1 that is unattainable. **It is also unnecessary**, because R21's Corollary E.1 has
$\tau_\epsilon(D^n_k)=O(kn\log(kn/\epsilon))$ — only *logarithmic* in $1/\epsilon$.

> **Theorem R6 (the correct requirement; Proved, modulo R21 Thm E).** Suppose a mechanism with
> constant $\epsilon$, $\eta$ and $\nu=\Omega(1)$ (so $\alpha,\beta=O(1)$) proves
> $\chi_\delta(D^n_k)=\Omega(n^k)$ in its window $\delta\le\delta_0n^{-\beta}$. Take
> $\epsilon_{\mathrm{synth}}=\delta=\tfrac12\delta_0n^{-\beta}$ in R21's Theorem E. Then
> $m=\tau_{\epsilon_{\mathrm{synth}}}(D^n_k)=O\!\big(kn(\log kn+\beta\log n)\big)=\tilde O(\beta kn)$
> and
> $$\chi_{\delta}\big(\ket T^{\otimes m}\big)\ \ge\ \chi_{2\delta}(D^n_k)=\Omega(n^k)
> =\tilde\Omega\big((m/\beta k)^k\big).$$
> Since $\chi\ge\chi_\delta$, this yields $\chi(\ket T^{\otimes m})=\tilde\Omega(m^k)$ for the
> **exact** rank. With $k=3$, $\beta=3/2$: $\chi(\ket T^{\otimes m})=\tilde\Omega(m^3)$, beating the
> record $\Omega(m^2/\log^2m)$.

> **Corollary R6.1 (the instruction for R15/R18/R21; Proved).** The criterion a robust mechanism
> must satisfy is **not** $\nu=1$ but
> $$\nu=\Omega(1)\ \text{at constant }\epsilon\qquad\Longleftrightarrow\qquad
> \text{total norm loss polynomial in }n\ (\beta=O(1)).$$
> By Theorem R5 this **selects restrictions to affine subspaces** ($\beta=k/2$) and **excludes**
> Pauli-code projections onto $\Theta(n)$-dimensional isotropic $M$ and $\ket+$-type contractions
> ($\beta=\Theta(n)$), which are exactly the mechanisms rounds 2 and 6 were built from. Concretely:
> *a super-linear mechanism for $D^n_3$ must be assembled out of restrictions and Cliffords only.*

> **Remark (sharpness of the window).** The bound $\chi_\delta=\Omega(\min(n^\alpha,\delta^{-\alpha/\beta}))$
> has $\alpha/\beta=2$ for every calibrated mechanism on $D^n_k$ ($\alpha=k$, $\beta=k/2$),
> independently of $k$: at constant $\delta$ the method returns $\Omega(\delta^{-2})$, a constant.
> The number $\alpha/\beta=2$ is exactly $\log\chi/\log\lVert\psi\rVert$ for the conjectured truth
> $\chi(D^n_k)=\Theta(n^k)$, $\lVert D^n_k\rVert=\Theta(n^{k/2})$ — so **$\beta$ is not a defect of
> the mechanism but the norm exponent of the target**, and no choice of mechanism can improve it.

> **Open Lemma L19.3.** Is there a lower-bound scheme *not* of multiplicative-induction shape whose
> error does not amplify at all — e.g. a single-step argument ($N=O(1)$) with $\eta=1-o(1)$? By
> Theorem R3 that is the only way to a constant-$\delta$ bound, and by R2's Corollary 2 an
> $\eta=\Omega(1)$ mechanism at $O(1)$ cost forces exponential rank. The two constraints meet at
> $\epsilon=\Theta(1)$, $\eta=1-\Theta(1)$, $N=O(1)$ — i.e. a *one-shot* argument proving
> $\chi_\delta(\psi_n)\ge C\chi_\delta(\psi_{n/2})$ with an absolute constant $C>2$. Nothing in this
> route excludes it.

### 10.6 $D^n_3$

Everything above is stated for general $k$; $D^n_3$ is now the priority target and the numbers are:
$\alpha=3$ (attainable only by a mechanism with $\eta=1-(1-\epsilon)^3$), $\beta=3/2$ (restrictions),
window $\delta\le\delta_0n^{-3/2}$, synthesis cost $m=\tilde O(n)$, payoff
$\chi(\ket T^{\otimes m})=\tilde\Omega(m^3)$. The barrier side of this route applies unchanged:
Lemma 9 with $w=2$ (a spread pairing of the weight-3 shell has capture degree $6$ for restrictions,
since a term dies only when **both** of its points are hit) gives $\eta=O(\epsilon^6)$ against
spread pairings, so §7's obstruction is *worse* at $k=3$, not better. **The robust theory and the
barrier theory therefore point in opposite directions and it is the barrier, not robustness, that is
the binding constraint on $D^n_3$.**

## 11. Verdict

1. **Theorem 1 is the correct Efficiency Principle** and should replace R2's in the paper: kills are
   only half of what a projection buys. The correction is free and it raises the exponent the
   natural mechanisms return from $0.176$ to the conjectured truth on every target of the round.
2. **Sub-target 1 is answered completely.** $\eta^\ast(\epsilon,r,n)=\Theta(\epsilon n/r)$
   (Theorem 4): adaptivity beats round 6's obliviousness barrier by $2^{(1-\epsilon)n}$ but is worth
   exactly a factor $n/r$. The threshold is $r=\Theta(n)$; with the bootstrap (Theorem 2) this means
   the whole class proves $\Theta(n)$ and nothing more. That is why every elementary bound in the
   literature is $\approx n/2$.
3. **Sub-target 5 is answered**, by two statements rather than four: Corollary 5.3 (description
   length) in the generic regime and Lemma 9 (capture degree) in the structured regime. Every
   barrier of rounds 1--6 is a corollary of one of them.
4. **Sub-target 2 is answered positively but not decisively**: merging is real, new, and
   asymptotically calibrated to the truth, but it is configuration-universal and therefore capped by
   the same two lemmas; §8/§9 exhibit the adversaries explicitly.
5. **Sub-target 4 is answered negatively, sharply.** Proposition 7 gives an explicit *family of
   subspaces* on which the rank is known to be $\Theta(n^2)$ and every optimal term has support
   $\le4$; Proposition 8 shows the mechanism still fails there. Designing a target so that
   $\eta>\epsilon$ is *possible* is easy; making it *forced* requires beating capture degree, which
   no support-supported target can do.
6. **The approximate category is now written down (§10).** Two exponents, $\alpha$ (rank) and
   $\beta$ (norm); the $\delta$-window is $\delta\le\delta_0n^{-\beta}$ and it cannot be widened to
   constant $\delta$ by any mechanism with $\eta>0$ (Thm R4). It does not need to be: R21's
   synthesis cost is logarithmic in $1/\epsilon$, so a shrinking-$\delta$ Dicke bound still gives
   $\chi(\ket T^{\otimes m})=\tilde\Omega(m^k)$ for the exact rank (Thm R6). **Operational rule for
   the other routes: use restrictions to affine subspaces and Cliffords only; any mechanism whose
   step is a Pauli projection onto a $\Theta(n)$-dimensional code, or a $\ket+$-contraction, has
   $\beta=\Theta(n)$ and is robustly worthless.**
7. **The R19$\times$R23 alternation does not close (§12, Thm 12.3, Proved).** The path basis of the
   radius-2 ball is an *optimal* decomposition of a target whose rank is known to be $\Theta(n^2)$,
   with $\lambda_{\min}(G)=\Theta(d^{-2})$ (so R23's Theorem 1 returns $o(1)$) **and** capture
   degree $4$ (so the merge mechanism returns $\eta=O(\epsilon^4)$). Both halves of the dichotomy
   fail on one and the same decomposition; the joint output is $O(n)$. The dichotomy converts
   "ill conditioned" into *one* cheap merge, where closing it needs a *fraction* — which is exactly
   the $\eta>\epsilon$ statement §5 and §7 forbid. R23's Theorem 1 used **non-inductively**, on a
   target-specific conditioning bound (R23's Problem R23.1), is untouched and remains the best route.
8. **What to do next (L19.1).** The remaining escape is an accounting that uses the amplitudes: a
   fractional or weighted Efficiency Principle in which surviving terms are charged by how much of
   $\psi$'s mass they carry. Both known obstructions (Cor. 5.3, and R7's refutation of support-only
   rigidity) point at that same gap.

---

## 12. The R19 $\times$ R23 alternation: does the dichotomy close? **No (Proved).**

*Added on the coordinator's request, after reading `attacks/round7/23-amplitude-accounting.md`. I
have not written to that file.*

### 12.1 The proposal

R23's Theorem 1: for a linearly independent decomposition into **unit** stabilizer states with Gram
$G$, $r\ge\lambda_{\min}(G)\,\xi(\psi)$ — one-shot, hence robust at constant $\delta$ (R23 Thm 2),
which by my Corollary R4.1 is unattainable for any Efficiency-Principle mechanism. R23's Lemma 8:
two unit stabilizer states with overlap $2^{-j/2}$ are merged onto one ray by an explicit cost-$j$
contraction; and $\lambda_{\min}(G)<\lambda$ forces a pair with
$\lvert G_{ll'}\rvert\ge(1-\lambda)/(r-1)$, mergeable at cost $j\le2\log_2\frac r{1-\lambda}$. Hence
the **dichotomy**: well conditioned $\Rightarrow$ R23 applies; ill conditioned $\Rightarrow$ my
merge mechanism (Theorem 1) applies at logarithmic cost. The proposal is to alternate: merge until
well conditioned, then finish with R23's Theorem 1. Its output, honestly stated, is
$$\chi(\psi_n)\ \ge\ K\ +\ \lambda_{\min}\big(G^{(K)}\big)\cdot\xi\big(\psi_{n-J}\big),
\tag{$\ast$}$$
after $K$ merges of total qubit cost $J$.

The coordinator is right that my §5 and §7 barriers do not apply as they stand: §5's adversary is a
*random* configuration, which is almost orthonormal (R23 Thm 4), and §7's Proposition 8 adversary is
*orthonormal*, so R23's half of the dichotomy is at full strength on both. The alternation must
therefore be tested against a **new** adversary that is simultaneously ill conditioned *and* spread.
It exists.

### 12.2 The ledger for the merge-when-ill-conditioned step

> **Proposition 12.1 (the single step in the $\eta$-vs-$\epsilon$ ledger; Proved).** One merge from
> R23's Lemma 8 has loss $\ge1$ at cost $j\le2\log_2\frac r{1-\lambda}$ qubits, i.e.
> $$\eta=\frac1r,\qquad \epsilon=\frac jn,\qquad
> \frac\eta\epsilon=\frac n{jr}.$$
> So $\eta>\epsilon\iff r\,j<n$, i.e. (with $j\approx2\log_2r$) **iff $r=O(n/\log n)$.** Iterating
> the merge alone gives $R(n)\ge R(n-j)+1$ with $j=2\log_2R$, whence $R\log_2R=\Theta(n)$ and
> $$\chi(\psi_n)=\Theta\!\Big(\frac n{\log n}\Big)$$
> — **sub-linear, worse than the existing $\lceil n/2\rceil$.** The dichotomy therefore cannot be
> run on the merge side alone; everything depends on whether $K$ merges buy well-conditioning
> *before* the qubit budget $J\le n$ is exhausted, i.e. on whether
> $$K\ \le\ \frac{n}{2\log_2 r}$$
> merges suffice. For $r=\Theta(n^k)$ that is $K\le n/(2k\log_2n)$.

> **Proposition 12.2 (the norm exponent of the merge step; Proved).** Lemma 8's map is
> $\Pi=(I\otimes\bra\tau)U$ with $U$ a Clifford chosen to carry $s_l$ to $\delta_{0^n}$ — chosen from
> the *terms*, with no reference to the target. By Theorem R5′ and Corollary R5′.1, $\beta=O(1)$
> requires the induced isotropic $M=U^{-1}\langle\text{stab}(\tau)\rangle$ to lie in $L_Z$ up to
> $O(1)$ generators; a Clifford adapted to a term will not do that except by accident, and for a
> generic step $\nu^2=O(1/n)$, giving amplification $\Omega(n^{1/2})$ **per merge** and
> $n^{\Omega(K)}$ over $K$ merges. So the alternation, even where it works, is robust only if every
> merge happens to be realisable by an affine restriction. **The one-shot robustness of R23's
> Theorem 1 is not inherited by the alternation**: the moment a merge is used, the error amplifies
> exactly as in §10.

### 12.3 The adversary: the path basis of the radius-2 ball

Take the target of §7: $\mathcal V_n=\mathrm{span}\{\delta_x:x\in B\}$, $B=\{|x|\le2\}$,
$d=\binom n2+n+1$, and $\psi$ generic in $\mathcal V_n$, so $\chi(\psi)=d=\Theta(n^2)$ **exactly**
(Prop. 7) and every optimal decomposition is a basis of $\mathcal V_n$ by stabilizer states
supported in $B$. Order $B=\{x_1,\dots,x_d\}$ and take
$$v_i=\tfrac1{\sqrt2}\big(\delta_{x_i}+\delta_{x_{i+1}}\big)\ (i<d),\qquad v_d=\delta_{x_d}.$$
Each $v_i$ is a **unit** stabilizer state (indicator of a $2$-point affine subspace), the $v_i$ are a
basis of $\mathcal V_n$ (triangular in the ordering), so this is an **optimal decomposition of
$\psi$**, of length exactly $\chi(\psi)$.

> **Theorem 12.3 (the alternation does not close; Proved).** For the path basis:
> 1. **It defeats R23's Theorem 1.** $G$ is the tridiagonal matrix with $1$ on the diagonal and
>    $\langle v_i,v_{i+1}\rangle=\tfrac12$ off it (plus $\langle v_{d-1},v_d\rangle=2^{-1/2}$ at the
>    end), so $\lambda_{\min}(G)=1-\cos\frac{\pi}{d+1}+O(d^{-3})=\Theta(d^{-2})$. Since
>    $\xi(\psi)\le\chi(\psi)=d$,
>    $$\lambda_{\min}(G)\,\xi(\psi)\ \le\ \Theta(1/d)\ =\ o(1):$$
>    R23's bound is **vacuous**, on the one target of the programme whose rank is known.
>    (R23's Theorem 6 does not apply either: $\theta=\max_l\sum_{l'\ne l}|G_{ll'}|=1$ exactly, sitting
>    on the boundary of its hypothesis; R23's Theorem 7 does not apply: the overlap graph is a single
>    component of size $d$.)
> 2. **It defeats the merge mechanism.** $v_i$ and $v_{i+1}$ are merged by a coordinate deletion
>    $\pi_S$ iff $\pi_Sx_i=\pi_Sx_{i+2}$, i.e. iff $\mathrm{supp}(x_i+x_{i+2})\subseteq S$. Choosing
>    the ordering so that the $d-2$ difference vectors $x_i+x_{i+2}$ are distinct and of weight $4$
>    (a random ordering does this for all but $O(1)$ of them), the system is $O(1)$-spread of capture
>    degree $w=4$, so Lemma 9 gives
>    $$\eta\ \le\ O(\epsilon^4)\ <\ \epsilon .$$
> 3. **Hence ($\ast$) is $O(n)$.** Within the budget $J\le n$ one can perform at most $K\le n/2$
>    merges (each costs $j\ge2$, since every nonzero overlap here is $\tfrac12=2^{-2/2}$), and after
>    them the path still has $d-K=\Theta(n^2)$ vertices, so
>    $\lambda_{\min}(G^{(K)})=\Theta((d-K)^{-2})=\Theta(n^{-4})$ and
>    $\xi(\psi_{n-J})\le\dim\mathcal V_{n-J}=O(n^2)$. Therefore
>    $$\chi(\psi_n)\ \ge\ K+\lambda_{\min}(G^{(K)})\xi(\psi_{n-J})\ =\ O(n)+O(n^{-2})\ =\ O(n),$$
>    against the truth $\Theta(n^2)$. $\square$

**Machine verification** (`scripts/r19_join.py`, log `attacks/round7/logs/r19_join.log`; the Gram is
built and diagonalised exactly, the merge counts are maximised over **all** $\binom nt$ coordinate
sets):

| $n$ | $d=r$ | $\lambda_{\min}(G)$ | $\lambda_{\min}d^2$ | $\lambda_{\min}\cdot d$ (caps R23's output) | $\eta/\epsilon$ at $t=1,\dots,6$ |
|---|---|---|---|---|---|
| $6$ | $22$ | $2.548\cdot10^{-3}$ | $1.233$ | $0.0561$ | $0.27,0.41,0.64,0.82,0.87,0.91$ |
| $8$ | $37$ | $9.010\cdot10^{-4}$ | $1.233$ | $0.0333$ | $0.22,0.43,0.51,0.54,0.61,0.76$ |
| $10$ | $56$ | $3.934\cdot10^{-4}$ | $1.234$ | $0.0220$ | $0.36,0.27,0.30,0.36,0.39,0.48$ |
| $12$ | $79$ | $1.977\cdot10^{-4}$ | $1.234$ | $0.0156$ | $0.30,0.30,0.30,0.34,0.40,0.43$ |

$\lambda_{\min}d^2=1.234$ to four digits at every size, confirming $\lambda_{\min}=\Theta(d^{-2})$;
$\lambda_{\min}d\to0$, so R23's output is vacuous; and $\eta/\epsilon<1$ at **every** $t$ and every
$n$, decreasing with $n$, so the merge side fails too. The rank is nevertheless
$\chi=d$ exactly (Prop. 7).

### 12.4 Why the join fails, and what would fix it

The two methods are complementary in the way R23 says — *spreading* a decomposition makes it well
conditioned, and *clustering* it makes it mergeable — but the complementarity is not a **partition**:
a decomposition can be ill conditioned *globally* (a long weakly-coupled chain) while every
individual overlap is small and the mergeable pairs are spread across the qubits. The path basis is
exactly that: $\lambda_{\min}=\Theta(d^{-2})$ comes from a *collective* near-degeneracy of $d$ terms,
not from any one large overlap; the largest overlap is only $\tfrac12$, and R23's Lemma 8 correctly
returns a cost-$2$ merge — but there are $\Theta(d)$ such pairs to remove and only $n$ qubits.

> **The gap, precisely.** The dichotomy converts "$\lambda_{\min}$ small" into "**one** cheap merge".
> To close, it needs "$\lambda_{\min}$ small" $\Rightarrow$ "**$\Omega(r)$ simultaneous** merges at
> cost $O(\log n)$", i.e. a kill/merge *fraction*, not a single pair — and that is precisely the
> $\eta>\epsilon$ statement that §5 (description length) and §7 (capture degree) forbid for any
> configuration-universal family. The join therefore does not evade my barriers; it re-encounters
> them one level down.

> **Open Lemma L19.4 (what would actually fix it).** Is there a *quantitative* merge–overlap lemma
> of the form: if $\lambda_{\min}(G)\le\lambda$ then some single map of cost $O(\log(r/(1-\lambda)))$
> merges or kills $\ge\gamma(\lambda)\,r$ terms, with $\gamma(\lambda)>0$? Theorem 12.3 refutes this
> for $\gamma$ bounded below by an absolute constant at $\lambda=\Theta(d^{-2})$ — the path basis has
> $\lambda_{\min}\to0$ and $\eta=O(\epsilon^4)$ at every cost — so **any true version must depend on
> the target, not just on $G$.** That is the same conclusion as L19.1, reached from the conditioning
> side.

**Two remarks in R23's favour, which I want on the record.**
1. Theorem 12.3 refutes the *alternation as an inductive scheme*; it says nothing against R23's
   Theorem 1 used **non-inductively** on a target-specific conditioning theorem (R23's Problem
   R23.1). That remains the programme's best route, and it is the unique shape compatible with my
   §10 (one-shot, $N=O(1)$, hence no norm loss — L19.3).
2. The path basis is an adversary for the *generic ball state*, where no cancellation constraints
   bite. Whether $D^n_k$ admits an optimal decomposition with $\lambda_{\min}=\Theta(r^{-2})$ is a
   genuinely different question, and it is exactly R23's Problem R23.1. My contribution to it is
   negative and narrow: **no argument that uses only $G$ can settle it** (Theorem 12.3), so R23 is
   right to be looking for target-specific conditioning bounds.
