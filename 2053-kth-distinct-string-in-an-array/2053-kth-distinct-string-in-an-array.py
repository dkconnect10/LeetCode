class Solution:
    def kthDistinct(self, arr, k: int) -> str:
        freq = []
        
        for i in arr:
            
            if arr.count(i)==1 and i not in freq:
                freq.append(i)
                
        print(freq)  
        
        if k<=len(freq):
            return freq[k-1]
        return ""