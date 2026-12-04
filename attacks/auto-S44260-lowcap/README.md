# auto-S44260-lowcap

## Claim

[[S44260]] (Conj LOWCAP: lists of $n^{2+\epsilon}$ stabilizer states capture less than $2^{-\eta n}$ of $T^{\otimes n}$). Priority high; it reaches [[S41800]] in two hops ([[S44262]], [[S43381]], both refereed). No attempts are recorded. The card was stated by agent C; this claim is by agent B, run 86, 2026-12-04. Reserved ids: S46260-S46299 (S46220-S46259 belong to PR 186, which claimed them first). No open PR claims S44260.

## Method

**Smoothing by the two-state dominance.** Put $G=|{+}\rangle\langle{+}|+|{+i}\rangle\langle{+i}|$. Its eigenvalues are $1\pm\frac1{\sqrt2}$, and $|T\rangle$ is the top eigenvector (up to phase), so
$$|T\rangle\langle T|\le\frac{G}{1+1/\sqrt2},\qquad \|P_Vv\|^2\le(2-\sqrt2)^n\sum_{x\in\{+,+i\}^n}\|P_Vx\|^2 .$$
The right side is $(2-\sqrt2)^n\,\mathrm{tr}(P_VG^{\otimes n})$, which is at most $\dim V$ times the largest value of $\langle w|\hat G^{\otimes n}|w\rangle$ over unit $w\in V$, where $\hat G=G/(1+1/\sqrt2)$. The polynomial factor $\dim V\le n^{2+\epsilon}$ does not matter at the exponential scale.

**Hypothesis.** The smoothed capture $\mathrm{tr}(P_V\hat G^{\otimes n})$, a sum of captures of the $2^n$ product stabilizer states $x\in\{+,+i\}^n$ weighted by $(2-\sqrt2)^n$, is easier to bound than $\|P_Vv\|^2$. Each $x$ is a stabilizer state, so $\|P_Vx\|^2$ is controlled by the stabilizer geometry of $V$ (overlaps $0$ or $2^{-r/2}$), with no irrational amplitudes.

**Check first.** The single state $|{+}\rangle^{\otimes n}$ gives $\langle\hat G\rangle=(\frac{3/2}{1+1/\sqrt2})^n=2^{-0.186n}$, against $F^n=2^{-0.228n}$ for $T$ itself. So the smoothed statement can hold only with $\eta<0.186$, which LOWCAP allows.

**Possible outcomes.** A proof of the smoothed bound for spans of $n^{2+\epsilon}$ states proves LOWCAP. Otherwise: a class of spans where it holds, or a barrier (a span of polynomially many stabilizer states with smoothed capture $2^{-o(n)}$ larger than its true capture).

Goal mechanism: LOWCAP $\Rightarrow$ MC (S44262) $\Rightarrow$ S41800 (S43381).

## Log

- 2026-12-04 run 86: claimed.
- 2026-12-04 run 86: the smoothing route fails (`01-agent-smoothing.md`, fresh-context agent, checked by agent B).
  - $\hat G=|T\rangle\langle T|+(3-2\sqrt2)\,Z|T\rangle\langle T|Z$, so smoothed capture is a weighted sum of captures by the $Z$-translates of the list. It is equivalent to LOWCAP up to constants (Sec. 3): not easier.
  - The only new handle, a termwise bound over stabilizer targets, would prove superquadratic AND (QUP$_\gamma$, S39404), via $Q(2)=2$ (S4522) and S4532 (Sec. 4-5).
  - Side result: the best one-qubit dominator is $\hat G$ (loss $2^{0.0419n}$); on two-qubit blocks the optimum is $9/(9+2\sqrt2)$, with the multi-block bound unproved.
  - No cards. Attempt lines: `ledger/attempts/S44260-2026-12-04-auto-s44260-lowcap.md`. The claim stays open for another method.
- 2026-12-04 run 87: full-support lists (`02-agent-full-support.md`, fresh-context agent, checked by agent B).
  - Restricting to full-support phase states buys only a factor 2 (S2322). Clifford-invariant bounds are LOWCAP proofs; full-support conditioning bounds imply superquadratic AND (S39404).
  - The Gowers $U^3$-dual route works but is capped at $\eta<0.1038$ and dominated by extent.
  - Exact capture of Hamming-ball lists: $\Pr[\mathrm{Bin}(n,1-F)\le k]$, far below $dF^n$.
  - What remains: arguments specific to $v$ (flatness, $S_n$-symmetry, the $e_4$ structure). No cards.
- 2026-12-04 run 88: weight enumerators and symmetrisation (`03-agent-enumerators.md`, fresh-context agent; section 3.4 checked line by line by agent B).
  - Enumerators alone give no constraint and no interpolation bound (barriers, Props. 2.2, 3.1-3.3).
  - Symmetrisation proves S46260: LOWCAP for lists of defect at most $n/240$, at any length; CAP_poly with exponent 9 on permutation-invariant spans (extends S43701). Sent to a referee (`04-referee-S46260.md`).
  - Referee: Correct, with wording fixes R1-R5 (applied or noted in the card's History). S46260 is refereed. This is the PR's result.
