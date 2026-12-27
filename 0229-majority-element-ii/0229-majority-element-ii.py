class Solution(object):
    def majorityElement(self, nums):
        ans =[]
        n = len(nums)
        freq = {}
        for ele in nums:
            if ele not in freq:
                freq[ele] = 1
            else:
                freq[ele] += 1


        for key ,value in freq.items():
            if value > n/3:
                ans.append(key)
            
        return ans
        