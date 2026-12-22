class Solution:
    def canBeTypedWords(self, text, brokenLetters):
        cnt = 0
        
        key = list(brokenLetters)

        for word in text.split(" "):
            flag = True
            
            i = 0
            while i<len(word):
                if word[i] in key:
                    flag=False
                    break
                else:
                    i+=1
            if flag:
                cnt+=1
                
            
        return cnt