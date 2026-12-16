class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        maxi = 0
        count = 0
        for i in range(0 , len(nums)):
            if nums[i] == 1:
                count += 1
            else:
                if count > maxi:
                    maxi = count
                count = 0
        if count > maxi:
            maxi = count
        return maxi
        