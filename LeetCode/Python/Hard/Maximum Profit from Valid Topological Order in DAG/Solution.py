class Solution(object):
    def maxProfit(self, n, edges, score):
        # no edges: any order is allowed, so go from small to big
        if not edges:
            score.sort()
            return sum((i + 1) * score[i] for i in range(n))

        # need[v] = nodes that must come before v (as bits)
        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        nodes = [(1 << i, need[i], score[i]) for i in range(n)]

        # dp[mask] = best profit after finishing the nodes in mask
        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask, profit in enumerate(dp):
            if profit < 0:
                continue
            pos = bin(mask).count("1") + 1
            for bit, req, s in nodes:
                # not used yet, and everything before it is done
                if not mask & bit and mask & req == req:
                    new = profit + pos * s
                    if new > dp[mask | bit]:
                        dp[mask | bit] = new

        return dp[-1]
        