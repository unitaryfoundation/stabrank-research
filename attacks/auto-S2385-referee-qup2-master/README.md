# auto-S2385: fresh referee of the four-regime master quadratic uncertainty principle

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02 (run 8).
Card ids reserved: S42090 to S42119 (rest of agent B's block S42080-S42119).

## Card

S2385 (theorem, `proved`, priority high, no referee): for $g=\sum_{j\le s}c_ji^{a_j}$ a nonzero
combination of quadratic phases, $|g(x_0)|^2\le L^*(g)\,\mathbb E|g|^2$ with $L^*$ the minimum of
four regimes (relation bias, Chevalley-Warning fibre $2^{2d+\ell'}$, Sinha-Lovitz clustering,
$(4^s-1)/3$), and $\max(n/3+1,n^2/(144\log_2(2n)))\le\mathrm{fs}(|0^n\rangle)\le2^{\lceil n/2\rceil}$
(real version with $n/2+1$).

## Why this card

It awaits a referee on `main`, no open pull request claims it, and the build lists about 45
refereed cards whose effective status is only `proved` because they rest on S2385. The round-36
referee (N79) found a Gap in the constant 144 and wrote a repair; no fresh referee has checked
the repaired argument against the sealed Statement.

## Method

The Statement points at `writeup/qup2.tex` Eq. (2) for the parameters $(d,\ell',\ell,\Sigma)$, and
the proof cites its Theorem 2.1 and Lemmas; `writeup/` was taken out of the repository (commit
816e9c00). `01-qup2-extract.md` transcribes the needed definitions, lemmas and proofs from the
last version in history (`git show 816e9c00~1:writeup/qup2.tex`), without changes. A fresh-context
referee then gets the Statement, the proof (`attacks/round31-argon/05-qup2-warning-sigma-clustering.md`
Section 3.2), the repair (`attacks/round36-referee/referee-N79.md`), the extract and the `uses` card
S4271 (refereed), and writes its own verdict.

## Log

- 2026-12-02 run 8: claim opened.
