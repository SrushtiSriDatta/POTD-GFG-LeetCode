class Solution(object):
    def kthDistinct(self, arr, k):
        freq = {}

        # count how many times each string comes
        for s in arr:
            if s in freq:
                freq[s] += 1
            else:
                freq[s] = 1

        # go in the same order and find the kth string that comes once
        for s in arr:
            if freq[s] == 1:
                k -= 1
                if k == 0:
                    return s

        return "" 