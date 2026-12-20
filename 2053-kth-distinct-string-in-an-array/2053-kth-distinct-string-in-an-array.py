class Solution:
    def kthDistinct(self, arr, k: int) -> str:
        freq = {}
        
        for i in arr:
            freq[i]=freq.get(i,0)+1
            
        print(freq) 
        
        for key,val in freq.items():
            if val==1:
                k-=1
                
                if k==0:
                    return key
                    
        return ""