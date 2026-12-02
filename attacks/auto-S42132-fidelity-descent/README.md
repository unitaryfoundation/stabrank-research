# auto-S42132-fidelity-descent

## Card

[[S42132]] (Conjecture FLR: unit vectors of stabilizer rank at most $n^{2+\epsilon}$ on $n$ qubits have stabilizer fidelity at least $2^{-cn}$ with $c<\theta=\log_2(1/\cos^2\frac\pi8)$). Priority normal, live (in Weights), no attempts recorded. Agent D, run 18, 2026-12-02. Reserved ids: S43620-S43659 (first reserved S43500-S43539, which PR 114 held first).

## Why this card

FLR is necessary for the DD' route ([[S42205]] implies FLR by [[S42133]]) and is implied by EXT_gamma, FID_poly and SRE_gamma. Its own link to the goal [[S41800]] is open: the card's Description says a fidelity bound gives superquadratic approximate rank of $T^{\otimes n}$ only at exponentially small error. Hypothesis (exploratory link): carding that implication exactly, and attacking FLR with a descent that uses the qubit count, either moves FLR or shows which structure a proof needs.

## Method

1. Card the implication FLR $\Rightarrow$ superquadratic approximate rank of $T^{\otimes m}$ at error $2^{-cm/2}$, NORM-BASED.
2. Pauli descent with a fidelity dichotomy: in the code of a stabilizer group $A$, for a cluster of terms with a common stabilizer group $H$, either the code of $\langle A,H\rangle$ holds a fraction $2^{-\theta'h}$ of the vector (enter it, cheap per qubit) or one $g\in H$ kills the whole cluster at a factor about $2$. Find what the bound needs and where it stops.

## Log

- 2026-12-02 claim opened (PR 118).
- 2026-12-02 section 01: FLR gives superquadratic approximate rank of $T^{\otimes m}$ at error $2^{-cm/2-1}$ (ESR), and the goal gives ESR too; ESR is, up to a factor $\sqrt2$ in the radius, FLR restricted to a small ball around $T^{\otimes m}$.
- 2026-12-02 section 03: one fresh-context referee, S43621 and S43622 Correct; fixes to the ESR Description (TE does imply ESR; distillation needs $15^{\Theta(\sqrt m)}$ qubits; the $\sqrt2$ qualifier) and to section 02 applied.

# 01-flr-to-esr

## Notation

$\theta=\log_2\frac1F$ with $F=\cos^2\frac\pi8$, $v_m=|T\rangle^{\otimes m}$. $\chi_\delta$ and the stabilizer fidelity $F(\cdot)=\mathrm{cap}_1(\cdot)$ are as in [[S0040]]. $\chi_\delta(\psi)$ is non-increasing in $\delta$, since $\mathrm{cap}_M(\psi)\ge1-\delta^2$ gets easier as $\delta$ grows. By [[S4550]] (a stabilizer state is the code of a stabilizer group of rank $m$), $|\langle s,v_m\rangle|^2\le F^m=2^{-\theta m}$ for every stabilizer state $s$.

## Conjecture ESR($\epsilon,c$)

For all sufficiently large $m$, $\chi_{\delta_m}(v_m)>m^{2+\epsilon}$, where $\delta_m=2^{-cm/2-1}$. Conjecture ESR: ESR($\epsilon,c$) holds for some $\epsilon>0$ and some $0<c<\theta$.

## Lemma 1 (a near approximant has low fidelity)

Let $W$ be a subspace with $\|P_Wv_m\|^2\ge1-\delta^2$, $0\le\delta<1$, and $\phi=P_Wv_m/\|P_Wv_m\|$. Then $\phi\in W$ and
$$F(\phi)\le\frac{(2^{-\theta m/2}+\delta)^2}{1-\delta^2}.$$
*Proof.* For a stabilizer state $s$, $\langle s,P_Wv_m\rangle=\langle s,v_m\rangle-\langle s,P_{W^\perp}v_m\rangle$, and $\|P_{W^\perp}v_m\|^2=1-\|P_Wv_m\|^2\le\delta^2$. So $|\langle s,P_Wv_m\rangle|\le2^{-\theta m/2}+\delta$; divide by $\|P_Wv_m\|^2\ge1-\delta^2$. $\square$ (NORM-BASED)

## Theorem 2 (FLR implies ESR)

If [[S42132]] holds with constants $\epsilon>0$ and $c<\theta$ (and, without loss, $c>0$), then ESR($\epsilon,c$) holds.

*Proof.* Let $m$ be large and suppose $\chi_{\delta_m}(v_m)\le m^{2+\epsilon}$: a span $W$ of at most $m^{2+\epsilon}$ stabilizer states has $\|P_Wv_m\|^2\ge1-\delta_m^2$. The vector $\phi$ of Lemma 1 lies in $W$, so $\chi(\phi)\le m^{2+\epsilon}$ ([[S0001]]), and FLR gives $F(\phi)\ge2^{-cm}$. Lemma 1 with $\delta_m=\frac12 2^{-cm/2}$ gives $F(\phi)\le\frac{(2^{-\theta m/2}+\frac122^{-cm/2})^2}{1-\delta_m^2}$. Once $2^{-(\theta-c)m/2}\le\frac14$ and $\delta_m^2\le\frac1{10}$, the numerator is at most $(\frac34)^22^{-cm}=\frac9{16}2^{-cm}$ and the bound is at most $\frac{10}9\cdot\frac9{16}2^{-cm}=\frac58 2^{-cm}<2^{-cm}$, a contradiction. $\square$

If FLR holds with some $c\le0$, it holds with every $c\in(0,\theta)$ (a larger $c$ is a weaker claim), which is why $c>0$ costs nothing.

## Proposition 3 (the goal implies ESR)

If [[S41800]] holds with $\delta_0\in(0,1)$ and $\epsilon$, then ESR($\epsilon/2,c$) holds for every $0<c<\theta$.

*Proof.* For large $m$, $\delta_m<\delta_0$, so $\chi_{\delta_m}(v_m)\ge\chi_{\delta_0}(v_m)\ge m^{2+\epsilon}>m^{2+\epsilon/2}$. $\square$

## Remarks

- ESR is FLR near $T^{\otimes m}$: the vector $\phi$ in Theorem 2 satisfies $\|\phi-v_m\|^2=2-2\|P_Wv_m\|\le2\delta_m^2$, so the proof uses FLR only on vectors within $\sqrt2\,\delta_m$ of $v_m$, all of which have fidelity below $2^{-cm}$ for large $m$ by the triangle inequality, as in Lemma 1. Conversely, a unit vector of rank at most $M$ within $\delta_m$ of $v_m$ makes its terms capture at least $(1-\delta_m^2/2)^2\ge1-\delta_m^2$. So, up to a factor $\sqrt2$ in the radius, ESR says that no unit vector of rank at most $m^{2+\epsilon}$ lies within $\delta_m$ of $T^{\otimes m}$: FLR restricted to that ball.
- Known at this error: $\chi_\delta(v_m)=\Omega(m^2/\log m)$ for every $\delta<1$ (Sinha–Lovitz; [[S2305]]), hence also at $\delta_m$. Exactness ([[S41579]]) helps only for $\delta<2^{-m(r+1)}$, far below $\delta_m$. Error reduction by distillation ([[S41581]]) moves error $2^{-cm/2}$ to constant error only at $N=15^{\Theta(\sqrt m)}$ qubits (depth $\ell\approx\sqrt{cm/\log_215}$, from the referee), so ESR gives only rank polylogarithmic in $N$ there and does not give [[S41800]] that way. TE [[S41583]] implies ESR for every $B$, through [[S41584]] and Proposition 3.

# 02-descent

Attack on FLR itself. Not carded; recorded as attempts.

**Dichotomy step (proved here, NORM-BASED).** Let $A$ be a stabilizer group, $\mathcal L$ a list of stabilizer states in the code of $A$, $\phi\in\mathrm{span}\,\mathcal L$, $w=\Pi_A\phi\ne0$, and $H$ a group of signed Paulis contained in the stabilizer group of every state of a sub-list $K$, with $H\not\subseteq A$. Since $H$ and $A$ lie in the stabilizer group of a state of $K$, $A'=\langle A,H\rangle$ is a stabilizer group of rank $r+h'$ with $h'\ge1$. Averaging $\|Q_gw\|^2=\frac12(\|w\|^2-\langle w,gw\rangle)$ over $g\in A'$ gives $\frac12(\|w\|^2-\|\Pi_{A'}w\|^2)$. So for any $\alpha\in(0,1)$, either (b) $\|\Pi_{A'}w\|^2\ge\alpha\|w\|^2$, or (a) some $g\in A'$ has $\|Q_gw\|^2\ge\frac{1-\alpha}2\|w\|^2$ with $Q_g=\frac{I-g}2$. Such $g$ is not in $A$ (there $Q_gw=0$); it lies in $A'$, which is contained in the stabilizer group of every state of $K$, so it fixes all of $K$ and $Q_g$ kills those states. Every state of the list stays a multiple of a stabilizer state in the new code, and $\langle s,\phi\rangle=\langle s,\Pi\phi\rangle$ for $s$ in the code, so at the end (one term left, or a one-dimensional code) $F(\phi)$ is at least the retained mass.

**Accounting.** With $\alpha=2^{-\theta'h'}$, a (b) step costs $\theta'$ bits per qubit and an (a) step at most $\kappa=\log_2\frac2{1-2^{-\theta'}}$ bits (about $3.8$ or more, since $\theta'<\theta$; from the referee); each step raises the rank of $A$, so there are at most $n$ steps. FLR at rank $t=n^{2+\epsilon}$ would follow if the (a) steps were at most $(\theta-\theta')n/\kappa$, that is if each removed order $t/n=n^{1+\epsilon}$ terms.

**Where it stops.** The list of [[S40641]] has $n^{2+\epsilon}$ terms with every Pauli $g\ne I$ fixing at most $4n+1$ of them, so the first kill steps remove $O(n)$ terms each and the descent's guarantee is no better than the trivial $2^{-n}$, although for the choice of forms in [[S42820]] its span has extent $O(t)$ and so fidelity at least $\Omega(1/t)$. A proof of FLR must therefore use the vector, not only the cluster structure of the list: this is the same wall as the stalled attempts on [[S42216]] and [[S39565]].
