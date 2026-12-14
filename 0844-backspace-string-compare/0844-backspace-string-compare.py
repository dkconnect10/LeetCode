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
                
        return m==n