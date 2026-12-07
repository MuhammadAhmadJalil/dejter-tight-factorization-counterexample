"""Verify the counterexample from its edge list, independently of the generator."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def edge(u, v):
    return tuple(sorted((u, v)))


def verify(data):
    vertices = set(data['vertices'])
    require(len(vertices) == len(data['vertices']) == 32, 'Expected 32 distinct vertices')
    adj = {v: set() for v in vertices}
    colors = {}
    for e in data['edges']:
        u, v, c = e['u'], e['v'], e['color']
        require(u in vertices and v in vertices and u != v, 'Invalid endpoint or loop')
        require(edge(u, v) not in colors, 'Repeated edge')
        require(type(c) is int and c in range(4), 'Invalid color')
        colors[edge(u, v)] = c
        adj[u].add(v)
        adj[v].add(u)
    require(len(colors) == 64, 'Expected 64 edges')
    require(all(len(n) == 4 for n in adj.values()), 'Not 4-regular')
    reached = set()
    stack = [min(vertices)]
    while stack:
        u = stack.pop()
        if u not in reached:
            reached.add(u)
            stack.extend(adj[u] - reached)
    require(reached == vertices, 'Disconnected graph')

    # Enumerate triangles by testing the edges induced by each vertex triple.
    triangles = sum(v in adj[u] and w in adj[u] and w in adj[v]
                    for u, v, w in combinations(sorted(vertices), 3))
    require(triangles == 0, 'Contains a triangle')

    # Opposite vertices of a square have two common neighbors. The same
    # square is found twice, so deduplicate by its four undirected edges.
    squares = set()
    for u, v in combinations(sorted(vertices), 2):
        for a, b in combinations(sorted(adj[u] & adj[v]), 2):
            squares.add(frozenset((edge(u, a), edge(a, v), edge(v, b), edge(b, u))))
    require(len(squares) == 32, 'Expected 32 squares')
    multiplicity = Counter(e for square in squares for e in square)
    signatures = Counter(tuple(sorted((multiplicity[edge(u, v)] for v in adj[u]), reverse=True))
                         for u in vertices)
    require(signatures == {(3, 2, 2, 1): 32}, f'Unexpected signatures: {signatures}')
    require(all({colors[edge(u, v)] for v in adj[u]} == set(range(4))
                for u in vertices), 'Improper coloring')
    require(all({colors[e] for e in square} == set(range(4)) for square in squares),
            'A square is not rainbow')
    counts = Counter(colors.values())
    require(counts == {c: 16 for c in range(4)}, 'Unexpected color class sizes')
    print('Vertices: 32\nEdges: 64\nConnected: yes\nDegree: 4\nTriangles: 0\nGirth: 4')
    print('Squares: 32\nSignature (3, 2, 2, 1): 32/32 vertices')
    print('Proper edge-coloring: yes\nRainbow squares: 32/32\nEdges per color: 16')
    print('PASS: counterexample verified.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('graph', nargs='?', type=Path,
                        default=Path(__file__).with_name('graph.json'))
    verify(json.loads(parser.parse_args().graph.read_text(encoding='utf-8')))
