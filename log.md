# Checks and limitations, 27 December 2026

## Scope and literature

The [2019 interior-pull paper](https://doi.org/10.1088/1751-8121/ab3cb1) treats the same physical model. In its §2 and near Fig. 6 it asks if a mixed region reaches the critical point, particularly at 7/16. Its lower-bound comparison, including equation (18), motivated our necessary and sufficient condition. Our question is whether there can be a mixed interval in adsorption weight, followed by a gap and then more mixed windows, at one fixed pulling location. In the note each such weight is tested by varying the applied force. This is distinct from multiple transitions in a single force scan.

We checked arXiv by topic and author, DOI metadata and citations through Crossref, OpenCitations, OpenAlex and Semantic Scholar, with catalog searches. Some OpenAlex requests were rate limited. Examples of later treatments include [uniform blocks](https://arxiv.org/abs/2008.08699), [stars](https://arxiv.org/abs/2203.05470), [endpoint scaling](https://arxiv.org/abs/2211.13422), [angled pulling](https://arxiv.org/abs/2511.21036) and [compression in boxes and tubes](https://arxiv.org/abs/2612.27683). The bounds for the square-lattice constant in §21 concern the unweighted model; [weighted-walk techniques](https://arxiv.org/abs/2508.01993) give further context for upper estimates. We did not find the precise disconnection question or a resolution. This is not an exhaustive literature claim.

## Analytical checks

* The upper bound splits at the first wall return after pulling. The returning segment receives a complementary field. Its terminal contact is counted once. A walk pulled on the wall itself is handled separately.
* The unequal-arm construction permits returning walks of a different length. Force convexity bounds the required return length strictly below the available length whenever the mixed candidate wins. A free column absorbs the height discrepancy without shifting the pulled index. The formula at nondifferentiable pressures follows by perturbing both fields, not by assuming smoothness.
* Independently of that construction, the equal-arm bound in the source proves sufficiency for a window. The upper bound proves necessity including equality. A window is open by the uniform Lipschitz estimate. Strict excess implies simultaneous extensive contacts and height in probability.
* At 7/16 the elementary and published input ranges are separate. Neither reaches the supercritical endpoint. In the main disconnection test a separator at the putative upper limit need not work throughout the lower range; the sign of the cross product supplies the actual implication.

## Finite computations

All 79 nonzero counts through length 22 agree between a direct irreducibility search and renewal subtraction from unrestricted bridge enumeration. All 7- and 8-letter states and edges were independently checked by a zero-displacement test. The main upper proof does not divide by zero on trapped states: it uses only entrywise comparisons of nonnegative integers. Floating short-memory exploratory estimates in the development file are not upper certificates. The six rejection tests cover insufficient renewal weight, a too-small upper candidate, two failed separator tests and two invalid locations. Both analytical comparison ranges were checked by exact rational subdivision.

The conditional bound 2.6413 is tighter than the published upper input used here. A decimal estimate near 2.63816 is not a proof of the required hypothesis. The development records are selected research excerpts, including drafts and a wording correction, not a complete transcript.
