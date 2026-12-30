# Working on this project

- `src/build.py` is the source of `app/index.html`. Never edit `app/index.html` by hand. The build applies its changes in order to `src/base.html` with `rep(old, new)`, which stops if the old text isn't found exactly once.
- After a change: `python3 src/build.py`, then `sh tests/run.sh`. Every `nbad`, `badFind` and `dupOpts` count should be 0.
- The app and the widget run as two private Claude artifacts. Their links are not kept here, because this repository is public. Before saving a new version, read the live one and make sure that it matches `app/` or `widget/`.
- For the widget, change `widget/src/`, then run `widget/src/build.py`. `widget.js` has to stay under 64 KB, which is why `build.py` packs the text files. Sentences and labels have to fit on their lines, so check after every wording change. `widget/src/test.py <check.mjs>` runs all 300 words through the widget checker.
- The widget reads `paintings/words/NNN.jpg` at a fixed commit. Keep that commit in the history: don't squash or rewrite it.
- This repository is public. Keep out private links, keys and server addresses.

## Tracking changes

Every change to the app or the widget is kept here, so that `main` always matches what is live.

1. Get the newest `main` before you start.
2. Make the change in the sources, build, and run the checks.
3. Save the new version of the app or the widget.
4. Commit the sources and the built files together, with a message that says in plain words what changed for the person using it, and push to `main`.

To undo a change, use `git revert`, build again and save. Never rewrite the history of `main`.
