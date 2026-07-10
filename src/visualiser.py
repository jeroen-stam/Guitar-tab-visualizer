import matplotlib.pyplot as plt
import numpy as np

def teken_gitaarhals(matrix, max_fret=24):
    fig, ax = plt.subplots(figsize=(30,3))

    # Teken fret-lijnen (verticaal)
    for fret in range(max_fret + 1):
        ax.axvline(x=fret, color='gray', linewidth=1, zorder=1)
    
    # Teken snaar-lijnen (horizontaal)
    for snaar in range(6):
        ax.axhline(y=snaar, color='black', linewidth=1.5, zorder=1)

    ax.set_xlim(-0.5, max_fret + 0.5)
    ax.set_ylim(-0.5, 5.5)
    ax.invert_yaxis()
    ax.set_yticks(range(6))
    ax.set_yticklabels(['e', 'B', 'G', 'D', 'A', 'E'])

    # Enkele stip markers
    enkele_markers = [3, 5, 7, 9, 15, 17, 19, 21]
    for fret in enkele_markers:
        ax.plot(fret - 0.5, 2.5, 'o', color='lightgray', markersize=8, zorder=3)

    # Dubbele stip op 12 en 24
    for fret in [12, 24]:
        ax.plot(fret - 0.5, 1.5, 'o', color='lightgray', markersize=8, zorder=3)
        ax.plot(fret - 0.5, 3.5, 'o', color='lightgray', markersize=8, zorder=3)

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

test_matrix = np.zeros((6, 25))
test_matrix[0][0] = 1   # weinig gespeeld → geel
test_matrix[0][5] = 3   # middel → oranje
test_matrix[2][4] = 5   # veel gespeeld → rood
teken_gitaarhals(test_matrix)