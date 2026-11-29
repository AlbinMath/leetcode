class Solution:
    def maxScore(self, parent: list[int], op: list[int], score: list[int]) -> int:
        n = len(parent)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[parent[i]].append(i)
            
        # Iterative BFS/DFS to get topological order (root to leaves)
        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            order.append(u)
            for v in children[u]:
                stack.append(v)
                
        dp = [0] * n
        for u in reversed(order):
            if not children[u]:
                dp[u] = score[u]
            else:
                total_children = 0
                min_child = float('inf')
                for v in children[u]:
                    val = dp[v]
                    total_children += val
                    if val < min_child:
                        min_child = val
                        
                with_zero = score[u] + total_children - min_child
                if op[u] == 1:
                    dp[u] = with_zero
                else:
                    without_zero = score[u] + total_children
                    dp[u] = without_zero if without_zero > with_zero else with_zero
                    
        return dp[0]
