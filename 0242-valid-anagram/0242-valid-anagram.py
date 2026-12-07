class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        
        freqs ={}
        for i in s:
            if i not in freqs:
                freqs[i] = 1
            else:
                freqs[i] += 1
        for  j in t:
            if j not in freqs:
                return False
            else:
                freqs[j] -= 1

        for val in freqs.values():
            if val != 0:
                return False
        
        return True
               
        