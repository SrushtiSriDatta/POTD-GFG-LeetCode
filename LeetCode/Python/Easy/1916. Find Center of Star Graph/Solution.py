class Solution(object):
    def findCenter(self, edges):
        a, b = edges[0]

        # the center must also be in the second edge
        if a in edges[1]:
            return a
        return b