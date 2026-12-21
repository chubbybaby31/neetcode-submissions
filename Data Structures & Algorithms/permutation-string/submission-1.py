class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1): return False
        char_freq = [0] * 26
        comp_freq = [0] * 26
        for i in range(len(s1)):
            char_freq[ord(s1[i]) - ord('a')] += 1
            comp_freq[ord(s2[i]) - ord('a')] += 1
        
        if char_freq == comp_freq: return True
        
        lp = 0
        rp = len(s1) - 1

        while rp < len(s2) - 1:
            comp_freq[ord(s2[lp]) - ord('a')] -= 1
            lp += 1
            rp += 1
            comp_freq[ord(s2[rp]) - ord('a')] += 1
            if char_freq == comp_freq: return True
        
        return False
        

