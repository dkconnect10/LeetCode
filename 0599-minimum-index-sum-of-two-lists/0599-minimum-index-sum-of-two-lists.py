class Solution:
    def findRestaurant(self, list1, list2):
        
        result = []
        
        min = float("inf")
        
        for i in range(len(list1)):
            if list1[i] in list2:
                val = list2.index(list1[i])
                total = i+val
                if total==min:
                    result.append(list1[i])
                elif total<min:
                    min=total
                    if len(result)>0:
                        result.pop()
                    result.append(list1[i])
                    
        return result