import math 

class Solution:
    def percentageLetter(self, s, letter):
        
        num = s.count(letter)
        n = len(s)
        
        print(num)
        
        percantage = (num/n)*100
        
        return math.floor(percantage)