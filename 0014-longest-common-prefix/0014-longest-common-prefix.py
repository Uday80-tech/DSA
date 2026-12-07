class Solution(object):
    def longestCommonPrefix(self, strs):
        prefix = strs[0]

        for i in range(1,len(strs)):
            n = min(len(prefix) ,len(strs[i]))
            common =""
            for j in range(n):
                if prefix[j] == strs[i][j]:
                    common = common + prefix[j]
                else:
                    break
            
            prefix = common
        
        return prefix
        
        