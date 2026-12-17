# Two-base Block Complexity and Separation of Multiplicative Rays

AMI research report, v1.0.1 (2026-12-17)

## Abstract

The arithmetic separation theorem splits algebraic linear relations among low-complexity series by multiplicative class. Its sparse-scale rational approximation bound fixes the logarithmic height budget before the requested accuracy. No all-scale claim is made for Liouville numbers.

## Main theorem

Let r and s be multiplicatively independent integer bases, both greater than one. For each irrational real number, the upper limit of (p_r(n)+p_s(n))/n is infinite, where p_b counts length-n blocks in the fractional base-b expansion. If the ratio is bounded along an unbounded subsequence, the number is Liouville. In particular the ratio tends to infinity for every non-Liouville irrational.

## Prior work and scope

Bugeaud and Kim (2017), DOI 10.5802/aif.3134, Theorem 1.3 gives additive divergence of p_r(n)+p_s(n)-2n. Becher, Bugeaud and Lew Deveali, arXiv:2612.09007, concern zero entropy and normality, not the common sparse-scale bound. Bilu, arXiv:0907.2098, Theorem 2.5 supplies the fixed-form Subspace Theorem. The candidate distinction is the multiplicative-class separation and the sparse-scale conclusion.

## Review and verification

An independent AI written review checked the finite-dimensional amplification before applying the Subspace Theorem, the Laurent pivot and width arguments, and the uniform height budget. There is no Lean formalization, and computation cannot verify the limiting assertions.

[English PDF](paper.pdf) · [LaTeX source](paper.tex) · [Verification](VERIFY.md) · [Review summary](REVIEW.md) · [中文说明](SUMMARY-ZH.md) · [Citation](CITATION.bib)

AI research agents developed the mathematics and carried out independent internal checks; an AI coordinator handled the final technical check and release. Zhang Xun is the human project initiator and maintainer, not a mathematical author. Neither a human nor an AI is listed as a mathematical author. This report has not received external peer review. No priority claim is made.

Report errors or relevant literature via [Issues](https://github.com/noodle1122/ami-008-two-base-complexity/issues). Public availability does not grant a new reuse licence.

### Primary sources

- [Bugeaud–Kim, Theorem 1.3](https://aif.centre-mersenne.org/articles/10.5802/aif.3134/)
- [Becher–Bugeaud–Lew Deveali](https://arxiv.org/abs/2612.09007)
- [Bilu, Theorem 2.5](https://www.numdam.org/item/AST_2008__317__1_0.pdf)
