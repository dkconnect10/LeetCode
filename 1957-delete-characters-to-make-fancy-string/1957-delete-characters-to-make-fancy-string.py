class Solution:
    def makeFancyString(self, s):
        
        s = list(s)
        
        result = []
        
        i=0
        
        while i<len(s):
            cnt = 0
            j=i
            while j<len(s):
                if s[i]==s[j]:
                    cnt+=1
                    if  cnt<3:
                        result.append(s[j])
                else:
                    break
                j+=1
            i=j    
                
        return "".join(result) 