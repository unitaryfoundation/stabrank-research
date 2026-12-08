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
- Random lists over three letters ($0,+,+i$), over rare letters, or over all six, at $n\le7$, $R\le20$: $\log B/\log d\le0.42$, and $B$ is within $10\%$ of the true $c$. (Wrong for lists over all six letters; corrected in section 05.)
- Hill-climbed adversary seeded with disjoint heavy sets, stars and random lists, at $n\le8$, $R\le16$: $\log B/\log d\le0.52$ and $B/c\le1.32$.

The recursion is close to exact wherever it was tested. On a full $\{+,+i\}$ subcube, $Z$ splits alone give $(2\theta)^m=F^{-m}$, the exact capture.

**Why both parts are needed.** On $R$ pairwise disjoint heavy sets of $0$s on a $+$ background:
- Peeling one $0$ of $F_1$ by an $X$ split costs $\kappa$, because only word $1$ reaches the $-$ side. Peeling all of them gives $B\le1+\kappa\sum_i|F_i|$, which grows with $n$.
- $Z$ splits along $F_1$ give $\theta^fB+\frac{\theta}{1-\theta}B(\mathcal L\setminus w_1)$, a factor $\sqrt2$ per word, which is exponential in $R$.
- The leaf gives $R^{2.77}$, uniformly in $n$.

So a proof must charge rare letters to splits and dense two-letter structure to leaves. The difficult lists have, in every word, many rare letters spread over many qubits; each one costs $\kappa$ in a split and a factor $2$ in the leaf.

**Next.** Look for a potential that the best split lowers, for example $\Phi=\log\tilde R$ against $\log d$, or prove $B\le Ad^C$ for lists whose rare letters are bounded per qubit.

## 04 Lists with no good split, and the remaining core (run 110, notes)

**Reduction to independent lists.** Every product span is spanned by an independent sublist, which is again a product list. So take $R=d$. A Pauli projection of an independent list is a product list whose dimension is at most its number of distinct rests, and it can be reduced again. Induct on $n$ with the hypothesis $c\le AR^C$.

**Lemma (structure of split-resistant qubits; proof below).** Let $n_\ell$ be the number of words with letter $\ell$ at qubit $j$, in an independent list of $R$ words. Words with an eigenletter of $P_j$ lie in that eigenspace and are independent, so they cut the other piece's dimension. Hence:
- the $Z$ split certifies $c\le AR^C$ if $\theta\big((R-n_1)^C+(R-n_0)^C\big)\le R^C$;
- the $X$ split certifies it if $(R-n_-)^C+\kappa(R-n_+)^C\le R^C$;
- the $Y$ split certifies it if $(R-n_{-i})^C+\kappa(R-n_{+i})^C\le R^C$.

If none of the three certifies at $j$, then $n_0,n_1<0.347R/C$ and $n_-,n_{-i}<0.189R/C$. So at least $R(1-1.07/C)$ words carry $+$ or $+i$ at $j$.

*Proof.* If the $Z$ test fails, then $(1-n_0/R)^C>1/\theta-1=1/\sqrt2$, because $(1-n_1/R)^C\le1$. Hence $n_0/R<1-2^{-1/(2C)}\le\ln2/(2C)<0.347/C$. The same holds for $n_1$. If the $X$ test fails, then $(1-n_-/R)^C>1-\kappa$, so $n_-/R<-\ln(1-\kappa)/C<0.189/C$. The same argument applies to $Y$. $\square$

So the core of CAP_poly on product spans is lists dominated by the two letters of fidelity $F$, namely $+$ and $+i$, with each other letter present on at most $O(R/C)$ words per qubit. On such lists a pure $\{+,+i\}$ list is a leaf ([[S44460]]). What remains is how the rare letters are distributed over the words.

**Obstruction for the certificate of section 03.** Take $R$ words over $\{+,+i\}$, and give each word $k$ rare letters $0$, at qubits private to that word ($n\ge kR$).
- The rewrite leaf costs $(R2^k)^{2.77}$.
- Peeling the rare letters by $X$ splits costs about $\kappa\,c(\text{the }+i\text{-words})$ for each of the $kR$ rare letters.

Both are superpolynomial when $k\gg\log R$, so $B$ need not be polynomial here. The true capture is small, though: each word has $c\le\theta^k$. Moreover a word with $k\ge(2+g_0)\log_2R+O(1)$ private rare letters is almost orthogonal to the span of the others, since $|\langle w,w'\rangle|\le2^{-k/2}$ and the rest has Gram floor $R^{-g_0}$. So the missing third move is gluing. Split the list into words with few rare letters, which are cheap to rewrite, and words with many, which are nearly orthogonal to everything else, and glue the two parts by Weyl's inequality. For lists over $0,1,+$ this is exactly the multi-alphabet gluing of [[S46381]]. Its HF use stalled on words close to several alphabets (S43742 attempts). Here the weighted splits may be able to remove those intermediate words.

**Next.** Add gluing as a third move in the certificate. Test the obstruction family at $n\approx16$ to $20$ with $R=4$ or $5$. Then try to prove that the three moves close.

## 05 Gluing, and frame leaves by the Schur product theorem (run 111, notes)

**Gluing (proved, NORM-BASED).** Let $W_1,W_2$ be subspaces with $\gamma=\|P_{W_1}P_{W_2}\|<1$. Then $c(W_1+W_2)\le\big(c(W_1)+c(W_2)\big)/(1-\gamma)$.

*Proof.* For $u=u_1+u_2$ with $u_i\in W_i$, $\|u\|^2\ge(1-\gamma)(\|u_1\|^2+\|u_2\|^2)$. So $\langle u,T\rangle\le\|P_1T\|\|u_1\|+\|P_2T\|\|u_2\|$, and Cauchy–Schwarz gives the claim. $\square$

For spanning lists of $W_1$ and $W_2$ with cross Gram $X$, $\gamma\le\|X\|_F/\sqrt{\lambda_1\lambda_2}$.

**Gluing tested** (`glue_cert.py`, scratchpad). The test family is the obstruction family of section 04, with $R=3,4,5$, $k=2,3,4$ and $n\le18$.
- $B$ of section 03 grows like $0.67\cdot2^{R/2}$: it is $1.9$, $2.7$ and $3.8$ for $R=3,4,5$, while $c\le1.6$. The cost comes from the $Z$ splits of section 03, a factor $\sqrt2$ per word, not from the rewrite and $X$ costs that section 04 predicted.
- Gluing a rewritten low-rare part $L_1$ to the words $H$ with at least $t$ rare letters never lowers $B$. On this family the partition is degenerate, because every word has $k$ rare letters. In general the move is circular: words below the threshold cost $2^t$ in the rewrite, while $\gamma<1$ needs $t\ge(1+g_0)\log_2\tilde R_1$, and $\log_2\tilde R_1$ can be as large as $t$.

**Frame leaf, with $\lambda_{\min}$ bounded by Schur (proved).** The Gram matrix of a product list is the entrywise product over qubits of rank-at-most-$2$ PSD matrices. So for any set $S$ of qubits, $G=G_S\circ G_{S^c}$, and $G_{S^c}$ has unit diagonal. By the Schur product theorem, $\lambda_{\min}(G)\ge\lambda_{\min}(G_S)$. This is not new: it is clause (2) of [[S4561]] in the form for product lists. The frame leaf is $c\le\sum_u|\langle u,T\rangle|^2F^{-n}/\lambda_{\min}(G)$.

On the obstruction family, take $S$ to be the rare qubits. Then $|G_S(u,h)|\le2^{-k}$, so $\lambda_{\min}\ge1-R2^{-k}$ and
$$c\le R\theta^k/(1-R2^{-k}),$$
which is linear in $R$ for $k>\log_2R$. Numerically, for $R\le8$ and $n\le23$, the frame leaf is within a factor $1.3$ of $c$, and the Schur bound is within $1.6$.

**Correction to section 03.** On lists over all six letters ($n=6,7$, $R\le20$), $B$ without the frame leaf reaches about $7c$. Two independent computations of $c$ agree: the SVD of the $2^n$ vectors and $g^*G^+g$. With the frame leaf, $B/c\le2.7$ on these lists, $\le1.45$ on rare-letter lists, and $\le1.13$ on three-letter lists.

**What remains.** The certificate now has three moves:
- weighted splits;
- rewrite leaves ([[S44460]]);
- frame leaves, with $\lambda_{\min}$ bounded on a set of qubits by Schur.

A proof of CAP_poly on product spans would need $\lambda_{\min}(G_S)\ge R^{-C}$ for some $S$ whenever no split certifies. The structure lemma of section 04 makes the rare letters sparse. The hard case is when some pairs of words have rare supports with small symmetric difference, the intermediate words of the S43742 attempts.

## 06 Adversary against the three-move certificate (run 112, notes)

The adversary (`adv3.py`, scratchpad) hill-climbs over lists of all six letters. It starts from two-letter, rare-letter and flat seeds and changes one or two letters per step. The certificate $B_3$ has three moves: weighted splits, rewrite leaves, and frame leaves.

**Results.**

| $n$ | $R$ | worst $\log B_3/\log d$ | $B_3$ | $d$ | $c$ |
|---|---|---|---|---|---|
| 6 | 8 | 0.45 | 2.40 | 7 | 1.88 |
| 6 | 12 | 0.39 | 2.37 | 9 | 2.19 |
| 7 | 16 | 0.40 | 2.92 | 15 | 2.63 |

On these worst lists $B_3/c\le1.28$.

A run that maximised $B_3/c$ instead reached $4.4$. It did so only on lists with $c=0.04$ and $B_3=0.17$, which says nothing about polynomial growth.

As in run 109, $d\le16$ here, so these numbers cannot tell polynomial from quasi-polynomial growth. The test that matters is a family scaled in $R$, as in section 05. I found no family with intermediate words on which $B_3$ grows faster than a polynomial.

## Log

- Run 108: claim opened (PR 212). Two adversaries ran (section 02). There is no SYN failure among product lists ($\min(C_{\rm split},C_{\rm frame})\le2.47$), and capture is at most $0.47d$. I noted the T-weighted single-qubit split, with weights $(\theta,\theta)$ for $Z$ and $(1,\kappa)$ for $X$ and $Y$. Next: an induction for CAP_poly on product spans, combining weighted splits with the two-letter frames of S44460 as leaves. The case to handle is qubits with three dependent letters of which two are rare.
- Run 109: defined the recursive certificate $B$, which combines weighted splits with rewrite leaves (section 03). It is within a factor $1.32$ of the true capture on random and adversarial lists ($n\le8$). Neither part alone is uniform in $n$. No proof yet.
- Run 110: structure lemma (section 04). Without a certifying single-qubit split, $+$ and $+i$ carry all but $1.07R/C$ of the words at every qubit. There is an obstruction family for $B$, with many private rare letters per word, where gluing by near-orthogonality ([[S46381]]) is the missing move. Next: add gluing and test at $n\approx20$.
- Run 111: gluing lemma and Schur frame leaf (section 05). On the obstruction family, $B$ of section 03 is exponential ($\sqrt2$ per word). Gluing by rewrite does not help. The frame leaf, with $\lambda_{\min}$ bounded by Schur on the rare qubits, gives $c\le R\theta^k/(1-R2^{-k})$. I corrected run 109's figure: on six-letter lists $B$ was up to $7c$. Next: an adversary against the three-move certificate, measuring $\log B/\log d$.
- Run 112: the adversary against $B_3$ (section 06) gives $\log B_3/\log d\le0.45$ for $d\le15$. Section 05 now cites [[S4561]] for the Schur step. There is still no proof and no carded result: run 5 of 6. Run 113 closes the claim as attempts unless a proof of the intermediate-word case appears.
- Run 113: closed as attempts, after six runs with no proved card and no carded reduction. The attempt lines are in `ledger/attempts/S44060-2026-12-08-auto-s44060-product-spans.md`. Reserved ids S47220-S47259 are released.
