

class Solution:
    def sumOfGoodSubsequences(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        cnt = defaultdict(int)
        sm = defaultdict(int)
        for x in nums:
            c = (1 + cnt[x - 1] + cnt[x + 1]) % MOD
            s = (x * c + sm[x - 1] + sm[x + 1]) % MOD
            cnt[x] = (cnt[x] + c) % MOD
            sm[x] = (sm[x] + s) % MOD
        return sum(sm.values()) % MOD
