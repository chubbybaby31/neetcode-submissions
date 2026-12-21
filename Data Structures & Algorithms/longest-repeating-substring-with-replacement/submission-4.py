class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) == 1: return 1
        longest = 0
        freq = defaultdict(int)
        max_freq = 0
        i = 0
        lp = 0
        while i < len(s):
            freq[s[i]] += 1
            max_freq = max(max_freq, freq[s[i]])
            valid = False
            while not valid:
                total_chars = i - lp + 1
                valid = total_chars - max_freq <= k
                if not valid: 
                    lp += 1
                    freq[s[lp - 1]] -= 1
            longest = max(i - lp + 1, longest)
            i += 1
        return longest
