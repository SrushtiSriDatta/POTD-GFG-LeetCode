class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)

        # mark the range lit by each working bulb
        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n - 1, i + v) + 1] -= 1

        # lit[i] is True if position i is already illuminated
        lit = []
        cur = 0
        for i in range(n):
            cur += diff[i]
            lit.append(cur > 0)

        # greedy: a bulb at i + 1 covers i, i + 1 and i + 2
        ans = 0
        i = 0
        while i < n:
            if lit[i]:
                i += 1
            else:
                ans += 1
                i += 3
        return ans