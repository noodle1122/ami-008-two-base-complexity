"""Finite exact-arithmetic examples for the periodic dictionary in Section 5."""
from fractions import Fraction as F
from itertools import product


def P(label, x):
    return label * x * x + (1 - label) * x + 2 * label


def G(word, x, a):
    return sum((P(c, x+i) * a**i for i,c in enumerate(word)), F(0))


def test(word, a):
    d = len(word)
    s = a**d
    c0, f1, f2 = (G(word, n, a) for n in range(3))
    c2 = (f2 - 2*f1 + c0)/2
    c1 = f1 - c0 - c2
    u = c2/(1-s)
    v = (c1 + s*2*d*u)/(1-s)
    w = (c0 + s*(u*d*d+v*d))/(1-s)
    def A(x):
        return u*x*x+v*x+w
    for x in [-2, 0, 4]:
        assert A(x)-s*A(x+d) == G(word, x, a)
        for k in [0, 1, 2, 7]:
            assert G(word*k,x,a) == A(x)-s**k*A(x+k*d)


tests=0
for d in range(1,6):
    for word in product(range(2), repeat=d):
        for a in [F(1,2),F(-1,3),F(2,5)]:
            test(word,a)
            tests += 1
print(f"PASS: {tests} exact word/base cases for periodic dictionary identity")
