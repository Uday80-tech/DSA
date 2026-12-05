class Solution(object):
    def rotateString(self, s, goal):
        n = len(s)
        target = None

        for i in range(0 , n):
            if s[i] == goal[0]:
                if s[i:] + s[:i] == goal:
                    return True

        return False

        
        i