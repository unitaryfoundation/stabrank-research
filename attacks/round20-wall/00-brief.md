# Round 20 brief: attack the four-term wall (pure math, 2026-09-19)

**Rule (user): no computation at all.** Run commands only to read repo files and to append to your own report.

**IMPORTANT (practical):** agents in round 19 crashed when a single response exceeded the 64k output-token limit. Create your report file immediately with a title and plan. Then **append in small pieces (at most about 60 lines per append)** after each step. Keep every response short and split long derivations over several steps.

## The target

Round 19 (`attacks/round19-pure/README.md`, synthesis at the end; details in `09-descent-cap.md`) proved the following for heterogeneous identities $T^{\otimes n}=\sum_{j=1}^kF_j(T^{\otimes m_j})$, where the $F_j$ are stabilizer maps and the savings are $d_j=n-m_j$. Framework: `attacks/round18-pure/README.md`.
- **Descent:** any term can be deleted; this gives an identity at $n-2$ with the other savings lowered by 2. Rounds 18/19, routes 03, 05, 09.
- **Criterion:** if the sorted savings satisfy $d_{(t)}\ge2t-1$ for all $t$, the pattern is impossible. This is exactly the reach of descent.
- **QPG ($\alpha=\log_23/4$) is optimal among identities with $\le3$ terms**, and among identities with all savings $\le5$.
- **The wall.** The 4-term cap is *equivalent* to ruling out, at every $n$, exactly two patterns:
  - $\{4,5,6,6\}$, rate about $0.388$;
  - $\{5,5,5,6\}$, rate about $0.383$.

  Both beat QPG. The savings-$\le6$ cap additionally needs $\{6,6,6,6,6\}$. $\{6,6,6,6\}$ (rate $1/3$) is also beyond descent.
- **Every descendant of these patterns exists** (they lie below $\{4,4,4\}$, which QPG realises). So descent alone can never decide them.
- This is round 16's Theorem U wall: a full optimality proof is equivalent to an exponential lower bound. But a *4-term* cap is a restricted statement and need not be that hard.

**Upward closure.** An identity at $n$ gives one at every $n'\ge n$ with the same pattern: tensor with $T^{\otimes(n'-n)}$. So "at every $n$" means "at any $n$".

**Goal of this round:** a new invariant or argument beyond single descent that kills $\{4,5,6,6\}$ and $\{5,5,5,6\}$ (and ideally $\{6,6,6,6\}$). Or, if the math points the other way, a construction of one of them. That would beat QPG and would be a breakthrough; verify it amplitude by amplitude.

## Tools available (cite; re-check what you rely on)

- Projection bound: $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(n-2)$ for $Q\notin\{I,Z^{\otimes n}\}$.
- Singlet and $XX$ gadgets.
- Galois span lemma; pencil theorem; $\chi(T^{\otimes n})\ge c_{n+1}$.
- Labels $\lambda_j=-a_j/b_j$; descent maps labels by $\lambda\mapsto\lambda$ or $i/\lambda$ (round 19 route 03).
- Unit accounting and $\nu(T^{\otimes7})=6$ (the latter is computer-derived; say so if you use it).
- Sign separation; multi-kill; spread cap (round 19 route 11).
- $D_2=4$, $D_3=6$ (round 19 route 10).
- Unit pairing and the $\mu_8$ lift (round 19 route 01).
- Round 19 route 02's structural facts for A2 $=\{4,5,6,6\}$ at $n=7$.

## Report

`attacks/round20-wall/NN-slug.md`. Use dated entries and label every claim **Proved** / **Sketch** / **Heuristic** / **Conjecture**. Be adversarial with yourself. Math in LaTeX (`$...$`, `\lvert` in tables). End with **Verdict** and confidence. Final message at most 250 words.
