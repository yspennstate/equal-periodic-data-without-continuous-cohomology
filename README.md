# Equal periodic data without continuous cohomology

**Joshua Paik and Yitzchak Shmalo** · 19 December 2026 · Preprint

[Read the four-page paper](main.pdf) · [LaTeX source](main.tex) · [Reproduce the checks](verify.py)

**Abstract.** Two matrix rules can agree on every return along every periodic orbit and still admit no continuous change of coordinates between them. We construct such rules on the two-torus for any prescribed finite order of differentiability. A bounded measurable change of coordinates works everywhere.

## The question

Two rules move vectors along the same orbits. Start at any point that eventually returns to itself. By the time the point comes back, the two rules have done exactly the same thing to every vector. Can a continuous choice of coordinates make the rules agree at every step?

**In general, no.** On a mixing automorphism of the two-torus we construct a family of upper triangular, determinant-one matrices with identical return products. Any two different members admit a bounded Borel change of coordinates with bounded inverse. No continuous one exists. The construction works for each prescribed finite number of derivatives. The growth parameter depends on that number.

## Why two points matter

Figure 1 shows two orbits with four different limits. Near the middle of each orbit, an auxiliary shear takes the value one on a sequence of rings and zero in the gaps. Both values occur arbitrarily close to the center. For a potential continuous change of coordinates, the rings and gaps at the first center force a ratio to be one. At the second, they force that same ratio to be the exponential of the difference of the two parameters. These demands agree only when the parameters agree.

The surprising part is that the matrix rules themselves can have many derivatives even though the shear jumps. Equation (4) gives the reason. At every scale all the interior terms cancel in pairs. The two terms left over are small enough even after differentiation.

## Reading and verification

| Where | What to check |
| --- | --- |
| Page 1 | The product at each starting point and the order of the factors. |
| Page 2 | The two surviving terms and the derivative estimate. |
| Page 3 | The return formula, growth comparison and incompatible continuity conditions. |
| Page 4 | Each symbol has two links. The section number opens the relevant section and the page number opens its definition. |

Run `python3 verify.py` offline with Python 3.9 or later. It uses only the standard library. Compare the output with [checks.txt](checks.txt).

The simple grid calculation is exact. The two eigenline residuals use floating point. The remaining checks use integer and rational arithmetic. They cover 400 choices of scale and ratio and 9,330 cyclic words. Every cyclic word is tested at two parameters. The test also reverses the product order on purpose to check that the calculation is sensitive to order. These finite algebraic examples are independent of the proof of convergence and the obstruction to continuity.

Build the PDF with three passes of `pdflatex -no-shell-escape -halt-on-error main.tex`. The [notation record](main.notation.json) refers to the exact deposited file. A fresh build can differ in timestamps and local font metadata.

## Background

The question is [Question 4.5 in Victoria Sadovskaya’s survey](https://vsadovskaya.github.io/Papers/bookchapter.pdf#page=9). Positive results use additional hypotheses. See [Sadovskaya](https://doi.org/10.1017/etds.2014.43), [Backes](https://arxiv.org/abs/1308.6539) and [Kalinin and Sadovskaya](https://arxiv.org/abs/2604.13401). The last result assumes sufficiently narrow periodic data. Our example allows the required width to be arbitrarily large.

The AI disclosure, acknowledgments, funding and competing interest statement appear on page 3.
