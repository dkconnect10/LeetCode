class Solution:
    def findWords(self, words):
        
        key = [set("qwertyuiop"),set("asdfghjkl"),set("zxcvbnm")]
         
        result = []
        
        for word in words:
            # print("*"*35,word)
            i=0
            while i<len(key):
                # print("checking word in str",i,key[i])
                target=True
                for j in word.lower():
                    # print("j",j)
                    if j not in key[i]:
                        target=False
                        break
                # print("target result",target)    
                if target==True:
                    result.append(word)
                    break
                i+=1
                    
                    
        return result           
            