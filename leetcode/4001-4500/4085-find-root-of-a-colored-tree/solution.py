class Solution:
    def findColoredRoot(self, edges: list[list[int]], colors: str) -> int:
        n = len(colors)
        cmap = {'R': 0, 'B': 1, 'W': 2}
        degree = [0] * n
        in_degree = [0] * n

        for u, v in edges:
            degree[u] += 1
            degree[v] += 1
            cu, cv = cmap[colors[u]], cmap[colors[v]]

            if (cu + 1) % 3 == cv:
                in_degree[v] += 1
                if in_degree[v] > 1:
                    return -1
            elif (cv + 1) % 3 == cu:
                in_degree[u] += 1
                if in_degree[u] > 1:
                    return -1
            else:
                return -1

        for i in range(n):
            if in_degree[i] == 0:
                return i if degree[i] <= 2 else -1

        return -1
