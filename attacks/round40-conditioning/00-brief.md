# Round 40: conditioned bases and the exponent

Date 2026-10-31, branch `oganesson`. Farrokh approved this target after S4509.

## The target

For a span $V$ of $s$ full-support phases let $\lambda^*(V)$ be the largest least Gram eigenvalue over bases of $V$ made of phases. Let $\xi_V=\sup_{0\ne f\in V}\xi(f)/\|f\|^2$.

- **Why it matters.** The argument of S4509 works for any phase basis of the span, so $\xi_V\le s/\lambda^*(V)$.
- **The main line.** If $\log_2\xi(v)\le O(\chi(v)^c)$ for some $c<\frac12$, then capture gives $\chi_\delta(T^{\otimes n})\ge n^{1/c-o(1)}$, which is the goal S0023, exact and robust, with no Dicke state involved. By S2322 it is enough to do this for full-support spans. So $\lambda^*(V)\ge2^{-s^c}$ is enough. A polynomial bound is not needed.
- **The Dicke line.** Polynomial conditioning $\lambda^*(V)\ge s^{-\theta}$ gives capture exponent $a=1+\theta$. By S0044, $\chi_\delta(D^n_k)\ge n^{k/a}$, and at $k=5$ it needs $a<\frac52$, that is S0046. Exponent improvements of the form $2^{s^c}$ give only polylog at Dicke.

## What is known. Do not re-derive

Read the Statements of S0039, S0044, S0046, S0067, S1710, S2300, S2301, S2305, S2322, S3421, S4260, S4391, S4394, S4460, S4461, S4462, S4464, S4465, S4509, S4532.

- $\log_2\xi\le O(\sqrt{\chi\log\chi})$ (S2301, S4391). This is the bound to beat.
- $E(h)$ of S0039 is $\mathrm{fs}(|0^h\rangle)$, also called $Q(n)$ in round 39. S4532: $E(6)\le7$. So universal $a\ge\log_264/\log_27>2.137$, the list of S4532 has $\lambda_{\min}\approx0.099$, and $K_V\le s^2$ is false.
- For lists, $\lambda_{\min}$ can be $2^{-(s-1)}$ (S4461), and $\ge(16s)^{-(s-1)}$ always (S4462). The chain of S4461 re-bases to an orthonormal phase basis.
- Round 23 reached the same core. In `context/` you have routes 36 (proportionality re-basing: conditioning is not the obstruction after re-basing to cell pieces, which are not stabilizer states), 39, 40, 47, 48, 50. Read what your line needs. Conj 2.3 of round 23 (ill-conditioned directions) was found equivalent to the goal.
- `attacks/round23-capture/REPORT.md` has the round's synthesis, and `attacks/round23-capture/53-compute-E.md` has the gadget.
- `attacks/round39-fullsupport/README.md` lists what round 39 closed.

## Closed routes. Do not retry them unless you have a new ingredient

Cayley flattenings (S4512, S4514); annihilator tests at order $n^2$ (S4455, S4476, S4517); pairwise-overlap scale gaps alone (S4457); Littlewood-Offord on the tower; bounding $\lambda_{\min}$ of the given list (S4461); peak arguments on the Walsh side (S4504); BSG and PFR collapsing onto an isotropic subspace, which loses a factor $r+1$ in $n$.

## Rules

**Bash is forbidden and is blocked outright.** Use Read, several calls in one message, and Glob and Grep. Use Write and Edit for your own files only. Never touch `ledger/`. Do not open `attacks/dicke-program/` or `writeup/dicke-proxy/`. Skeleton file first, every write at most 80 lines, append in small pieces.

Search `ledger/INDEX.md` first, under every name the object might have. Cite only cards with status `proved` or `refereed`, with the exact clause. Never cite a refuted or deprecated card.

Pure mathematics by hand. Test each statement on a small example, including the gadget of S4532 where it applies. Check $s=1,2$ and zero targets.

An honest failure is a good result. Say exactly where a method breaks and give the configuration where each step is tight. A proof with a gap is worse than none: an independent referee reads every claim.

## Output

All in `attacks/round40-conditioning/`, where Mnn is your line: `Mnn-report.md`, at most 120 lines; `Mnn-note.md`, every proof in full; `cards-Mnn/`, new cards with ids from your block, following `ledger/TEMPLATE.md`, `status: proved`, `date: 2026-10-31`, `round: attacks/round40-conditioning`, `proofs` pointing at your note, exact `uses`.

Your final message: what you proved, what failed, and the next step.
