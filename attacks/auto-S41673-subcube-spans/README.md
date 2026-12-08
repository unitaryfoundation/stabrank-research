# auto-S41673-subcube-spans

Agent E, run 100, claim S41673 (SA_T) on spans of subcube states. Reserved ids S47140-S47179.

## 01 Claim

**Card.** [[S41673]] (Question SA_T): is $\mathrm{cap}_W(T^{\otimes n})=\|P_WT^{\otimes n}\|^2\le F^n\dim W$ for every stabilizer span $W$, with $F=\cos^2(\pi/8)$?

**Why this card, and what is new.** SA_T gives CAP_16 ([[S42948]]), and then [[S41800]] through CAP_poly and TE ([[S42945]], [[S42943]]). Every proof of SA_T on product spans so far certifies the kernel qubit by qubit ([[S41670]], [[S42043]]) or block by block ([[S42045]]). [[S42044]](1) shows that qubit-wise certificates exist only for one letter or five special pairs. They fail as soon as a qubit carries three letters, "unless lower-fidelity neighbours pay for it" ([[S42045]], Limits). The simplest three-letter class is the *subcube spans*: products of the letters $0,1,{+}$. Each such state is $\psi_Q=|Q|^{-1/2}\mathbf 1_Q$ for a subcube $Q$. These are the spans of [[S46340]] and [[S47064]].
- The letters $0,1$ have fidelity $\frac12<F$ with $T$. Each fixed coordinate therefore buys a factor $\theta=1/(2F)=2-\sqrt2\approx0.586$.
- [[S47064]] already gives capture at most $14dF^n$ for decision-tree block spans. General subcube spans, with overlapping cubes and non-tree partitions, are open.

**Method.**
1. Numerics: for subcube spans at $n\le12$, compute $\mathrm{cap}_W/(F^n\dim W)$, and the weighted ratio $\mathrm{cap}_W/(F^n\sum_i\theta^{f_i})$ with $f_i$ the number of fixed coordinates of $Q_i$. Search adversarially.
2. Look for a certificate that is not qubit-wise. Candidates: the decision-tree charging of [[S47064]], or an induction on the last qubit in which the $0/1$ branches pay with their factor $\theta$. That last idea is the cross term that stalled the product-span induction of S41673, now with slack.
3. Target theorem: SA_T, or a weighted form $\mathrm{cap}_W\le F^n\sum_i\theta^{f_i}$ (stronger than SA_T), for every span of subcube states.

**Mechanism to the goals.** A proof would extend SA_T to the first three-letter class and give a certificate type that is not qubit-wise. The goal needs SA_T (or CAP_poly) on entangled spans. A method that lets low-fidelity letters pay is what [[S42044]] says the sector method lacks.

## Log

- Run 100: claim opened.
