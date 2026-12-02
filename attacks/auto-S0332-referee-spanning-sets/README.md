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
- 2026-12-02 Overlap check after claiming: pull requests 44 to 54 open, none names
  S0332 besides this one (52).
- 2026-12-02 Restored the eight files
  `attacks/dicke-program/proofs/spanning_certificates/certificate_m{7..14}_r{12,15,18,24,36,45,54,81}_real.json`
  (944 KB) from a checkout predating the prune. Their SHA-256 equal the eight
  values in `attacks/dicke-program/proofs/spanning_vetting/RESULTS.md`.
- 2026-12-02 Wrote `verify_spanning_s0332.py` (this directory) without reading
  `verify_independent.py`. Each file carries two descriptions of every vector:
  the block parameters (`terms`) and an explicit affine-plus-quadratic
  descriptor (`canonical_stabilizers`). The script expands both and requires
  them to agree, then tests each vector and the spanning identities.
  First draft used the block weight $w_j$ in the phase for tied blocks; the
  note's family uses $z_j=w_j/b_j$ (the common bit), which differs on tied
  blocks of even size, and 25 descriptors disagreed. Corrected to the note's
  definition: every descriptor agrees.
- 2026-12-02 Run `logs/verify_spanning_s0332.log` (run_capped, 3.7 s, 0.10 GiB):
  all eight lists pass: stabilizer and real for every vector, rank equal to
  the list size, all $m+1$ layers spanned with denominators at most 16, exact
  integer re-check on all $2^m$ coordinates. Nine planted controls behave
  (cubic phase, non-affine support, odd mixed $\mathbb Z_4$ term, and unequal
  magnitudes rejected; S-phased graph state and scaled GHZ accepted; dropping,
  duplicating, or altering one vector of the $m=7$ list breaks the test).
- 2026-12-02 Referee started (fresh context, given the Statement, S0001, S0300,
  the certificates, the vetting report, Note 2d, the script, and the log).
- 2026-12-02 Referee verdict: Correct (`referees.md#01-referee-s0332`, folded into
  `referees.md`). Beyond rerunning both verifiers it computed the rank modulo a
  prime, solved for every layer itself, counted the Pauli operators fixing each
  vector for $m\le10$, expanded two $m=7$ vectors by hand, and checked the
  submultiplicativity argument behind the $c_{\mathrm{sym}}$ clause. Its
  remarks (the Description's "no vector is redundant" does not follow from the
  rank, though it holds; the note pointer resolves only outside the worktree;
  pruned helper scripts named in RESULTS.md) are recorded in the card's
  History. Card set to `refereed`.
