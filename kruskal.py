#!/usr/bin/env python3
# kruskal.py
# Glenn G. Chappell
# 2026-12-03
"""Kruskal's Algorithm.
For CS 311 Fall 2026
"""


import union_find  # For .UF
import itertools   # For .combinations


# CONVENTIONS

# A GRAPH, in this program, is finite and simple; that is, there is no
# edge from a vertex to itself, and each pair of vertices has at most
# one edge joining them.
#
# We use V for the number of vertices in a graph. Vertices are numbered
# 0 .. V-1.
#
# An edge is represented as a 2-tuple of vertices (its endpoints).
#
# A graph is represented by adjacency lists. Adjacency lists are stored
# in a list of size V, each item of which is a list. Item #i is a list
# of the neighbors of vertex i, in ascending order.
#
# A WEIGHTED GRAPH (weights on edges) is represented by a matrix of
# weights, possibly along with adjacency lists. The matrix is stored as
# a list of lists with size V, in which all items have size V. Entry
# [i][j] holds the weight of the edge with endpoints i, j, if this edge
# exists. Otherwise it holds the special value NO_EDGE.
#
# To create a weighed graph represented as above, first set a variable V
# to the number of vertices. Call empty_wt_matrix, passing V, to get a
# weight matrix for an V-vertex graph with all weights set to NO_EDGE.
# Make zero or more calls to set_wt to set the weights of various edges.
# Lastly, call make_adj_lists to get adjacency lists for the graph.


NO_EDGE = -1  # In weight matrix, represents no edge


def kruskal(adj_lists, wt_matrix):
    """Weighted graph -> min spanning tree; use Kruskal's Alg.
    """

    assert isinstance(adj_lists, list)
    V = len(adj_lists)  # Number of vertices in graph

    assert isinstance(wt_matrix, list)
    assert len(wt_matrix) == V
    for row in wt_matrix:
        assert isinstance(row, list)
        assert len(row) == V

    # Set up data
    uf = union_find.UF()
               # Union-Find structure
    for _ in range(V):
        uf.make_set()
    all_edges = [ (a, b) for a, b in itertools.combinations(range(V), 2)
                  if wt_matrix[a][b] != NO_EDGE ]
               # List of all edges in graph
    tree = []  # Edges in tree

    # NOW THE ACTUAL ALGORITHM

    # Sort the list of all edges
    all_edges.sort(key=lambda e: wt_matrix[e[0]][e[1]])

    # Build the minimum spanning tree
    for (a, b) in all_edges:
        if uf.find(a) != uf.find(b):
            tree.append((a, b))
            uf.union(a, b)

    # Done
    return tree


def empty_wt_matrix(V):
    """Return weight matrix for an edgeless graph with V vertices."""

    assert isinstance(V, int)
    assert V >= 0

    return [ [ NO_EDGE for _ in range(V) ] for _ in range(V) ]


def set_wt(wt_matrix, a, b, wt):
    """Given weight matrix, add edge a-b to graph with given weight."""

    assert isinstance(wt_matrix, list)
    V = len(wt_matrix)
    assert isinstance(a, int)
    assert 0 <= a < V
    assert isinstance(b, int)
    assert 0 <= b < V
    assert isinstance(wt, int)
    assert wt > 0

    wt_matrix[a][b] = wt
    wt_matrix[b][a] = wt


def make_adj_lists(wt_matrix):
    assert isinstance(wt_matrix, list)
    V = len(wt_matrix)

    adj_lists = [ [] for _ in range(V) ]
    for a in range(V):
        for b in range(V):
            if wt_matrix[a][b] != NO_EDGE:
                adj_lists[a].append(b)
    return adj_lists


def print_wt_matrix(wt_matrix):
    assert isinstance(wt_matrix, list)
    V = len(wt_matrix)

    print("    | ", end="")
    for col in range(V):
        print(f"{col:3} ", end="")
    print()

    print(" ---+-", end="")
    for col in range(V):
        print("----", end="")
    print()

    for row in range(V):
        print(f"{row:3} | ", end="")
        for col in range(V):
            value = wt_matrix[row][col]
            if value == NO_EDGE:
                print("  -", end="")
            else:
                print(f"{value:3}", end="")
            print(" ", end="")
        print()


def print_adj_lists(adj_lists):
    V = len(adj_lists)
    for a in range(V):
        print(f"{a:3}: ", end="")
        print(", ".join([ str(b) for b in adj_lists[a] ]))


def user_pause(msg):
    """Print given message and wait for user to press ENTER."""

    assert isinstance(msg, str)

    print("", end="", flush=True)
    _ = input(msg)


# Main program
# Compute a minimum spanning tree using function kruskal. Print graph
# and result.

if __name__ == "__main__":
    # Opening message
    print("Weighted Graph")
    print()

    V = 5  # Number of vertices in graph

    # Make weight matrix
    wt_matrix = empty_wt_matrix(V)
    set_wt(wt_matrix, 0, 1, 7)
    set_wt(wt_matrix, 0, 2, 6)
    set_wt(wt_matrix, 0, 3, 2)
    set_wt(wt_matrix, 0, 4, 8)
    set_wt(wt_matrix, 1, 2, 3)
    set_wt(wt_matrix, 1, 4, 4)
    set_wt(wt_matrix, 2, 3, 5)
    set_wt(wt_matrix, 2, 4, 1)
    set_wt(wt_matrix, 3, 4, 9)

    # Print weights
    print("Weight matrix:")
    print_wt_matrix(wt_matrix)
    print()

    # Compute & print adjacency lists
    adj_lists = make_adj_lists(wt_matrix)
    print("Adjacency lists:")
    print_adj_lists(adj_lists)
    print()

    # Pause before running algorithm
    user_pause("Press ENTER to run Kruskal's Algorithm ")
    print()

    # Run Kruskal's Algorithm & print result
    print(f"Running Kruskal's Algorithm ... ",
          end="", flush=True)
    tree = kruskal(adj_lists, wt_matrix)
    print("DONE", flush=True)
    print()

    print("Edges in minimum spanning tree:")
    if len(tree) == 0:
        print("[NONE]")
    for e in tree:
        print(f"  {e}")

    # Wait for user
    print()
    user_pause("Press ENTER to quit ")

