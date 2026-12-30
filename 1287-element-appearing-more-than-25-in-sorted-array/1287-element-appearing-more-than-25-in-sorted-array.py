from collections import Counter
class Solution:
    def findSpecialInteger(self, arr: list[int]) -> int:
        f=len(arr)//4
        d=dict(Counter(arr))
        c=[]
        for key,value in d.items():
            if value>f:
                c.append(key)
        return c[0]
        