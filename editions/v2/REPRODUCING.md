# Reproducing the calculations

Use Python 3.9 or later. The program uses the standard library and runs offline.

```
python3 verify.py
```

Compare the six lines with [checks.txt](checks.txt). The [program](verify.py) stops if a check fails. The two eigenline checks use floating point. The remaining checks use integer or rational arithmetic.

The quarter grid supplies four fixed points and a two-cycle. The cancellation check tries 400 choices of scale and ratio. The matrix calculation uses 9,330 formal cyclic words. The words are algebraic examples and need not be itineraries of points on the torus. Of them, 2,006 give a unit diagonal on return. Reversing the product order deliberately changes the result in 8,102 examples at the parameter log(4). The last check compares the two centers at 161 ratios.

The estimates proving differentiability, the equality for all periodic returns and the obstruction to a continuous change of coordinates are proved in [Sections 2–4](main.pdf#page=2). The finite checks illustrate those arguments.

## Building the paper

With a complete TeX installation, work in a separate directory containing a copy of [main.tex](main.tex). Run the following command three times to resolve cross-references.

```
pdflatex -no-shell-escape -halt-on-error main.tex
```

The [table of notation](main.pdf#page=6) has 42 rows. Its section links lead to the start of the relevant section and its page links lead to the defining passages. The [notation record](main.notation.json) refers to the deposited PDF. TeX versions, fonts and timestamps can affect the bytes of a local build.

## Editions

The [first edition](https://doi.org/10.5281/zenodo.25408391) is preserved. The revised edition retains the date, theorem and proof. It uses a traditional layout, provides more detail on research and review contributions, and moves the notation table to page 6. The full declaration appears on page 5.
