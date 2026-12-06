"""LC 48 Rotate Image: rotate an n x n matrix 90 degrees clockwise, in place."""


def rotate_in_place(matrix):
    """Transpose across the main diagonal, then reverse each row.

    Transposing maps (i, j) -> (j, i); reversing each row then maps
    (j, i) -> (j, n-1-i), which is exactly a clockwise rotation.
    """
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
    return matrix
