class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = {}
        groups = []
        for word in strs:
            count = [0] * 26
            for c in word:
                count[ord(c) - ord('a')] += 1
            if tuple(count) in freq: freq[tuple(count)].append(word)
            else: freq[tuple(count)] = [word]
        for key in freq:
            groups.append(freq[key])
        return groups