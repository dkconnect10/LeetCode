class Solution:
    def divisorSubstrings(self, num, k):
        cnt = 0
        convertnum = str(num)
        
        
        for i in range(len(convertnum)):
            
            val = ""
            for j in range(i,len(convertnum)):
                if len(val)==k:
                    break
                else:
                    val+=convertnum[j]
            # print(val,num)
            # input()
            if len(val)==k:
                if int(val)>0:
                    if num%int(val)==0:
                        cnt+=1
            else:
                break
            
        return cnt 