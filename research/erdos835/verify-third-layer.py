#!/usr/bin/env python3
"""Verify a partial 17-coloring directly in the Johnson graph J(32,16)."""
import argparse
import json
from pathlib import Path

MOVING = (1 << 17) - 1
WHOLE = (1 << 32) - 1
FIXED = WHOLE ^ MOVING


def color_certificate(starters, sections):
    coloring = {}

    def assign(mask, color):
        assert bin(mask).count("1") == 16 and mask not in coloring
        coloring[mask] = color

    def fixed_point(f):
        return 1 << (17 + f)

    def moving_mask(vertices, shift):
        return sum(1 << ((v+shift) % 17) for v in vertices)

    for x in range(17):
        assign(FIXED | (1 << x), x)
    assert len(starters) == 15
    for f, starter in enumerate(starters):
        assert len(starter) == 8
        for shift in range(17):
            for edge in starter:
                assert len(edge) == 2 and 0 <= edge[0] < edge[1] < 17
                assign((FIXED ^ fixed_point(f)) | moving_mask(edge,shift), shift)
    assert len(coloring) == 2057

    seen = set()
    for section in sections:
        f, g = section["pair"]
        assert 0 <= f < g < 15 and (f,g) not in seen
        seen.add((f,g))
        base = FIXED ^ fixed_point(f) ^ fixed_point(g)
        assert len(section["triples"]) == 40
        for triple in section["triples"]:
            assert len(triple) == 3 and 0 <= triple[0] < triple[1] < triple[2] < 17
            for shift in range(17):
                assign(base | moving_mask(triple, shift), shift)
    for vertex,color in tuple(coloring.items()):
        assign(vertex ^ WHOLE, color)
    assert len(coloring) == 4114 + 1360*len(seen)
    return coloring


def verify_graph(coloring):
    point_masks = [1 << i for i in range(32)]
    edges = 0
    for vertex,color in coloring.items():
        shifted = (vertex & FIXED) | ((vertex << 1) & MOVING) | ((vertex >> 16) & 1)
        assert coloring[shifted] == (color+1) % 17
        present = [p for p in point_masks if p & vertex]
        absent = [p for p in point_masks if not p & vertex]
        for removed in present:
            for inserted in absent:
                other = vertex ^ removed ^ inserted
                if other > vertex and other in coloring:
                    assert coloring[other] != color
                    edges += 1
    return edges


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("starters", type=Path)
    parser.add_argument("sections", type=Path)
    args = parser.parse_args()
    coloring = color_certificate(json.loads(args.starters.read_text()), json.loads(args.sections.read_text()))
    edges = verify_graph(coloring)
    print(f"Verified cyclic equivariance and proper colors on {len(coloring)} vertices and {edges} edges.")
