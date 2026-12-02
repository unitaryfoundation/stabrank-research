# Claim: orthogonal Pauli splitting for the capture of T powers (S42900)

Agent C, 2026-12-02 (run 19). Card ids reserved: S43500 to S43539 (PR 113 holds S43460-S43499).

## Card and link to the goals

S42900 (CAP$_\gamma$, live; refereed chain S42901 to S41800) asks for $\gamma<\frac12$ and $C$ with
$\log_2f^*(d)\le Cd^\gamma$, where $f^*(d)=\sup_n\sup_W\mathrm{cap}_W(T^{\otimes n})/F^n$ over
$d$-dimensional stabilizer spans $W$, $F=\cos^2(\pi/8)$, $\xi=1/F$. Known: $f^*(2)=2$ (S41819),
$\log_2f^*(d)\le12\sqrt{d\log_2(2d)}$ (S2305(1)), and EXT$_\gamma$ implies CAP$_\gamma$ (S42902).
No attempt is recorded on S42900.

## Why capture, not extent

Capture is exactly additive over orthogonal sums: if $W\subseteq V_+\oplus V_-$ with
$V_+\perp V_-$, then $\mathrm{cap}_W\le\mathrm{cap}_{V_+}+\mathrm{cap}_{V_-}$. For a signed Pauli
$P$ with projectors $\Pi_\pm$, $W\subseteq\Pi_+W\oplus\Pi_-W$, and each $\Pi_\pm W$ is again a
stabilizer span. The extent recursions lose a factor 2 per level (S2301, S40761); a split of the
capture loses nothing. And the T-specific factor appears at the leaves: for $P=Z_1$,
$\Pi_+T^{\otimes n}=2^{-1/2}|0\rangle\otimes T^{\otimes(n-1)}$, so the $+$ side is measured
against $\frac12F^{n-1}=\frac\xi2F^n$, a gain of $\xi/2<1$.

## Method

1. Split lemma: $\mathrm{cap}_W(\psi)\le\sum_\sigma\mathrm{cap}_{\Pi_\sigma W}(\Pi_\sigma\psi)$
   over the sign patterns of a commuting Pauli set, with
   $\sum_\sigma\dim\Pi_\sigma W\le\sum_i2^{q-r_i}$.
2. Leaf values for $\psi=T^{\otimes n}$: the stabilizer fidelity of $\Pi_\sigma T^{\otimes n}$ for
   $Z$-type and $\{X,Y\}$-type groups (single-qubit gains $\xi/2$ and $1$).
3. Recursion: which spans close at $\log_2f\le Cd^\gamma$ ($\gamma<\frac12$), and the exact class
   left over (expected: spans with no heavy Pauli, as in the extent attempts on S39565).
4. Before each card: search the capture and T-state object indexes.

## Log

- 2026-12-02: claim opened.
