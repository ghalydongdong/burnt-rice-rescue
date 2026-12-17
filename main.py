#!/usr/bin/env python3
"""u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea entry: second beat, compressed, revised."""
from pathlib import Path
PARTS=('1) Cut the heat and scoop only the untouched top rice into a clean bowl, never scraping the crust. ', '2) Lay white bread on top, cover 10 minutes to absorb the smoke. 3) Toss the bread, fluff with a pinch of salt.')
def emit():
    out=Path("/output/entry.txt")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("".join(PARTS),encoding="utf-8")
if __name__=="__main__":
    emit()
