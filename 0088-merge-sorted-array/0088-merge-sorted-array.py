class Solution(object):
    def merge(self, nums1, m, nums2, n):
        i = m-1
        j = n-1
        cur = m+n -1
        if n == 0:
            return
        
        if m == 0:
            nums1[:] = nums2
            return

        while(i>-1 and j> -1 and cur >-1):
            if nums1[i] >= nums2[j]:
                nums1[cur] = nums1[i]
                i -= 1
            else:
                nums1[cur] = nums2[j]
                j -= 1
            cur -= 1

        
        while j> -1:
            nums1[cur] = nums2[j]
            cur -= 1
            j -= 1

        

        