class Solution:
    def commonChars(self, words):
        freq = {}
        result = []
        
        word = words[0]
        
        for i in word:
            freq[i]=freq.get(i,0)+1

        for char in word:
            for word in words[1:]:
                count = word.count(char)
                freq[char]=min(freq[char],count)
                
        
        for key,val in freq.items():
            result.extend([key]*val)
            
        return result 