from collections import deque

class Solution:
    def longestEqualK(self, arr, k):
        dq = deque()          # indices with decreasing values -> front is window max
        total = 0
        L = 0
        best = 0

        for r, x in enumerate(arr):
            total += x
            while dq and arr[dq[-1]] <= x:
                dq.pop()
            dq.append(r)

            # cost to raise every element in the window to the window max
            while arr[dq[0]] * (r - L + 1) - total > k:
                total -= arr[L]
                if dq[0] == L:
                    dq.popleft()
                L += 1

            best = max(best, r - L + 1)
        return best