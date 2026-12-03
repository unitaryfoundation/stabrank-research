# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44501

## Referee report: S44501

Verdict: Correct

Card: `ledger/cards/S44501-reduction-NEARF-implies-TE.md`. Proof: `attacks/auto-S41583-fractional-near-descent/README.md#01-nearf-implies-te`. Read against [[S0040]], [[S44500]], [[S41583]] and Lemma 1 of `attacks/auto-S4581-multi-cluster-iteration/README.md#01-code-form`.

### 1. Definition of $\chi_\delta$ and monotonicity

[[S0040]]: $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$, with $\mathrm{cap}_M$ a maximum of $\|P_S\psi\|^2$ over sets of $M$ stabilizer states. Since $v=|T\rangle^{\otimes m}$ is a unit vector, $\|P_Vv\|^2\ge1-\delta^2$ iff $\|v-P_Vv\|^2\le\delta^2$. So an optimal set for $\chi_{\delta_m}(v)$ is a list $L_0$ with $|L_0|=\chi_{\delta_m}(v)$ and $\|v-P_{V_0}v\|^2\le\delta_m^2=e$. A lower bound on every such list is a lower bound on $\chi_{\delta_m}$. Correct.

Monotonicity is not written in S0040 but is immediate: $1-\delta^2$ decreases in $\delta$, so the set of admissible $M$ grows and its minimum does not increase. Citing S0040 for it is acceptable.

### 2. Lemma A and Lemma B

Lemma A matches Lemma 1 of the S43381 proof: $Q_gs=0$ when $gs=s$, $Q_gs=s$ when $gs=-s$, and otherwise $\langle s|g|s\rangle=0$ and $\sqrt2Q_gs$ is the outcome-$(-1)$ post-measurement stabilizer state. So the nonzero $Q_gs$ are $|L|-f_g(L)$ multiples of stabilizer states, and their span is $Q_gV$. The degenerate $g=\pm I$ are harmless: $g=-I$ has $f_g=0<\alpha|L|$, and $g=I$ has $\langle x|g|x\rangle=\|x\|^2>\frac12\|x\|^2$ for $x\ne0$, so NEARF never returns either.

Repetitions: the projected list may repeat a state even if $L_0$ is a set. This is harmless either way. The proof file defines a list as a sequence, so NEARF covers it. If NEARF were read for sets only, deduplicating $L_{j+1}$ keeps its span and can only lower its size, so the recursion (iii) survives.

Lemma B: $Q_gP_Vx\in Q_gV$, so $\|Q_gx-P_{Q_gV}Q_gx\|\le\|Q_gx-Q_gP_Vx\|=\|Q_g(x-P_Vx)\|\le\|x-P_Vx\|$, because $Q_g$ is an orthogonal projector. Correct.

### 3. The induction

Put $e=2^{-cm-2}$, $J=\lfloor cm/2\rfloor$, and fix $m\ge m_0$.

- Projected target: $x_{j+1}=Q_gx_j$ adds one factor. Yes.
- Mass threshold: for $j<J$ we have $2j\le2J-2\le cm-2$, so $\|x_j\|^2\ge4^{-j}\ge2^{-cm}\ge2^{-c_0m}$, using $c\le c_0$. Yes.
- Relative error: $e=2^{-cm-2}\le\frac14\cdot2^{-cm}\le\frac14\|x_j\|^2$. Yes.
- Size: $|L_j|\le|L_0|\le2^{c_1m}$. Yes.
- Nonemptiness: for $j\le J$ we have $2j\le cm$, so $\|x_j\|^2\ge2^{-cm}>e$. If $V_j=0$ then $\|x_j-P_{V_j}x_j\|^2=\|x_j\|^2>e$, contradicting (ii). So $L_j\ne\emptyset$, also at $j=J$.
- Mass per step: $\|Q_gx\|^2=\langle x|Q_g|x\rangle=\frac12(\|x\|^2-\langle x|g|x\rangle)\ge\frac14\|x\|^2$. This gives (i).
- (ii) follows from Lemma B with $V_{j+1}=Q_gV_j=\mathrm{span}\,L_{j+1}$ (Lemma A).
- (iii): $|L_{j+1}|=|L_j|-f_g(L_j)\le(1-\alpha)|L_j|$.
- End: $1\le|L_J|\le(1-\alpha)^J|L_0|$, so $|L_0|\ge2^{\lambda J}\ge2^{\lambda(cm/2-1)}=(1-\alpha)2^{\lambda cm/2}$.

The case split $|L_0|>2^{c_1m}$ together with $c''<\min(c_1,\frac{\lambda c}2)$ gives $\chi_{\delta_m}(v)\ge2^{c''m}$ for large $m$. All correct.

### 4. Passage to TE

TE ([[S41583]]) asks for $B,c'>0$ with $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$.

- $m\ge m_1$: $B\ge\frac c2+1$ and $m\ge1$ give $2^{-Bm}\le2^{-cm/2-m}\le2^{-cm/2-1}=\delta_m$. By monotonicity, $\chi_{2^{-Bm}}\ge\chi_{\delta_m}\ge2^{c''m}\ge2^{c'm}$. Correct.
- $m<m_1$: $T^{\otimes m}$ is not a stabilizer state, there are finitely many stabilizer states, and $\mathrm{dist}(v,\mathbb Cs)^2=1-|\langle s|v\rangle|^2$ is positive. So $d_0>0$. Then $2^{-Bm}\le2^{-B}\le\frac{d_0}2<d_0$, so $\mathrm{cap}_1(v)<1-2^{-2Bm}$ and $\chi_{2^{-Bm}}\ge2$. Since $c'm\le m/m_1<1$, $2\ge2^{c'm}$. Correct.
- Cosmetic: if $m_1=1$ the minimum defining $d_0$ is empty; then drop that term and take $B=\frac c2+1$. The sentence about the empty span is unneeded, since $M\ge1$ in S0040. Neither point affects the result.

### 5. Remark 2, circularity, vacuity

Remark 2 is correct. For $g_i=-X_i$, $Q_{g_i}=|{+}\rangle\langle{+}|_i$, and $x=\langle{+}|T\rangle^m|{+}\rangle^{\otimes m}$ has mass $\cos^{2m}\frac\pi8=2^{-\theta m}$. The one-term list $(|{+}\rangle^{\otimes m})$ has error $0$. Any $g$ with $f_g\ge\alpha>0$ fixes $|{+}\rangle^{\otimes m}$, hence fixes $x$, so $\langle x|g|x\rangle=\|x\|^2$. So NEARF needs $c_0<\theta$.

There is no circularity. The uses cone is [[S0040]] and [[S43381]], a refereed reduction from MC whose Lemma 1 is unconditional, and neither depends on TE or NEARF.

**A second necessary condition and a shortcut (not a gap).** NEARF at $x=v$ already gives exponential approximate rank at constant error, with no descent. Let $L_{\rm good}$ capture $\frac34$ of $v$ with $|L_{\rm good}|\le2^{c_1m}$. Pad it to exactly $2^{c_1m}$ terms with independent uniformly random stabilizer states.

- A fixed signed Pauli $g\ne\pm I$ fixes a random stabilizer state with probability $\frac1{2(2^m+1)}$.
- By Chernoff and a union bound over the $2\cdot4^m$ signed Paulis, some padding has every $g\ne\pm I$ fixing at most $O(m)+O(2^{(c_1-1)m})$ padding terms.
- Padding only enlarges $V$, so the hypotheses of NEARF hold with $x=v$.
- NEARF returns $g\ne\pm I$ with $\alpha2^{c_1m}\le f_g(L)\le|L_{\rm good}|+O(m)+O(2^{(c_1-1)m})$.

Hence NEARF$(\alpha,c_0,c_1)$ implies $\chi_{1/2}(T^{\otimes m})\ge(\alpha-o(1))2^{c_1m}$. The sparsification bound $\chi_\delta\le1+\xi/\delta^2$ with $\xi(T^{\otimes m})=2^{\theta m}$ then forces $c_1\le\theta$.

This does not affect the correctness of S44501. It does show that NEARF is at least as strong as exponential rank at constant error $\frac12$, which is stronger than TE and gives [[S41800]] directly. Coordinators weighing NEARF as a target should know this. Lists with a planted good part and spread-out junk are the natural test cases.

### Required fixes

None for correctness. Suggested, optional:

1. Add to the proof file a Remark 3 recording the padding argument of section 5: NEARF forces $c_1\le\theta$ and directly implies $\chi_{1/2}(T^{\otimes m})\ge(\alpha-o(1))2^{c_1m}$. The S44500 Description could then say that NEARF is at least as strong as exponential constant-error rank.
2. Handle $m_1=1$ in the definition of $d_0$. Drop the empty-span sentence.
3. Optionally note that monotonicity of $\chi_\delta$ in $\delta$ is immediate from the definition in S0040 rather than stated there.

Referee: independent subagent (fresh context), 2026-12-03
