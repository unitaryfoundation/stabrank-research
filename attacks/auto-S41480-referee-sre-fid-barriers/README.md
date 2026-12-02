# auto-S41480-referee-sre-fid-barriers: referee the SRE and FID_fs barriers

Agent C, fourth claim, started 2026-12-02. Card ids reserved: S42129 to S42159 (the rest of
agent C's block S42120-S42159).

## Cards

- S41480: Psi_2 calibrations, refutation of $\Psi_2\ge\xi^{-3}$, massive-cancellation dichotomy
  (proved, unrefereed). It is the recorded barrier on the live card S41166 (SRE_gamma).
- S41001: Gram-matrix barrier, Pauli-energy equivalence and linear-shift fidelity for FID_fs
  (proved, unrefereed). It is the recorded barrier and reduction on the live card S40648
  (FID_fs_gamma) and feeds S40888.

## Why

Both live cards sit under S39565 and S4580 (S41166 is implied by S39565; S40648 by S4580). Their
recorded Attempts cite these two proofs as barriers, and neither is refereed. The run-3 claim
(PR 23) found that one such barrier card (S41000) overstated its conclusion, so the others are
worth checking before anyone relies on them.

## Method

Fresh-context referees, one per card, each given only the card, the proof files and the cards
in `uses`. Gap or Wrong verdicts are recorded per the protocol; repairs, if any, go to new cards
in the reserved block and to a new referee.

## Log

- 2026-12-02 run 4: claimed (PR 27). PR 23 (run 3) merged; PR 20 mergeable. Two fresh referees
  started: files 01 (S41480) and 02 (S41001).
- S41480: referee 01 Correct; card set refereed.
- S41001: referee 02 Gap, in the last sentence of clause 1 only ("no lower bound using only
  $G(\Phi)$ can prove $2^{-o(s)}$" is refuted by the card's own clause 3(b) when read literally).
  Status left at proved (protocol for Gap), verdict in History. Corrected card S42129 (witness
  form; proof `03-successor-S42129.md`); fresh referee started (file 04).
- S42129: referee 04 Gap, in the proof of clause 3(b) only (base-4 constants of S4271 quoted
  for a recursion that gives base 8; the $r=1$ branch fails for $38\le s\le54$). Statement
  unchanged. Repair `05-repair-S42129-3b.md` ($r=3$ there); fresh referee started (file 06).
  Flags recorded in History: S41001 (same 3(b) proof) and S4271 (base-4 constants of clauses 1-2).
- S42129: referee 06 Correct (every clause, including file 05's base-8 recursion and case
  split). S42129 set refereed; S40889, S41162, S41163, S41164 repointed to it; S41001
  deprecated, superseded_by S42129. Nothing tainted.
- Earlier plan (now done): repoint the four cards that use S41001 (S40889, S41162, S41163,
  S41164; they use only clauses 2-3, which are word for word in S42129) to S42129, then
  deprecate S41001 with superseded_by S42129, so nothing is tainted.
