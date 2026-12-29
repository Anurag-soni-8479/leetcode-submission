from collections import Counter
class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        s=list(map(str,str(n)))
        d=dict(Counter(s))
        a=[]
        for i in d.values():
            a.append(i)
        c=[]
        for key,value in d.items():
            if value==min(a):
                c.append(int(key))
        return min(c)