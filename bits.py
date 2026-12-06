def count_bits(n):
    # n & (n - 1) clears the lowest set bit, so the loop runs once per set bit
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


def is_power_of_two(n):
    # a power of two has exactly one set bit
    return n > 0 and n & (n - 1) == 0


def single_number(nums):
    # x ^ x == 0, so every pair cancels and the lone value is left
    out = 0
    for n in nums:
        out ^= n
    return out


def missing_number(nums):
    # xor the indexes 0..n with the values; everything pairs up except the missing one
    out = len(nums)
    for i, n in enumerate(nums):
        out ^= i ^ n
    return out


def reverse_bits(n, width=32):
    out = 0
    for _ in range(width):
        out = (out << 1) | (n & 1)
        n >>= 1
    return out


def hamming_distance(a, b):
    # bits that differ are exactly the set bits of a ^ b
    return count_bits(a ^ b)
