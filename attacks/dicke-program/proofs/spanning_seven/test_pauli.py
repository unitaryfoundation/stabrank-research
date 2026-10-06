import numpy as np, random
from blockfam import Family
from stab import apply_pauli
F = Family([3, 2])
for _ in range(200):
    c = random.randrange(4 ** F.n); i = random.randrange(len(F.V))
    img = F.pauli_chunk(np.array([c]), F.V[i])[0]
    assert np.allclose(img, apply_pauli(F.n, c, F.V[i])), c
print("pauli_chunk agrees with apply_pauli")
