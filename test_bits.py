from bits import count_bits, is_power_of_two, single_number, missing_number, reverse_bits, hamming_distance

for n in range(2000):
    assert count_bits(n) == bin(n).count("1")
    assert is_power_of_two(n) == (bin(n).count("1") == 1)
    assert reverse_bits(n) == int(format(n, "032b")[::-1], 2)
assert not is_power_of_two(-8)
assert single_number([4, 1, 2, 1, 2]) == 4
assert missing_number([3, 0, 1]) == 2
assert missing_number([0, 1]) == 2
assert reverse_bits(0b1011, 4) == 0b1101
assert hamming_distance(1, 4) == 2
print("all checks passed")
