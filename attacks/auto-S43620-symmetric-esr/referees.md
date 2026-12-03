# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 04-referee-s44301

## Referee report: S44301

Verdict: Correct

Card: `ledger/cards/S44301-reduction-NEAR1-implies-ESR.md`. Proof file: `attacks/auto-S43620-symmetric-esr/README.md#02-near-one-descent`. Checked against S0040, S44300, S43620 and Lemma 1 of `attacks/auto-S4581-multi-cluster-iteration/README.md#01-code-form` (proof of S43381).

### 1. The definition of $\chi_\delta$ (S0040)

S0040: $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$ with $\mathrm{cap}_M(\psi)=\max_S\|P_S\psi\|^2$ over sets of $M$ stabilizer states. For the unit vector $v=T^{\otimes m}$, $\|v-P_Vv\|^2=1-\|P_Vv\|^2$, so $\|P_Vv\|^2\ge1-\delta^2$ is exactly $\|v-P_Vv\|^2\le\delta^2$; both inequalities are non-strict, matching the proof's $\|v-P_{V_0}v\|^2\le e=\delta_m^2$.

If $\chi_{\delta_m}(v)=M\le m^{2+\epsilon'}$, an optimal set $S$ of $M$ states is a list of at most $m^{2+\epsilon'}$ normalised stabilizer states with $\|v-P_Vv\|^2\le\delta_m^2$, which the proof excludes. So the proof gives $\chi_{\delta_m}(v)>m^{2+\epsilon'}$. Lists may repeat terms and sets may not, but only the span enters, and the direction used (set $\Rightarrow$ list) needs nothing. Normalisation of the terms is irrelevant to spans and to $f_g$. Check passes.

### 2. Lemma A (projected list)

The stabilizer group $S(s)$ is exactly the set of signed Paulis fixing $s$, so $g\in S(s)$ iff $gs=s$ iff $Q_gs=0$: the removed terms are exactly the $f_g(L)$ fixed ones. If $-g\in S(s)$, $Q_gs=\frac12(s+s)=s$. Otherwise $\pm g\notin S(s)$, so $g$ anticommutes with some $h\in S(s)$ and $\langle s|g|s\rangle=0$ (argument written out in Lemma 1 of the S43381 proof, cited). Then $\|Q_gs\|^2=\frac12(1-\langle s|g|s\rangle)=\frac12$, so $\sqrt2\,Q_gs$ is a unit vector.

It is a stabilizer state: $gQ_g=-Q_g$, so $-g$ fixes $Q_gs$; every $h\in S(s)$ commuting with $g$ commutes with $Q_g$ and fixes $Q_gs$. This centraliser has index $2$ in $S(s)$ (order $2^{m-1}$, as $g$ anticommutes with some element), and adjoining $-g$ (not in it, since $\pm g\notin S(s)$) gives an abelian group of order $2^m$ without $-I$ ($-g\cdot h=-I$ would force $h=g\in S(s)$). So $\sqrt2\,Q_gs$ is its stabilizer state, as stated. The edge cases $g=\pm I$ fall in cases one and two. Span: $Q_g$ is linear, so $Q_gV=\mathrm{span}\{Q_gs\}$, and dropping zero vectors and rescaling does not change it. The lemma agrees with Lemma 1 of the S43381 proof file word for word in content; no commutation of successive $g$'s is used anywhere. Check passes.

### 3. Lemma B (the error does not grow)

$Q_gP_Vx\in Q_gV$, so $\mathrm{dist}(Q_gx,Q_gV)\le\|Q_gx-Q_gP_Vx\|=\|Q_g(x-P_Vx)\|\le\|x-P_Vx\|$, as $Q_g$ is an orthogonal projector of norm at most $1$, and $\mathrm{dist}(y,W)=\|y-P_Wy\|$. Correct. The point the descent rests on is that this is an absolute bound; the relative error may grow by a factor up to $4$ per step, which the mass bound pays for.

### 4. The Theorem's induction and constants

Setup: $m\ge m_0$ and $(\frac{cm}2-1)m^{1+\epsilon}>m^{2+\epsilon'}$, which holds for large $m$ because the left side is $\frac c2m^{2+\epsilon}-m^{1+\epsilon}$ and $\epsilon'<\epsilon$ (with $\epsilon'=\epsilon$ it would need $c>2$, so the strict $\epsilon'<\epsilon$ is needed and is stated). $e=\delta_m^2=2^{-cm-2}$, $J=\lfloor cm/2\rfloor$.

Base case: $x_0=v$ is a projected target ($j=0$), $\|v\|^2=1$, (ii) is the hypothesis on $L_0$, (iii) is trivial.

Step $j<J$: then $2j<cm$.
- Projected target: $x_j=Q_{g_j}\cdots Q_{g_1}v$ by construction, with the $g$'s produced by NEAR1; NEAR1 allows arbitrary, possibly non-commuting, signed Paulis, so nothing more is needed.
- Mass: $\|x_j\|^2\ge4^{-j}=2^{-2j}\ge2^{-cm}\ge2^{-c_0m}$, using $c\le c_0$.
- Relative error: $\|x_j-P_{V_j}x_j\|^2\le e=\frac142^{-cm}\le\frac14\|x_j\|^2$.
- Size: $|L_j|\le|L_0|\le m^{2+\epsilon'}\le m^{2+\epsilon}$, a list of normalised stabilizer states on $m$ qubits (Lemma A).

So NEAR1 applies with $V=V_j=\mathrm{span}\,L_j$. Since $Q_g$ is an orthogonal projector and $g$ Hermitian, $\|Q_gx\|^2=\langle x|Q_g|x\rangle=\frac12(\|x\|^2-\langle x|g|x\rangle)$, real, and with $\langle x_j|g|x_j\rangle\le\frac12\|x_j\|^2$ this is $\ge\frac14\|x_j\|^2\ge4^{-(j+1)}$. (ii) for $x_{j+1}$, $V_{j+1}=Q_gV_j$ is Lemma B together with the span clause of Lemma A. (iii): $|L_{j+1}|=|L_j|-f_g(L_j)\le|L_0|-(j+1)m^{1+\epsilon}$. All three hold.

End: at $j=J$, $2J\le cm$ gives $\|x_J\|^2\ge2^{-cm}>0$ and $\|x_J-P_{V_J}x_J\|^2\le e\le\frac14\|x_J\|^2<\|x_J\|^2$, so $P_{V_J}x_J\ne0$, $V_J\ne0$, $L_J$ nonempty. Then $|L_0|\ge|L_J|+Jm^{1+\epsilon}\ge1+Jm^{1+\epsilon}>(\frac{cm}2-1)m^{1+\epsilon}>m^{2+\epsilon'}$ (using $J>\frac{cm}2-1$), contradicting $|L_0|\le m^{2+\epsilon'}$. The case $J=0$ (small $m$) is also covered, but large $m$ is assumed anyway.

Constants against S43620: ESR asks for some $\epsilon>0$ and $0<c<\theta$, $\theta=\log_2(1/\cos^2\frac\pi8)\approx0.2284$, with $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$ and $\delta_m=2^{-cm/2-1}$ built from the same $c$. The Theorem gives this with $\epsilon_{\rm ESR}=\epsilon'$ (any value in $(0,\epsilon)$, e.g. $\epsilon/2$) and $c=\min(c_0,\theta/2)$, which satisfies $0<c\le c_0$ and $c\le\theta/2<\theta$. The card writes $\frac12\log_2(1/\cos^2\frac\pi8)=\theta/2$, consistent with the proof file. The card's $\delta_m=2^{-cm/2-1}$ and the proof's $e=2^{-cm-2}$ agree. Check passes.

### 5. Vacuity, circularity, plausibility of NEAR1

Not circular: S44301 assumes only NEAR1 (S44300); its `uses` are a definition (S0040) and S43381, of which only the proved Lemma 1 is borrowed, not the conjecture MC.

Remarks on NEAR1 (they do not affect the implication):
- (a) NEAR1 forces $c_0<\theta$. With $g_i=-X_i$, $Q_{g_i}=\frac{I+X_i}2$ and $x=\prod_iQ_{g_i}v=\langle+|T\rangle^m|+\rangle^{\otimes m}$ with $F=|\langle+|T\rangle|^2=\cos^2\frac\pi8$, $\|x\|^2=2^{-\theta m}$; the one-term list $(|+\rangle^{\otimes m})$ captures $x$ exactly and no $g$ fixes $m^{1+\epsilon}>1$ terms. So if $c_0\ge\theta$, NEAR1 is false. Hence in any true instance $c=c_0$ already satisfies $c<\theta$ and the $\min$ with $\theta/2$ is harmless but unnecessary. Conversely, for $c_0<\theta$ no single term works: $\langle s|x\rangle=\langle Q_{g_1}\cdots Q_{g_j}s|v\rangle$ and, by Lemma A iterated, $Q_{g_1}\cdots Q_{g_j}s$ is $0$ or a multiple of norm at most $1$ of a stabilizer state, so $|\langle s|x\rangle|^2\le2^{-\theta m}<\frac34\|x\|^2$ for large $m$. This confirms the "single terms" remark in S44300.
- (b) NEAR1 is an implication whose hypothesis may well be empty: if no list of $m^{2+\epsilon}$ terms captures $\frac34$ of any projected target of mass at least $2^{-c_0m}$, NEAR1 holds vacuously. Its $x=v$ instances are vacuous exactly when $\chi_{1/2}(T^{\otimes m})>m^{2+\epsilon}$, i.e. under the goal S41800 at $\delta=\frac12$. This is the expected shape of a heavy-Pauli conjecture (MC has it too) and does not make the reduction empty: NEAR1 also covers projected targets of exponentially small mass, which the goal does not.
- (c) No obvious counterexample to NEAR1 with $c_0<\theta$ was found. The natural candidates are targets with a stabilizer factor, e.g. $|+\rangle^{\otimes k}\otimes T^{\otimes(m-k)}$ up to scale, $k\le(c_0/\theta)m$; there $X_1$ fixes every term of a list built inside the code but fails the mass condition ($\langle x|X_1|x\rangle=\|x\|^2$), so NEAR1 has to find its heavy Pauli in the $T^{\otimes(m-k)}$ factor, which is the original problem on $(1-c_0/\theta)m$ qubits. Whether NEAR1 holds is open; it is not obviously false.

### Required fixes

None. Optional:
- The proof file could note (as in 5(a)) that NEAR1 forces $c_0<\theta$, so ESR holds with $c=c_0$ itself.
- In the inductive step, "$2j\le cm$" can read "$2j<cm$"; the weaker form is what is used, so nothing changes.

Referee: independent subagent (fresh context), 2026-12-03
