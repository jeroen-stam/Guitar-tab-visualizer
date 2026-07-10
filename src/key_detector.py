NOTEN = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

OPEN_SNAREN = ['E', 'B', 'G', 'D', 'A', 'E']  # hoog naar laag, index 0 = hoge e

def fret_naar_noot(snaar_index, fret):
    open_noot = OPEN_SNAREN[snaar_index]
    open_index = NOTEN.index(open_noot)
    noot_index = (open_index + fret) % 12
    return NOTEN[noot_index]

def haal_gespeelde_noten_op(matrix):
    noten = set()
    for snaar in range(6):
        for fret in range(matrix.shape[1]):
            if matrix[snaar][fret] > 0:
                noot = fret_naar_noot(snaar, fret)
                noten.add(noot)
    return noten

import numpy as np

test_matrix = np.zeros((6, 25))
test_matrix[0][0] = 1   # hoge e open → E
test_matrix[0][5] = 1   # hoge e fret 5 → A
test_matrix[2][4] = 1   # G snaar fret 4 → B

print(haal_gespeelde_noten_op(test_matrix))