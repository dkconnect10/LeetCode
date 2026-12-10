class Solution:
    def checkRecord(self, s):
        a = s.count("A")
        l=0
        
        i=0
        
        while i<len(s):
            cnt =0
            if s[i]=="L":
                j=i
                while j<len(s) and  s[j]=="L":
                    j+=1
                    
                cnt=j-i
                i=j
                
                l = max(cnt,l)
            else:
                i+=1    
        
        if a <2 and l<3:
            return True
        return False 