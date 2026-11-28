

class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        seen = set()
        s = len(nums)
        for i in range(len(nums) - 1, -1, -1):
            if nums[i] in seen:
                s = i + 1  
                break
            seen.add(nums[i])
        else:
            s = 0
        return (s + 2) // 3
