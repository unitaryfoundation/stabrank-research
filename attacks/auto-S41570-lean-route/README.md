# Autonomous run: does a Lean proof put $c_T>0$ on checked ground?

Status: report written; one Evidence pointer added to S41570; no status changed (run 9, 2026-12-02).

## Card and why

[[S41570]] ($c_T>0$, exponential exact stabilizer rank of $T$ powers) is the result on which the settled exact goal [[S0023]] and the exponent goal [[S41810]] stand. In the ledger it is `proved` with no referee, and it rests on three statements of the OpenAI preprint "Euclidean geometry in the asymptotic spectrum of tensors" ([[S41562]], [[S41563]], [[S41564]]) that were source-checked for their wording and never refereed for their proofs.

Run 6 found the repository `github.com/jackryan225/exponential-stabilizer-rank`, which claims a Lean 4 proof that $\chi(\psi^{\otimes n})\ge2^{c_\psi n}$ for every non-stabilizer qubit vector $\psi$, from a single hypothesis (`MatrixSpectralPlane`, a statement of the same preprint that OpenAI has formalised), without the tripartite normal form and without the extension and midpoint statements. If the claim is what it says, [[S41570]] gets a second proof whose only unverified input is machine-checked upstream.

## Method

No Lean can be built here. A reading agent fetches the repository's statement files and informal paper and reports: the exact Lean statement of the main theorem and of the hypothesis; whether the Lean definitions of stabilizer state and stabilizer rank agree with [[S0001]]; how the hypothesis relates to [[S41562]]; and the mathematical argument, refereed as mathematics. The outcome is a report, and at most a `stated` literature card with the limits of the check written on it. No status in the ledger changes on the strength of a README.

## Deviations from `AGENT-BRIEF.md` in this run

- No shell commands: no draft claim, no listing of open pull requests, no build. Runs 2 to 8 are still uncommitted on local `main`.

## Log

- 2026-12-02 launched the reading agent.
- 2026-12-02 the agent wrote `01-lean-route-report.md` (about 70 fetches; its fetch tool returns digests, so Lean signatures are as relayed, and it could not find the file defining the structure behind the hypothesis). The coordinator took the summary from the agent's hand-back and did not re-read the sources.

## What the reading found

1. **The statement is the right one.** The main Lean theorem says: for every non-stabilizer $\psi$ on finitely many qubits there is $c>0$ such that every decomposition of $\psi^{\otimes n}$ into $J$ stabilizer vectors has $J\ge2^{cn}$, for all $n$. Stabilizer vectors are the closure of multiples of $|0\cdots0\rangle$ under $H$, $S$, CNOT, with a proved normal form. This matches [[S0001]] and, for $T$, [[S41570]].
2. **Run 6 overstated the gain.** The route does not avoid the extension and midpoint steps ([[S41563]], [[S41564]]). It uses both; they are proved inside the build from 867 vendored OpenAI files. Only the planar prices ([[S41562]], in a stronger form: all fields, all finite configurations, convexity) are a hypothesis, and a second build discharges that too from OpenAI's library. So it is the Liu–Zhou argument with every input inside one Lean development, not a route with fewer inputs. `01-findings.md` of the literature-watch run is corrected accordingly.
3. **One real simplification.** The tripartite normal form ([[S41567]]) is not needed: stabilizer tables in number-on-forehead form cost at most their bit count by a direct argument, which the agent checked on paper.
4. **Not verified by anyone here.** No build reproduced. OpenAI's catalogue marks its formalisation as review status unchecked. The repository's reviews are by AI models. The agent did not check the extension theorem, a rectangular matrix-multiplication fact behind the betweenness step, or the CAT(0) theorems.
5. **No explicit exponent.** The paper's formula gives at best about $1.5\times10^{-5}$, far below the ledger's $0.01346$. Nothing for [[S41810]].
6. **Strength of the input.** In OpenAI's own development the hypothesis sits beside a lower bound $\omega\ge3/\sqrt2$ on the exponent of matrix multiplication, and their documentation states $\omega=9/4$. Together with the checked part it gives a three-party tensor whose asymptotic rank exceeds its local dimension (already noted in the ledger as [[S41572]]). So [[S41570]], the settled exact goal [[S0023]] and the baseline of [[S41810]] all depend on a claim of that strength. This is a dependency to keep in view, not a finding that anything is wrong.

## Suggested follow-up, not done

- A reduction card "planar prices imply $c_\psi>0$ for every non-stabilizer $\psi$" with `assumes: [S41562]` would record the Lean route in the graph. It should wait until someone has reproduced the build or read the statement files directly.
- The elementary replacement for [[S41567]] could be carded and refereed on its own; it would remove the Bravyi–Fattal–Gottesman dependency from [[S41568]].
