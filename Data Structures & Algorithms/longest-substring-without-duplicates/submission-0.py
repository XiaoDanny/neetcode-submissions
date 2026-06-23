class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        
        res = 0
        seen = set() 

        l = 0 

        for r in range(len(s)):
            cur = s[r] 
            while cur in seen:
                seen.remove(s[l]) 
                l += 1
            
            seen.add(cur)
            res = max(res, r - l + 1)
        
        return res