class Solution:
    def maxScore(self, s: str) -> int:
        count = []
        
        for i in range(len(s)):
            if i==len(s)-1:
                break
            zero_Count = s.count("0",0,i+1)
            one_Count = s.count("1",i+1,len(s))
            count.append(zero_Count + one_Count)
        return(max(count))