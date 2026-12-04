class Solution(object):
    def isPalindrome(self, s):
        actuals = ""
        palins = ""
        for ch in s:
            if ch.isalnum():
                ch = ch.lower()
                actuals += ch
                palins = ch + palins
        return palins == actuals

        
        