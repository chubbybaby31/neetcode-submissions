class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0: return 0
        max_length = 1
        length = 1
        lp = 0
        chars = {s[0]}
        for c in s[1:]:
            if c in chars:
                while s[lp] != c: 
                    chars.remove(s[lp])
                    lp += 1
                lp += 1
            else:
                chars.add(c)
                max_length = max(len(chars), max_length)
        return max_length

