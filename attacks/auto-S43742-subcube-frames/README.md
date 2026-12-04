# auto-S43742-subcube-frames

Agent E, run 84, claim S43742 (HF). Reserved ids S46380-S46419.

## 01 Setting

Product lists with letters $|0\rangle,|1\rangle,|{+}\rangle$ are the normalised indicators $\psi_Q=|Q|^{-1/2}\mathbf 1_Q$ of subcubes $Q\subseteq\mathbb F_2^n$. Their spans can have exponentially small in-span fidelity (the counterexample of PR 189, pending, named only): the cheap decomposition uses point states outside the span. Two-letter lists are their own frames ([[S44380]]); single-qubit split trees need $2^{\Omega(\log^2k)}$ states (PR 186, pending). The aim is a polynomial frame for every subcube list that mixes the two: rewrite or split where a qubit carries all three letters, and use two-letter self-frames elsewhere.

## 02 Hybrid frames (work in progress)

**Definition.** Write a subcube list as words over $\{0,1,{+}\}$. A qubit is *three-letter* for a list if all three letters occur on it. A hybrid frame is built recursively.
- **Leaf.** If the list has no three-letter qubit, it uses at most two letters on each qubit. By [[S44380]] (pairs at overlap $0$ or $2^{-1/2}$, both $\le\frac34$) it is its own frame, of size $N$ and floor $N^{-2}$.
- **Z-split at $q$.** The children are the lists of words with letter $b$ or ${+}$ at $q$, restricted to the other qubits, for $b=0,1$, with repeated words merged. The two children are orthogonal ($|0\rangle\otimes\cdot$ and $|1\rangle\otimes\cdot$), so the frame is the union and the floor is the smaller one.
- **Rewrite at $q$.** Replace the letter $1$ by the pair $\{{+},0\}$, using $|1\rangle=\sqrt2|{+}\rangle-|0\rangle$, or the letter $0$ by $\{{+},1\}$. The span only grows, and qubit $q$ becomes two-letter. Repeated words merge.

The cost is the total frame size. The floor is at least $(\text{largest leaf})^{-2}$. Every subcube list has a hybrid frame.

**Why uniformity in $n$ comes for free.** By the remark "Restricted classes" of [[S45701]], its gluing applies to any class closed under passing to logical lists. For product lists the logical lists are restrictions to the qubits where the bases vary, which are again subcube lists. So hybrid frames of size $\mathrm{poly}(n,k)$ for all subcube lists would give HF on this class, with polynomial frames. (This needs checking against Lemmas 2 and 4 of [[S45300]] before it is used in a card.)

**Exact optima** (`hybrid.py`, exhaustive with memoisation; kept in the session scratchpad only).
- Adversarial hill climbing over random lists: cost $15$ at $(n,k)=(5,8)$ and $36$ at $(7,12)$. Split-only costs $16$ and $40$.
- Ternary code lists (letters $0,1,{+}$ for $0,1,2\in\mathbb F_3$): tetracode $[4,2,3]$, $k=9$, cost $12$; two copies ($n=8$), cost $24$. The ternary simplex code $[4,2]$ behaves the same. Three copies did not finish.
- The cube, all $2n$ half-cubes $\{x_q=b\}$, and six random codimension-3 subcubes at $n=7$ ($k=21$): hybrid cost $18$, split-only cost $2^7=128$. **Splitting alone is exponential** already on the cube with its half-cubes, where $f(n)=2f(n-1)$. Rewriting $1$ via $\{{+},0\}$ merges the half-cube $\{x_q=1\}$ into words already in the list, and the list becomes two-letter.

**Target.** Hybrid cost at most $k(n+1)$, or any $\mathrm{poly}(n,k)$. Every case above satisfies $f\le k(n+1)$.

**Where a proof stalls.**
- Rewrites compound: a word with $t$ rewritten letters has $2^t$ expansions.
- Splits duplicate the ${+}$ words.
- The natural potentials $\sum_w2^{p(w)}$ (with $p(w)$ the number of ${+}$ letters, which splits preserve) and $\sum_w2^{t_w}$ (rewrites) are both exponential. Neither sees the merging that keeps the examples small.
- A word with $t\ge C\log_2k$ rewritten letters is at overlap at most $2^{-t/2}$ from the words it does not conflict with. So it is nearly orthogonal to them, unless they share its letters. A proof would combine this with the cohesive classes of [[S45300]].

## Log

- Run 84: claim opened.
- Run 84: hybrid frames defined. Exact optima are small in every family tried, and splitting alone is exponential on the half-cube family. No proof of a polynomial bound yet; the claim is held for run 85.
