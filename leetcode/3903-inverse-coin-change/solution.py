class Solution:
    def findCoins(self, numWays):
        n = len(numWays)
        ways = [0] * (n + 1)
        ways[0] = 1
        coins = []
        for i in range(1, n + 1):
            diff = numWays[i - 1] - ways[i]
            if diff == 0:
                continue
            if diff != 1:
                return []
            coins.append(i)
            for j in range(i, n + 1):
                ways[j] += ways[j - i]
        return coins
