class Solution(object):
    def sortColors(self, nums):
        c0 = 0
        c1 = 0
        c2 = 0
        for ele in nums:
            if ele == 0:
                c0 += 1
            elif ele == 1:
                c1 += 1
            else:
                c2 += 1
        
        for i in range(c0):
            nums[i] = 0
        for i in range(c0 , c0 + c1):
            nums[i] = 1
        for i in range(c1 + c0 , c0 + c1 + c2):
            nums[i] = 2
        