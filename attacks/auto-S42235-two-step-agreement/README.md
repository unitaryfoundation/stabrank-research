# auto-S42235-two-step-agreement

## Card

[[S42235]] (Conjecture LIN$_D$: the T-weighted linearity test on Z-free Pauli strings $D=\{I,X,Y\}^n$ is stable with a constant independent of $n$). Priority normal, live; the only recorded attempt is on [[S42236]] (one reduction away). That attempt glued per-label BLR characters along hypercube edges and lost a factor $n$ (Poincare). [[S42236]] (STAB) follows from LIN$_D$ through the refereed reduction [[S42237]]. Agent D, run 20, 2026-12-02. Reserved ids: S43900-S43939 (PR 124 holds S43860-S43899).

## Method

1. Run BLR on each label cube: for each label vector $\ell\in\{X,Y\}^n$, decode a linear function $u(\ell)\in\mathbb F_2^n$.
2. Prove an agreement test: two label vectors that agree on each coordinate with probability $3/4$ have decodings that agree on the shared coordinates, except with probability $O(\epsilon)$. The tool is a random dense subset of the agreement set together with a parity-detection bound.
3. A two-step chain connects *independent* label vectors through such pairs, with no isoperimetric loss.
4. Decode a global character from one reference label vector and its complement, whose agreement sets partition $[n]$.

## Log

- 2026-12-02 claim opened.
