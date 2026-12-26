class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        tup = defaultdict(int)
        v = set()
        res = []
        for i in bulbs:
            tup[i] += 1
    
    
        for i in tup.keys():
            o = tup[i]
            if o % 2 == 1:
                res.append(i)
        return sorted(res)


        
        