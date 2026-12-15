# Saving terms in an exact magic cat decomposition

15 December 2026. This draft reserves S47962–S48001 for a proposed improvement to S0006.

The initial construction gives a decomposition of the 110-qubit magic cat with at most 7,624,915,067,835 stabilizer terms. This gives an exact T upper exponent at most 0.3962394297, strictly below $(\log_2 3)/4$. It uses an alternative expansion of two slices of the five-qubit cat and an exact count of cancellations.

Independent review is pending. This argument uses no matrix multiplication or planar stability inputs.

The first construction takes a path of five copies of the six-qubit magic cat, then attaches 22 further copies. In the path expansion, one term produces a shared computational basis bit. For this term we use two different expansions, one for each value of the bit. They agree on the relative coefficient of every remaining word, so one stabilizer per remaining word suffices.
