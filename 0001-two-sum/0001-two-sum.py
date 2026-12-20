class Solution(object):
    def twoSum(self, nums, target):
        j = len(nums)
        freq = {}

        for i in range(j):
            more = target - nums[i]
            if more in freq:
                return [freq[more] , i]
            else:
                freq[nums[i]] = i

        



        

        