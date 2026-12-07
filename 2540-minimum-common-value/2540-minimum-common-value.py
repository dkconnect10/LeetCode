class Solution:
    def getCommon(self, nums1: list[int], nums2: list[int]) -> int:
        nums2=set(nums2)

        for i in nums1:
            if i in nums2:
                return i

        return -1        
        