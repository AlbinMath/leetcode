class Solution:
    def countMagicalPairs(self, s: str) -> int:
        n = len(s)
        nums = [ord(ch) - 97 for ch in s]
        ans = 0

        for j in range(n - 1):
            left_count = [0] * 27
            mask = 0
            distinct = 0
            for i in range(j, -1, -1):
                bit = 1 << nums[i]
                if not (mask & bit):
                    mask |= bit
                    distinct += 1
                left_count[distinct] += 1

            mask = 0
            distinct = 0
            for k in range(j + 1, n):
                bit = 1 << nums[k]
                if not (mask & bit):
                    mask |= bit
                    distinct += 1
                ans += left_count[distinct]

        return ans
