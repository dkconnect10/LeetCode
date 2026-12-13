class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        s=list(s)
        i=0
        j=len(s)-1
        
        while i<=j:
            if ((s[i]>="a" and  s[i]<="z") or (s[i]>="A" and  s[i]<="Z")) and ((s[j]>="a" and  s[j]<="z") or (s[j]>="A" and  s[j]<="Z")):
                s[i],s[j]=s[j],s[i]
                i+=1
                j-=1
            elif  not ((s[i]>="a" and  s[i]<="z") or (s[i]>="A" and  s[i]<="Z")):
                i+=1
            else:
                j-=1
        return "".join(s)