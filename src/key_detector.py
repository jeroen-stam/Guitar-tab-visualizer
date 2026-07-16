import numpy as np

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

# Krumhansl-Schmuckler toonladderprofielen (empirisch bepaalde nootgewichten per key)
# Index 0 = rootnoot, elke stap is een halve toon hoger
# Hogere waarde = die noot is karakteristieker voor de toonsoort
KS_MAJEUR = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
KS_MINEUR = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]

def detecteer_key(matrix):
    gespeelde_noten = haal_gespeelde_noten_op(matrix)

    # Bouw een 12-element pitch class vector (C=0 t/m B=11)
    # Dit is een lijst van 12 getallen: hoe vaak elke noot (C t/m B) gespeeld is
    pitch_vector = np.zeros(12)
    for noot, freq in gespeelde_noten.items():
        pitch_vector[NOTEN.index(noot)] += freq

    # Als er helemaal geen noten zijn, geef een lege lijst terug
    if pitch_vector.sum() == 0:
        return []

    # Bereken voor alle 24 mogelijke keys (12 rootnoten × majeur/mineur) de correlatie
    # en sla elk resultaat op als tuple (correlatie, key-naam) in een lijst
    scores = []
    for i, grondnoot in enumerate(NOTEN):
        for modus, profiel in [('majeur', KS_MAJEUR), ('mineur', KS_MINEUR)]:
            # Roteer het profiel zodat index 0 overeenkomt met de rootnoot i
            # Voorbeeld: voor D (index 2) schuift het profiel 2 posities op
            geroteerd = np.roll(profiel, i)
            # np.corrcoef geeft een 2×2 matrix; [0,1] is de correlatie tussen de twee vectoren
            correlatie = np.corrcoef(pitch_vector, geroteerd)[0, 1]
            scores.append((round(correlatie, 3), f'{grondnoot} {modus}'))

    # Sorteer van hoog naar laag op correlatie en geef de beste 3 terug
    # 'reverse=True' zorgt dat de hoogste score bovenaan staat
    scores.sort(key=lambda x: x[0], reverse=True)
    return scores[:3]