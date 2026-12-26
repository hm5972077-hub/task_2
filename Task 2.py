import numpy as np
from collections import deque

# 1 = Land, 0 = Water
grid = np.array([
    [1, 1, 0, 0, 0, 1],
    [1, 1, 0, 1, 1, 1],
    [0, 0, 0, 0, 0, 0],
    [1, 0, 1, 1, 0, 0],
    [1, 0, 1, 0, 0, 1],
    [0, 0, 0, 0, 1, 1]
], dtype=int)

ROWS, COLS = grid.shape
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def count_islands_dfs(matrix):
    """Count 4-directionally connected groups of land using DFS."""
    visited = np.zeros(matrix.shape, dtype=bool)
    rows, cols = matrix.shape
    islands = 0

    def dfs(r, c):
        stack = [(r, c)]
        visited[r, c] = True

        while stack:
            current_r, current_c = stack.pop()

            for dr, dc in DIRECTIONS:
                nr, nc = current_r + dr, current_c + dc

                if (0 <= nr < rows and 0 <= nc < cols
                        and matrix[nr, nc] == 1
                        and not visited[nr, nc]):
                    visited[nr, nc] = True
                    stack.append((nr, nc))

    for r in range(rows):
        for c in range(cols):
            if matrix[r, c] == 1 and not visited[r, c]:
                islands += 1
                dfs(r, c)

    return islands


def count_islands_bfs(matrix):
    """Count 4-directionally connected groups of land using BFS."""
    visited = np.zeros(matrix.shape, dtype=bool)
    rows, cols = matrix.shape
    islands = 0

    for r in range(rows):
        for c in range(cols):
            if matrix[r, c] == 1 and not visited[r, c]:
                islands += 1
                queue = deque([(r, c)])
                visited[r, c] = True

                while queue:
                    current_r, current_c = queue.popleft()

                    for dr, dc in DIRECTIONS:
                        nr, nc = current_r + dr, current_c + dc

                        if (0 <= nr < rows and 0 <= nc < cols
                                and matrix[nr, nc] == 1
                                and not visited[nr, nc]):
                            visited[nr, nc] = True
                            queue.append((nr, nc))

    return islands


if __name__ == "__main__":
    print("Grid (1 = Land, 0 = Water):")
    print(grid)
    print("\nNumber of islands:")
    print("DFS:", count_islands_dfs(grid))
    print("BFS:", count_islands_bfs(grid))

    # Both methods should return the same answer.
    assert count_islands_dfs(grid) == count_islands_bfs(grid)
