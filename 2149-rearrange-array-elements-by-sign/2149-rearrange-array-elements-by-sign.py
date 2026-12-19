class Solution(object):
    def rearrangeArray(self, nums):
        positive =[]
        negitive = []
        result =[]

        for i in nums:
            if i >=0:
                positive.append(i)

            else:
                negitive.append(i)

        for i in range(len(positive)):
            result.append(positive[i])
            result.append(negitive[i])

        return result

        
        