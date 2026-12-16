class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        freq = {}
        
        result = []
        
        for i in chars:
            freq[i]=freq.get(i,0)+1
            
        # print(freq) 
        
        for word in words:
            flag = True
            for i in word:
                count = word.count(i)
                # print("freq:",freq,i)
                # input()
                if not i in freq or count>freq[i]:
                    flag = False
                    break   
                
            if flag:
                result.append(word)
                
        cnt = 0
        for i in result:
            cnt+=len(i)
        
        return cnt 