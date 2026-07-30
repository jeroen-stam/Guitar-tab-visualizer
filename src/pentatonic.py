NOTEN = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

# De open snaren van hoog naar laag (index 0 = hoge e, index 5 = lage E)
OPEN_SNAREN = ['E', 'B', 'G', 'D', 'A', 'E']

# Intervallen in halve tonen t.o.v. de rootnoot
# Majeur pentatoniek:  root, grote secunde (2), grote terts (4), kwint (7), grote sext (9)
# Mineur pentatoniek:  root, kleine terts (3), kwart (5), kwint (7), kleine septiem (10)
SCHAAL_INTERVALLEN = {
    'majeur pentatoniek': [0, 2, 4, 7, 9],
    'mineur pentatoniek': [0, 3, 5, 7, 10],
}


def bereken_schaalposities(rootnoot, schaaltype, max_fret=12):
    """
    Berekent alle posities op de gitaarhals die in de gegeven pentatonische schaal zitten.

    Geeft een lijst van tuples terug: (snaar_index, fret, is_root, nootnaam)
      - snaar_index : 0 = hoge e, 5 = lage E
      - fret        : 0 (open) t/m max_fret
      - is_root     : True als dit de rootnoot is (voor aparte kleur)
      - nootnaam    : bijv. 'A' of 'C#'

    Python-concepten die hier gebruikt worden:
      - list vs set: een set slaat unieke waarden op zonder volgorde en is snel om
        in te checken ('x in mijnset' is O(1), bij een list is dat O(n))
      - set comprehension: { uitdrukking for var in reeks } bouwt een set in één regel
      - enumerate(): geeft bij elke waarde uit een lijst een rangnummer mee,
        zodat je niet zelf een teller hoeft bij te houden
      - modulo %: (index + fret) % 12 "wikkelt" de nootindex terug naar 0-11,
        zodat noot 12 weer C wordt (de octaafcyclus)
    """

    root_index = NOTEN.index(rootnoot)      # bijv. 'A' → 9
    intervallen = SCHAAL_INTERVALLEN[schaaltype]

    # Set comprehension: bereken de 5 nootindices (0-11) die in de schaal zitten
    # Voorbeeld voor A mineur penta: {9, 0, 2, 4, 7}  (A C D E G)
    schaal_noten = {(root_index + interval) % 12 for interval in intervallen}

    posities = []

    # enumerate(OPEN_SNAREN) geeft paren: (0, 'E'), (1, 'B'), (2, 'G') ...
    for snaar_index, open_noot in enumerate(OPEN_SNAREN):
        open_index = NOTEN.index(open_noot)

        for fret in range(max_fret + 1):
            # Welke noot klinkt op dit fret? Elke fret is een halve toon hoger.
            noot_index = (open_index + fret) % 12

            if noot_index in schaal_noten:      # O(1) dankzij set
                is_root = (noot_index == root_index)
                nootnaam = NOTEN[noot_index]
                posities.append((snaar_index, fret, is_root, nootnaam))

    return posities
