class Solution:
    def findTheDistanceValue(self, arr1, arr2, d):
        cnt = 0
        for i in range(len(arr1)):
            target=True
            for j in range(len(arr2)):
                if abs(arr1[i]-arr2[j])>d:
                    pass
                else:
                    target=False
                    break
            if target:
                cnt+=1
                
        return cnt 