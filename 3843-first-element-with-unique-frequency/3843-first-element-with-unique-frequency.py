from collections import Counter
class Solution:
    def firstUniqueFreq(self, nums: List[int]) -> int:
        d=dict(Counter(nums))
        a=[]
        for k in d.values():
            a.append(k)
        d1=dict(Counter(a))
        c=[]
        for key,value in d1.items():
            if value==1:
                c.append(key)
        
        if len(c)>0:
            t=[]
            for key,value in d.items():
                if value==c[0]:
                    t.append(key)
            return t[0]
        return -1