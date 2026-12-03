class Solution:
    def isPalindrome(self, s: str) -> bool:
        output = ""
        for c in s:
            if c.isalnum(): output += c
        output = ''.join(output.split(' '))
        return output.lower() == output.lower()[::-1]