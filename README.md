# Guitar Tab Visualizer

A Streamlit web app that turns guitar tabs into visual heatmaps and shows pentatonic scale diagrams across the fretboard.

## Features

- **Tab Heatmap** — paste any guitar tab and see a colour-coded heatmap of which fret/string positions you play most. Red = played often, yellow = played rarely.
- **Key detection** — uses the Krumhansl-Schmuckler algorithm to suggest the top 3 most likely keys based on the notes in your tab.
- **Pentatonic scale diagrams** — pick any root note and scale type (major or minor pentatonic) to see every position on the fretboard, with root notes highlighted in red.

## Project structure

```
app.py                  # Streamlit UI
src/
    tab_parser.py       # Parses raw guitar tab text into (string, fret) pairs
    visualiser.py       # Draws the fretboard diagrams with matplotlib
    key_detector.py     # Krumhansl-Schmuckler key detection
    pentatonic.py       # Computes pentatonic scale positions on the fretboard
requirements.txt
```

## Installation

```bash
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
streamlit run app.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

### Tab format

The parser expects standard ASCII tab notation with string names followed by a pipe and fret numbers:

```
e|--0--3--5--|
B|--0--3--5--|
G|--0--2--4--|
D|--2--3--5--|
A|--2--1--3--|
E|--0--------|
```

Technique symbols (`h`, `b`, `p`, `r`, `/`, `\`, `~`) are handled — bend targets (e.g. the `7` in `5b7`) are ignored so only physically fretted positions are counted.

## Dependencies

- [Streamlit](https://streamlit.io/) — web UI
- [matplotlib](https://matplotlib.org/) — fretboard diagrams
- [NumPy](https://numpy.org/) — frequency matrix and correlation calculations
