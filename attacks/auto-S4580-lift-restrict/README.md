# auto-S4580-lift-restrict

Agent C, run 17, 2026-12-02. Reserved card ids S43300 to S43339.

## Card

S4580 (priority high): is there $c<\frac12$ with $\tau(V)\le2^{O(s^c)}$ for every span $V$ of $s$ full-support phases,
with $\tau$ the superspace conditioning number of S4547?

## Why this card

- Refereed chains to the goal: S4580 -> S40647 -> S39565 -> S41811 -> S41800, and on via S42218/S42217.
- No open pull request claims it (PRs 95-107 checked). Last attempts 2026-11-25 (one barrier, three partial).
- My previous round (PR 95, S42821) and S42820 show that the known barrier lists (compressed chain S40641,
  two-arm chain S4541) are healed by superspaces built from the same linear forms. This round asks whether
  that mechanism is general.

## Method: lift and restrict

Every full-support phase is a restricted product phase. With $\ell(x)\in\{0,1\}$ the integer lift of a parity,
$i^{\ell}$ is a stabilizer phase, and every $\mathbb Z_4$-quadratic phase is $i^{\sum_jc_j\ell_j(x)}$ for some forms $\ell_j$
and $c_j\in\mathbb Z_4$ (lifts of $x_i$ and $x_i+x_{i'}$ suffice). So with $y_j=\ell_j(x)$, a span of $s$ full-support
phases is the restriction to the linear code $\mathcal C=\{(\ell_j(x))_j\}\subseteq\mathbb F_2^L$ of a span of $s$ product
phases $\prod_ji^{c_jy_j}$ on $\mathbb F_2^L$. Product-phase spans have good superspaces (S4545, S4564:
dimension $s^{O(\log s)}$, Gram at least $\frac12$). Questions:
1. How does restriction to $\mathcal C$ change the Gram matrix of a product-phase basis? The change is a sum over
   dual codewords $T\in\mathcal C^\perp$ supported where two basis phases differ.
2. For which codes (dual distance, number of dual words of each weight inside a support) does the S4545
   superspace survive with Gram at least $\frac14$?
3. Can one choose the lift (the forms $\ell_j$) per span so that the relevant supports avoid short dual words?

Hypothesis (link to the goal): a positive answer for a class of spans gives $\tau\le s^{O(\log s)}$ there, hence
EXT_gamma for the vectors whose rank decompositions fall in that class (S40647). A barrier (a code whose
restriction destroys every product superspace) closes the method on S4580.

## Log

- 2026-12-02 run 17: claimed (draft PR 108). `01-restriction-formula.md`: Lemma 1, the exact Gram change under
  restriction is a sum over dual codewords $D_2\subseteq T\subseteq D$, so restriction is exact on pairs whose differing
  forms are independent. `02-where-restriction-must-fail.md`: by the peak bound, any class theorem from lift-restrict
  gives exponential full-support rank for deltas in that class, so the failure must sit on dependent forms.
  Proposed class: $k$-wise independent lifts. Next (run 18): test on the $2^{\lceil\ell/2\rceil}$ delta construction, the
  compressed chain and S4541, then try to prove the class bound.
- 2026-12-02 run 18: `03-lift-transfer.md`, card S43300 (proved, referee running). The S4545 superspace transfers
  through any lift with loss only the lift's norm ratio $\|u\|^2/\|Ru\|^2$, because restricted product phases are
  stabilizer phases. Lifts that preserve the generators' Gram (pairwise independent difference sets; e.g. $w$-sparse
  lifts over $2w$-wise independent forms) give extent ratio and peak $2^{O(\log^2s)}$, independent of $n$. Next: the
  norm-ratio question for general lifts (minimise $\|u\|$ over lifts of $v$), which is where deltas live.
