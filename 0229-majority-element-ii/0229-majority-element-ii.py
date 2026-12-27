class Solution(object):
    def majorityElement(self, nums):
        ans = []
        count1 = 0
        count2 = 0
        ele1  = float("-inf")
        ele2 = float("-inf")
        n = len(nums)

        for i in range(0 ,n):

            if count1 == 0 and nums[i] != ele2:
                ele1 = nums[i]
                count1 += 1

            elif count2 == 0 and nums[i] != ele1:
                ele2 = nums[i]
                count2 += 1

            elif ele1 == nums[i]:
                count1 += 1
            
            elif ele2 ==nums[i]:
                count2 += 1

            else:
                count1 -= 1
                count2 -= 1

        count1 = 0
        count2 = 0

        for i in nums:
            if i == ele1:
                count1 += 1

            elif i == ele2:
                count2 += 1
            
        if count1 > n/3:
            ans.append(ele1)

        if count2 > n/3:
            ans.append(ele2)

        return ans
        
        
        