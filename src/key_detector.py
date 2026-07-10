NOTEN = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

OPEN_SNAREN = ['E', 'B', 'G', 'D', 'A', 'E']  # hoog naar laag, index 0 = hoge e

def fret_naar_noot(snaar_index, fret):
    open_noot = OPEN_SNAREN[snaar_index]
    open_index = NOTEN.index(open_noot)
    noot_index = (open_index + fret) % 12
    return NOTEN[noot_index]

def haal_gespeelde_noten_op(matrix):
    """Geeft een dict terug van {noot: totale_frequentie}."""
    noten = {}
    for snaar in range(6):
        for fret in range(matrix.shape[1]):
            if matrix[snaar][fret] > 0:
                noot = fret_naar_noot(snaar, fret)
                noten[noot] = noten.get(noot, 0) + matrix[snaar][fret]
    return noten

MAJEUR_INTERVALS = [0, 2, 4, 5, 7, 9, 11]
MINEUR_INTERVALS = [0, 2, 3, 5, 7, 8, 10]

def bouw_toonladders():
    toonladders = {}
    for i, grondnoot in enumerate(NOTEN):
        majeur_noten = {NOTEN[(i + interval) % 12] for interval in MAJEUR_INTERVALS}
        mineur_noten = {NOTEN[(i + interval) % 12] for interval in MINEUR_INTERVALS}
        toonladders[f'{grondnoot} majeur'] = majeur_noten
        toonladders[f'{grondnoot} mineur'] = mineur_noten
    return toonladders

def detecteer_key(matrix):
    gespeelde_noten = haal_gespeelde_noten_op(matrix)  # dict {noot: frequentie}
    toonladders = bouw_toonladders()
    
    # Vind de meest gespeelde noot
    max_frequentie = 0
    meest_gespeeld = None
    for snaar in range(6):
        for fret in range(matrix.shape[1]):
            if matrix[snaar][fret] > max_frequentie:
                max_frequentie = matrix[snaar][fret]
                meest_gespeeld = fret_naar_noot(snaar, fret)
    
    beste_key = None
    beste_score = 0
    
    for key, toonladder_noten in toonladders.items():
        # Weeg overlap: tel de frequentie van elke noot die in de toonladder zit
        overlap = sum(freq for noot, freq in gespeelde_noten.items() if noot in toonladder_noten)
        # Bonuspunten als de meest gespeelde noot de rootnoot is
        grondnoot = key.split()[0]
        if grondnoot == meest_gespeeld:
            overlap += 2
        if overlap > beste_score:
            beste_score = overlap
            beste_key = key
    
    return beste_key, beste_score

import numpy as np

test_matrix = np.zeros((6, 25))
test_matrix[0][0] = 5   # E
test_matrix[0][5] = 1   # A
test_matrix[2][4] = 1   # B

key, score = detecteer_key(test_matrix)
print(f"Gedetecteerde key: {key} ({score} noten matchen)")