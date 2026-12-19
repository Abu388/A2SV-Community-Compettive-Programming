class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        res = ""
        for i in range( len(words)):
            res += words[i]
            if res == s:
                return True
        return False
            
        