# Corollaries of the second-layer milestone

2026-11-24. Four cards that were still open after rounds 53 to 56 were adopted follow at once from the milestone [[S1125]] or from [[S37385]]. This note is their proof pointer. Nothing here is refereed.

## Inputs

- [[S1125]]: there is $\epsilon>0$ such that $\chi(D^n_2)\ge n^{1+\epsilon}$ for all large $n$.
- [[S37385]]: with $\gamma(a,b)=\chi(W_a\otimes W_b)$, one has $\gamma(m,m)\ge m^{6/5}\,2^{-O(\sqrt{\log m})}$ and $\chi(D^n_2)\ge n^{6/5}\,2^{-O(\sqrt{\log n})}$.

Fix $\epsilon>0$ and $n_0\ge1$ with $\chi(D^n_2)\ge n^{1+\epsilon}$ for every $n\ge n_0$, as [[S1125]] provides.

## Corollary 1 ([[S35867]])

$\chi(D^n_2)/n\to\infty$ as $n\to\infty$.

Proof. For $n\ge n_0$, $\chi(D^n_2)/n\ge n^{\epsilon}$, and $n^\epsilon\to\infty$. $\square$

## Corollary 2 ([[S32866]])

$\chi(D^n_2)-\frac n2\to\infty$ as $n\to\infty$.

Proof. For $n\ge n_0$, $n^\epsilon\ge1$, so $\chi(D^n_2)-\frac n2\ge n\,(n^\epsilon-\frac12)\ge\frac n2$, which tends to infinity. $\square$

## Corollary 3 ([[S32867]])

$\liminf_{n\to\infty}\chi(D^n_2)/n>\frac12$.

Proof. For $n\ge n_0$, $\chi(D^n_2)/n\ge n^\epsilon\ge1$, so the liminf is at least $1$. By Corollary 1 it is in fact infinite. $\square$

## Corollary 4 ([[S36375]])

$\liminf_{n\to\infty}\chi(D^n_2)/n\ge\frac54$ and $\liminf_{m\to\infty}\gamma(m,m)/m\ge\frac52$.

Proof. By [[S37385]] there are constants $C$ and $m_0$ with $\gamma(m,m)\ge m^{6/5}\,2^{-C\sqrt{\log_2 m}}$ for every $m\ge m_0$. Put $L=\log_2 m$. Then
$$\frac{\gamma(m,m)}{m}\ \ge\ 2^{\,L/5-C\sqrt L},$$
and $L/5-C\sqrt L\to\infty$ as $L\to\infty$. So $\gamma(m,m)/m\to\infty$, and in particular its liminf is at least $\frac52$. The same computation with the second bound of [[S37385]] gives $\chi(D^n_2)/n\to\infty$, so that liminf is at least $\frac54$. $\square$

The first clause also follows from Corollary 1. The second clause is taken from [[S37385]] directly, because [[S1125]] is a statement about $D^n_2$ and does not mention $\gamma$.
