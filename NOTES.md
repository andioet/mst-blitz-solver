# Solver notes

Kruskal over weight-sorted edges, union-find with path halving.
Dense inputs switch to a heap so untouched edges never get sorted.
Disconnected graphs answer -1; a single vertex answers 0.
