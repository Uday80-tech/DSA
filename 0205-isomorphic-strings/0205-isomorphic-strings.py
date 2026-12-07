class Solution(object):
    def isIsomorphic(self, s, t):
        if len(s) != len(t):
            return False

        freqs ={}
        freqt ={}

        for i in range(len(s)):
            if s[i] not in freqs:
                freqs[s[i]] = i
            if t[i] not in freqt:
                freqt[t[i]] = i

            if freqs[s[i]] != freqt[t[i]]:
                return False
            
            
        return True

    

        