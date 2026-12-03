# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44261

## Referee report: S44261

Verdict: Correct

Checked against: the card S44261, Theorem 1 of `README.md#01-equivalence`, the Statement of S43380, and Lemma 1 of `attacks/auto-S4581-multi-cluster-iteration/README.md#01-code-form` (the proof of S43381).

### 1. Exact form of MC (S43380)

The Statement of S43380 says: there are constants $\epsilon>0$, $\eta>0$, $C>0$ (fixed once for all $n$) such that for all $n\ge n_1$, every list of at most $n^{2+\epsilon}$ normalised stabilizer states on $n$ qubits with span $V$ and $\|P_Vv\|^2\ge2^{-\eta n}$ has a signed Pauli $g$ with (i) $gs=s$ for at least $n^{1+\epsilon}$ terms (so "fixed" means $g|s\rangle=|s\rangle$, counted with multiplicity in the list) and (ii) $\|P_{Q_gV}v\|^2\ge2^{-C}\|P_Vv\|^2$. The proof file's $f_g$ and mass $\pi$ match this exactly. The mass condition is the non-strict $\ge2^{-\eta n}$, and the proof uses exactly that.

### 2. Bookkeeping of the induction

- $\pi_0\ge2^{-\eta n/2}$ and $\pi_0\le1$ give $0\le b=\log_2\frac1{\pi_0}\le\frac{\eta n}2$, so $\eta n-b\ge\frac{\eta n}2\ge0$ and $j^*=\lfloor(\eta n-b)/C\rfloor\ge0$ (here $C>0$ is used).
- For $j\le j^*$: $Cj\le Cj^*\le\eta n-b$, so $\pi(\mathcal L_j)\ge2^{-Cj}\pi_0=2^{-Cj-b}\ge2^{-\eta n}$. Correct.
- Size: $|\mathcal L_j|\le t-jn^{1+\epsilon}\le t\le n^{2+\epsilon'}\le n^{2+\epsilon}$ (as $n\ge1$, $\epsilon'<\epsilon$). So both hypotheses of MC hold at every step $j\le j^*$, at the same $n\ge n_1$.
- Each step: MC gives $g$ with $f_g(\mathcal L_j)\ge n^{1+\epsilon}$ and $\|P_{Q_gV_j}v\|^2\ge2^{-C}\pi(\mathcal L_j)\ge2^{-C(j+1)}\pi_0$. Lemma 1 turns this into $\mathcal L_{j+1}$ with $|\mathcal L_{j+1}|=|\mathcal L_j|-f_g(\mathcal L_j)\le t-(j+1)n^{1+\epsilon}$ and the stated mass. The induction runs for $j=0,\dots,j^*$ and produces $\mathcal L_{j^*+1}$; MC is never applied at $j^*+1$, where the mass may be below $2^{-\eta n}$. Correct.
- If at some stage the size bound $t-jn^{1+\epsilon}$ became negative, that would already be a contradiction; the argument as written covers this, since it only derives a contradiction at the end.
- The hypothesis $\eta n\ge2$ in the choice of $n$ is never used. Harmless.

### 3. Lemma 1 (projected list) and applicability of MC

Lemma 1 (refereed with S43381) states: for any list $\mathcal L$ of normalised stabilizer states with span $V$ and any signed Pauli $g$, the normalised nonzero $Q_gs$ form a list of stabilizer states with span $Q_gV$ and exactly $|\mathcal L|-f_g(\mathcal L)$ terms. There are no extra hypotheses. I rechecked its proof:
- $gs=s\Rightarrow Q_gs=0$; $gs=-s\Rightarrow Q_gs=s$;
- otherwise $\pm g\notin S$, and a Hermitian Pauli commuting with all of the maximal group $S$ lies in $\pm S$, so $g$ anticommutes with some $h\in S$, giving $\langle s,gs\rangle=0$ and $\sqrt2Q_gs$ a stabilizer state (measurement rule);
- $\mathrm{span}\{Q_gs\}=Q_g\,\mathrm{span}\{s\}=Q_gV$.

So the projected terms are again normalised stabilizer states on the same $n$ qubits (repetitions possible, which MC allows: S43380 Description, "Lists may repeat states"). MC therefore applies to $\mathcal L_{j+1}$. The degenerate Paulis cause no trouble: $g=I$ has $Q_I=0$ and fails (ii) since $\pi>0$; $g=-I$ fixes no term and fails (i).

### 4. Final count and contradiction

$\pi(\mathcal L_{j^*+1})\ge2^{-C(j^*+1)}\pi_0>0$, so the list is nonempty: $1\le|\mathcal L_{j^*+1}|\le t-(j^*+1)n^{1+\epsilon}$. With $j^*+1>(\eta n-b)/C\ge\frac{\eta n}{2C}$ this gives $t\ge1+(j^*+1)n^{1+\epsilon}>\frac\eta{2C}n^{2+\epsilon}$, which exceeds $n^{2+\epsilon'}$ by the choice of $n$ (possible because $\epsilon'<\epsilon$). This contradicts $t\le n^{2+\epsilon'}$. Correct. The threshold on $n$ depends only on $\epsilon,\epsilon',\eta,C,n_1$, so the conclusion holds uniformly for all large $n$.

### 5. Statement versus proof

The Statement asserts, for every $0<\epsilon'<\epsilon$ and all large $n$, mass $<2^{-\eta n/2}$ for lists of at most $n^{2+\epsilon'}$ stabilizer states; that is exactly Theorem 1. LOWCAP (S44260) needs some $\epsilon'>0$, $\eta'>0$: take $\epsilon'=\epsilon/2$, $\eta'=\eta/2$. The strict inequality $\epsilon'<\epsilon$ is needed when $\eta\le2C$ (one could instead keep $\epsilon$ and shrink the list to $\min(1,\frac\eta{2C})n^{2+\epsilon}$, but that is not claimed). The Statement says "stabilizer states" rather than "normalised stabilizer states"; normalisation does not change the span, so this is immaterial.

I looked for a gap and found none: the argument is the induction of S43381 started at $\pi_0\ge2^{-\eta n/2}$, with $b\le\eta n/2$ playing the role of the $\eta n\ge2b$ condition there.

### Required fixes

None. Optional nits:
1. Drop the unused condition $\eta n\ge2$ from the choice of $n$ in Theorem 1.
2. `uses: [S43381]` points at a card whose Statement is the conditional MC $\Rightarrow$ S41800; what is actually used is the unconditional Lemma 1 in its proof file. Consider saying so in the Description (it already does, step 2) or adding S4554 (projection of stabilizer states) to `related`.

Referee: independent subagent (fresh context), 2026-12-03

# 03-referee-s44262

## Referee report: S44262

Verdict: Correct

Checked against: the card S44262, Theorem 2 of `README.md#01-equivalence`, the Statements of S43380 (MC) and S44260 (LOWCAP).

### 1. Quantifiers of MC and of LOWCAP

- MC$(\epsilon,\eta,C)$ (S43380): for all $n\ge n_1$, for every list of at most $n^{2+\epsilon}$ normalised stabilizer states on $n$ qubits with span $V$ and $\|P_Vv\|^2\ge2^{-\eta n}$, there is a signed Pauli with (i) and (ii). The conjecture is "there exist $\epsilon,\eta,C>0$ with MC$(\epsilon,\eta,C)$".
- LOWCAP$(\epsilon,\eta)$ (S44260, and the Definition in `README.md#01-equivalence`): for all $n\ge n_0$, every list of at most $n^{2+\epsilon}$ stabilizer states on $n$ qubits has $\|P_Vv\|^2<2^{-\eta n}$.

The list sizes ($\le n^{2+\epsilon}$, same $\epsilon$) and the mass threshold ($\ge$ versus $<$ at the same $2^{-\eta n}$) are exact complements. "Stabilizer states" and "normalised stabilizer states" denote the same objects (stabilizer states are unit vectors; in any case normalisation does not change the span).

### 2. Vacuity

For $n\ge n_0$, LOWCAP$(\epsilon,\eta)$ says the set of lists satisfying MC's hypothesis at that $n$ is empty. So the universally quantified statement inside MC holds for all $n\ge n_0$ (take $n_1=n_0$), whatever $C$ is. No condition on $C$ is needed beyond $C>0$, which MC's Statement requires. Correct.

Sanity checks:
- LOWCAP$(\epsilon,\eta)$ forces $\eta<\beta$ (the one-term product list $|{+}\rangle^{\otimes n}$ has mass $F^n=2^{-\beta n}$), which is also the range where MC can hold (S43380 Description). So the theorem does not produce MC in a range where MC is known false; consistent.
- The same vacuity argument shows LOWCAP$(\epsilon,\eta)$ makes MC$(\epsilon,\eta,C)$ hold with any conclusion whatsoever, so the Corollary's reading, that MC's popular Pauli adds nothing beyond the capture bound, is accurate: by Theorem 1 (S44261) MC implies LOWCAP, and by this theorem LOWCAP implies MC, with constants changed only from $(\epsilon,\eta)$ to $(\epsilon',\eta/2)$, $\epsilon'<\epsilon$.

### 3. Statement versus proof

The Statement (LOWCAP with constants $\epsilon,\eta$ implies MC with the same $\epsilon,\eta$ and every $C>0$) is exactly what the vacuity argument proves. Nothing else is claimed.

### Required fixes

None.

Referee: independent subagent (fresh context), 2026-12-03

# 04-referee-s44263

## Referee report: S44263

Verdict: Correct with minor fixes

Checked against: the card S44263, Theorem 3 of `README.md#01-equivalence`, the Statements of S42940 (CAP_poly, definition of $f^*$) and S42942 (properties of $f^*$).

### 1. Does $f^*(d)$ bound every span of dimension $d$?

S42940 defines, for $d\ge1$, $f^*(d)=\sup_n\sup_W\|P_WT^{\otimes n}\|^2/F^n$, the inner supremum over $n$-qubit stabilizer spans $W$ (spans of stabilizer states) of dimension exactly $d$. The span $V$ of a list of $t$ stabilizer states on $n$ qubits is such a span, of dimension $d$ with $1\le d\le t$ when the list is nonempty (the case $d=0$, an empty list, has mass $0$). So directly from the definition, with the same $n$:
$$\|P_Vv\|^2\le f^*(d)F^n=f^*(d)2^{-\beta n}.$$
No monotonicity is needed for this step: $f^*$ is evaluated at the exact dimension of $V$.

### 2. Role of monotonicity (S42942(2)) and the sign of $C$

The proof then writes $f^*(d)\le Ad^C\le An^{C(2+\epsilon)}$. The first inequality is CAP_poly. The second uses $d\le t\le n^{2+\epsilon}$ and needs $C\ge0$; it is monotonicity of $x\mapsto x^C$, not of $f^*$.

CAP_poly as stated in S42940 allows any real $C$ ("constants $A>0$ and $C$"), so $C\ge0$ is not automatic from the hypothesis as written. It is supplied by S42942(4) (refereed): if $f^*(d)\le Ad^C$ for all $d$, then $C\ge1$. (Alternatively, for $C<0$ one has $Ad^C\le A$, and the bound $A2^{-\beta n}$ is even better.) So the step is right, but the justification cited, S42942(2) ("$f^*$ is nondecreasing"), is not the one used. The route through (2), $f^*(d)\le f^*(\lfloor n^{2+\epsilon}\rfloor)\le A\lfloor n^{2+\epsilon}\rfloor^C$, also needs $C\ge0$ at the last step, so (2) alone never suffices and is in fact superfluous.

This is a citation and exposition fix, not a gap: every needed fact is available in refereed cards.

### 3. Asymptotics

With $C\ge0$: $An^{C(2+\epsilon)}2^{-\beta n}<2^{-\eta n}$ iff $\log_2A+C(2+\epsilon)\log_2n<(\beta-\eta)n$, which holds for all large $n$ because $\beta-\eta>0$. The threshold depends only on $A,C,\epsilon,\eta$, so the bound is uniform over lists, as LOWCAP requires. For $\eta\le0$ there is nothing to prove, and LOWCAP needs only one pair $(\epsilon,\eta)$ with $\eta>0$, for instance $\eta=\beta/2$. Correct.

### 4. Statement versus proof

The Statement (CAP_poly with constants $A,C$ gives, for every $\epsilon>0$ and every $0<\eta<\beta$ and all large $n$, mass $<2^{-\eta n}$ for lists of at most $n^{2+\epsilon}$ stabilizer states) is exactly Theorem 3 once $C\ge0$ is justified. The restriction $\eta<\beta$ is sharp, by the one-term product list (Remark 1 of the proof file). The list in the Description of further implications (CAP_16, S42120, IN-SPAN, HF) concerns other cards and was not checked here; it is Description, not Statement.

### Required fixes

1. In the card's Description and in Theorem 3 of the proof file, justify $Ad^C\le An^{C(2+\epsilon)}$ by $C\ge1$ from S42942(4) (or by treating $C<0$ separately), and either drop the appeal to monotonicity S42942(2) or say it is not needed: $f^*(d)$ applies directly to a span of dimension exactly $d$. Adjust `uses` accordingly (S42942 stays, now for (4)).

Referee: independent subagent (fresh context), 2026-12-03
