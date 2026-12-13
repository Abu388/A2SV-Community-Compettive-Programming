class Solution:
    def replaceDigits(self, s: str) -> str:
        s = [j for j in s]
        for i in range(len(s)):
            if i % 2 == 0:
                continue
            l = ord(s[i - 1]) + int(s[i])
            s[i] = chr(l)
        return ''.join(s)