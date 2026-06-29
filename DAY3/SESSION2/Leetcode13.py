class Solution:
    def romanToInt(self, s: str) -> int:
        RomDic={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
        out=0
        flag=0
        for i in range(len(s)-1):
            if RomDic[s[i]]<RomDic[s[i+1]]:
                out-=RomDic[s[i]]
            elif RomDic[s[i]]>RomDic[s[i+1]]:
                out+=RomDic[s[i]]
            else:
                out+=RomDic[s[i]]
        out=out+RomDic[s[-1]]
        return out
                