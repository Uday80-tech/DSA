class Solution(object):
    def threeSum(self, nums):
        n = len(nums)
        ans = []
        nums.sort()
        for i in range(n):
            remain = -nums[i]
            left = i + 1
            right = n-1

            while(left < right):
                if nums[left] + nums[right] == remain:
                    ans.append([nums[i] , nums[left] ,nums[right]])
                    left += 1
                    right -= 1

                elif nums[left] + nums[right] < remain:
                    left += 1
                
                else:
                    right -= 1
        ans = list(set(tuple(x) for x in ans))       
        return ans

            


        