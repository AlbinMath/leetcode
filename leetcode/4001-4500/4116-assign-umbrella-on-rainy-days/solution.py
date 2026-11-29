class Solution:
    def assignUmbrella(self, rain):
        n = len(rain)
        a = b = 0
        ans = []
        for i in range(n):
            if rain[i] == 0:
                ans.append("None")
                continue
            alice = i < n - 1 and rain[i + 1] == 1
            if alice:
                if a <= b:
                    ans.append("Alice")
                    a += 1
                else:
                    ans.append("Bob")
                    b += 1
            else:
                ans.append("Bob")
                b += 1
        return ans
