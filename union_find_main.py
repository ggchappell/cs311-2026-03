#!/usr/bin/env python3
# union_find_main.py
# Glenn G. Chappell
# 2026-12-03
"""Simple main program for union_find.UF
For CS 311 Fall 2026
"""


import union_find  # For .UF


def check(uf, v1, v2, expected):
    """Union-Find, 2 verts, correct result -> ck in same component."""

    print(f"Checking vertices; expected result: {expected!s:5} ... ",
          end="")
    if (uf.find(v1) == uf.find(v2)) == expected:
        print("correct")
    else:
        print("INCORRECT ********************")


def user_pause(msg):
    """Print given message and wait for user to press ENTER."""

    assert isinstance(msg, str)

    print("", end="", flush=True)
    _ = input(msg)


# Main program
# Do some Union-Find operations and print the results.

if __name__ == "__main__":
    # Make Union-Find structure
    uf = union_find.UF()

    # Opening message
    print("Union-Find")
    print()

    V = 8  # Number of vertices

    # Create vertices
    print(f"Creating {V} vertices")
    print()
    for _ in range(V):
        uf.make_set()

    # Checks
    check(uf, 1, 4, False)
    check(uf, 5, 3, False)
    check(uf, 6, 0, False)
    check(uf, 3, 6, False)
    print()

    # Add edges
    print(f"Adding edges")
    print()
    uf.union(5, 0)
    uf.union(7, 4)
    uf.union(2, 6)
    uf.union(1, 7)
    uf.union(4, 3)
    uf.union(0, 2)

    # Checks
    check(uf, 1, 4, True)
    check(uf, 5, 3, False)
    check(uf, 6, 0, True)
    check(uf, 3, 6, False)
    print()

    # Add another edge
    print(f"Adding another edge")
    print()
    uf.union(0, 4)

    # Checks
    check(uf, 1, 4, True)
    check(uf, 5, 3, True)
    check(uf, 6, 0, True)
    check(uf, 3, 6, True)

    # Wait for user
    print()
    user_pause("Press ENTER to quit ")

