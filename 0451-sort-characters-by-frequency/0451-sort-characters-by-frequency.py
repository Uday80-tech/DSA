class Solution(object):
    def frequencySort(self, s):
        freq = {}
        for ch in s:
            if ch not in freq:
                freq[ch] = 1
            else:
                freq[ch] += 1

        ans = ""
        for key, value in sorted(freq.items(), key=lambda x: x[1], reverse=True):
            ans = ans + key*value
        
        return ans
            
        