class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        key = "balloon"
        freq = {}
        cnt = 0
        
        for i in text:
            freq[i]=freq.get(i,0)+1

        flag = True
        
        while flag:
            for i in key:
                if freq.get(i) and freq[i]!=0:
                    freq[i]=freq[i]-1
                else:
                    flag=False
                    break
            if flag:    
                cnt+=1
        return cnt    