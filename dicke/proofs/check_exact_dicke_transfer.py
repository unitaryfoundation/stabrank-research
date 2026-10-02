"""Exact basis-state checks for the private Dicke postselection note.

Standard library only. The all-n argument is in exact_dicke_transfer.tex;
these checks independently verify arithmetic, cleanup, and gate counts.
"""

from itertools import product
from math import comb


class Circuit:
    def __init__(self, input_count):
        self.wire_count = input_count
        self.gates = []

    def fresh(self):
        wire = self.wire_count
        self.wire_count += 1
        return wire

    def cx(self, control, target):
        self.gates.append((control, target))

    def ccx(self, control1, control2, target):
        self.gates.append((control1, control2, target))

    def add(self, left, right):
        assert len(left) == len(right)
        carry = self.fresh()
        output = []
        for a, b in zip(left, right):
            p, q, s, next_carry = (self.fresh() for _ in range(4))
            self.cx(a, p)
            self.cx(carry, p)
            self.cx(b, q)
            self.cx(carry, q)
            self.cx(a, s)
            self.cx(b, s)
            self.cx(carry, s)
            self.cx(carry, next_carry)
            self.ccx(p, q, next_carry)
            output.append(s)
            carry = next_carry
        return output + [carry]

    def run(self, input_value):
        # Wire values are bits of an integer; all fresh wires start at zero.
        state = input_value
        for gate in self.gates:
            if len(gate) == 2:
                control, target = gate
                if (state >> control) & 1:
                    state ^= 1 << target
            else:
                control1, control2, target = gate
                if ((state >> control1) & 1) and ((state >> control2) & 1):
                    state ^= 1 << target
        return state


def weight_circuit(n):
    levels = (n - 1).bit_length()
    padded_size = 1 << levels
    circuit = Circuit(padded_size)
    words = [[i] for i in range(padded_size)]
    while len(words) > 1:
        words = [
            circuit.add(words[i], words[i + 1])
            for i in range(0, len(words), 2)
        ]
    forward = list(circuit.gates)
    weight = [circuit.fresh() for _ in words[0]]
    for control, target in zip(words[0], weight):
        circuit.cx(control, target)
    circuit.gates.extend(reversed(forward))
    assert len(weight) == levels + 1
    actual = sum(len(gate) == 3 for gate in circuit.gates)
    expected = 2 * (2 * padded_size - levels - 2)
    assert actual == expected
    assert 7 * actual < 56 * n
    return circuit, weight, actual


def main():
    for a, b, c in product((0, 1), repeat=3):
        s = a ^ b ^ c
        carry = c ^ ((a ^ c) & (b ^ c))
        assert a + b + c == s + 2 * carry
        phase = a + b + c - (a ^ b) - (a ^ c) - (b ^ c) + (a ^ b ^ c)
        assert phase == 4 * a * b * c

    total_inputs = 0
    for n in range(1, 13):
        circuit, weight, toffolis = weight_circuit(n)
        histogram = [0] * (n + 1)
        for x in range(1 << n):
            actual = circuit.run(x)
            count = x.bit_count()
            expected = x
            for bit, wire in enumerate(weight):
                expected |= ((count >> bit) & 1) << wire
            # Comparing the entire state checks input preservation, output,
            # zero padding, and every temporary wire simultaneously.
            assert actual == expected, (n, x, actual, expected)
            histogram[count] += 1
            total_inputs += 1
        assert histogram == [comb(n, k) for k in range(n + 1)]
        print(f"n={n:2}: {1 << n:4} inputs passed; {toffolis:3} Toffolis")

    # Check the k-block parity restriction independently on small supports.
    parity_cases = 0
    for k in (1, 2, 3, 5):
        for m in range(1, 4):
            surviving = 0
            block_mask = (1 << m) - 1
            for x in range(1 << (k * m)):
                if x.bit_count() != k:
                    continue
                weights = [((x >> (j * m)) & block_mask).bit_count()
                           for j in range(k)]
                odd = all(w % 2 == 1 for w in weights)
                assert odd == all(w == 1 for w in weights)
                surviving += odd
            assert surviving == m ** k
            parity_cases += 1
    print(f"Passed {total_inputs} basis inputs, all 8 arithmetic/phase triples, "
          f"and {parity_cases} block-parity cases.")


if __name__ == "__main__":
    main()
