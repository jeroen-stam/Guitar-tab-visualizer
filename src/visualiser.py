import matplotlib.pyplot as plt
import numpy as np


def _teken_halsframe(ax, max_fret):
    """
    Hulpfunctie die het kale halskader tekent: fretlijnen, snaarlijnen,
    snaaropschriften en fretmarkers (stippen).

    Dit is een 'private' functie (naam begint met _) — conventie in Python
    om aan te geven dat ze alleen intern in dit bestand gebruikt wordt.
    """
    for fret in range(max_fret + 1):
        ax.axvline(x=fret, color='gray', linewidth=1, zorder=1)
    for snaar in range(6):
        ax.axhline(y=snaar, color='black', linewidth=1.5, zorder=1)

    ax.set_xlim(-0.5, max_fret + 0.5)
    ax.set_ylim(-0.5, 5.5)
    ax.invert_yaxis()
    ax.set_yticks(range(6))
    ax.set_yticklabels(['e', 'B', 'G', 'D', 'A', 'E'])

    enkele_markers = [3, 5, 7, 9, 15, 17, 19, 21]
    for fret in enkele_markers:
        if fret <= max_fret:
            ax.plot(fret - 0.5, 2.5, 'o', color='lightgray', markersize=8, zorder=3)
    for fret in [12, 24]:
        if fret <= max_fret:
            ax.plot(fret - 0.5, 1.5, 'o', color='lightgray', markersize=8, zorder=3)
            ax.plot(fret - 0.5, 3.5, 'o', color='lightgray', markersize=8, zorder=3)

def teken_gitaarhals(matrix, max_fret=24):
    fig, ax = plt.subplots(figsize=(30, 3))
    _teken_halsframe(ax, max_fret)

    # Teken noot-cirkels
    max_waarde = matrix.max()

    for snaar in range(6):
        for fret in range(max_fret + 1):
            waarde = matrix[snaar][fret]
            if waarde > 0:
                intensiteit = waarde / max_waarde
                ax.plot(fret - 0.5, snaar, 'o',
                    color=plt.cm.YlOrRd(intensiteit),
                    markersize=18,
                    zorder=4)
                ax.text(fret - 0.5, snaar, str(int(waarde)),
                    ha='center', va='center',
                    fontsize=7, color='black', zorder=5)

    return fig


def teken_pentatoniek(posities, rootnoot, schaaltype, max_fret=12):
    """
    Tekent een gitaarhals met de pentatonische schaalposities ingekleurd.

    Rootnoten krijgen een rode cirkel, de overige scalenoten een blauwe.
    In elke cirkel staat de nootnaam als tekst.

    Parameters
    ----------
    posities  : lijst van (snaar_index, fret, is_root, nootnaam) zoals
                geproduceerd door pentatonic.bereken_schaalposities()
    rootnoot  : string, bijv. 'A'
    schaaltype: string, bijv. 'mineur pentatoniek'
    max_fret  : tot welk fret de hals getoond wordt (standaard 12)

    Python-concept — 'unpacking' in een for-loop:
        for snaar, fret, is_root, nootnaam in posities:
    Dit haalt de vier waarden uit elke tuple in één keer op,
    zodat je ze direct als losse variabelen kunt gebruiken.
    """
    breedte = max(8, max_fret * 1.4)   # figuurgrootte schaalt mee met het aantal frets
    fig, ax = plt.subplots(figsize=(breedte, 3))
    _teken_halsframe(ax, max_fret)
    ax.set_title(f'{rootnoot} {schaaltype}', fontsize=13, pad=8)

    for snaar, fret, is_root, nootnaam in posities:
        if fret > max_fret:
            continue

        # Ternaire uitdrukking: waarde_als_waar if conditie else waarde_als_onwaar
        kleur = '#e63946' if is_root else '#457b9d'     # rood = root, blauw = overig

        ax.plot(fret - 0.5, snaar, 'o',
                color=kleur, markersize=20, zorder=4)
        ax.text(fret - 0.5, snaar, nootnaam,
                ha='center', va='center',
                fontsize=6, color='white', fontweight='bold', zorder=5)

    return fig

