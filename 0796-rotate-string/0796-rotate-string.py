class Solution(object):
    def rotateString(self, s, goal):
        if len(s) != len(goal):
            return False
        return goal in s+s
        # n = len(s)
        # target = None

        # for i in range(0 , n):
        #     if s[i] == goal[0]:
        #         if s[i:] + s[:i] == goal:
        #             return True

        # return False