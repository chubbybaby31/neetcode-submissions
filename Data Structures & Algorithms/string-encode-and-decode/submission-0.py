class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for word in strs:
            result += str(len(word)) + "#" + word
        return result

    def decode(self, s: str) -> List[str]:
        words = []
        prev_hash = 0
        i = 0
        while i < len(s):
            if s[i] == '#':
                length = int(s[prev_hash:i])
                words.append(s[i+1:i+length+1])
                prev_hash = i + 1 + length
                i = prev_hash
            else: i += 1
        return words
