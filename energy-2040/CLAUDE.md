# energy-2040/: ENERGY 2040 in the geometric order

This folder recasts Divan & Sharma's book *ENERGY 2040: Aligning Innovation, Economics and
Decarbonization* (Springer, 2024) as a Spinoza-style deductive system. It is the same method,
schema and viewer as `../lyra/` (Lyra's IPO PRFAQ). Read `../lyra/CLAUDE.md` for the element
schema, the validation rules and how the viewer works. This file covers only what is specific to the book.

## Files

| File | Role |
|---|---|
| `energy-2040.txt` | Full book text extracted from the epub (one paragraph per line, with `===== html/…_N_Chapter.xhtml =====` markers). **Git-ignored**: the book is copyrighted. It exists only so the build can check quotes. Regenerate it with the snippet below. |
| `energy-2040-ethica.json` | **The source of truth**: 123 elements and 180 dependencies, in five Parts. |
| `energy-2040-ethica-graph.html` | **Output** (generated). Open it in a browser. |

The builder and template are shared with Lyra:
```bash
python ../lyra/build_ethica.py energy-2040-ethica.json          # validate + build
python ../lyra/build_ethica.py energy-2040-ethica.json --check  # validate only
```

## The five Parts

Parts are in argument order, because every parent must appear earlier in the file:

1. **Of Energy and Society.** Energy ↔ development, CO2 as a by-product, the Tragedy of the
   Horizon. This yields the *Faustian bargain* (I.P1) and why climate concern alone cannot drive change.
2. **Of Learning Curves.** Learning rates, exponential technologies, the bulk-material world, and
   why forecasts failed. It reaches the *tipping point* (II.P10) and *economics and climate aligned* (II.P13).
3. **Of the Grid.** The regulated utility, dispatchable generation, the real-time-must-run grid,
   inertia lost to inverters, standards lag, transmission and queues. It ends with the *irresistible force vs.
   immovable object* (III.P16) and *utilities may not transform in time* (III.P17).
4. **Of Innovation.** Deep tech, innovation risk, metrics drive behaviour, the broken
   science-to-market path, death by pilot. It ends with *Innovation-by-Design* (IV.P13).
5. **Of Alignment.** The authors' prescriptions: the transformation is inevitable but may be chaotic; the grid is
   enabler or spoiler; build modular and distributed; augment the existing grid with autonomous devices
   (V.P10); use technology-agnostic policy. It culminates in **V.P17**: the FREE vision is achievable with
   technologies already in hand. 89 of the other 122 elements lie in its ancestry.

## How it was built

1. The text was extracted from the epub.
2. The preface, Ch. 1 and Ch. 9 were read in full to set the Parts and the core terms.
3. Four parallel agents mined Ch. 2–3, Ch. 4, Ch. 5–6 and Ch. 7–8 for candidate elements, each with a verbatim
   quote, its premises and the book's connective (about 130 candidates in all).
4. The candidates were merged: duplicates dropped, kept the load-bearing claims, each assigned to a
   Part in dependency order, and demonstrations written that cite exactly their parents.

`ref` gives the chapter of each quote. Quotes are kept short (one clause to two sentences): enough to
ground the claim, not a reproduction of the text. Keep it that way when extending, since the
built page is shareable.

## Links to other analyses

- `narrative` ids point to events in `../narrative_modeling/energy-2040.json` (Text2Story graph of
  the same book). The build checks that they exist.
- `V.P10` (augment the grid with autonomous dynamic control devices) carries a scholium linking it to
  the Lyra PRFAQ system. `../narrative_modeling/energy-2040-lyra-notes.md` maps book evidence to
  PRFAQ claims in detail.

## Regenerating energy-2040.txt

```bash
python - <<'EOF'
import zipfile, re, html
z = zipfile.ZipFile(r'C:\Users\claud\Desktop\Deepak Divan, Suresh Sharma - ENERGY 2040.epub')
opf = z.read('OEBPS/package.opf').decode('utf8')
items = {a: b for b, a in re.findall(r'<item[^>]*href="([^"]+)"[^>]*id="([^"]+)"', opf)}
items.update(dict(re.findall(r'<item[^>]*id="([^"]+)"[^>]*href="([^"]+)"', opf)))
with open('energy-2040.txt', 'w', encoding='utf8') as fh:
    for sid in re.findall(r'<itemref[^>]*idref="([^"]+)"', opf):
        x = z.read('OEBPS/' + items[sid]).decode('utf8')
        x = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', x, flags=re.S)
        x = re.sub(r'<(p|div|h\d|li|tr|br)[^>]*>', '\n', x)
        t = html.unescape(re.sub(r'<[^>]+>', '', x))
        t = re.sub(r'[ \t\xa0]+', ' ', t); t = re.sub(r'\n\s*\n+', '\n\n', t).strip()
        fh.write(f'\n\n===== {items[sid]} =====\n\n' + t)
EOF
```
