class Solution(object):
    def nextPermutation(self, nums):
        index = -1
        n = len(nums)
        for i in range(n-2 , -1 ,-1):
            if nums[i] < nums[i + 1]:
                index = i
                break

        if index == -1:
            i = 0
            j = n-1
            while( i < j):
                nums[i] ,nums[j] = nums[j] ,nums[i]
                i += 1
                j -= 1

            return nums

        greater = -1
        for i in range(n - 1 , index ,-1):
            if nums[i] > nums[index]:
                greater = i
                break

        nums[index] , nums[greater] = nums[greater] ,nums[index]

        i = index + 1
        j = n - 1
        while(i < j):
            nums[i] ,nums[j] = nums[j] ,nums[i]
            i += 1
            j -= 1

        return nums

        