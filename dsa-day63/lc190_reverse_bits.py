def reverse_bits(n):
    return int(f'{n:032b}'[::-1], 2)

class S:
    reverseBits = staticmethod(reverse_bits)
