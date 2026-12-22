# Source files

`index.html` (one folder up) is the finished app and the only file the website needs.
It's built from the files here:

- `template.html`: the page itself (layout, colors, plant lists, search code), with two placeholders where the map data goes.
- `data/veg1940.json`: the 1940 ecosystem outlines, traced from Steinberg (1976). `ALIGNMENT.md` explains how they were lined up with today's map.
- `data/veg1943.json`: the 1943 map outlines (Davis 1943), used where the 1940 map has no coverage. Also covered in `ALIGNMENT.md`.
- `data/veg1967.json`: the 1967 statewide map (Davis 1967). Not used in this version; kept in case we go back to it.
- `build.py`: puts the map data into the template and writes `index.html`.

To make a change: edit `template.html`, run `python3 source/build.py` from the top folder, then commit both files.
Editing `index.html` directly also works, but the change would be lost the next time someone runs the build.
