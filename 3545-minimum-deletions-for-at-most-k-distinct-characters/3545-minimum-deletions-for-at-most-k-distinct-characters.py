class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c = Counter(s)
        sorted_desc = sorted(c.items(), key=lambda x: x[1])
        al = set(s)
        n = len(al)
       
        removed = 0
        for _,v in sorted_desc:
            if n <= k:
                break
            removed += v
            n -= 1
            
        return removed 
        