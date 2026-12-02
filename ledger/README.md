# Ledger: the statement DAG

The ledger is the project's shared state, modelled on how the Anthropic/Prove2Me
formalization of Fermat's Last Theorem (Sept 2026) kept dozens of agents from
"losing track of the project's state": every mathematical claim is one
**immutable card**, proofs are attached to cards, dependencies are explicit, and
the status of a claim is **computed from its dependency chain**, never asserted.

It lives entirely in this folder. `attacks/` and `writeup/` are untouched; cards
only point into them. `writeup/` (paper drafts) is kept out of the repository:
a pointer into it resolves only in a checkout that has the folder, and the
builder reports it as a warning elsewhere.

```
ledger/
  README.md      this protocol
  TEMPLATE.md    copy to make a card
  build.py       uv run python ledger/build.py
  cards/         one file per statement, S0001-slug.md
  INDEX.md       generated: every card, declared vs effective status
  FRONTIER.md    generated: errors, tainted chains, weights, what to attack, what needs a referee
  GRAPH.md       generated: Mermaid DAG (renders in Obsidian)
  graph.dot      generated: Graphviz
  OBJECTS.md     generated: table of object indexes
  objects/       generated: object-S0004.md, every card about one definition
  dossiers/      generated: dossier-S1125.md, one live card and its neighbourhood
  build_site.py  uv run python ledger/build_site.py (the public site; reads the cards, writes nothing in ledger/ but site/)
  web/           sources of the site: index.html, app.js, graph.js, md.js, style.css
  site/          generated and git-ignored: web/ plus data/index.json and data/cards/<id>.json
```

The site is a reader for people outside the project: the frontier map (open
cards and the reduction cards between them), one page per card, the referee
queue, and the graveyard of refuted, withdrawn and barrier cards. Serve
`ledger/site/` with any static server, for example
`uv run python -m http.server --directory ledger/site`.

## A card

```markdown
---
id: S0017
aliases: [S0017]            # so [[S0017]] resolves in Obsidian
kind: theorem               # definition | lemma | proposition | theorem | computation | conjecture | question
title: chi(T^7) >= 7        # plain ASCII, no $..$ (used in tables and graphs)
status: proved              # stated | claimed | proved | refereed | refuted | deprecated
priority: normal            # goal | milestone | high | normal | parked | archived (optional; milestone = open card worth proving in its own right, chain to the goal or not; parked = open card kept but never offered as frontier; archived = true result on an abandoned route)
date: 2026-09-19
round: attacks/round16-ideas
uses: [S0012, S0016]        # cards the PROOF (or, for a conjecture, the statement) depends on
assumes: []                 # reduction cards only: open cards taken (jointly) as hypotheses
concludes: []               # reduction cards only: cards that follow from the hypotheses
related: [S0013]            # context links, not logical dependencies
proofs: [attacks/round16-ideas/README.md]   # paths (optionally #anchor) or "literature: ..."
referees: []                # referee files; required for status refereed
superseded_by:              # required for status deprecated
tags: [T-state, lower-bound]
lean: proved: Dicke.W.Pairing.w_theorem   # optional: Lean declarations discharging the Statement (see Formalization)
---

## Statement
(LaTeX in $...$; IMMUTABLE once built — build.py seals it with statement_sha)

## Description
(natural language: what it is, why it matters, how it is proved, what it connects to.
 This is what the next round's agents search before stating anything new.)

## Evidence
(pointers to proofs, logs, scripts, paper sections; appendable)

## History
- YYYY-MM-DD what changed
```

### Statuses

| declared | meaning |
|---|---|
| `stated` | statement recorded, no proof attached (Prove2Me "open"; Lean `sorry`). Natural state of a conjecture/question. |
| `claimed` | someone is working on it (name the round/agent in History). |
| `proved` | a proof pointer is attached and the author believes it. |
| `refereed` | an independent referee file is attached and says Correct. **Only a referee moves a card here.** |
| `refuted` | shown false; keep the card, it documents the error. |
| `deprecated` | statement withdrawn (wrong range, bad definition, superseded); `superseded_by` names the replacement. |

Definitions are always sound (nothing to prove); conjectures/questions are `stated` or `claimed`.

### Effective status (what `build.py` computes)

The effective status of a card is the weakest link in its `uses` chain:

- any dependency `refuted`/`deprecated`/tainted ⇒ **tainted**;
- otherwise the minimum of the card's own status and its dependencies' effective
  statuses, with an open conjecture counting as `stated`.

So "Proved modulo round-23 lemmas" stops being a phrase: the card is declared
`proved`, its effective status shows `stated`, and FRONTIER lists it under
*Conditional* with the exact card it rests on. When the Dicke draft's Prop 4.5
was refuted ([[S0034-dicke-prop45-REFUTED|S0034]]), everything that used it
turned orange ([[S0036-dicke-prop415-cstar-k|S0036]], since deprecated in
favour of S0312) instead of staying "proved" in a PDF.

### Reductions between open statements

`uses` records what a proof depends on; it cannot say "conjecture A implies
conjecture B". A reduction card does: a theorem-kind card whose Statement is the
implication, with `assumes: [A]` and `concludes: [B]`.

- `assumes` lists conjectures or questions (a question means its positive
  answer), taken jointly. Two alternative hypotheses are two cards.
- `concludes` lists the cards that follow. Give both fields or neither.
- Neither field affects the card's effective status. Do not repeat the ids in
  `uses`: a hypothesis is not a dependency of the proof, and listing an open
  card there makes the reduction show as conditional on it.
- The reduction has a status like any theorem. A two-line combination of carded
  results may be `proved`, with the proof in the Description and `proofs`
  pointing at the sources of the ingredients. If more is needed, leave it
  `stated` and say what is missing.
- An existing theorem whose Statement, possibly at a fixed parameter, is the
  implication may carry the fields itself (frontmatter is not sealed).

`build.py` validates the ids and writes *Weights* in `FRONTIER.md`: for every
open non-parked card, every chain of reduction cards from it to a final
`priority: goal` card (a goal card that reaches another goal card counts as an
intermediate) and to a `priority: milestone` card, with the hop count and the
effective status of each reduction, plus the open cards it would settle and the
open cards that imply it. Tainted reductions are ignored, and so is a chain that
one of its own reduction cards shortcuts (padding). Cards are ordered by
priority, then by whether some chain has every reduction proved or refereed,
then by how many open cards they would settle. Chain length is shown but never
ranks a card: a statement three open steps from the goal is not worth less than
one that is a single step away, and a one-step reduction is often a restatement
of the goal. Card a proved implication between two open statements as a
reduction even when neither reaches the goal; that is how long chains appear.
In `GRAPH.md` reduction edges are thick arrows; in `graph.dot` they are bold and
purple.

### Attempts

A card records what is known. An attempt records what was tried and did not
settle the card, so that the next agent does not walk the same route. One line
per method:

```
- YYYY-MM-DD `attacks/roundNN/03-route.md` **stalled**: the method in a phrase; where it broke.
```

**Where the line goes.** In a new file
`ledger/attempts/<card id>-<date>-<slug>.md`, never in the card. The slug is
the name of your round directory in lower case (letters, digits, hyphens), so
that two pull requests cannot pick the same file name. The file holds the
attempt lines of one pull request on one card and nothing else, and it is not
edited after it is merged. The reason is mechanical: two pull requests that
each append a line to the same card conflict with each other, and a pull
request that adds a new file conflicts with nothing. Lines written into a
card's `## Attempts` section before this rule (2026-12-02) stay where they are
and the builder reads them too; do not add to those sections.

- The pointer is the file holding the notes of the attempt (a file, as for
  `proofs`).
- The outcome is one of `stalled` (no proof and no obstruction found),
  `reduced` (the card was reduced to other open cards: cite the reduction
  card), `barrier` (the method provably cannot reach the card: cite the card
  that says so) and `partial` (a weaker statement was proved: cite it). The
  last three must cite a card id; if that card does not exist yet, write it
  first.
- The text names the method and says where it broke, in a sentence or two.
  Indented lines continue an entry.
- Success is not an attempt: it changes the status and goes in History.
- Attempts are append-only and stay after the card is settled.

The builder fails on an attempt file with a bad name or an unknown card id,
warns on a malformed line, shows a card's attempts at the top of
its dossier together with those recorded on cards one reduction away, and lists
the attempted open cards in `FRONTIER.md`. Attempts are logged from 2026-11-24;
earlier rounds are not backfilled wholesale (see Backfill policy), so an old
card with no recorded attempt does not mean nothing was tried.

### Dossiers and object indexes

`INDEX.md` and `FRONTIER.md` grow with the ledger and are no longer meant to be
read in full. The builder writes two smaller views that follow the graph.

- `dossiers/dossier-<id>.md`, one per live card (open and not parked, or
  priority goal or milestone). It holds the Statement, every reduction
  chain to a goal or milestone, the open cards it would settle, the Statements
  of the cards it uses, the rest of its `uses` cone, the cards that use it, the
  reductions into and out of it, `related` in both directions, and the refuted
  and deprecated cards among all of these. An agent sent to a card starts here.
- `objects/object-<id>.md`, one per definition card: every card about that
  object, grouped by effective status, refuted and deprecated last. A card is
  about the definitions it lists in `uses`; a card that lists none inherits the
  definitions of the cards it uses (marked `inherited`). `OBJECTS.md` is the
  table of these indexes, followed by the cards that are in none.
- An object index of more than 200 cards is also split by tag:
  `objects/object-<id>--<tag>.md` holds its cards carrying that tag, for every
  tag on 15 to 200 of them (at most 30 pages, case ignored). Round labels and
  kind or status words (`open`, `reduction`, `computation`, ...) get no page.
  A dossier links the tag pages that match its own card's tags.

All of these are regenerated on every build, and a dossier disappears when its
card is settled or parked. Listing the definitions a statement is about in
`uses` (rule 3) puts the card in the right index, and tags that name its topic
(`second-layer`, `barrier`), in one spelling, put it on the right tag page.

### Formalization

The optional field `lean:` makes the formalization DAG readable off the
ledger. One entry per line (a scalar, or a `- ` block list for several):

```
lean: proved: Dicke.W.Pairing.w_theorem
lean: partial: Dicke.W.Lower.dicke_linear_lower, Dicke.W.Lower.w_weighted_lower (the unweighted bound; weighted only at k = 1)
lean: defined: Dicke.DickeShared.dickeVec, Dicke.W.Statement.wVec
```

- `proved`: the Statement is the conclusion of the named theorem(s), checked
  by the Lean kernel in the private project `lean/` (axioms audited in
  `lean/Dicke/Audit.lean` and `lean/Dicke/W/Audit.lean`: only `propext`,
  `Classical.choice`, `Quot.sound`). The card must be `proved` or `refereed`.
- `partial`: only the part named in the parenthesis is formalized; the
  parenthesis is required and says which part.
- `defined`: definition cards only; the Lean counterpart of the object.
- Names are `Module.declaration` with the module path as in `lean/`
  (`Dicke.W.Pairing.w_theorem` is `theorem w_theorem` in
  `lean/Dicke/W/Pairing.lean`); the prefix `LeanProofs` refers to the public
  library in the sibling checkout `../stabrank/lean_proofs`. The builder
  resolves every name to its module file and declaration and errors when
  either is missing (warns for the public library).
- The field never changes a card's status. It is frontmatter, so adding it
  does not touch `statement_sha`. The existing convention of citing the Lean
  module under `referees:` (the kernel as referee, status `refereed`) stays;
  `lean:` adds the exact theorem name. A formalization is not a new card: the
  card is the statement, and the Lean theorem is one more proof of it.
- `INDEX.md` has a `lean` column, `FRONTIER.md` a *Formalized* section
  (proved / partial / defined, with the parts), and the graphs mark the nodes
  (`[Lean]`, `[Lean partial]`; double border in `graph.dot`).

## Rules

1. **Statements are immutable.** `build.py` seals `## Statement` on first build
   and errors if it changes. To fix a statement: set `status: deprecated`,
   `superseded_by: S0xxx`, create the new card. Everything else on the card may
   be appended to.
2. **Search before you state.** Search the object index of each definition the
   statement involves (`OBJECTS.md` lists them), the shortest first; refuted
   and deprecated cards are in it. `INDEX.md` and a search of `cards/` are the
   fallback for an object with no definition card yet. Reuse an existing card
   (cite it in `uses`) rather than restating. A statement that other proofs `use` is the ledger's citation.
3. **Every proved claim names its dependencies.** `uses` lists the cards the
   proof invokes, including definitions. If the proof needs something not yet in
   the ledger, add it as a `stated` card first (that is how a proof sketch spawns
   subproblems) and use it.
4. **Status is earned, not declared.** `proved` needs a `proofs` pointer;
   `refereed` needs a `referees` pointer written by someone other than the
   prover. The builder refuses otherwise.
5. **Refutations are kept.** A refuted card stays, with the counterexample in
   `Evidence`, so nobody re-proves it.
6. **One claim per card.** A card with "and" in the statement usually wants to
   be two cards; dependencies become unmanageable otherwise.
7. **Generated files are never edited.** Rebuild instead.
8. **Only referenced files live in the repository.** A file under `attacks/`
   stays only while a card reaches it: as a `proofs`/`referees` pointer, as an
   exact file path named in a card body, as the round's `00-brief.md` or
   `README.md`, or as a local import of a cited script. Everything else is
   removed at round close (first applied 2026-10-27: 7,310 files, 430 MB).
   New pointers are file-valued, never directories; a computation card cites
   a script, a log and a witness of modest size, and raw output lives
   outside this repository.

## Rounds

For a new attack round, the brief hands each agent a block of ids (agent 1:
S0100–S0119, agent 2: S0120–S0139, ...) so parallel work cannot collide. An
agent's deliverable is:

- new cards (`stated` for what it conjectures, `proved` for what it proves, with
  `proofs` pointing at its route file in `attacks/roundNN/`);
- for existing cards it settles: append to `Evidence`/`History`, set
  `status: proved`, add the pointer. Never touch `## Statement`;
- for open cards it attacked and did not settle: one attempt line per method
  it tried (see Attempts), in its report when it cannot edit the ledger. The
  coordinator adds them as attempt files at merge, and a round is not closed
  while a card it attacked has no line from it.

Referees read a card's Statement + proof pointer and write
`attacks/roundNN/NN-referee-MM.md`; on Correct they add it to `referees:` and set
`refereed`; on Wrong they set `refuted` (or `deprecated` if the statement, not
the proof, is at fault) and write the counterexample into `Evidence`.

The coordinator runs `uv run python ledger/build.py` at the end and reads
`FRONTIER.md`: errors first, then tainted chains, then the weights and the
ready-to-attack list, which are the input for the next brief.

## Sharing with a collaborator

`uv run python ledger/build.py --handoff ledger/handoff` writes a self-contained
folder: the whole ledger, plus every file cited as proof or referee report by a
card in the dependency cone of the open (non-parked) frontier, plus the briefs
of the rounds involved and the paper PDFs, with paths preserved, and a
`HANDOFF.md` giving the reading order. Zip that folder; nothing else is needed
to start from the frontier. It is git-ignored; regenerate it when the frontier
moves. Tell the recipient: **cards outrank PDFs** (the Dicke draft still
contains statements the ledger marks refuted or tainted).

## Backfill policy

Started 2026-10-02 with a seed of ~25 cards (T-count spine, W state, Dicke
error). Rounds 1–24 are **not** backfilled wholesale; a result from an old round
gets a card when something new `uses` it, at which point its proof pointer is
re-read (the "re-verify every Proved label" rule from `attacks/README.md`).

## Lineage

- Prove2Me (Peng et al., arXiv 2608.28433): immutable theorem cards with
  DESCRIPTION / PREAMBLE / FORMAL STATEMENT, statement–proof separation, the
  DAG as shared state, verified iff all imported lemmas verified, deprecate
  instead of edit, natural-language search before stating.
- `leanblueprint` (Massot): `\uses{}` edges and status-coloured dependency graph.
- Anthropic, "Formalizing Fermat's Last Theorem" (Sept 2026): the DAG "was
  particularly helpful for mitigating memory degradation and allowing multiple
  agents to work in parallel."
