from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # sliding window
        # window is always a valid substring according to:
        #   windowlen - maxCount <= k


        counts = defaultdict(int) 
        l = 0
        maxCount = -1
        for r in range(len(s)):
            length = r - l + 1
            counts[s[r]] += 1
            if counts[s[r]] > maxCount:
                maxCount = counts[s[r]]
            if length - maxCount > k: # not while because always ++r
                counts[s[l]] -= 1
                l += 1
        return len(s) - l
            
        