"""Exact length-r Schur coefficients for complete multipartite graphs."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate, permutations, product
from math import factorial, prod


def parts(n, bound):
    if not n:
        yield ()
        return
    for a in range(min(n, bound), 0, -1):
        for tail in parts(n-a, a):
            yield (a,) + tail


@lru_cache(None)
def kostka(shape, weight):
    if not weight:
        return int(not shape)
    if len(shape) > len(weight):
        return 0
    if len(weight) == 1:
        return int(shape == weight)
    ranges = (range(b, a+1) for a, b in zip(shape, shape[1:] + (0,)))
    return sum(kostka(tuple(y for y in z if y), weight[:-1])
               for z in product(*ranges) if sum(z) == sum(weight[:-1]))


def factor(row, target):
    def match(x):
        if not x:
            yield (), 1
            return
        for tail, sign in match(x[1:]):
            yield x[:1] + tail, sign
        if len(x) >= 2:
            for tail, sign in match(x[2:]):
                yield (x[0]+1, x[1]-1) + tail, -sign
    return sum(s for v, s in match(row) if sorted(v, reverse=True) == list(target))


def parity(x):
    return (-1)**sum(a < b for i, a in enumerate(x) for b in x[i+1:])


def support(mu):
    r = len(mu)
    delta = tuple(reversed(range(r)))
    counts = Counter()
    for d in permutations(delta):
        z = tuple(a+b for a, b in zip(mu, d))
        if len(set(z)) == r:
            shape = tuple(a-b for a, b in zip(sorted(z, reverse=True), delta))
            counts[shape] += parity(d)*parity(z)
    return {x: v for x, v in counts.items() if v}


def block_means(mu):
    for ends in product((0, 1), repeat=len(mu)-1):
        start = 0
        shape = ()
        sign = 1
        for i, end in enumerate(ends+(1,), 1):
            if end:
                k = i-start
                shape += (sum(mu[start:i])//k,) * k
                sign *= (-1)**(k*(k-1)//2)
                start = i
        yield shape, sign


totals = Counter()
for n in range(1, 15):
    shapes = list(parts(n, n))
    for r in range(1, n+1):
        rows = [x for x in shapes if len(x) == r]
        for mu in rows:
            mult = prod(factorial(z) for z in Counter(mu).values())
            coeff = {}
            for x in rows:
                coeff[x] = mult*int(mu == x) - sum(
                    v*kostka(y, x) for y, v in coeff.items() if v)
                totals["pairs"] += 1
                ds = [a-b for a, b in zip(accumulate(mu), accumulate(x))]
                if not set(ds) <= {0, 1}:
                    continue
                start, prediction, blocks = 0, mult, 0
                for j, d in enumerate(ds):
                    if not d:
                        if start < j:
                            prediction *= factor(x[start:j+1], mu[start:j+1])
                            blocks += 1
                        start = j+1
                assert prediction == coeff[x], (x, mu, prediction, coeff[x])
                totals["interval"] += 1
                totals["multiple"] += int(blocks >= 2)
                totals["negative"] += int(prediction < 0)
                totals["zero"] += int(prediction == 0)
            nonzero = {x: v for x, v in coeff.items() if v}
            separated = all(a-b >= r for a, b in zip(mu, mu[1:]))
            assert len(nonzero) <= factorial(r)
            assert (len(nonzero) == factorial(r)) == separated
            if r <= 6:
                assert nonzero == support(mu)
                totals["sorted expansions"] += 1
for r in range(2, 9):
    mu = tuple(range(2*r-1, 0, -2))
    coeff = support(mu)
    means = dict(block_means(mu))
    assert len(means) == 2**(r-1)
    assert all(coeff.get(x) == v for x, v in means.items())
    sharp = support(tuple(1+i*r for i in reversed(range(r))))
    assert Counter(sharp.values()) == {1: factorial(r)//2, -1: factorial(r)//2}
    print(r, len(means), len(sharp))
print(dict(totals))
