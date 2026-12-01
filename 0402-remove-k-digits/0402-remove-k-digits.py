class Solution:
    def removeKdigits(self, num, k):
        if len(num)==k:
            return "0"
            
        num = list(num)
        print(num)
        
        i = 0
        while i<len(num)-1 and k!=0:
            if num[i]>num[i+1]:
                num.pop(i)
                k-=1
                
                if i>0:
                    i-=1
                    
            else:    
                i+=1
                
        if k>0:
            num=num[:-k]
        result =  "".join(num).lstrip("0")
        return result if result else "0"