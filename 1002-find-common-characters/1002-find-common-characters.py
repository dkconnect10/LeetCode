class Solution:
    def commonChars(self, words):
        freq = {}
        
        word = words[0]
        
        for i in word:
            freq[i]=freq.get(i,0)+1
        
        # print(freq)   
        
        for char in word:
            # print("char:",char,"freq[char]",freq[char])
            
            j=0
            while j<len(words):
                count = words[j].count(char)
                # print("count:",count)
                # input()
                
                if count < freq[char]:
                    freq[char] = count
                    # print("after update freq:",freq[char])
                j+=1
                
        # print(freq)
        
        result = []
        
        for key,val in freq.items():
            while val:
                result.append(key)
                val-=1
            
        return result 