class Solution:
    def numJewelsInStones(self, jewels, stones):
        cnt = 0
        freq = {}
        
        for i in stones:
            freq[i]=freq.get(i,0)+1
            
        # print("freq",freq)
        
        for i in jewels:
            if i in freq:
                cnt+=freq[i]
                    
        return cnt