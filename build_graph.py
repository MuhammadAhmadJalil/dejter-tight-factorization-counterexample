"""Generate the explicit four-cube construction (Python 3, standard library)."""
import json
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VERTICES = list(product(range(2), range(2), range(2), range(4)))
# Vertex: (first cube bit, second cube bit, height: 0=top, 1=bottom, corner).

def label(v):
    a, b, h, i = v
    return f'{a}{b}-{("T", "B")[h]}{i}'


def permute(c, a, b):
    return c ^ 2 if (c % 2 == 0 and a) or (c % 2 == 1 and b) else c


def build():
    edges = {}

    def add(u, v, c, kind):
        a, b, _, _ = u
        key = tuple(sorted((label(u), label(v))))
        value = (permute(c, a, b), kind)
        if key in edges and edges[key] != value:
            raise ValueError(f'Inconsistent edge: {key}')
        edges[key] = value

    for a, b, h, i in VERTICES:
        u = (a, b, h, i)
        add(u, (a, b, h, (i + 1) % 4), (i + h) % 4, 'horizontal')
        if h == 0:
            add(u, (a, b, 1, i), (i + 2) % 4, 'vertical')
        v = (a ^ (i % 2 == 0), b ^ (i % 2 == 1), h, i)
        add(u, v, (i + 1 + 2*h) % 4, 'connector')

    return {'vertices': sorted(map(label, VERTICES)),
            'edges': [{'u': u, 'v': v, 'color': c, 'type': kind}
                      for (u, v), (c, kind) in sorted(edges.items())]}


if __name__ == '__main__':
    path = ROOT / 'graph.json'
    path.write_text(json.dumps(build(), indent=2) + '\n', encoding='utf-8')
    print(f'Wrote {path.name}')
