class Solution:
    def minimumChairs(self, s: str) -> int:
        top =0
        
        chair = 0
        
        for i in s:
            if i=="E":
                chair+=1
                if chair>top:
                    top=chair
            else:
                chair-=1
                
        return top  