class Solution:
    def earliestTime(self, tasks):
        return min(s + t for s, t in tasks)
