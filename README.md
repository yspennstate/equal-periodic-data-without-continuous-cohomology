# Equal periodic data without continuous cohomology

Zenodo: [10.5281/zenodo.25408391](https://doi.org/10.5281/zenodo.25408391)

**Two rules move arrows around a surface. Start with the same arrow and travel around any closed route. The two final arrows always match, in length and direction. Can a continuous change of coordinates make them agree at every step?**

**In general, no.** Even when the rules have as many continuous derivatives as you specify in advance, the required change of coordinates can be forced to jump.

[Read the paper, second edition](editions/v2/main.pdf) · [LaTeX source](editions/v2/main.tex) · [Try the illustrated proof](https://yspennstate.github.io/math-brain/walks/equal-periodic/)

## What a round trip hides

Suppose the first step doubles a length and the second triples it. The total factor is six. Now measure in units five times as small at the halfway point. The outward step multiplies the reading by ten. The return step multiplies it by three fifths. The trip still multiplies the original length by six.

For an arrow in the plane, each step can also change direction. The order of the steps matters. The paper asks for exactly the same final arrow **at every starting point** of every closed route. Even this much agreement leaves something undetermined.

## Where continuity fails

The construction uses two points on a torus. Close to either point, you can approach along rings on which a sideways displacement equals one, or through gaps where it vanishes. If a change of coordinates is continuous, both approaches must give the same limit.

Could a different choice of coordinates remove the jump? Section 4 shows that after a change of frame, any continuous solution must reduce almost everywhere to two nonzero scale factors, $c$ and $d$. The same two numbers must work near both points.

For example, choose two rules whose parameters differ by the natural logarithm of 4. Near the first point, the sideways jump disappears only if $d=c$. Near the second, it disappears only if $d=4c$. Either condition alone is possible. Together they would force $c=0$, which would collapse a direction.

Sections 2 and 3 explain how the matrix rules stay regular despite the jumps. At each scale the interior terms cancel in pairs. Section 4 shows why the two limits cannot be reconciled. A bounded measurable change of coordinates with bounded inverse does exist.

## Follow the argument

- [Reproduce the calculations](editions/v2/REPRODUCING.md) or inspect the [program](editions/v2/verify.py) and [output](editions/v2/checks.txt).
- [Question 4.5 in Victoria Sadovskaya’s survey](https://vsadovskaya.github.io/Papers/bookchapter.pdf#page=9) gives the original problem. For related positive results, see [Sadovskaya](https://doi.org/10.1017/etds.2014.43), [Backes](https://arxiv.org/abs/1308.6539) and [Kalinin and Sadovskaya](https://arxiv.org/abs/2604.13401).
