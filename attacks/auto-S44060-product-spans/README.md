# auto-S44060-product-spans

Agent E, run 108, claim S44060 (SYN_16) on spans of product stabilizer states. Reserved ids S47220-S47259.

## 01 Claim

**Card.** [[S44060]] (Conj SYN_16). Every stabilizer span of dimension $d\ge d_0$ has one of three certificates:
- (a) a frame inside it with $|B|\le d^{16}\lambda^+$;
- (b) a stabilizer code hull of dimension $2^D$ with $\xi^D\le d^{16}$;
- (c) a syndrome split over an abelian Pauli group with $\sum_\sigma(\dim P_\sigma W)^{16}\le d^{16}$.

By [[S44061]], SYN_C gives capture exponent at most $C$, and the chain continues CAP_16 → CAP_poly → TE → [[S41800]].

**Why this class.** Product stabilizer spans are closed under single-qubit Pauli projections: $\Pi_\pm$ of a product word is a product word or zero. So for this class, a certificate for every member gives SYN_C, and hence polynomial capture of $T^{\otimes n}$, by the induction of S44061. What is known:
- Two-letter product lists are their own polynomial frames, with exponent $\log_2(2+\sqrt2)$ ([[S44460]], [[S44660]]); this is certificate (a).
- The three-letter span [[S46340]] fails (a) but has a one-Pauli split (c) ([[S47061]], defect criterion [[S47062]]).
- Frames for general product lists are only quasi-polynomial ([[S44100]]). Polynomial frames are blocked by a dominant letter with a dependent third letter (S43742 attempts).

Polynomial capture for all product spans is not carded anywhere as far as I can find: [[S43861]] and S44100 give quasi-polynomial bounds.

**Method.** Dichotomy at the qubit level. For a qubit $j$ and a Pauli $P\in\{X,Y,Z\}$ on it, the words whose letter at $j$ is the $\pm$ eigenstate of $P$ lie in $V_\pm(P_j)$. So $p\ge\dim\mathrm{span}\{\text{words with the }+\text{ letter}\}$, and likewise for $q$.
- If some $(j,P)$ has both $p,q\ge\varepsilon d$, the split is a degree-$C$ certificate for $C\ge C(\varepsilon)$.
- Otherwise every qubit has, in each basis, a rare eigenletter, so at most three common letters, one per basis. The aim is then to show that the span is close to a span with at most two independent common letters per qubit, plus a small part, and to build a frame there from S44460.

**Mechanism to the goals.** SYN_C on product spans would give CAP_poly on product spans, the base case of [[S42940]] that frames have not reached, by a certificate that tolerates ill-conditioning. Entangled spans are not touched. Exploratory within the S44060 chain.

## 02 Numerics and the T-weighted split (run 108, notes)

**Certificates found by an adversary** (`syn_prod.py`, scratchpad). It hill-climbs product lists with a dominant letter $+$ and rare letters drawn from $\{0,+i\}$, from $\{0,1,+i\}$, or from all five others, at $n=5$ to $8$ and $R\le20$. For each list it computes:
- the best single-qubit split exponent $C_{\rm split}$, the least $C$ with $d_+^C+d_-^C\le d^C$ over all $(j,P)$;
- the frame exponent of the list itself, $C_{\rm frame}=\log(|B|/\lambda^+)/\log d$.

The adversary maximises $\min(C_{\rm split},C_{\rm frame})$. The maximum found is $2.47$, and it falls with $n$ (to $1.92$ at $n=8$). No list resisted both certificates. At these sizes, however, $\log d$ is small, so this is weak evidence.

**The T-weighted single-qubit split (for capture, not SYN).** For a single-qubit Pauli $P_j$ with eigenstates $e_\pm$, and any stabilizer span $W$, $P_\pm W=e_\pm\otimes W'_\pm$ with $W'_\pm$ stabilizer spans on $n-1$ qubits. Since $\mathrm{cap}_W\le\mathrm{cap}_{P_+W}+\mathrm{cap}_{P_-W}$, writing $c(W)=\mathrm{cap}_W(T^{\otimes n})/F^n$ gives
$$c(W)\le\frac{|\langle e_+|T\rangle|^2}{F}\,c(W'_+)+\frac{|\langle e_-|T\rangle|^2}{F}\,c(W'_-).$$
The weights are:
- for $Z$: $(\theta,\theta)$, with $\theta=1/(2F)\approx0.586$;
- for $X$ and for $Y$: $(1,\kappa)$, with $\kappa=(1-F)/F\approx0.172$, because $|\langle{+}i|T\rangle|^2=F$ as well.

So, to induct a bound $c\le d^C$, a $Z$ split needs only $\theta(d_+^C+d_-^C)\le d^C$. Even with $d_+=d$ this holds once $d_-\le(1/\theta-1)^{1/C}d\approx(1-0.35/C)\,d$. An $X$ or $Y$ split needs $d_+^C+\kappa d_-^C\le d^C$. This is laxer than certificate (c) of SYN, which has weights $(1,1)$. It is the step pair of the S41673 lattice induction, extended to all six letters and to any stabilizer span split by a single-qubit Pauli.

**True capture on product spans** (`cap_prod.py`, scratchpad). The adversary hill-climbs $c(W)/d$ over product lists, either over $\{+,+i,0\}$ with $+$ dominant or over all six letters, at $n=6,8,10$ and $R\le24$. The maximum of $c/d$ is $0.47$, at $d=5$, and it falls with $d$, to $0.08$ to $0.18$ at $d=24$. Capture itself stays between $2$ and $4.4$ for $d\le24$. The worst lists are made almost entirely of the two high-fidelity letters $+$ and $+i$. So SA_T holds on product spans in these tests with a large margin, and capture looks closer to logarithmic in $d$ than to linear. The target is therefore CAP_poly on product spans, which is the S44060 chain's need, not the sharp constant.

**Where it can fail.** Product lists in which every qubit carries a dominant high-fidelity letter ($+$ or $+i$), with the other letters rare. Then a $Z$ split loses almost no dimension on either side and costs the factor $2\theta\approx1.17$, and an $X$ split keeps $d_+=d$. Two-letter qubits are handled by the frames of [[S44460]]. The open core is qubits with three letters that are dependent and rare, the same obstacle that the HF attempts on product lists hit.

## 03 A recursive capture certificate for product lists (run 109, notes)

**The certificate** (`rec_cert.py`, scratchpad). For a product list $\mathcal L$,
$$B(\mathcal L)=\min\Big(\mathrm{leaf}(\mathcal L),\ \min_{j,P}\big(w_+B(\mathcal L_+)+w_-B(\mathcal L_-)\big)\Big),\qquad B(\text{one word})=1 .$$
- The split runs over single-qubit Paulis $P$ at qubit $j$, with the weights of section 02. $\mathcal L_\pm$ are the rests of the words whose letter at $j$ is not the opposite eigenstate.
- The leaf is $\tilde R^{1+g_0}$. Here $\tilde R$ counts the distinct words after every letter outside the two most frequent letters at its qubit is rewritten as a combination of those two, so each rewrite doubles the word. Then [[S44460]] bounds $c$ by $\tilde R\cdot\tilde R^{g_0}$.
- Qubits that carry a single letter are dropped, at a factor of at most $1$.

By section 02 and $W\subseteq\mathrm{span}(\text{rewritten list})$, $c(W)\le B(\mathcal L)$ always (NORM-BASED). So $B\le Ad^C$ for all product lists would give CAP_poly on product spans.

**Numerics.**
- Random lists over three letters ($0,+,+i$), over rare letters, or over all six, at $n\le7$, $R\le20$: $\log B/\log d\le0.42$, and $B$ is within $10\%$ of the true $c$.
- Hill-climbed adversary seeded with disjoint heavy sets, stars and random lists, at $n\le8$, $R\le16$: $\log B/\log d\le0.52$ and $B/c\le1.32$.

The recursion is close to exact wherever it was tested. On a full $\{+,+i\}$ subcube, $Z$ splits alone give $(2\theta)^m=F^{-m}$, the exact capture.

**Why both parts are needed.** On $R$ pairwise disjoint heavy sets of $0$s on a $+$ background:
- Peeling one $0$ of $F_1$ by an $X$ split costs $\kappa$, because only word $1$ reaches the $-$ side. Peeling all of them gives $B\le1+\kappa\sum_i|F_i|$, which grows with $n$.
- $Z$ splits along $F_1$ give $\theta^fB+\frac{\theta}{1-\theta}B(\mathcal L\setminus w_1)$, a factor $\sqrt2$ per word, which is exponential in $R$.
- The leaf gives $R^{2.77}$, uniformly in $n$.

So a proof must charge rare letters to splits and dense two-letter structure to leaves. The difficult lists have, in every word, many rare letters spread over many qubits; each one costs $\kappa$ in a split and a factor $2$ in the leaf.

**Next.** Look for a potential that the best split lowers, for example $\Phi=\log\tilde R$ against $\log d$, or prove $B\le Ad^C$ for lists whose rare letters are bounded per qubit.

## Log

- Run 108: claim opened (PR 212). Two adversaries ran (section 02). There is no SYN failure among product lists ($\min(C_{\rm split},C_{\rm frame})\le2.47$), and capture is at most $0.47d$. I noted the T-weighted single-qubit split, with weights $(\theta,\theta)$ for $Z$ and $(1,\kappa)$ for $X$ and $Y$. Next: an induction for CAP_poly on product spans, combining weighted splits with the two-letter frames of S44460 as leaves. The case to handle is qubits with three dependent letters of which two are rare.
- Run 109: defined the recursive certificate $B$, which combines weighted splits with rewrite leaves (section 03). It is within a factor $1.32$ of the true capture on random and adversarial lists ($n\le8$). Neither part alone is uniform in $n$. No proof yet.
