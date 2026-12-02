# Autonomous claim: are bilinear rank methods bounded? (S42005)

Status: settled, run 14, 2026-12-02. S42005 answered (finite) by S42006, refereed Correct in `03-referee-S42006.md`; S42007 stated. Pull request 14 marked ready.

## Card and why

[[S42005]]: for linear $\Phi$ on $\mathbb C^N\otimes\mathbb C^N$, is $R_2/C_2$ bounded, where $R_2=\max_\psi\mathrm{rank}\,\Phi(\psi\otimes\psi)$ and $C_2=\max_{s,s'}\mathrm{rank}\,\Phi(s\otimes s')$ over stabilizer states?

Exploratory, in the sense of `AGENT-BRIEF.md`. The link to the goal [[S41800]]: a family with $R_2/C_2$ growing on $T^{\otimes n}$ gives $\chi(T^{\otimes n})^2\ge R_2/C_2$, and with a flat spectrum the Frobenius argument of [[S42000]] carries it to fixed error. A bounded ratio would instead extend the barrier [[S42002]] to degree two. Either outcome is a card. The mechanism is a hypothesis, not a proof.

Chosen because it is the first question [[S42002]] leaves open, and because the reason the degree-one proof fails is specific: products of stabilizer states are a 2-design in each factor only, and two mixed marginals are uncontrolled (`attacks/auto-S41800-literature-watch/08-degree-k-note.md`).

## Method

Two fresh-context agents, neither told which answer is expected.
- `01-barrier.md`: try to prove a bound on $R_2/C_2$, or on a natural subclass, and say exactly where the argument needs more than the factorwise 2-design property.
- `02-construction.md`: try to build maps with $C_2$ small and $R_2$ large, starting from maps that are far from a product across the two copies.

## Ids

Block S42000 to S42039 (reserved in pull request 13). S42005 is the question. Next free: S42006.

## Branch

`auto/S42005-bilinear-rank-methods`, stacked on the branch of pull request 13, because the question refers to S42002, which is not on `main` yet.

## Log

- 2026-12-02 stated S42005; opened the draft claim (pull request 14); launched the two agents.
- 2026-12-02 both agents finished, independently and in agreement: the question is answered, $R_2<4C_2$, by applying S42002 to one slot at a time; for degree $k$ the ratio is below $2^k$ and the ordered count certifies at most rank $2$. The hypothesis behind this claim, a growing degree-two ratio as a route to S41800, is false.
- 2026-12-02 carded the theorem as [[S42006]] (`proved`) and the one surviving question, the symmetric count, as [[S42007]] (`stated`). Corrected what the agents found wrong: the Description of S42005, `08-degree-k-note.md`, and the Scope of S42002. Added a `barrier` Attempts line to S41800 and a `partial` one to S42005. Sent S42006 to a fresh-context referee. Next free id: S42008.
- The coordinator checked the slot-by-slot proof itself (it is five lines, in the Description of S42006) and took the rest of the two notes from the agents' hand-backs.
