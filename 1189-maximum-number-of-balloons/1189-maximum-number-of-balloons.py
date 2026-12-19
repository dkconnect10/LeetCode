class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        key = "balloon"
        freq = {}
        
        cnt = 0
        
        for i in text:
            freq[i]=freq.get(i,0)+1
            
        # print(freq)   
        
        flag = True
        
        while flag:
            for i in key:
                if freq.get(i):
                    freq[i]=freq[i]-1
                    
                    if freq[i]==0:
                        del(freq[i])
                else:
                    flag=False
                    break
            if flag:    
                cnt+=1
            
        return cnt 