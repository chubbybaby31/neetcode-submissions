class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) == 1: return 1
        longest = 0
        freq = defaultdict(int)
        i = 0
        lp = 0
        while i < len(s):
            freq[s[i]] += 1
            valid = False
            while not valid:
                total_chars = i - lp + 1
                max_freq = 0
                for key in freq:
                    max_freq = max(freq[key], max_freq)
                valid = total_chars - max_freq <= k
                if not valid: 
                    lp += 1
                    freq[s[lp - 1]] -= 1
            longest = max(i - lp + 1, longest)
            i += 1
        return longest
