# union_find.py  UNFINISHED
# Glenn G. Chappell
# 2026-12-03
"""Union-Find, implemented as Disjoint-Set Forest.
For CS 311 Fall 2026
"""


class UF:
    """Union-Find, implemented as Disjoint-Set Forest."""

    def __init__(self):
        """Create empty structure."""

        self._data = []

    def make_set(self):
        """MakeSet. Make a new vertex; return index."""

        n = len(self._data)
        self._data.append([n, 0])
        return n

    def union(self, v1, v2):
        """Union. Join sets containing given vertices.
        Do Union by Rank optimization.
        """

        assert isinstance(v1, int)
        assert 0 <= v1 < len(self._data)
        assert isinstance(v2, int)
        assert 0 <= v2 < len(self._data)

        # TODO: WRITE THIS!!!

    def find(self, v):
        """Find. Return index of given vertex's root.
        Do Path Compression optimization.
        """

        assert isinstance(v, int)
        assert 0 <= v < len(self._data)

        # TODO: WRITE THIS!!!
        return 0  # Dummy

