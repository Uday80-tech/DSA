class Solution(object):
    def majorityElement(self, nums):
        count = 0
        for i in range(len(nums)):
            if count == 0:
                ele = nums[i]
                count += 1

            elif nums[i] == ele:
                count += 1
            
            else:
                count -= 1
        return ele
        # freq = 0
        # for i in nums:
        #     if i == ele:
        #         freq += 1
            
        # if freq > len(nums)//2:
        #     return ele

        