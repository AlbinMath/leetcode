

class Solution:
    def handleQuery(self, nums1: List[int], nums2: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums1)
        size = 1
        while size < n:
            size *= 2

        cnt = [0] * (2 * size)
        length = [0] * (2 * size)
        lazy = [False] * (2 * size)

        for i in range(n):
            cnt[size + i] = nums1[i]
            length[size + i] = 1
        for i in range(size - 1, 0, -1):
            cnt[i] = cnt[2 * i] + cnt[2 * i + 1]
            length[i] = length[2 * i] + length[2 * i + 1]

        def apply(node):
            cnt[node] = length[node] - cnt[node]
            lazy[node] = not lazy[node]

        def push(node):
            if lazy[node]:
                apply(2 * node)
                apply(2 * node + 1)
                lazy[node] = False

        def update(node, nl, nr, l, r):
            if r < nl or nr < l or length[node] == 0:
                return
            if l <= nl and nr <= r:
                apply(node)
                return
            push(node)
            mid = (nl + nr) // 2
            update(2 * node, nl, mid, l, r)
            update(2 * node + 1, mid + 1, nr, l, r)
            cnt[node] = cnt[2 * node] + cnt[2 * node + 1]

        total = sum(nums2)
        res = []
        for t, a, b in queries:
            if t == 1:
                update(1, 0, size - 1, a, b)
            elif t == 2:
                total += a * cnt[1]
            else:
                res.append(total)
        return res
