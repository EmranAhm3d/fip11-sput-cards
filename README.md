# SPUT card updates

The card files SP Ultimate Team 11 downloads: Team of the Week, Player of the Month, Icons, Heroes, Future Stars.

## How players get them

`plugins\SputSave.ini` (SputSave v11 or newer):

```
[Update]
Url=https://raw.githubusercontent.com/<user>/<repo>/main/cards/
```

Once per game start, in the background, SPUT reads `cards/manifest.json` and downloads each listed file that differs
from the player's copy. A file replaces the player's only if its size and CRC-32 match the manifest and it reads as a
card file; the old one moves to `SPUT\cards\previous`. Anything else is left alone. The result is in
`SPUT\cards\update_log.txt`. When a new Team of the Week (or Player of the Month) is out, SPUT says so on its main screen.

## Releasing a new Team of the Week

1. Add the week's cards to `cards/totw.json` (`"week": N` on each card) and the week to its `"weeks"` list with its
   release time (`{"week": N, "release": "2026-12-02 18:00"}`, UTC). Before that time the cards are not in packs.
2. Run `python make_manifest.py` (updates `cards/manifest.json`).
3. Commit and push `cards/`.

Players get it the next time they start the game (GitHub can take up to 5 minutes to show a push).
All the fields: `CARD_FILES.txt`.

## Rules

- File names: letters, digits, `_` and `-`, ending `.json`. One `{ }` object per file, saved as UTF-8.
- Keep `.gitattributes` (`cards/*.json -text`): Git must not change the files' line endings, or their CRC-32 no longer
  matches the manifest and players' games turn them down.
- Always run `make_manifest.py` after a change. A file whose size or CRC-32 differs from the manifest is never used.
