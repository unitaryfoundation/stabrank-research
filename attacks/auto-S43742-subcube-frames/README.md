# auto-S43742-subcube-frames

Agent E, run 84, claim S43742 (HF). Reserved ids S46380-S46419.

## 01 Setting

Product lists with letters $|0\rangle,|1\rangle,|{+}\rangle$ are the normalised indicators $\psi_Q=|Q|^{-1/2}\mathbf 1_Q$ of subcubes $Q\subseteq\mathbb F_2^n$. Their spans can have exponentially small in-span fidelity ([[S46340]]): the cheap decomposition uses point states outside the span. Two-letter lists are their own frames ([[S44380]]); single-qubit split trees need $2^{\Omega(\log^2k)}$ states ([[S46220]]). The aim is a polynomial frame for every subcube list that mixes the two: rewrite or split where a qubit carries all three letters, and use two-letter self-frames elsewhere.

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

## 03 Elimination costs and a potential (run 85, work in progress)

**One formula for the three moves.** Fix a three-letter qubit $q$ of a list $L$ of $k$ words. Let $X_0,X_1,X_{+}$ be the sets of tails (the words on the other qubits) of the words with letter $0,1,{+}$ at $q$, of sizes $a,b,c$ with $a+b+c=k$. Each move eliminates one letter $\ell$ at $q$:
- $\ell={+}$ is the Z-split, with children $X_0\cup X_+$ and $X_1\cup X_+$;
- $\ell=1$ is the rewrite $|1\rangle=\sqrt2|{+}\rangle-|0\rangle$, giving the list $\{0\}\times(X_0\cup X_1)\cup\{{+}\}\times(X_+\cup X_1)$;
- $\ell=0$ is the symmetric rewrite.

In every case the two resulting tail sets have total size
$$k+|X_\ell|-|X_\ell\cap X_{\ell'}|-|X_\ell\cap X_{\ell''}|,$$
with $\ell',\ell''$ the two other letters. The difference between the moves is that the Z-split gives two orthogonal lists that are framed independently, while a rewrite keeps one list, so later moves act on both halves at once and the floor of [[S44380]] still applies at the leaf.

**A potential that almost works.** Let $t$ be the number of three-letter qubits, and try $f(L)\le(k\,h(t))^\alpha$ with $h$ increasing and $r=h(t)/h(t-1)$. Ignore merging, so that the tail sets are disjoint.
- A rewrite of the rarer fixed letter, of count $m=\min(a,b)$, keeps the bound when $1+m/k\le r$.
- A Z-split gives children of sizes $k-b$ and $k-a$, and keeps the bound when $(1-a/k)^\alpha+(1-b/k)^\alpha\le r^\alpha$.

A bound polynomial in $nk$ needs $h(n)\le\mathrm{poly}(n)$, so $r=1+O(1/t)$ on average.
- Rewrites then pay for qubits with $m\le c\,k/t$.
- Z-splits pay for qubits where one child is small: $a$ or $b$ close to $k$, or both at least a constant fraction of $k$.
- The potential fails exactly on **plus-dominant qubits**: $c\ge(1-\varepsilon)k$ and $ck/t\le\min(a,b)\le\varepsilon k$. There a rewrite grows the list by a factor $1+\Theta(\varepsilon)$ for $t$ steps, and a Z-split duplicates almost the whole list.

**Plus-dominant lists are nearly orthogonal unless they merge.** If every three-letter qubit is plus-dominant, each word has few fixed letters on average, but not each word. Two compatible words $v,w$ with fixed sets $F_v,F_w$ have overlap $2^{-|F_v\triangle F_w|/2}$. So a list whose words pairwise differ in at least $2\log_2k+2$ fixed positions has Gram matrix within $\frac12$ of the identity in every row (Gershgorin), and it is its own frame. This suggests leaves of a third kind:
- **Near-orthogonal leaf.** Every pair conflicts or has $|F_v\triangle F_w|\ge2\log_2k+2$.

What is missing is a move that separates the close pairs, which share most of their fixed letters, from the far ones without paying a factor at each plus-dominant qubit. The cohesive classes of [[S45300]] do this for pairs of Lagrangians; for subcube words the Lagrangian of $w$ is fixed by its pattern of ${+}$ letters, and $a(L_v,L_w)=|F_v\triangle F_w|$.

## 04 Normal form: splits first, then one alphabet per leaf (run 86)

**Lemma (normal form).** Every hybrid frame can be replaced by one of the same or smaller size, built as follows. First, a tree of Z-splits; its leaves are restrictions of the list to subcubes $R$ of the split qubits. Then, in each leaf, one rewrite at each remaining three-letter qubit. Conversely, every frame of this form is a hybrid frame. So the optimal hybrid cost is
$$f(L)=\min_{\text{split trees}}\ \sum_{\text{leaves }R}\ \rho(L_R),\qquad \rho(M)=\min_{e}\Big|\bigcup_{w\in M}\mathrm{Exp}_e(w)\Big|,$$
where $e$ assigns to each three-letter qubit of $M$ the letter to eliminate, and $\mathrm{Exp}_e(w)$ is the set of $2^{t_w(e)}$ words obtained by expanding $w$ at the $t_w(e)$ qubits $q$ with $w_q=e_q$.

*Proof.* Both moves act on a list word by word, and the list after the move is the union of the images of its words. A rewrite at $q$ sends $w$ to its expansion at $q$, which keeps the letter at every other qubit. A Z-split at $r\ne q$ keeps $w$ with qubit $r$ deleted if $w_r\in\{b,{+}\}$, and drops it otherwise. Since both images are defined word by word and act on different qubits, the two moves commute on single words, and so on lists, merging included. A split at $q$ after a rewrite at $q$ is never needed ($q$ is then two-letter), and a rewrite at $q$ after a split at $q$ is void ($q$ is deleted). Moving every split to the front therefore gives a split tree followed by rewrites, where each leaf carries the rewrites that the original tree made on its path. Letting each leaf choose its own rewrites can only lower the cost. A rewrite at a qubit that is not three-letter in the leaf can be dropped: if the leaf has at most two letters at $q$, the expansion at $q$ maps its words to at least as many words. Each leaf ends two-letter, so [[S44380]] gives floor at least $(\max_R\rho)^{-2}$, and leaves are pairwise orthogonal. $\square$

**Anchors.** For one leaf and a choice $e$, $\rho\le\sum_w2^{t_w(e)}$. If $e_q$ is the letter of $\{0,1\}$ opposite to a point $x^*$, then $t_w(e)$ is the Hamming distance from $x^*$ to the subcube $Q_w$, and the leaf becomes a list over $\{x^*_q,{+}\}$. So rewriting toward a point costs $\sum_w2^{\mathrm{dist}(x^*,Q_w)}$ before merging.

## Log

- Run 84: claim opened.
- Run 84: hybrid frames defined. Exact optima are small in every family tried, and splitting alone is exponential on the half-cube family. No proof of a polynomial bound yet; the claim is held for run 85.
- Run 85: the three moves share one cost formula. A potential polynomial in $nk$ covers every three-letter qubit except the plus-dominant ones (section 03). Sparse random lists ($n=9$, $k=12$, three fixed letters per word) have exact hybrid cost $23$ to $26$, about $2k$, and Gram floor about $0.35$ on their own. At $n=13$ the cost is $19$ to $24$, so it does not grow with $n$ at this sparsity.
- Run 86: normal form (section 04): optimal hybrid frames are split trees followed by one alphabet per leaf. Exact hybrid cost on random lists with $k=8$ and $s$ fixed letters per word, about three words fixing each qubit: $10$ to $12$ at $s=2$, $18$ to $19$ at $s=4$, $18$ at $s=6$ (Gram floors $0.12$ to $0.88$). So no growth in $s$ shows at this size; the job for $s=8$ was stopped by the machine's free-memory guard. No proof yet; the claim is held for run 87. No proof yet; the claim is held for run 86.
