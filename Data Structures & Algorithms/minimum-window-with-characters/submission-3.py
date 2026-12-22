from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s): return ""

        freq = Counter(t)
        comp = {}
        for key in freq:
            comp[key] = 0

        lp = 0
        rp = 0
        have = 0
        shortest = float('inf')
        res = None

        while rp < len(s):
            if s[rp] in freq:
                comp[s[rp]] += 1
                if comp[s[rp]] == freq[s[rp]]: have += 1
            
            if have == len(freq.keys()):
                while have == len(freq.keys()):
                    if rp - lp + 1 <= shortest:
                        shortest = rp - lp + 1
                        res = (lp, rp)
                    if s[lp] in freq:
                        comp[s[lp]] -= 1
                        if comp[s[lp]] < freq[s[lp]]: have -= 1
                    lp += 1
            rp += 1
        
        return "" if not res else s[res[0]: res[1] + 1]
            

        
        

        
                
        


