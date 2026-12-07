# A counterexample to Dejter's Conjecture 1

An explicit 32-vertex graph disproving the `(3,2,2,1)` case of Conjecture 1 in Italo José Dejter's *Tight factorizations of girth-g-regular graphs* (2025).

The graph is connected, simple, 4-regular, and has girth 4. Every vertex has signature `(3,2,2,1)`, yet the graph admits a proper four-edge-coloring in which every 4-cycle contains all four colors.

## 1. Source and statement

Italo José Dejter, *Tight factorizations of girth-g-regular graphs*, Open Journal of Discrete Applied Mathematics **8**(3), 59–92 (2025), Section 4, Conjecture 1. DOI: [10.30538/psrp-odam2025.0123](https://doi.org/10.30538/psrp-odam2025.0123).

Conjecture 1 asserts that girth-4-regular graphs with signatures `(3,2,2,1)` and `(4,4,4,3)` are not edge-girth chromatic. The signature of a vertex is the nonincreasing list of the numbers of girth cycles containing its incident edges. An edge-girth coloring is a proper edge-coloring using as many colors as the girth, with each girth cycle receiving every color.

The construction below refutes the first case only.

## 2. Construction

Take four disjoint copies of the ordinary cube graph, labeled `00`, `10`, `01`, and `11`. Label the four corners of each top and bottom face `0,1,2,3` in cyclic order, with corresponding corners connected vertically.

Add one connector edge at every vertex, joining it to the vertex at the same corner and height in another cube:

- At even corners (0 and 2), flip the first bit of the cube label.
- At odd corners (1 and 3), flip the second bit.

Each connector is an undirected edge, included only once. The resulting graph has 32 vertices, 48 cube edges, and 16 connectors. Each vertex has degree 4. There are no loops or parallel edges. Since every cube is connected and the cube labels are connected through the two possible bit flips, the entire graph is connected.

Equivalently, this is the prism of a cubic 16-vertex graph obtained by applying the same connector rule to four disjoint 4-cycles.

## 3. Girth and signature

The connectors form a perfect matching, so no simple cycle can traverse two connectors consecutively. A closed cycle must flip each bit of the cube label an even number of times.

Consequently a triangle cannot use connectors: using one cannot return to the starting cube, and using two would require consecutive connectors in a triangle. There are no triangles within a cube either. The graph contains square faces, so its girth is 4.

A 4-cycle either stays within a cube or uses exactly two connectors, separated by two cube edges. Both connectors must flip the same bit, and the two cube edges must move between the same pair of corner-height positions. Horizontal cube edges join corners of opposite parity, so they cannot occur in such a cycle. The two cube edges must therefore be vertical, at the same corner in two different cubes.

This describes every square: 24 original cube faces and 8 additional squares formed by pairs of vertical edges and connectors. There are 32 squares in total.

| Edge incident to a vertex | Cube faces | Additional squares | Total |
| --- | ---: | ---: | ---: |
| Vertical edge | 2 | 1 | 3 |
| First horizontal edge | 2 | 0 | 2 |
| Second horizontal edge | 2 | 0 | 2 |
| Connector | 0 | 1 | 1 |

Thus every vertex has signature `(3,2,2,1)`.

## 4. Edge-girth coloring

Use colors `0,1,2,3`. The base pattern for cube `00` is given below. Horizontal entries in column `i` refer to the edge from corner `i` to corner `(i+1) mod 4` at the indicated height. Other entries refer to the edge at corner `i`.

| Edge | 0 | 1 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: |
| Top horizontal | 0 | 1 | 2 | 3 |
| Bottom horizontal | 1 | 2 | 3 | 0 |
| Vertical | 2 | 3 | 0 | 1 |
| Top connector | 1 | 2 | 3 | 0 |
| Bottom connector | 3 | 0 | 1 | 2 |

For the other cubes, apply the following commuting permutations of the base colors:

- First bit 1: swap colors 0 and 2.
- Second bit 1: swap colors 1 and 3.

At an even corner, connector colors are 1 and 3 and are fixed by the swap `(0 2)`; at an odd corner, they are 0 and 2 and are fixed by `(1 3)`. The two endpoints therefore assign the same color to each connector.

The coloring is proper. At top corner `i` the incident base colors, modulo 4, are `i-1, i, i+2, i+1`; at bottom corner `i` they are `i, i+1, i+2, i+3`. Each list contains all four colors, and permutations preserve this property.

Both horizontal faces are rainbow. The four edges of the side face between corners `i` and `i+1` have base colors `i, i+1, i+2, i+3` modulo 4, so every original cube face is also rainbow.

For an additional square at an even corner, the two connectors have colors 1 and 3, and its two vertical edges have colors 0 and 2 because crossing the connector swaps those colors. At an odd corner the roles reverse. Any common permutation from the other cube bit preserves distinctness.

Every 4-cycle is therefore rainbow. The proper coloring proves that the chromatic index is 4 (the degree provides the lower bound). Hence the graph is girth-4-regular in Dejter's sense and is edge-girth chromatic, contradicting the `(3,2,2,1)` assertion of Conjecture 1. The four color classes form a tight 1-factorization. ∎

![Four-cube construction with labeled connector stubs](counterexample.svg)

The diagram shows connectors as paired, labeled stubs to keep the drawing readable. Each pair represents one edge, not two.

## 5. Reproduce the verification

Requires Python 3.8 or later; no external packages are required.

```bash
python verify.py
```

Expected output:

```text
Vertices: 32
Edges: 64
Connected: yes
Degree: 4
Triangles: 0
Girth: 4
Squares: 32
Signature (3, 2, 2, 1): 32/32 vertices
Proper edge-coloring: yes
Rainbow squares: 32/32
Edges per color: 16
PASS: counterexample verified.
```

The verifier reads the explicit JSON edge list without importing the generator. It enumerates triangles and squares directly, computes every vertex signature, and checks all vertex and square color constraints. To regenerate the graph, run:

```bash
python build_graph.py
python verify.py
```

## 6. Repository contents

| File | Purpose |
| --- | --- |
| `README.md` | Construction, proof, and citation |
| `graph.json` | Complete vertex list and colored undirected edge list |
| `build_graph.py` | Deterministic construction from the four-cube rules |
| `verify.py` | Standalone verifier for the explicit graph |
| `counterexample.svg` | Labeled diagram of the colored construction |
| `LICENSE` | MIT license for repository materials |

## Scope

This counterexample was documented on 7 December 2026. No claim of publication priority or minimality is made. The `(4,4,4,3)` case of Conjecture 1 is not addressed here.