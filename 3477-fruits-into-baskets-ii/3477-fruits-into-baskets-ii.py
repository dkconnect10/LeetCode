class Solution:
    def numOfUnplacedFruits(self, fruits, baskets):
        
        for i in range(len(fruits)):
            j=0
            while j<len(baskets):
                if baskets[j]>=fruits[i]:
                    baskets.pop(j)
                    break
                else:
                    j+=1
        return len(baskets)