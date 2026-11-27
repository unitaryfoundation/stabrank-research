# Can the Liu–Zhou bound be made robust? Approximate stabilizer rank

2026-11-26. Continues `01-liu-zhou-analysis.md`. Cards S41575–S41579. Pure reasoning, nothing refereed.

## 0. Result

No proof. The exponential bound for $\chi_\delta(T^{\otimes n})$ at constant $\delta$ does not follow from the strict-gap point [[S41565]] by any argument I could find, and Sections 3 and 4 say why. What is proved:

- **Transfer is not the obstacle.** For every unit $\psi$: $\chi_{\delta_1}(T^{\otimes m})\ge\chi_{\delta_1+\epsilon}(\psi)$ once $m\ge\tau_\epsilon(\psi)$, with no loss in $\delta$ (Section 1, [[S41577]]).
- **A conditional theorem.** If the spectral point stays above $(2^j\rho)^N$ on a $\delta$-ball around $\Psi^{\otimes N}$ (robust gap, [[S41575]]), then $\chi_{\delta/2}(T^{\otimes m})\ge2^{\Omega(m/\log m)}$, and $\ge\rho^{\lfloor m/t\rfloor}$ if $\Psi$ is an exact Clifford+$T$ state (Section 2, [[S41576]]).
- **A barrier.** The standard way to make a spectral bound robust (marginal entropies and Fannes, as for the quantum functionals) cannot see the gap: every such minorant is at most $n/3$, the stabilizer cap (Section 4, [[S41578]]).
- **A weak unconditional transfer.** $\chi(T^{\otimes n})>r$ implies $\chi_\delta(T^{\otimes n})>r$ for $\delta<2^{-n(r+1)}$ (Section 5, [[S41579]]). With $c_T>0$ this gives $\chi_\delta(T^{\otimes n})\ge\log_2(1/\delta)/n-1$ up to the exponential range, which is far from constant $\delta$.

Conventions: $\chi_\delta$ as in [[S0040]]. For a unit vector $\psi$, $\chi_\delta(\psi)\le r$ if and only if some span of $r$ stabilizer states is at distance at most $\delta$ from $\psi$.

## 1. Transfer at constant $\delta$ (card [[S41577]])

$\tau_\epsilon(\psi)$ is the least number of $T$ gates in a Clifford+$T$ circuit $C$ on $n+\lambda$ qubits with $\|C|0^{n+\lambda}\rangle-\psi\otimes|0^\lambda\rangle\|\le\epsilon$ (as in [[S4233]]).

**Lemma 1.1.** Let $\psi$ be a unit vector, $\delta_1,\epsilon\ge0$, $\delta_1+\epsilon\le1$. For every $m\ge\tau_\epsilon(\psi)$: $\chi_{\delta_1}(T^{\otimes m})\ge\chi_{\delta_1+\epsilon}(\psi)$.

*Proof.* Let $t=\tau_\epsilon(\psi)$ and $C$ the circuit. Gate teleportation writes the action of $C$ on $|0\rangle$ as an instrument on the magic register: stabilizer maps $K_b$, $b\in\{0,1\}^t$ (stabilizer ancillas, Cliffords, the projections $\langle b_i|$, the Clifford corrections), with $\sum_bK_b^\dagger K_b=\mathbb 1$ and $K_bT^{\otimes t}=2^{-t/2}e^{i\theta_b}C|0\rangle$. Let $v$ lie in a span of $r=\chi_{\delta_1}(T^{\otimes t})$ stabilizer states with $\|v-T^{\otimes t}\|\le\delta_1$. Then $\sum_b\|K_b(v-T^{\otimes t})\|^2\le\delta_1^2$, so some $b$ has $\|K_bv-K_bT^{\otimes t}\|\le\delta_12^{-t/2}$. The vector $w=2^{t/2}e^{-i\theta_b}K_bv$ lies in a span of $r$ stabilizer states and $\|w-C|0\rangle\|\le\delta_1$, hence $\|w-\psi\otimes0^\lambda\|\le\delta_1+\epsilon$. The contraction $\mathbb 1\otimes\langle0^\lambda|$ is a stabilizer map, so $\psi$ is within $\delta_1+\epsilon$ of a span of $r$ stabilizer states. For $m>t$, measure the extra $m-t$ magic qubits in the $Z$ basis: the same averaging gives $\chi_{\delta_1}(T^{\otimes t})\le\chi_{\delta_1}(T^{\otimes m})$. $\square$

This is the transfer principle behind [[S4233]] (whose sealed statement is for Dicke states only). For an exact Clifford+$T$ state $\epsilon=0$ and nothing is lost. For a general state on $3j$ qubits, $\tau_\epsilon(\Psi^{\otimes N})\le N\tau_{\epsilon/N}(\Psi)$, and $\tau_\epsilon(\Psi)=O_j(\log(1/\epsilon))$ by Ross–Selinger synthesis (literature), so $m=O(N\log N)$.

Compare the exact case: there the transfer of `01`, Section 3 used [[S0307]], a postselected counting circuit with polynomially small success amplitude. That route would cost a factor $\mathrm{poly}(N)$ in $\delta$. Lemma 1.1 avoids it.

## 2. The conditional theorem (cards [[S41575]], [[S41576]])

**Robust gap (RG).** A spectral point $\phi$ on $S\supseteq\{A,B,C\}$ with EPR values at most $2^{2/3}$, an integer $j$, a unit vector $\Psi\in V_j$, $\rho>1$ and $0<\delta<1$ such that $\phi(U)\ge(2^j\rho)^N$ for all $N\ge1$ and all $U\in V_{jN}$ with $\|U-\Psi^{\otimes N}\|\le\delta$.

**Theorem 2.1.** RG implies $\chi_\delta(\Psi^{\otimes N})\ge\rho^N$ and $\chi_{\delta/2}(T^{\otimes m})\ge\rho^N$ for $m\ge\tau_{\delta/2}(\Psi^{\otimes N})$.

*Proof.* If $U$ is within $\delta$ of $\Psi^{\otimes N}$ and in a span of $r$ stabilizer states, then $r\ge\chi(U)\ge2^{-jN}\phi(U)\ge\rho^N$ by [[S41568]]. Then Lemma 1.1 with $\delta_1=\epsilon=\delta/2$. $\square$

RG with $N=1$, $U=\Psi$ is [[S41565]]. The difference is the ball, and its radius must not shrink with $N$.

## 3. Why the gap does not give the robust gap

Everything known about $\phi$ is: the axioms, the three EPR values, and one inequality $\phi(\Psi)>2^j$ at an unknown $\Psi$. Robustness needs a lower bound on $\phi$ at every point of a ball. I tried the following.

**3.1 Making the approximant exact.** A stabilizer map $L$ with $L(T^{\otimes n}+e)\propto$ an exact target for every small $e$ must have range inside the line of the target, so it is $|{\rm target}\rangle\langle\beta|$ and costs the rank of the target. A sum of $R$ stabilizer maps with this property needs $R\ge\chi({\rm target})$: circular. Twirling over the Clifford symmetries $C_i=(X_i+Y_i)/\sqrt2$ of $T^{\otimes n}$ gives exactly $T^{\otimes n}$ but costs $2^n$.

**3.2 Scale and orbit invariance.** $\phi$ is invariant under scalars and under local invertible maps. So $\phi(\Psi^{\otimes N})\le r2^{jN}+\phi(e)$ is useless: $\phi(e)$ does not see that $e$ is small. And an exact gap is a property of the orbit, while a robust gap is a property of the point. Two-party model: for $\phi$ the matrix rank, $\psi_\lambda=\sqrt\lambda|00\rangle+\sqrt{1-\lambda}|11\rangle$ has $\phi(\psi_\lambda^{\otimes N})=2^N$, but a vector within $\delta$ of $\psi_\lambda^{\otimes N}$ has rank $2^{N(h(\lambda)+o(1))}$ (typical subspace). Any cap strictly between $2^{h(\lambda)}$ and $2$ per copy is beaten exactly and not robustly. The maximally entangled point of the same orbit is robust. For three parties the analogue of that point is the locally maximally mixed representative of a stable orbit, but for an abstract $\phi$ nothing says it is robust.

**3.3 Restricting the approximant to a known tensor.** $\phi(U)\ge\phi(LU)$ for local $L$, so it would suffice that every $U$ near $\Psi^{\otimes N}$ restricts to $\Psi^{\otimes(1-\epsilon)N}$. Two obstructions.
- Tensors of known value cap at the stabilizer bound. The only exact values available are those of products of EPR pairs, and $E_{AB}^{a}\otimes E_{BC}^{b}\otimes E_{CA}^{c}\le U$ forces $a+c\le n_A$, $a+b\le n_B$, $b+c\le n_C$, so the certified value is at most $2^{2(a+b+c)/3}\le2^{n/3}$. A robust gap cannot be certified by restriction to anything whose value is known.
- Restriction to a structured witness is not robust anyway. Generic tensors are dense in every ball, and a generic $D\times D\times D$ tensor has subrank $\Theta(\sqrt D)$ (Derksen, Makam and Zuiddam, quoted from memory), so arbitrarily close to the unit tensor of level $D$ there are tensors that restrict to no unit tensor above level $O(\sqrt D)$. The same dimension count gives matrix multiplication of size $n^{1/2}$ inside generic neighbours of size $n$. Those neighbours do have large $\phi$, but for an abstract reason (maximality on a dense open set), which says nothing about the special, low-rank neighbours we care about.

**3.4 Invariant theory.** The set $\{\phi\le r2^{jN}\}$ is a closed cone, invariant under local $GL$, containing every span of $r$ stabilizer states and not $\Psi^{\otimes N}$. A covariant vanishing on it and not at $\Psi^{\otimes N}$ exists, and would give a distance bound, but of size governed by its degree and normalisation, about which the hypotheses say nothing. For the quantum functionals this is the step that the moment map makes quantitative. Section 4 shows that step cannot work here.

**3.5 Tensor powers go the wrong way.** Values of $\phi$ are exact under powers, closeness degrades under powers. There is no amplification of a fixed-size robust statement (which semicontinuity and compactness do give at $N=1$) to growing $N$.

## 4. The entropy route is closed (card [[S41578]])

A sufficient condition for RG: a scale-invariant function $E$ on nonzero tensors with (a) $\log_2\phi\ge E$, (b) $E(U')\ge E(U)-\epsilon(\delta)\,n-K$ for $\|U'-U\|\le\delta\|U\|$ on $n$ qubits, $\epsilon(\delta)\to0$, and (c) $E(\Psi^{\otimes N})\ge(j+\gamma)N$. Then $\phi\ge2^{(j+\gamma-3j\epsilon(\delta))N-K}$ on the ball. The quantum functionals have such an $E$: $E^\theta(U)=\sum_X\theta_XH(U_X)$, the entropies of the marginals of $U$ itself, with (b) by Fannes. This is the only mechanism I know that makes a spectral lower bound robust.

**Proposition 4.1.** Let $\phi$ have EPR values at most $2^{2/3}$ and let $E(U)=\alpha_AH(U_A)+\alpha_BH(U_B)+\alpha_CH(U_C)$, $\alpha_X\ge0$, satisfy $E\le\log_2\phi$ on the three EPR tensors. Then for every $n$-qubit vector $U$: $E(U)\le\frac13\big(H(U_A)+H(U_B)+H(U_C)\big)\le n/3$.

*Proof.* The EPR tensors give $\alpha_A+\alpha_B\le\frac23$, $\alpha_B+\alpha_C\le\frac23$, $\alpha_A+\alpha_C\le\frac23$. For a pure state $H_A\le H_B+H_C$ and cyclically, so $a=\frac12(H_A+H_B-H_C)$, $b=\frac12(H_B+H_C-H_A)$, $c=\frac12(H_A+H_C-H_B)$ are nonnegative with $H_A=a+c$, $H_B=a+b$, $H_C=b+c$. Then $E=a(\alpha_A+\alpha_B)+b(\alpha_B+\alpha_C)+c(\alpha_A+\alpha_C)\le\frac23(a+b+c)=\frac13\sum_XH_X\le n/3$. $\square$

So a minorant built from marginal entropies never exceeds the stabilizer cap $2^{n/3}$: it certifies nothing, robustly or exactly. The same holds for any minorant that depends only on the marginal spectra, at locally maximally mixed points: for even $j$ the ring $E_{AB}^{j/2}\otimes E_{BC}^{j/2}\otimes E_{CA}^{j/2}$ has maximally mixed marginals and value at most $2^j$. A robust gap needs a continuous minorant of $\log_2\phi$ that sees tripartite structure beyond the marginals. Whether the points of the OpenAI construction have one can only be read off their construction.

## 5. Exact rank controls approximate rank only at tiny $\delta$ (card [[S41579]])

**Proposition 5.1.** If $\chi(T^{\otimes n})>r$, then every span of $r$ stabilizer states is at distance at least $2^{-n(r+1)}$ from the unit vector $T^{\otimes n}$. Hence $\chi_\delta(T^{\otimes n})\ge\min\big(\chi(T^{\otimes n}),\lceil\log_2(1/\delta)/n\rceil-1\big)$.

*Proof.* Scale stabilizer states to have entries in $\{0,\pm1,\pm i\}$ and let $t=\sum_x\zeta^{|x|}|x\rangle$, $\zeta=e^{i\pi/4}$. Let $s_1,\dots,s_{r'}$ ($r'\le r$) be a basis of the span $W$, $G'$ their Gram matrix and $G$ the Gram matrix of $s_1,\dots,s_{r'},t$. Then $\mathrm{dist}(t,W)^2=\det G/\det G'$, $\det G'\le2^{nr'}$ by Hadamard, and $\det G>0$ since $t\notin W$. The entries of $G$ lie in $\mathbb Z[\zeta]$ and $\det G$ is real, so $\det G\in\mathbb Z[\sqrt2]$. Let $\sigma:\zeta\mapsto\zeta^3$, which sends $\sqrt2$ to $-\sqrt2$ and commutes with complex conjugation. Then $\sigma(G)$ is the Gram matrix of the conjugated vectors, whose entries are still $0$ or roots of unity, so $0\le\sigma(\det G)\le2^{n(r'+1)}$. The norm $\det G\cdot\sigma(\det G)$ is a nonzero integer, so $\det G\ge2^{-n(r'+1)}$. Therefore $\mathrm{dist}(t,W)^2\ge2^{-n(2r'+1)}$, and dividing by $\|t\|^2=2^n$ gives the claim. The second sentence: if $r<\chi(T^{\otimes n})$ and $r+1<\log_2(1/\delta)/n$ then $\chi_\delta>r$. $\square$

With $c_T>0$: $\chi_\delta(T^{\otimes n})\ge\lfloor n^{a}\rfloor$ at $\delta=2^{-n^{a+1}-n}$, for every fixed $a$ and large $n$. A superquadratic approximate bound at $\delta=\exp(-n^{3.1})$, nothing at constant $\delta$. The Liouville mechanism is the one of round 48, line 36, used here for distances instead of ranks.

## 6. Where this leaves the approximate question

- The approximate form of [[S0023]] is reduced to RG ([[S41576]]). RG is strictly stronger than the Liu–Zhou gap and is not implied by the three OpenAI statements as quoted.
- Sparsification gives $\chi_\delta(\Psi^{\otimes N})\le\xi(\Psi)^N/\delta^2$ with $\xi$ the stabilizer extent, so RG forces $\rho\le\xi(\Psi)$. An exact rate above the extent rate is not excluded, so the exact and approximate exponents may differ, and RG can fail at a witness where the exact gap holds.
- The useful next step is on the source: if the OpenAI points come with a formula (variational, entropic, or as a limit of explicit functionals), check whether it has a continuous minorant in the sense of Section 4 that is not a function of the marginals.
- For Dicke states nothing changes: by `01`, Section 6 the method does not see them, and $\chi_\delta(D^n_k)$ would only inherit a bound through $\chi_\delta(D^{2m}_m)$ and a robust version of [[S0304]], which costs at least a factor $\sqrt{m+1}$ in $\delta$ (the layer expansion of $T^{\otimes m}$; not worked out further).

## 7. Cards

| id | kind | content |
|---|---|---|
| S41575 | conjecture | robust gap RG |
| S41576 | reduction | RG implies the approximate exponential bound, hence S0023 in both forms |
| S41577 | lemma | $\delta$-preserving transfer: $\chi_{\delta_1}(T^{\otimes m})\ge\chi_{\delta_1+\epsilon}(\psi)$ for $m\ge\tau_\epsilon(\psi)$ |
| S41578 | proposition | marginal-entropy minorants are at most $n/3$ (barrier) |
| S41579 | proposition | exact rank above $r$ gives approximate rank above $r$ for $\delta<2^{-n(r+1)}$ |
