class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for i in s:
            if i.isdigit():
                a.append(int(i))
        b=sorted(list(set(a)))
        if len(b)>1:
            return b[-2]
        return -1
