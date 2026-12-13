"""Rebuild index.html from template.html and the map data.

Run from the repository's top folder:  python3 source/build.py
"""
import json, pathlib

here = pathlib.Path(__file__).parent
page = (here / "template.html").read_text()
veg40 = json.loads((here / "data" / "veg1940.json").read_text())
veg67 = json.loads((here / "data" / "veg1967.json").read_text())

page = page.replace("/*VEG40*/", json.dumps(veg40, separators=(",", ":")))
page = page.replace("/*VEG67*/", json.dumps(veg67, separators=(",", ":")))
(here.parent / "index.html").write_text(page)
print("Wrote index.html")
