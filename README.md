# Games

Live at https://edwarddbarrow.github.io/games/ (GitHub Pages from `main`, root).

| Folder | Game |
|---|---|
| `windward/` | Windward (sailing) - publish the iPad build (Windward-iPad.html) |
| `broadside/` | Broadside (pirates) |
| `gravity/` | Gravity (sailing space-time; Broadside's mechanics in space) |
| `stonefold/` | Stonefold (medieval village building, England and France) |
| `stonefold-before/` | Stonefold as it was before France, kept for comparison |
| `toybox/` | Toybox Turbo (kart racer) |
| `paperskies/` | Paper Skies (paper plane folding and flying) - retired, not on the main page |
| `podstorm/` | Podstorm (podracing) - retired, not on the main page |
| `allhallows/` | All Hallows (magical-school mystery board game; `gloamhallow/` redirects here) |

## Publishing an update

Always publish through `publish.py`, never by copying files in by hand. It adds the
home-screen icon and the fix that keeps taps working when a game is added to an iPad
Home Screen with "Open as Web App" on.

    python3 publish.py <folder> <path/to/build.html>
    git add -A && git commit -m "Update <game>" && git push

A new game: pick a new folder name, run the same command, then add a card for it to `index.html`.
