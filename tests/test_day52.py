from day52.lc896_monotonic_array import is_monotonic
from day52.lc383_ransom_note import can_construct
from day52.lc91_decode_ways import num_decodings

def test_monotonic_examples():
    assert is_monotonic([1, 2, 2, 3]) is True
    assert is_monotonic([6, 5, 4, 4]) is True
    assert is_monotonic([1, 3, 2]) is False
    assert is_monotonic([1]) is True
    assert is_monotonic([2, 2, 2]) is True

def test_ransom_examples():
    assert can_construct("a", "b") is False
    assert can_construct("aa", "ab") is False
    assert can_construct("aa", "aab") is True
    assert can_construct("", "x") is True

def test_decode_examples():
    assert num_decodings("12") == 2
    assert num_decodings("226") == 3
    assert num_decodings("06") == 0
    assert num_decodings("0") == 0
    assert num_decodings("1") == 1
    assert num_decodings("11106") == 2
    assert num_decodings("1111") == 5
