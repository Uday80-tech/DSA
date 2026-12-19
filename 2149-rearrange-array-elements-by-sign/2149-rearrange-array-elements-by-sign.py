class Solution(object):
    def rearrangeArray(self, nums):
        result = [0]*len(nums)
        i = 0
        j = 1
        for ele in nums:
            if ele >= 0:
                result[i] = ele
                i += 2
            else:
                result[j] = ele
                j += 2

        return result

        
        