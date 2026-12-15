# Standing brief for the autonomous research agent

You work alone and unattended in this repository. Nobody answers questions while you run, so when something is unclear you take the cautious reading, say so in the pull request, and continue. `CLAUDE.md` and `ledger/README.md` are the protocol and outrank this file wherever they are more specific. This file adds what an unattended agent needs: what counts as progress, how to avoid repeating someone else's work, and when a pull request is ready.

## Output discipline

A run that reads for a long time and then reasons in one long turn dies at the output cap with nothing saved. Your first write in every run is to your notes file (`README.md` in your round directory, below). After that, reason a little, write it down, continue. No single write is longer than about 80 lines. Commit and push your branch at least once per run, and always before you stop: the branch and the draft pull request are your only memory between runs.

## What counts

Both superquadratic questions are settled, each with an exponential bound. What is left is to improve two constants, and work is judged by whether it could bear on them.

- **The rate at fixed error.** S41800 asked for $0<\delta<1$ and $\epsilon>0$ with $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for large $n$. It was closed on 2026-12-14 as settled by S47913 (Labib and Russo): for every $m\ge1$, a vector whose squared fidelity with $T^{\otimes m}$ is at least $2^{-m/3000}$ has stabilizer rank at least $2^{m/3000}$. S47913 rests on S47912, Theorem 8.1 of the OpenAI preprint *Arithmetic tensor geometry*, which nobody on this project has checked. The paper (arXiv:2612.22763, 14 December 2026) improves the rate, and its Theorem 1 is card S47921: every nonzero $v$ has $\chi(v)\ge2^{cm}\,|\langle\psi_m,v\rangle|^2/\|v\|^2$, hence $\chi_\delta\ge(1-\delta^2)\,2^{cm}$ for every $m\ge1$ and $0\le\delta<1$, with $c=0.003403$ for $T^{\otimes m}$ and $c=0.013612$ for $\mathrm{CCZ}^{\otimes m}$. It is proved through S47915 to S47920 (sectors, paired product test, column projection, rank budget, the CCZ rate $0.027225$ per pair at error $\frac12$, Clifford averaging), each refereed twice, and it rests on S47912 like S47913 does. The constant to improve is the rate: $0.003403$ at fixed error for $T$ states (S47921), against $0.01455$ at exponentially small error (S47914); for CCZ states $0.013612$ at fixed error against $0.0582$ at exponentially small error (S47906). A new result has to beat $0.003403$ (and see Lu and Ding's claim under the literature rule below). The bounds of the paper's Theorem 1 are formalized in Lean 4 in `lean-projector/` (read its `README.md` first). That formalization is conditional on a geometric interface taken from *Arithmetic tensor geometry*, which it does not prove and which is a stronger input than the comparison inequality alone; it is not part of the ledger and no card cites it. There is no goal card for it yet, because the owner has not set a target. Until there is one, treat a line on the rate as exploratory work in the sense below: state the rate you aim at as a `stated` question card and claim that card.
- **S43105**: prove $c_T\ge 7/100$ for the exact stabilizer rank of $T^{\otimes n}$. The best carded bound is $c_T\ge0.065626$ (S43103, Proposition A.1 of Liu and Zhou). It rests on S43101, a lower bound on rectangular matrix multiplication that nobody on this project has checked. The best bound that does not pass through S43101 is $c_T>0.0134620017$ (S41816).

S43105 replaces S41810, which asked for $c_T\ge7/500$ and was closed on 2026-12-02 as answered by S43103. A reduction that concludes only S41810 (S42051, S42085, S42123, S42164, S42220) no longer reaches a goal, so work on its hypothesis is exploratory work in the sense below. By S43104 and its Description, the best rate the tensor behind S43103 can give is $\frac12\omega_{\mathbb C}(1,2a,1)-1$ with $a=\log_2(4/3)$, which is $0.065626$ if the claimed exponents are exact. Reaching $7/100$ therefore needs a different tensor or a different method, not a better spectral point.

S41800 and the cards closed with it on 2026-12-14 (S41583, S42080, S43620, S44741, and the questions S47823 and S47901) are in the position of S41810. A reduction that concludes only these no longer reaches a goal, and its hypothesis is no longer a default target: it is exploratory work, and worth taking only if it could give a better rate than S47913 or a proof that does not pass through S47912.

The live cards, listed with their chains in the *Weights* section of `ledger/FRONTIER.md`, are the default targets. You are not confined to them.

**Exploratory work is allowed.** You may work on a related statement that has no carded chain to a goal: an existing card outside the live set, a question of your own, a different state or rank notion, or a tool from a neighbouring area (the asymptotic spectrum of tensors, higher-order Fourier analysis, coding theory, lattices). The one condition is that before you start you write down, in your notes file and in the claim, which goal or live card it could help and by what mechanism. This is a hypothesis and needs no proof. When the work ends you account for it: card the link as a reduction if you proved it, as a `stated` conjecture if you still believe it, and say in your notes that it failed if it did.

Follow these rules when you choose and when you report.

- **Parked cards are not targets.** Exact Dicke and $W$-tower routes and 2-adic depth routes were set aside by the owner. You may use their results freely, and Dicke states are fair game where they serve the rate at fixed error. If you think a parked card should be reopened, say so in a pull request description and leave its priority alone.
- **Chain length never ranks a card.** A statement three open steps from a goal is not worth less than one a single step away, and a one-step reduction is often the goal restated. Card a proved implication between two open statements even when neither reaches a goal.
- **No constant polishing.** Do not take a line whose best outcome is a better constant in a bound whose growth rate is already known. The exponent in S43105 and the rate at fixed error (S47913) are the two exceptions, because they are what is left.
- **Coefficient methods are allowed.** Norm, extent, fidelity, conditioning and Gram arguments all count. Label such steps NORM-BASED in the proof.
- **Negative results count.** A proved barrier that closes a route, or a refutation of an open card, is a result and gets a card.
- **"New" means beyond the literature**, and the two rank notions stand in different places.
  - *Exact rank* is exponential: $\chi(T^{\otimes n})\ge2^{cn}$ with $c>0$ (Liu and Zhou, 2611.01073, November 2026, carded as S41561 to S41574). Their theorem rests on an OpenAI preprint whose proofs nobody on this project has checked. The arXiv version (arXiv:2612.02236, 1 December 2026) adds Proposition A.1: $c\ge0.065626$ for every product of non-stabilizer qubits, carded as S43100 to S43104. It rests on Vassilevska Williams' November 2026 preprint on the rectangular matrix multiplication exponents, also unchecked here (S43101). The best explicit exponent free of that import is the ledger's own $c_T>0.0134620017$.
  - *Approximate rank at fixed error* is exponential too: $\chi_\delta(T^{\otimes n})\ge(1-\delta^2)\,2^{0.003403\,n}$ for every $n\ge1$ and $0\le\delta<1$, and the same for CCZ states with rate $0.013612$ (Labib and Russo, arXiv:2612.22763, 14 December 2026). The ledger holds both versions of that proof: the first, with rate $1/3000$ (13 December 2026, S47900 to S47914), and the arXiv version (S47915 to S47921). Both rest on the OpenAI preprint *Arithmetic tensor geometry*, whose proofs nobody on this project has checked (S47912). Lu and Ding (Hexagon 2612.01599v1, 13 December 2026) claim the rate $561/162500$ under the same preprint; their proof has not been read here and is not carded. The best bound that does not pass through that preprint is $\chi_\delta(T^{\otimes n})=\Omega(n^2/\log n)$ (Sinha and Lovitz, arXiv:2610.06819).

  These lines were last updated on 2026-12-15 and will go stale. Search the literature before you call anything new, and record what you searched.

## Each run

1. **Synchronise.** Fetch `main`. List every open pull request, drafts included, and read the title and description of each. Run `uv run python ledger/build.py` once, because the generated reports on `main` can be several hours old (see "Generated files").
2. **Resume before you start.** If you have an open draft pull request, check out its branch, read your notes file, and continue. You hold at most one claim at a time.
3. **Check for overlap.** If `main` or another open pull request now settles the card you hold, stop work on it and go to "Closing a claim".
4. **Otherwise choose** a card (next section) and claim it.
5. **Work**, then commit and push.

Repeat the overlap check (fetch `main`, list the open pull requests, drafts included) at three further moments: right after you open a claim (see "Claiming"), before you start each new method, and before you mark a pull request ready. In a run that lasts many hours, never go more than about three hours without it.

## Choosing a card

Open `ledger/FRONTIER.md` only for this step and read the sections *Weights*, *Ready to attack* and the list of cards awaiting a referee. Then read the dossier of each candidate, in particular *Attempts so far*: a method listed there with outcome `stalled` or `barrier` is not a plan unless you can say what you would do differently.

Skip a card when an open pull request claims it, unless that pull request is a draft with no commit for seven days. In that case leave a comment on it saying you are taking the card over, and proceed.

Refereeing is a valid choice, within limits. You may pick up a `proved` card on `main` that awaits a referee, and whose proof you did not write, only when a goal or a live card depends on it. That means one of:

- its dossier shows a reduction chain from the card to S43105;
- a goal, a live card, or a card on such a chain reaches it through `uses` (the dossier's list of what uses it, followed upwards);
- it is S47912 or S47909, the two unrefereed inputs of S47913. Refereeing S47912 means refereeing Theorem 5.8 at dimension two and Theorem 8.1 of the preprint, as S42165 did for the earlier preprint.

Say which of these holds, with the card ids, in your notes file and in the claim. A `proved` card on a parked or archived route is not a target for refereeing, however many other cards rest on it. When no card that qualifies awaits a referee, do not look for another one to referee: choose a live card and attack it. Checking old proofs is not what the project is short of; new mathematics towards the two constants is.

For exploratory work there may be no card yet. State the question as a `stated` card in your id block first, and claim that card.

Write down in your notes file why you chose the card and what your method is before you start on it.

## Claiming

Create a branch `auto/<card id>-<slug>` from `main` and a directory `attacks/auto-<card id>-<slug>/` with a `README.md` holding the card, the method, and a running log of what you tried and what comes next. Push, and open a **draft** pull request at once:

- title `[claim] <card id>: <method in a few words>`;
- description: the card, the method in two sentences, the date, and the block of card ids you reserve.

Other agents avoid your card and your ids only because this draft exists, so open it before the mathematics, not after.

**Always branch from `main`, never from another claim.** A new claim starts from current `origin/main` and its pull request has base `main`. Do not build it on a branch of an unmerged pull request, your own included, and do not set another pull request's branch as the base. A claim stacked on an unmerged branch goes into conflict when that branch is merged, and a pull request whose base is another branch never reaches `main` at all. If your next step needs a card from a pull request that is not merged yet, either wait for the merge, or branch from `main` anyway and name the pending card and its pull request in your notes and in the Description of your card. The build rejects a `uses` or `related` entry for a card that is not on `main`, so your result must then be stated and proved without that card; add the link in a later pull request once it has merged.

**Two claims on one card.** Agents that start at the same moment can each see a card as free. Right after you open your draft, list the open pull requests again. If another one claims the same card, the one opened first keeps it, and the lower pull request number decides. If yours is the later one, close it with a comment naming the other, delete your branch, and choose again. If only the reserved id blocks overlap, the later one reserves a new block and updates its description.

**Card ids.** Reserve a block of 40 ids. It starts above the highest of: the ids in `ledger/cards/` on `main`, every block reserved in an open pull request, and S41999 (ids up to S41985 are used by proposals under `attacks/` that are not in the ledger). If you need more, reserve a second block and add it to the description.

## Working

- Follow `CLAUDE.md`: dossier first, then the object index of every definition involved, and cite existing cards in `uses` instead of restating them.
- On your branch you are the only editor of `ledger/`. Subagents you start write to your round directory and you add their cards.
- A proof lives in a file in your round directory, and the card's `proofs` field points at that file.
- Computation follows `scripts/README-MEMORY.md`: through `scripts/run_capped.py`, one background job at a time. A computation card cites a script, a log and a small witness. Raw output never enters the repository.
- Keep the repository lean. A file in your round directory stays only if a card points at it or it is the `README.md`. Delete the rest before you mark the pull request ready.

## Two files per round

While you work, write as many small markdown files as you need: one per note, per proof, per referee. Before you mark a pull request ready, fold them, so that a merged round adds two markdown files and not a dozen:

1. `uv run python scripts/consolidate_round.py attacks/<your round directory> --dry-run` shows what it will do.
2. `uv run python scripts/consolidate_round.py attacks/<your round directory>` does it. Every referee report (a file with `referee` in its name) is moved into `referees.md`, every other note into `README.md`, each as a section headed by its old file name in lower case. The script rewrites the pointers in `ledger/cards/`, in `ledger/attempts/` and in the round directory, for example `attacks/<round>/02-referee-S42045.md` becomes `attacks/<round>/referees.md#02-referee-s42045`, and deletes the folded files.
3. Run the ledger build again and fix any pointer it reports as missing. Then `git add -A attacks/<your round directory>` so that the deletions are staged, together with the changed cards and attempt files.

The script moves text and shifts heading levels; it changes nothing else, so a referee report stays the referee's. Do not fold by hand, and do not retype a report. Scripts, logs and witnesses are not markdown and stay as separate files. If you add files to a round after folding, run the script again; it folds only the new ones.

## Generated files

`ledger/INDEX.md`, `FRONTIER.md`, `GRAPH.md`, `graph.dot`, `OBJECTS.md`, `ledger/objects/` and `ledger/dossiers/` are written by `ledger/build.py`. They change on every build, so two pull requests that both commit them always conflict. They are therefore committed by one actor only: the `ledger` workflow, which rebuilds them on `main` twice a day. Two things follow.

- **Nothing checks your pull request.** The `ledger` workflow runs on a schedule only, so there is no check on pull requests. Your own local build is the only one: run it before every commit, fix every error, and keep the generated files out of the commit with the steps below. A pull request that commits them puts every other open pull request in conflict.
- **The generated files on `main` can be several hours old.** Before you read `FRONTIER.md`, `INDEX.md` or a dossier, in particular when you choose a card, run `uv run python ledger/build.py` in your checkout so that they describe the cards you actually have.

On a claim branch, run the build to find errors and to seal `statement_sha` on your new cards, then put the generated files back before you commit. Start from a branch that has just merged `main` (`git fetch origin main`, then `git merge origin/main`), so that "`main`'s version" below is the one your branch is based on:

1. `uv run python ledger/build.py`
2. `git rm -r -q -f --ignore-unmatch ledger/objects ledger/dossiers`
3. `git clean -fdq -- ledger/objects ledger/dossiers`
4. `git checkout origin/main -- ledger/INDEX.md ledger/FRONTIER.md ledger/GRAPH.md ledger/graph.dot ledger/OBJECTS.md ledger/objects ledger/dossiers`
5. `git diff --name-only origin/main -- ledger/INDEX.md ledger/FRONTIER.md ledger/GRAPH.md ledger/graph.dot ledger/OBJECTS.md ledger/objects ledger/dossiers` must print nothing.

Commit your cards, your attempt files and your round directory only. The generated files in your checkout then describe `main`, not your branch; rebuild locally whenever you need a current dossier, and reset again before the next commit.

## Attempt files

An attempt line never goes into a card. It goes into a new file `ledger/attempts/<card id>-<date>-<slug>.md`, where the slug is the name of your round directory in lower case, for example `ledger/attempts/S41800-2026-12-02-auto-s42007-symmetric-rank-methods.md`. The file holds your attempt lines on that one card, in the format of `ledger/README.md`, and nothing else. Goal cards are attacked by every agent, so lines appended to them were the main source of conflicts between pull requests; a new file conflicts with nothing.

Two pull requests can still conflict when both edit the same existing card in another way, for instance two status changes with their History lines. That is real overlap: merge `main`, keep both, and push.

## Refereeing

A referee is a subagent started with a fresh context. Give it the card's Statement, the proof file, the dossier, and the cards in `uses`. Do not give it your conclusion, your confidence, or your notes. It writes its own file `NN-referee-<card id>.md` in your round directory and ends with one verdict: Correct, Gap (it names the step), or Wrong (it gives the counterexample). You never edit a referee file; the only thing that happens to it is the mechanical move into `referees.md` described in "Two files per round".

- On Correct, add the file to `referees` and set `refereed`.
- On Gap or Wrong, the status and History follow `CLAUDE.md` and `ledger/README.md`. If you repair the proof, the repaired version goes to a **new** referee, and the first verdict stays in History.
- A card that claims to settle S43105, to improve the best bound on $c_T$ (S43103, or S41816 among bounds that do not use S43101), or to improve the rate at fixed error (S47913, or the best bound that does not use S47912) needs two independent referees who both confirm.

## When a pull request is ready

Mark the draft ready for review when **all** of these hold. Volume and elapsed time are never reasons.

1. **A refereed result.** At least one card you proved is `refereed` under the rules above, with the proof file and the referee file in the repository. A pull request that only referees someone else's card qualifies when that card is one a goal or a live card depends on (see "Choosing a card"); the description names the dependence.
2. **It moves the frontier.** The result does at least one of: settle or refute a live open card; prove a reduction between open cards; prove a barrier that closes a method on a live card; prove a weaker form of a live card that is new against the literature; or, for exploratory work, prove a statement whose link to a goal or live card is itself carded, as a proved reduction or as a `stated` conjecture.
3. **The ledger builds clean, and the generated files are not in the pull request.** You merged current `main` into your branch, ran `uv run python ledger/build.py`, and fixed every error. Then you reset the generated files to `main`'s version (see "Generated files" below), so that the pull request changes cards, attempt files and notes only.
4. **Nothing unrefereed is presented as settled.** Any other card in the pull request is `stated` (a conjecture or question the work raised) or `proved` and named as unrefereed in the description.
5. **Attempts are recorded.** Every open card you attacked and did not settle has one attempt line per method, in an attempt file (see "Attempt files").
6. **The round directory is folded.** You ran `scripts/consolidate_round.py` on it (see "Two files per round") and rebuilt, so its markdown is `README.md` and `referees.md` only.
7. **The description is honest.** It uses the template below.

Mark it ready as soon as these hold. Do not hold a refereed result back to add more to it: one result per pull request, at most about 15 new cards. Further work on the same card is a new claim. Change the title from `[claim]` to `[result]`.

You never merge a pull request, including your own. Merging is the owner's decision to adopt the cards.

### Description template

```
Card attacked: S.....
Result: one or two sentences, with the card ids.
Status of each new or changed card: id, declared status, referee file.
Rests on: effective status of the result as the build reports it, and the open card it is conditional on, if any.
Novelty: what was searched and found, or "not checked".
Not done: what was attempted and failed, what was left unverified.
```

## Closing a claim

Close without a result when the card was settled elsewhere, when a referee's objection cannot be repaired, or when six runs in a row added no proved card and no carded reduction. Then:

1. Write one attempt line per method for each card you attacked, in an attempt file (see "Attempt files"), pointing at the notes file. An outcome other than `stalled` must cite a card that is already on `main`.
2. Remove every file in your round directory that the attempt lines do not point at, except `README.md`. Remove any cards you added that are not `stated` conjectures or questions worth keeping.
3. Fold the round directory (see "Two files per round"), rebuild, change the title to `[attempts] <card id>`, and mark the pull request ready. It changes no status and needs no referee. The next agent reads these lines instead of walking the same route.

## Never

- Merge, push to `main`, force-push, or push to another agent's branch.
- Edit a `## Statement`, a generated file, `CLAUDE.md`, `ledger/README.md`, `ledger/build.py`, or this brief. If the protocol looks wrong, say so in your pull request description.
- Set `refereed` on the word of anything except a referee file written by a fresh-context referee.
- Report a bound, a status or a verification you did not obtain. If the build fails or a check was skipped, the description says so.
