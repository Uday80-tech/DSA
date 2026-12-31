class Solution(object):
    def merge(self,arr,low , mid ,high):
        i = low
        j = mid + 1
        temp = []
        while(i<=mid and j <= high):
            if arr[i] <= arr[j]:
                temp.append(arr[i])
                i += 1
            else:
                temp.append(arr[j])
                j += 1
        while (i<=mid):
            temp.append(arr[i])
            i += 1
        while(j<=high):
            temp.append(arr[j])
            j += 1

        for k in range(len(temp)):
            arr[low + k] = temp[k]

    def merge_sort(self,arr , low ,high):
        if low < high:
            mid = (low + high)//2
            self.merge_sort(arr  ,low,mid)
            self.merge_sort(arr  , mid+1,high)
            left  =low
            right = mid + 1
            for i in range(low , mid + 1):
                while(right <= high and arr[i]>arr[right]*2):
                    right += 1
                self.count += right -(mid + 1)
            self.merge(arr , low,mid,high)



    def reversePairs(self, nums):
        self.count = 0
        self.merge_sort(nums , 0 , len(nums)-1)
        return self.count
        
        