from day51.lc48_rotate_image import rotate_in_place


def rotate(matrix):
    return rotate_in_place(matrix)


def test_examples():
    m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert rotate(m) == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    m = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
    assert rotate(m) == [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]


def test_edges():
    assert rotate([[1]]) == [[1]]
    assert rotate([[1, 2], [3, 4]]) == [[3, 1], [4, 2]]
    m = [[i * 4 + j for j in range(4)] for i in range(4)]
    once = rotate([row[:] for row in m])
    assert rotate([row[:] for row in once]) == [row[::-1] for row in m[::-1]]


def test_in_place():
    m = [[1, 2], [3, 4]]
    assert rotate(m) is m
