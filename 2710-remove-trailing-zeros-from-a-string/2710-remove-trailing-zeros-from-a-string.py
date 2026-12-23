class Solution:
    def removeTrailingZeros(self, num):
        num = list(num)
        
        i=0
        while i<len(num):
            if num[i]=="0":
                i+=1
            else:
                break
            
        j=len(num)-1
        
        while j<len(num):
            if num[j]=="0":
                j-=1
            else:
                break
            
        return "".join(num[i:j+1]) 