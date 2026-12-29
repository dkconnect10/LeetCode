class Solution:
    def minDeletionSize(self, strs: list[str]) -> int:
        cnt = 0
        
        m = 0
        
        i=0
        while i<len(strs[0]):
            j=0
            while j<len(strs)-1:
                if strs[j][m]>strs[j+1][m]:
                    cnt+=1
                    break
                
                j+=1
            i+=1
            m+=1
                
                
        return cnt  