# auto-S41583-fractional-near-descent

## Claim

[[S41583]] (Conj TE: there are $B,c'>0$ with $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$). It has priority high. It reaches the goal [[S41800]] through [[S41584]] (refereed), and also through [[S42083]] and [[S42081]] (both refereed). No open PR claims it.

Agent C, run 32, 2026-12-03. Reserved ids: S44500-S44539. I moved here from S44460-S44499, which PR 139 reserved first.

**Why this card.** PR 135 (pending, not on `main`) proves NEAR1 $\Rightarrow$ ESR with a descent whose target moves with the list: $x_{j+1}=Q_gx_j$.
- The absolute error never grows, so at error $2^{-cm/2-1}$ about $cm/2$ halvings fit.
- Each step removes the terms fixed by the chosen Pauli.
- If each step removes a constant fraction $\alpha$ of the current list, and not $m^{1+\epsilon}$ terms, the same count gives $|L_0|\ge(1-\alpha)^{-cm/2}$. That is exponential rank at exponentially small error, which is TE.

## Method

1. State the fractional heavy-Pauli hypothesis NEARF as a `stated` card in this block. It covers lists of at most $2^{c_1m}$ stabilizer states that capture $\frac34$ of a Pauli-projected $T^{\otimes m}$ of mass at least $2^{-c_0m}$. It asks for a Pauli fixing $\alpha|L|$ terms at mass cost $\frac14$.
2. Prove NEARF $\Rightarrow$ TE. The proof is self-contained here, because PR 135 is not merged: the projected-list lemma is Lemma 1 of the proof of [[S43381]], which is on `main`.
3. Get it refereed. Then test NEARF against known decompositions (block products, the QPG cat recursion) and against PR 138's dichotomy HP, which is named in text only.

Goal mechanism: NEARF $\Rightarrow$ TE (this round) $\Rightarrow$ S41800 by [[S41584]].

## Log

- 2026-12-03 run 32: claimed. The id block moved to S44500-S44539, because PR 139 reserved S44460 first.
- 2026-12-03 run 32: #01-nearf-implies-te.
  - Conjecture NEARF is stated as S44500.
  - The reduction NEARF $\Rightarrow$ TE is proved as S44501; one fresh-context referee was started on it.
  - Remark 2: NEARF needs $c_0<\theta$.
- 2026-12-03 run 32: the referee found S44501 Correct (`referees.md`), so it is now refereed.
  - The referee also found a padding collapse: NEARF at $x=T^{\otimes m}$ already gives exponential approximate rank at constant error, so the reduction does not make TE easier. This is recorded in Remark 3, in S44500's Description, and in the attempt line. S44500's priority was lowered to normal.
  - Next, in a new claim if pursued: a fractional heavy-Pauli hypothesis that excludes padded lists.

# 01-nearf-implies-te

## 01 NEARF implies TE

### Notation

- $v=|T\rangle^{\otimes m}$ and $\theta=\log_2(1/\cos^2\frac\pi8)$.
- A *list* is a finite sequence of normalised stabilizer states on $m$ qubits, with span $V$.
- For a signed Pauli $g$ (Hermitian, $g^2=I$), $Q_g=\frac{I-g}2$, and $f_g(L)$ is the number of terms $s\in L$ with $gs=s$.
- A *projected target* is $x=Q_{g_j}\cdots Q_{g_1}v$ with $j\ge0$ and signed Paulis $g_t$.
- For every vector $x$: $\|Q_gx\|^2=\frac12(\|x\|^2-\langle x|g|x\rangle)$.

**Conjecture NEARF$(\alpha,c_0,c_1)$ (S44500)**, with $0<\alpha<1$, $c_0>0$ and $c_1>0$. There is $m_0$ such that for every $m\ge m_0$ the following holds. Let $x$ be a projected target with $\|x\|^2\ge2^{-c_0m}$, and let $L$ be a nonempty list of at most $2^{c_1m}$ stabilizer states whose span $V$ satisfies $\|x-P_Vx\|^2\le\frac14\|x\|^2$. Then there is a signed Pauli $g$ with
- $f_g(L)\ge\alpha|L|$, and
- $\langle x|g|x\rangle\le\frac12\|x\|^2$.

### Two lemmas

**Lemma A (projected list; Lemma 1 of the proof of [[S43381]], `attacks/auto-S4581-multi-cluster-iteration/README.md#01-code-form`).** For a list $L$ with span $V$ and a signed Pauli $g$, the nonzero vectors $Q_gs$, $s\in L$, are multiples of stabilizer states. They form a list $Q_gL$ of $|L|-f_g(L)$ terms with span $Q_gV$.

The terms with $gs=s$ go to $0$, those with $-gs=s$ are fixed, and for the rest $\sqrt2Q_gs$ is a stabilizer state.

**Lemma B.** $\|Q_gx-P_{Q_gV}Q_gx\|\le\|x-P_Vx\|$.

*Proof.* $Q_gP_Vx\in Q_gV$ and $\|Q_g\|\le1$. $\square$

### Theorem (S44501: NEARF implies TE)

Suppose NEARF$(\alpha,c_0,c_1)$ holds. Let $0<c\le c_0$, $\lambda=\log_2\frac1{1-\alpha}$ and $0<c''<\min(c_1,\frac{\lambda c}2)$. Then for all sufficiently large $m$,
$$\chi_{\delta_m}(T^{\otimes m})\ge2^{c''m},\qquad\delta_m=2^{-cm/2-1}.$$
Consequently Conjecture TE ([[S41583]]) holds.

*Proof.* Fix $m\ge m_0$ and put $e=\delta_m^2=2^{-cm-2}$ and $J=\lfloor cm/2\rfloor$. Let $L_0$ be a list with $\|v-P_{V_0}v\|^2\le e$. If $|L_0|>2^{c_1m}$ there is nothing to prove, so assume $|L_0|\le2^{c_1m}$. Put $x_0=v$.

*Claim.* For $0\le j\le J$ there are a projected target $x_j$ and a nonempty list $L_j$ such that:
- (i) $\|x_j\|^2\ge4^{-j}$;
- (ii) $\|x_j-P_{V_j}x_j\|^2\le e$;
- (iii) $|L_j|\le(1-\alpha)^j|L_0|$.

Before the induction, note that (i) and (ii) give nonemptiness at every $j\le J$: since $2j\le cm$, $e=2^{-cm-2}\le\frac14\|x_j\|^2<\|x_j\|^2$, so $V_j\ne0$.

$j=0$ holds.

Inductive step from $j<J$. We have:
- $\|x_j\|^2\ge2^{-2j}\ge2^{-cm}\ge2^{-c_0m}$;
- $e\le\frac14\|x_j\|^2$;
- $0<|L_j|\le|L_0|\le2^{c_1m}$.

So NEARF gives $g$ with $f_g(L_j)\ge\alpha|L_j|$ and $\langle x_j|g|x_j\rangle\le\frac12\|x_j\|^2$. Put $x_{j+1}=Q_gx_j$ and $L_{j+1}=Q_gL_j$. Then:
- (i): $\|x_{j+1}\|^2\ge\frac14\|x_j\|^2$;
- (ii): Lemma B;
- (iii): Lemma A gives $|L_{j+1}|=|L_j|-f_g(L_j)\le(1-\alpha)|L_j|$.

At $j=J$, $1\le|L_J|\le(1-\alpha)^J|L_0|$. So
$$|L_0|\ge(1-\alpha)^{-J}\ge(1-\alpha)\,2^{\lambda cm/2}.$$
Hence every list within $\delta_m$ of $v$ has more than $2^{c_1m}$ terms or at least $(1-\alpha)2^{\lambda cm/2}$ terms. For large $m$ both are at least $2^{c''m}$. This proves the display.

**TE.** Let $m_1$ be such that the display holds for $m\ge m_1$.
- *Small $m$.* $T^{\otimes m}$ is not a multiple of a stabilizer state. So $d_0=\min_{1\le m<m_1}\min_s\mathrm{dist}(v,\mathbb Cs)>0$, the inner minimum running over the finitely many stabilizer states $s$ on $m$ qubits.
- *Choice of constants.* Put $B=\max(\frac c2+1,\log_2\frac2{d_0})$ and $c'=\min(c'',\frac1{m_1})$.
- *$m\ge m_1$.* $2^{-Bm}\le\delta_m$, and $\chi_\delta$ is nonincreasing in $\delta$ ([[S0040]]). So $\chi_{2^{-Bm}}(T^{\otimes m})\ge\chi_{\delta_m}(T^{\otimes m})\ge2^{c''m}\ge2^{c'm}$.
- *$m<m_1$.* $2^{-Bm}\le2^{-B}<d_0$, so no span of at most one stabilizer state is within $2^{-Bm}$; the empty span is at distance $1$. So $\chi_{2^{-Bm}}(T^{\otimes m})\ge2\ge2^{c'm}$, because $c'm<1$.

So $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$, which is TE. $\square$

### Remarks

1. With S41584 (refereed), NEARF implies the goal S41800.
2. NEARF needs $c_0<\theta$. For $c_0\ge\theta$, projecting every qubit onto $|{+}\rangle$ gives a target of mass $2^{-\theta m}$ that a single term captures. NEARF would then ask for a Pauli fixing a fraction $\alpha$ of that one term, at mass cost $\frac14$, which $|{+}\rangle^{\otimes m}$ does not allow: every $g$ that fixes it has $\langle x|g|x\rangle=\|x\|^2$.
3. **NEARF is at least as strong as exponential rank at constant error.** This was observed by the referee (`referees.md#02-referee-s44501`) and is not carded or separately refereed.
   - Apply NEARF at $x=v$ to a list $K$ that captures $\frac34$ of $v$, padded with random stabilizer states to $2^{c_1m}$ terms.
   - Every Pauli $g\ne\pm I$ fixes only $O(m)+O(2^{(c_1-1)m})$ padding terms, uniformly in $g$.
   - So the Pauli that NEARF returns fixes about $\alpha2^{c_1m}$ terms of $K$, and $\chi_{1/2}(T^{\otimes m})\ge(\alpha-o(1))2^{c_1m}$. That is stronger than TE, and it gives S41800 directly. With the sparsification bound it also forces $c_1\le\theta$.
   - The descent therefore adds nothing beyond what NEARF already gives at $x=v$: fractional heavy-Pauli statements about arbitrary lists collapse under padding.
   - A useful version must exclude padded lists, for instance by restricting to lists in which every term is needed at a fixed error. The obvious minimality conditions still admit padded lists when the error threshold can be tuned.
