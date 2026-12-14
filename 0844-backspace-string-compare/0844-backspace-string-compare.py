class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        m=[]
        n=[]
        
        for i in s:
            if i=="#" :
                if len(m)>0:
                    m.pop()
                else:
                    continue
            else:
                m.append(i)
                
        for j in t:
            if j=="#" :
                if len(n)>0:
                    n.pop()
                else:
                    continue
            else:
                n.append(j)
                
        if len(m)!=len(n):
            print(m,n)
            return False
            
        for i in range(len(m)):
            if m[i]!=n[i]:
                return False
        return True 