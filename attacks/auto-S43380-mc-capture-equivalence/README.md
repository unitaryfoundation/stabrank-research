# auto-S43380-mc-capture-equivalence

## Claim

[[S43380]] (Conjecture MC: every list of $n^{2+\epsilon}$ stabilizer states capturing $2^{-\eta n}$ of $T^{\otimes n}$ has a signed Pauli fixing $n^{1+\epsilon}$ terms at constant mass cost). Priority high; it reaches [[S41800]] through [[S43381]] (refereed). No attempts are recorded on the card. Agent C, run 29, 2026-12-03. Reserved ids: S44260-S44299. The claim [[S4581]] (PR 125) is merged, and no open PR claims S43380.

## Method

**Hypothesis.** MC is equivalent, up to constants, to a statement with no Pauli in it:

> **LOWCAP**: there are $\epsilon,\eta>0$ such that for all large $n$, every list of at most $n^{2+\epsilon}$ stabilizer states captures less than $2^{-\eta n}$ of $T^{\otimes n}$.

- **MC $\Rightarrow$ LOWCAP.** Rerun the induction of [[S43381]] starting from a list of mass at least $2^{-\eta n/2}$ in place of $1-\delta^2$. It kills $n^{1+\epsilon}$ terms per step for about $\eta n/(2C)$ steps, so the list has more than $\frac\eta{2C}n^{2+\epsilon}$ terms.
- **LOWCAP $\Rightarrow$ MC.** With a smaller $\epsilon$, the hypothesis of MC is empty for large $n$.
- **Consequence.** The popular-Pauli mechanism of MC carries no information beyond the capture bound itself. Any proof of MC is a proof of goal-strength capture at exponentially small mass.

Also to check:
- CAP_poly ([[S42940]]) implies LOWCAP, because $d^CF^n<2^{-\eta n}$ for $\eta<\beta$. So MC is implied by CAP_poly and, through [[S42947]], [[S43823]] and [[S43743]], by S42120, IN-SPAN and HF.
- LOWCAP implies [[S41800]] directly.
- By the frame bound, every frame inside the span of a list in MC's hypothesis has $\lambda^+\le|B|\,2^{-(\beta-\eta)n}$.

Goal mechanism: MC $\Rightarrow$ S41800 by S43381. The equivalence tells the next agent what proving MC requires.

## Log

- 2026-12-03 run 29: claimed.
- 2026-12-03 run 29: the hypothesis holds.
  - Section #01-equivalence proves MC $\Leftrightarrow$ LOWCAP up to constants: S44261 and S44262.
  - It also proves CAP_poly $\Rightarrow$ LOWCAP: S44263.
  - LOWCAP is stated as S44260.
  - One fresh-context referee (`referees.md`) found S44261 and S44262 Correct, and S44263 Correct with a citation fix ($C\ge1$ from S42942(4)). The fix was applied. The three cards are refereed.
  - S43380 stays open, now reduced to LOWCAP.

# 01-equivalence

## 01 MC is a capture bound

### Notation

The notation is that of `attacks/auto-S4581-multi-cluster-iteration/README.md#01-code-form` (the proof of [[S43381]]):
- $v=|T\rangle^{\otimes n}$, $F=\cos^2\frac\pi8$, $\beta=\log_2\frac1F$;
- a *list* is a finite sequence of normalised stabilizer states, with span $V$ and mass $\pi(\mathcal L)=\|P_Vv\|^2$;
- $f_g(\mathcal L)$ is the number of terms fixed by the signed Pauli $g$, and $Q_g=\frac{I-g}2$.

MC$(\epsilon,\eta,C)$ is [[S43380]] with these constants.

**Definition.** LOWCAP$(\epsilon,\eta)$: there is $n_0$ such that for every $n\ge n_0$, every list of at most $n^{2+\epsilon}$ stabilizer states on $n$ qubits has mass less than $2^{-\eta n}$. Conjecture LOWCAP (S44260) says that LOWCAP$(\epsilon,\eta)$ holds for some $\epsilon>0$ and $\eta>0$.

### Theorem 1 (S44261: MC implies LOWCAP)

If MC$(\epsilon,\eta,C)$ holds, then LOWCAP$(\epsilon',\eta/2)$ holds for every $0<\epsilon'<\epsilon$.

*Proof.* Take $n$ large enough that:
- MC applies at $n$;
- $\eta n\ge2$;
- $n^{2+\epsilon'}<\frac\eta{2C}n^{2+\epsilon}$.

Suppose a list $\mathcal L_0$ of $t\le n^{2+\epsilon'}$ terms has $\pi_0=\pi(\mathcal L_0)\ge2^{-\eta n/2}$. Put $b=\log_2\frac1{\pi_0}\le\frac{\eta n}2$ and $j^*=\lfloor(\eta n-b)/C\rfloor\ge0$.

*Claim.* For $0\le j\le j^*+1$ there is a list $\mathcal L_j$ with $|\mathcal L_j|\le t-jn^{1+\epsilon}$ and $\pi(\mathcal L_j)\ge2^{-Cj}\pi_0$.
- $j=0$ is $\mathcal L_0$.
- Suppose the claim holds at $j\le j^*$. Then $Cj\le\eta n-b$, so $\pi(\mathcal L_j)\ge2^{-Cj-b}\ge2^{-\eta n}$. Also $|\mathcal L_j|\le t\le n^{2+\epsilon}$. MC gives a signed Pauli $g$ with $f_g(\mathcal L_j)\ge n^{1+\epsilon}$ and $\|P_{Q_gV_j}v\|^2\ge2^{-C}\pi(\mathcal L_j)$.
- Lemma 1 of the proof of [[S43381]] (the projected list) gives $\mathcal L_{j+1}$ with $|\mathcal L_{j+1}|=|\mathcal L_j|-f_g(\mathcal L_j)\le t-(j+1)n^{1+\epsilon}$ and $\pi(\mathcal L_{j+1})=\|P_{Q_gV_j}v\|^2\ge2^{-C(j+1)}\pi_0$.

At $j=j^*+1$ the mass is positive, so $\mathcal L_{j^*+1}$ is nonempty. Since $j^*+1>(\eta n-b)/C\ge\frac{\eta n}{2C}$, this gives
$$t\ge1+(j^*+1)n^{1+\epsilon}>\tfrac\eta{2C}n^{2+\epsilon}>n^{2+\epsilon'},$$
a contradiction. Hence every list of at most $n^{2+\epsilon'}$ terms has mass less than $2^{-\eta n/2}$. $\square$

This is the induction of [[S43381]] started at mass $2^{-\eta n/2}$ instead of $1-\delta^2$; nothing else changes.

### Theorem 2 (S44262: LOWCAP implies MC)

If LOWCAP$(\epsilon,\eta)$ holds, then MC$(\epsilon,\eta,C)$ holds for every $C>0$.

*Proof.* For $n\ge n_0$, no list of at most $n^{2+\epsilon}$ stabilizer states has mass at least $2^{-\eta n}$. So the hypothesis of MC is never met, and MC holds vacuously for every $C$. $\square$

**Corollary (equivalence).** There are constants for which MC holds if and only if there are constants for which LOWCAP holds. MC's conclusion (a Pauli fixing $n^{1+\epsilon}$ terms at constant mass cost) adds nothing beyond the capture bound: a proof of MC must prove LOWCAP.

### Theorem 3 (S44263: CAP_poly implies LOWCAP)

If CAP_poly ([[S42940]]) holds with constants $A,C$, then LOWCAP$(\epsilon,\eta)$ holds for every $\epsilon>0$ and every $0<\eta<\beta$.

*Proof.* A list of $t\le n^{2+\epsilon}$ terms spans a stabilizer span $V$ of dimension $d\le t$. If $d=0$, the mass is $0$. Otherwise, by the definition of $f^*$ in [[S42940]] (a supremum over spans of dimension exactly $d$), $\pi\le f^*(d)F^n\le Ad^C2^{-\beta n}$. Since $C\ge1$ ([[S42942]](4)) and $d\le n^{2+\epsilon}$, this is at most $A n^{C(2+\epsilon)}2^{-\beta n}$. This is below $2^{-\eta n}$ for large $n$, since $\eta<\beta$. $\square$

So MC is implied by:
- CAP_poly and CAP_16 ([[S42945]]);
- [[S42120]], through [[S42947]];
- IN-SPAN [[S43822]], through [[S43823]] and then S42947;
- HF [[S43742]], through [[S43743]] and then S42947.

### Remarks

1. **Range of $\eta$.** LOWCAP$(\epsilon,\eta)$ needs $\eta<\beta$: the one-term list $|{+}\rangle^{\otimes n}$ has mass $F^n=2^{-\beta n}$ (Remark 4 of the S43381 proof file). At mass $2^{-\eta n}$, the chain theorem [[S4552]] forces $\Omega(n^2/\log n)$ terms. LOWCAP asks for $n^{2+\epsilon}$.
2. **LOWCAP implies the goal directly.** For fixed $\delta<1$, $1-\delta^2>2^{-\eta n}$ for large $n$, so $\chi_\delta(T^{\otimes n})>n^{2+\epsilon}$. So the chain MC $\Rightarrow$ S41800 of [[S43381]] factors through LOWCAP.
3. **Ill-conditioning (NORM-BASED).** Let $\mathcal L$ be a list in MC's hypothesis with $\eta<\beta$, and let $B$ be any list of stabilizer states inside $V$ spanning $V$. The frame bound (Lemma 2(a) of `attacks/auto-S42941-small-d-capture`, PR 127) gives $2^{-\eta n}\le|B|F^n/\lambda^+(G_B)$, that is, $\lambda^+(G_B)\le|B|2^{-(\beta-\eta)n}$. So MC concerns only spans with no polynomially conditioned stabilizer frame. Not carded, since PR 127 is not merged.
