# Return of the sheet current in an elliptic film

Does the ideal homogeneous Bean film recover its entire sheet current after a first positive peak, a partial decrease without changing sign, and reloading to that peak? See page 2 for the exact model.

[26-page analysis](proof.pdf) · [text](proof.md) · [sources and checks](log.md)

**For review.** All such loops close precisely when the distance to the edge minus twice any increment of the virgin loading curve stays 1-Lipschitz. We give the obstacle reduction, a sufficient order criterion, the disk control, a weak-field interior result on ellipses and counterexamples for different, doubly symmetric analytic ovals. The ellipse problem remains open in this analysis.

## Checking a proposed disproof

Tested with Python 3.12.3. [barriers.py](barriers.py) verifies sufficient strict bounds, with an existence argument for finite witnesses on pages 22–24. The included [example.json](example.json) encloses two static states but is deliberately **not** a counterexample.

```sh
python -m pip install python-flint==0.9.0
python barriers.py example.json --bounds-only
python barriers.py example.json
```

The first should pass. The second should reject the unsupported strict excess. Use the second command with a new file for an actual witness. Use --bits to adjust ball precision.

- Use integers or quoted fractions for scalars. The ellipse has positive semiaxes aspect > 1 and 1. P and Q are strictly interior points. The proposed inner disk about P has radius inner. The integer directions sets the number of angular subdivisions, depth the allowed quadtree depth.
- For each of b > c ≥ 0 give load. If zero, no other data are needed for that block. Otherwise give lower and upper. Each has a positive gap and a list of terms [coefficient, height, center x, center y], with positive coefficients and heights and interior centers. The checker subtracts the gap for lower and adds it for upper. See page 22 for the source normalization.
- Failure to certify means the data or numerical resolution were insufficient. It is not a proof of return.

## Diagnostics

```sh
python -m pip install numpy==2.5.5 scipy==1.18.1
python audit.py
python scan.py
```

[audit.py](audit.py) checks the source formula by singular integration and compares constants in the nonelliptic example. [scan.py](scan.py) uses a periodic FFT approximation. Its disk comparisons and secant tests do not prove continuum inequalities.

[65 selected development records](development.jsonl) include literature checks, technical drafts, progress updates and test results. They are excerpts, not a full transcript. Four sections are marked as corrected versions. Use the final files for reproduction. Rebuild the PDF using [layout.tex](layout.tex), Pandoc and TeX Live:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each), including equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with search, derivation, programming, verification and writing.

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). The OpenRSI Foundation may archive and redistribute the pinned materials under these terms.
