class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # chars = {} -> characters:indices
        # left = 0, right = i
        chars = {}
        left = 0
        longest = 0
        for i, c in enumerate(s):
            if c in chars and chars[c] >= left: # duplicate
                left = chars[c] + 1
            chars[c] = i
            longest = max(longest, i-left+1)
        
        return longest
