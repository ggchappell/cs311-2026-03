#!/usr/bin/env python3
# short_path.py
# Glenn G. Chappell
# Started: 2026-12-01
# Updated: 2026-12-02
"""Shortest Path via Almost-Dijkstra's Algorithm.
For CS 311 Fall 2026
Based on prim.py
"""


import heapq  # For .heappush, .heappop


# CONVENTIONS

# A GRAPH, in this program, is finite and simple; that is, there is no
# edge from a vertex to itself, and each pair of vertices has at most
# one edge joining them.
#
# We use V for the number of vertices in a graph. Vertices are numbered
# 0 .. V-1.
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


def almost_dijkstra(adj_lists, wt_matrix, start):
    """Weighted graph & start vert -> shortest path tree.
    Use Dijkstra's Algorithm, except the Priority Queue holds edges.
    """

    class _Edge:
        """Internal-use class for holding a graph edge.
        Has a comparison function appropriate for use in a Priority
        Queue whose front item is the Edge of least cost.
        Cost = distance of "near" vertex + weight of edge.
        """

        def __init__(self, a, b):
            """Create Edge given its endpoints."""

            self.a = a
            self.b = b

        def __lt__(self, other):
            """Comparison for Priority Queue."""

            dist_self = distance[self.a]
            assert dist_self is not None
            wt_self = wt_matrix[self.a][self.b]
            assert wt_self != NO_EDGE
            dist_other = distance[other.a]
            assert dist_other is not None
            wt_other = wt_matrix[other.a][other.b]
            assert wt_other != NO_EDGE
            return dist_self + wt_self < dist_other + wt_other

    assert isinstance(adj_lists, list)
    V = len(adj_lists)  # Number of vertices in graph

    assert isinstance(wt_matrix, list)
    assert len(wt_matrix) == V
    for row in wt_matrix:
        assert isinstance(row, list)
        assert len(row) == V
    assert isinstance(start, int)
    assert 0 <= start < V

    # Set up data
    reachable = [ False for _ in range(V) ]
               # Is each vertex reachable?
    distance = [ None for _ in range(V) ]
               # Distance from start; valid if vertex is reachable
    tree = []  # Edges in tree; each is a tuple of vertices: (a, b)
    pq = []    # Priority Queue of edges; front edge has least cost,
               #  where cost = dist of "near" endpoint + weight of edge

    # NOW THE ACTUAL ALGORITHM

    # Handle start vertex
    reachable[start] = True
    distance[start] = 0
    for nbr in adj_lists[start]:
        if not reachable[nbr]:
            heapq.heappush(pq, _Edge(start, nbr))

    # Repeat until done with all edges
    while pq:
        # We want least-cost edge from reachable to not-reachable
        e = heapq.heappop(pq)

        # Check "far" endpoint of edge. Reachable?
        u = e.b
        if reachable[u]:
            continue

        # Handle new edge (e) & its "far" vertex (u)
        tree.append((e.a, e.b))
        if len(tree)+1 == V:  # Easy optimization
            break

        reachable[u] = True
        distance[u] = distance[e.a] + wt_matrix[e.a][u]
        for nbr in adj_lists[u]:
            if not reachable[nbr]:
                heapq.heappush(pq, _Edge(u, nbr))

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
# Compute a minimum spanning tree using function almost_dijkstra. Print
# graph and result.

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
    user_pause("Press ENTER to run Almost-Dijkstra's Algorithm ")
    print()

    # Run Almost-Dijkstrsa's Algorithm & print result
    start = 0
    assert 0 <= start < V
    print("Running Almost-Dijkstra's Algorithm"
          + f" (start vertex: {start}) ... ",
          end="", flush=True)
    tree = almost_dijkstra(adj_lists, wt_matrix, start)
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

