"""Day 7 part 2, solved with the z3 constraint solver instead of merging locations.

    uv run --with z3-solver python day07/z3_alt.py [path/to/input]

Every line is a fact about unknown positions; z3 finds positions that make all of
them true, then we check that X could not be anywhere else.

Coordinates are fractions (Real), not whole numbers: some locations sit exactly
halfway between points whose coordinates add up to an odd number, so with whole
numbers there is no exact solution, and with rounding division z3 may pick a wrong X.
"""

import os
import re
import sys

from z3 import Real, Solver, sat, unsat


def solve(text: str) -> tuple[int, int]:
    xs: dict[str, Real] = {}
    ys: dict[str, Real] = {}

    def loc(name: str):
        """The two unknowns (x, y) for a location, made the first time it is seen."""
        if name not in xs:
            xs[name], ys[name] = Real(f"{name}_x"), Real(f"{name}_y")
        return xs[name], ys[name]

    s = Solver()
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
            kx, ky = loc(m[1])
            s.add(kx == int(m[2]), ky == int(m[3]))
        elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            (kx, ky), (fx, fy) = loc(m[1]), loc(m[4])
            s.add(kx == fx + int(m[2]), ky == fy + int(m[3]))
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            (kx, ky), (ax, ay), (bx, by) = loc(m[1]), loc(m[2]), loc(m[3])
            # K is the midpoint of A and B
            s.add(2 * kx == ax + bx, 2 * ky == ay + by)
        else:
            raise ValueError(f"can't parse: {line!r}")

    x, y = loc("X")
    if s.check() != sat:
        raise ValueError("the lines contradict each other")
    model = s.model()
    ans_x, ans_y = model[x], model[y]

    # X is only the answer if it is the only possible X: ask for a solution with X anywhere else
    s.add((x != ans_x) | (y != ans_y))
    if s.check() != unsat:
        raise ValueError("the lines don't pin down X")

    return ans_x.as_long(), ans_y.as_long()


def main() -> None:
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        # same lookup as aoc2026.read_input: ./input, else day07/input
        path = "input" if os.path.exists("input") else os.path.join("day07", "input")
    with open(path) as f:
        print(f"part 2: {solve(f.read())}")


if __name__ == "__main__":
    main()
