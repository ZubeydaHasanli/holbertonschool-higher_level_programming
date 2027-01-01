#!/usr/bin/python3
def square_matrix_simple(matrix=[]):
    matrix2 = []
    for row in matrix:
        setir = []
        for j in row:
            setir.append(j ** 2)
        matrix2.append(setir)
    return matrix2
