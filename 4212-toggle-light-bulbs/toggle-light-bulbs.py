class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        for i in bulbs:
            d[i]=d.get(i,0)+1
        a=[]
        for j in d:
            if d[j]%2==1:
                a.append(j)
        return sorted(a)