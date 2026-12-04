# union_find.py
# Glenn G. Chappell
# Started: 2026-12-03
# Updated: 2026-12-04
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

        root1 = self.find(v1)
        root2 = self.find(v2)
        if root1 == root2:
            return

        # We want to point root of lo-height tree at root of hi-height
        # tree. Is root1 lo? If so, swap root1, root2.
        if self._data[root1][1] < self._data[root2][1]:
            root1, root2 = root2, root1

        # Now point root2 at root1 and set the height for root1.
        self._data[root2][0] = root1
        self._data[root1][1] = max(self._data[root1][1],
                                   self._data[root2][1]+1)

    def find(self, v):
        """Find. Return index of given vertex's root.
        Do Path Compression optimization.
        """

        assert isinstance(v, int)
        assert 0 <= v < len(self._data)

        # Follow the chain of pointers up to the root.
        verts_to_update = []  # List of vertices to point at the root.
        ix = v
        while (parent := self._data[ix][0]) != ix:
            verts_to_update.append(ix)
            ix = parent
        # Now ix is the root vertex for v.

        # Point all vertices in the chain at the root.
        for k in verts_to_update:
            self._data[k][0] = ix

        return ix

