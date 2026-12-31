# Kanji Cards

Flash cards for beginning Japanese, with ink-and-watercolor paintings in the style of Hokusai's prints. It covers 101 radicals, 80 JLPT N5 kanji, 300 N5 words, 99 phone and computer words, and 60 N5 grammar points, with spaced reviews, practice questions, sound and search. A Word of the Day widget for iPhone and iPad goes with it.

![The word paintings](paintings/words-overview.jpg)

## What's here

| Folder | What it holds |
| --- | --- |
| `app/` | The app as it runs: one HTML page and its pictures |
| `src/` | The sources that `app/index.html` is built from. `src/kanji.txt` lists the meaning, radical and parts of each kanji in the words, for the app and the widget |
| `src/words/`, `src/tech/` | Word lists, example sentences, painting prompts, and the scripts that cut the paintings |
| `widget/` | The Word of the Day widget. Its sources are in `widget/src/`: the words, a third sentence for each, and notes on words in kana |
| `paintings/originals/` | The original paintings, as high-quality WebP copies |
| `paintings/words/` | One small picture per word, loaded by the widget |
| `strokes/` | Stroke drawings, and the brushstrokes made from them |
| `tests/` | Checks on the app's questions, answers, search and reviews |
| `archive/` | Older one-off scripts, kept for reference. They won't run as they are |

`index.csv` in a painting folder says which picture is which.

## Building

You need Python 3 and Node. The painting scripts also need `pillow`, `numpy` and `opencv-python`.

```sh
python3 src/build.py          # writes app/index.html
sh tests/run.sh               # runs the checks on it
python3 widget/src/build.py   # writes widget/widget.js
```

To cut the paintings again from the originals:

```sh
python3 src/words/cut.py && python3 src/words/pack.py   # N5 words
python3 src/tech/tcut.py && python3 src/tech/tpack.py   # tech words
python3 src/words/small.py                              # small pictures for the widget
```

The app is made to run as a Claude artifact. Sound and saved progress come from there, so opening the page on its own shows the cards without them.

## Before you change `paintings/words/`

The widget loads these pictures straight from this repository, at one fixed commit. Making the repository private, renaming it or deleting it would leave the widget without paintings. New or changed pictures show up only after their commit id is put into `widget/src/widget.src.js`.

## Credits

- **Stroke data:** [KanjiVG](https://kanjivg.tagaini.net) by Ulrich Apel, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The brushstrokes in `strokes/overlays/` and `app/img/os*.webp` are made from it and carry the same license.
- **Kanji readings and radicals** in `src/kanji.txt` were checked against [KANJIDIC2](https://www.edrdg.org/wiki/index.php/KANJIDIC_Project) by the EDRDG, and their parts against KanjiVG.
- **Paintings:** made with Google Gemini.
