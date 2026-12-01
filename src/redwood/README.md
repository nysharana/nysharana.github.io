# Redwood EduTours case study

The case study lives in the main site (`index.html`, between `REDWOOD START` and `REDWOOD END`).

- **Words and sections:** `build.py` (look for `SECS = [`). Each line is one section: label, heading, one line, visual.
- **Diagrams and annotated screens:** `pieces2.py` (user flow, annotated phones/laptop) and `viz3.py` (dot charts, confidence curve, personas).
- **Styles:** `/css/redwood.css` (edit directly, no build needed).
- **Images:** `/img/rw/`.

After editing the Python files, run from the repo root:

    python3 src/redwood/build.py

It only rewrites the Redwood block in `index.html`, and stops if an image is missing.
