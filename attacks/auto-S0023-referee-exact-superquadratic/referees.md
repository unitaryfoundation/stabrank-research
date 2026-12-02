# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s0023

## Referee report: S0023

Card: [[S0023]], "Superquadratic exact stabilizer rank of T powers" (kind theorem, status proved, `uses: [S0001, S41570, S41571]`). Referee: fresh-context subagent, 2026-12-02, worktree branch `auto/S0023-referee-exact-superquadratic`.

### What I read

- `ledger/cards/S0023-Conj-superquadratic.md`: Statement, Description, Evidence, Attempts, History, and the card's git history. The frontmatter changed on 2026-11-27 (commit a6630781: kind conjecture to theorem, status stated to proved, priority goal to normal, new title, `uses`, `related`, `tags`, and `proofs`). The Statement text is the one sealed at creation on 2026-10-02: the sha256 of the whitespace-normalized Statement, first sixteen hex digits, is 30c19d5756a6b82a, as recorded.
- `ledger/README.md`: A card, Statuses, Effective status, Reductions between open statements, Rules.
- The `uses` cards [[S0001]] ($\chi$ and $|T\rangle$), [[S41570]] ($c_T>0$, refereed), and [[S41571]] ($c_T>0$ implies the exact power bound, refereed), and the definition card [[S0300]] ($c_T$ as a limit that equals an infimum).
- `attacks/auto-S41569-referee-liu-zhou-chain/04-referee-S41570.md` and `05-referee-S41571.md`.
- The in-repository proof pointer `attacks/round65-exponent/liu-zhou-source-check.md`.
- For context: [[S41800]] (the fixed-error goal), [[S41810]], [[S0040]] (definition of $\chi_\delta$), [[S0006]], [[S0045]], [[S0354]], [[S42165]], lines 6 to 8 of `attacks/00-brief.md`, the S0023 rows of `ledger/INDEX.md` and `ledger/FRONTIER.md`, and the status checks in `ledger/build.py` (a conjecture or question cannot carry status proved, and `https://` proof pointers are accepted as external).
- Not read: the external PDF at hexagonmath.org, as instructed.

### 1. What the Statement asserts

The sealed Statement reads: "There is $\epsilon>0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$ (exact stabilizer rank); the approximate version asks the same for $\chi_\delta(T^{\otimes n})$ at some fixed $\delta>0$."

First clause, in quantifier form: there exist $\epsilon>0$ and an integer $n_0$ such that $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for every integer $n\ge n_0$, where $\chi$ is the exact stabilizer rank of [[S0001]] and $T^{\otimes n}$ is the $n$-fold tensor power of the magic state defined there.

Second clause: its grammatical subject is "the approximate version" and its verb is "asks". It reports what a question asks. It does not say that the bound holds for $\chi_\delta$, that it is proved, or that it is equivalent to the first clause. The only proposition in the sentence with a mathematical truth value is the first clause. A proof of the second clause is not something a referee can demand, because the clause does not state a mathematical claim. I read the Statement as one assertion (the exact bound) followed by a description of a variant question. This is the reading the Description and the 2026-11-27 History line give, and the wording supports it.

The counter-reading deserves a sentence. When the card was created its kind was conjecture and its priority was goal, and line 8 of `attacks/00-brief.md` posed the goal as the exact bound "(or $\chi_\delta$ for some range of $\delta$)". For a conjecture card the Statement is the question posed, and a reader of the 2026-10-02 card would have taken both questions as the goal. Turning the card into a theorem with status proved changes what "the Statement is established" means, and the sealed text was not written with that in mind. The project's reading is legitimate all the same, for two reasons. The sealed text says "asks", not "holds", so nothing asserted in it is left unproved. The unsealed fields a reader meets first all disclose the scope: the title says "exact", the Description names the separate goal [[S41800]] (whose Statement is the $\chi_\delta$ bound with constants $0<\delta<1$ and $\epsilon>0$, matching "at some fixed $\delta>0$"), and the History records the split. The alternative under rule 1, deprecating S0023 into one theorem card and one conjecture card, was available and not taken. That is a remark (section 4), not a gap.

### 2. The first clause follows from S41570 and S41571

The Statements as written:

- [[S41570]]: $c_T>0$ ([[S0300]]). Equivalently, there is $c>0$ with $\chi(T^{\otimes n})\ge2^{cn}$ for every $n\ge1$.
- [[S41571]]: If $c_T>0$ ([[S41570]]), then for every $\epsilon>0$ there is $n_0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all $n\ge n_0$.
- [[S0300]]: $c_T=\lim_m m^{-1}\log_2\chi(T^{\otimes m})$, and the limit exists and equals $\inf_{m\ge1}m^{-1}\log_2\chi(T^{\otimes m})$ (Fekete).

Derivation. By [[S41570]], $c_T>0$. This is word for word the hypothesis of [[S41571]], so for every $\epsilon>0$ there is $n_0(\epsilon)$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all $n\ge n_0(\epsilon)$. Fix one value, say $\epsilon=1$. Then $\epsilon$ and $n_0(\epsilon)$ witness the first clause of S0023.

Quantifier order. S0023 asserts $\exists\epsilon>0\,\exists n_0\,\forall n\ge n_0$. The conclusion of [[S41571]] is $\forall\epsilon>0\,\exists n_0\,\forall n\ge n_0$, which is stronger and gives S0023 by instantiating $\epsilon$. The threshold may depend on $\epsilon$ in both. "For all large $n$" and "there is $n_0$ with ... for all $n\ge n_0$" are the same condition. The exponent is $2+\epsilon$ in both cards, over the same $\chi$ ([[S0001]]) and the same $T^{\otimes n}$.

The meaning of $c_T>0$. S0023 does not mention $c_T$, so I checked that the hypothesis handed from [[S41570]] to [[S41571]] is the finite-$n$ statement one expects. Write $a_m=\log_2\chi(T^{\otimes m})$. Then $a_m\ge0$, and $a_{m+k}\le a_m+a_k$ because tensoring an $r$-term stabilizer decomposition of $T^{\otimes m}$ with an $s$-term one of $T^{\otimes k}$ gives an $rs$-term stabilizer decomposition of $T^{\otimes(m+k)}$, a tensor product of stabilizer states being a stabilizer state. Fekete's lemma for subadditive sequences gives $\lim_m a_m/m=\inf_m a_m/m$, which is the infimum clause of [[S0300]]. I verified this rather than rely on the definition card. Hence $c_T>0$ gives $\chi(T^{\otimes n})\ge2^{c_Tn}$ for every $n\ge1$ (take $c=c_T$), and conversely $\chi(T^{\otimes n})\ge2^{cn}$ for every $n\ge1$ with $c>0$ gives $\inf_na_n/n\ge c$, so $c_T\ge c>0$. The two forms in [[S41570]] are equivalent and either one is the hypothesis of [[S41571]]. S0023 needs only the forward direction, and in fact only the syntactic match between the conclusion of [[S41570]] and the hypothesis of [[S41571]].

The step inside [[S41571]] is that card's own content, refereed Correct in `05-referee-S41571.md`. I re-derived it: for $n\ge2$, $2^{c_Tn}\ge n^{2+\epsilon}$ is equivalent to $n/\log_2n\ge(2+\epsilon)/c_T$, and since $n/\log_2n\to\infty$ there is $n_0$ beyond which it holds. The monotonicity of $n/\log_2n$ used in that referee file is not needed. Nothing further enters.

### 3. `uses` and the proof pointers

`uses: [S0001, S41570, S41571]`. The step in section 2 invokes [[S41570]] as a fact, [[S41571]] as an implication, and [[S0001]] for the symbols in the Statement. It does not invoke [[S0300]] directly: the hypothesis of [[S41571]] and the conclusion of [[S41570]] are the same proposition, and [[S0300]] is reached through both. No `uses` entry is open. [[S0001]] is a definition, and [[S41570]] and [[S41571]] are refereed. The card is not conditional on any stated or claimed card. In the generated `INDEX.md` of this worktree (built at commit b029a11c) [[S41570]] shows effective status proved rather than refereed, with [[S42165]] as its weakest link, and the card file of [[S42165]] now carries status refereed. In either reading the cone below S0023 holds no open card, and the effective status of S0023 is proved.

The second clause names $\chi_\delta$, whose definition card [[S0040]] is not in `uses`. Since the clause is descriptive this does not touch the proof. It only affects which object index lists the card.

In-repository pointer `attacks/round65-exponent/liu-zhou-source-check.md`: present. Its paragraph "From the three inputs to the exponent" ends with "The infimum characterization in [[S0300]] gives [[S41570]] for every $n$, and [[S41571]] yields the exact superquadratic bound in [[S0023]]", and its last paragraph says the fixed-error version of S0023 "remains a separate question". The pointer states the step the card needs and its scope. It does not write the corollary out. The two-line argument is in the Description of [[S41571]] (refereed), and in one sentence in the Description of S0023. For a step of this size that is enough, by the README's own allowance for a two-line combination of carded results with the proof in the Description.

External pointer `https://hexagonmath.org/pdf/2611.01073v1`: not read. It is the source of the content of [[S41570]] and is already the proof pointer of [[S41570]] and [[S41565]]. The proof of S0023 is carried by [[S41570]] and [[S41571]] alone, and the PDF entry is redundant for this card. The builder accepts `https://` pointers as external, so the entry is not an error.

### 4. Title, kind, Statement, Description

- The file name and wikilink slug `S0023-Conj-superquadratic` say "Conj" while the kind is theorem and the status proved. The same pattern holds for [[S41570]] (`S41570-Conj-...`, theorem, refereed) and the OAI26 cards [[S41562]] to [[S41565]], so it is the project's practice when a conjecture card is settled in place, and renaming the file would break every `[[S0023-Conj-superquadratic|S0023]]` link in the generated files. Cosmetic.
- The title "Superquadratic exact stabilizer rank of T powers" is accurate for the first clause, and "exact" is the reader's first signal of the scope.
- Kind theorem with status proved is consistent with the builder's rule that a conjecture cannot be proved. The Statement was not touched.
- In the Description, "For every fixed $\epsilon>0$ and sufficiently large $n$, $c_Tn\ge(2+\epsilon)\log_2n$, so [[S41571]] yields the stated power bound" restates the internal step of the proof of [[S41571]] before citing [[S41571]], which as a statement needs only $c_T>0$. Redundant, not wrong.
- The settlement left the two-clause Statement in place, which rule 6 (one claim per card) discourages, and the second clause is now a pointer to a question that lives on [[S41800]]. A reader who sees only the sealed Statement and the status proved could take the $\chi_\delta$ question as settled. The title, the Description, and the History line "Exact assertion settled" counter this. Deprecation into two cards would have removed the ambiguity.
- Four Attempts entries on the card (`02-approximate-rank`, `03-error-reduction-and-approximate-goal`, `11-rank-reducing-instruments`, `13-adversary`) concern $\chi_\delta$ and are duplicated on [[S41800]]. The History says they stay as record. Fine.
- `date: 2026-09-05` against the History line "2026-10-02 card created (seed)". The seed cards share this. Not misleading.
- Reduction cards such as [[S0354]] and [[S0623]] still list `concludes: [S0023]`. The Weights section follows chains from open cards to goal cards, and S0023 is now neither, so these carry no weight. Nothing to do.

### Reservations

- The verdict covers the card's own step given [[S41570]] and [[S41571]], as the brief asks. The mathematical weight of the result sits below [[S41570]]: [[S41565]] and the three OAI26 statements [[S41562]], [[S41563]], and [[S41564]], which rest on an external preprint and, through [[S41562]], on [[S42165]]. Those cards carry their own referee files, which I did not re-examine. If any of them falls, the builder marks S0023 tainted with no change to S0023 itself.
- My reading of the second clause as descriptive rests on the word "asks". A reader who holds that a conjecture card's Statement lists everything the conjecture wanted will disagree, and for that reader the card is proved in a narrower sense than its sealed text suggests. The unsealed fields disclose the scope, and short of deprecation the ledger has no way to change the sealed text.

### What I did not check

- The external PDF (Liu and Zhou, Theorem 1).
- The cards [[S41565]], [[S41569]], [[S41562]] to [[S41564]], [[S41566]] to [[S41568]], [[S42165]], and [[S0307]], and their referee files, beyond reading `04-referee-S41570.md` and `05-referee-S41571.md`.
- The Lean sources named in the Evidence of [[S41570]].
- I did not run `ledger/build.py`, since it rewrites generated files. The effective statuses quoted above are from the committed `INDEX.md` and the card files.

Verdict: Correct
