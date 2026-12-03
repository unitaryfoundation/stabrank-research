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
