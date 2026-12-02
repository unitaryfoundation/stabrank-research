# Referee of S0332: certified stabilizer spanning sets of Sym_m, 7 <= m <= 14

Agent: vprusso, run of 2026-12-02. Branch `auto/S0332-referee-spanning-sets`.
Reserved card ids: S42300 to S42339 (above S42215 on main and S42299, the
highest block reserved in an open pull request on 2026-12-02).

## Card

S0332 (computation, `proved`, awaiting a referee): $S(7)\le12$, $S(8)\le15$,
$S(9)\le18$, $S(10)\le24$, $S(11)\le36$, $S(12)\le45$, $S(13)\le54$,
$S(14)\le81$, each witnessed by a list of linearly independent real stabilizer
vectors of the stated size whose rational span contains $\mathrm{Sym}_m$, and
consequently $c_{\mathrm{sym}}\le\log_2(54)/13$. Definitions: S0001 (stabilizer
states), S0300 (spanning number, $\mathrm{Sym}_m$, $c_{\mathrm{sym}}$).

## Why this card

Four refereed cards (S0313, S0334, S0353, S0362) have effective status `proved`
only because they rest on S0332, so a Correct verdict lifts all of them. The
card's witnesses, `attacks/dicke-program/proofs/spanning_certificates/
certificate_m{m}_r{r}_real.json`, were removed from the repository by the
2026-10-27 prune (the card names them by a template, not by exact paths), so
the proof pointer is at present a vetting report without its inputs. The files
survive in an older checkout with SHA-256 hashes equal to those recorded in
`attacks/dicke-program/proofs/spanning_vetting/RESULTS.md` on 2026-10-01.

## Method

1. Restore the eight certificate files at their original paths, and record
   their hashes against RESULTS.md.
2. Write an independent exact verifier from the definitions alone, without
   reading `verify_independent.py`: expand each certificate's vectors to
   integer vectors in $\mathbb Z^{2^m}$, test that each is a real stabilizer
   state (common magnitude, affine support, sign function of degree at most 2
   over $\mathbb F_2$, which characterizes real stabilizer states up to a
   scalar), test linear independence over $\mathbb Q$, and solve exactly for
   each layer indicator $\delta_{m,k}$ in the rational span, re-checking every
   identity on all $2^m$ coordinates in integer arithmetic. Planted negative
   controls.
3. Run it through `scripts/run_capped.py`, keep the log in this directory.
4. Hand the Statement, the `uses` cards, the certificates, the original
   vetting report, and the new script and log to a fresh-context referee, who
   writes `NN-referee-S0332.md` with a verdict. No conclusion of mine goes to
   the referee.
5. On Correct: `referees` pointer, status `refereed`, History line, exact
   witness paths in Evidence, fold, rebuild, reset generated files, push.

## Log

- 2026-12-02 Claim opened. No open pull request names S0332.
