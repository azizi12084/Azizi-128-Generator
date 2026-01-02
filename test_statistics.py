import os
from azizi128_generator import Azizi128Generator

seed = os.urandom(32)
gen = Azizi128Generator(seed)

N_BITS = 1_000_000
bits = []

while len(bits) < N_BITS:
    byte = gen.generate_bytes(1)[0]
    for i in range(8):
        bits.append((byte >> (7 - i)) & 1)
        if len(bits) == N_BITS:
            break

zeros = bits.count(0)
ones = bits.count(1)

print("Total bits:", N_BITS)
print("Zeros:", zeros)
print("Ones:", ones)
print("Difference %:", abs(zeros - ones) / N_BITS * 100)
