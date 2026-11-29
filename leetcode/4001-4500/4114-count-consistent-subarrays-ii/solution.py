class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        max_val = max(nums)
        last_pos = [-1] * (max_val + 1)
        
        ans = 0
        suffix_ands = []
        
        for r, x in enumerate(nums):
            last_pos[x] = r
            
            new_ands = []
            for val, start_idx in suffix_ands:
                nxt_val = val & x
                if new_ands and new_ands[-1][0] == nxt_val:
                    continue
                new_ands.append([nxt_val, start_idx])
                
            if not new_ands or new_ands[-1][0] != x:
                new_ands.append([x, r])
                
            suffix_ands = new_ands
            
            m_len = len(suffix_ands)
            for idx in range(m_len):
                val, l_start = suffix_ands[idx]
                l_end = suffix_ands[idx + 1][1] - 1 if idx + 1 < m_len else r
                
                lp = last_pos[val]
                if lp >= l_start:
                    valid_end = lp if lp < l_end else l_end
                    ans += valid_end - l_start + 1
                    
        return ans
