# Crossword Learning

A Python application that automatically generates crossword puzzles from user-provided text.

The program:

1. Extracts important keywords and clues.
2. Generates a crossword puzzle using those keywords.
3. Displays the crossword in a graphical interface built with Pygame.
4. Allows the crossword to be saved as an image.

## Features

* Automatic text summarisation
* Keyword extraction
* Crossword generation
* Crossword clue generation
* Pygame interface
* Save crossword as an image

## Requirements

* Python 3.8+
* Pygame
* NLTK

Install dependencies:

```bash
pip install -r requirements.txt
```

## NLTK Setup

Run the following once before using the application:

```python
import nltk

nltk.download("punkt")
nltk.download("wordnet")
```

## Project Structure

```text
.
├── game.py
├── mainproj.py
├── cw.py
├── summary.py
├── stopword.py
├── 10k.txt
├── background.jpeg
├── gameicon.png
├── requirements.txt
└── README.md
```

## Running the Application

Start the program using:

```bash
python game.py
```

## Usage

1. Launch the application.
2. Click **Enter your own text**.
3. Paste or type text into the input box(Ctrl+V for all systems).
4. Click **SUBMIT**.
5. The application generates a crossword puzzle and clues automatically.
6. Click **SAVE CROSSWORD** to save the puzzle as an image.

## Notes

* All project files must remain in the same directory.
* The files `10k.txt`, `background.jpeg`, and `gameicon.png` are required for the application to run correctly.
* Crossword generation uses randomisation, so puzzles may differ between runs.

## Author

Created as an educational project demonstrating natural language processing and crossword generation using Python.
