import re 

SNAAR_NAMEN = ['e', 'B', 'G', 'D', 'A', 'E']

def parse_tab(tab_tekst):
    noten = []
    regels = tab_tekst.strip().splitlines()

    for regel in regels:
        delen = regel.split('|')
        if len(delen) < 2:
            continue

        snaar_letter = delen[0].strip()
        tab_inhoud = delen[1]

        if snaar_letter not in SNAAR_NAMEN:   # sla onbekende snaren over
            continue

        snaar_index = SNAAR_NAMEN.index(snaar_letter)
        fret_nummers = [int(f) for f in re.findall(r'\d+', tab_inhoud)]
                            
        for fret in fret_nummers:
            noten.append((snaar_index, fret))

    return noten
            
import numpy as np

def bouw_frequentiematrix(noten, max_fret=24):
    matrix = np.zeros((6, max_fret + 1))

    for snaar, fret in noten:
        matrix[snaar][fret] += 1

    return matrix



