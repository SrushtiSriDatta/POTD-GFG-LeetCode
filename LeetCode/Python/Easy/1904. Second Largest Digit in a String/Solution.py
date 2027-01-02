class Solution(object):
    def secondHighest(self, s):
        first = -1
        second = -1

        for ch in s:
            if ch.isdigit():
                d = int(ch)
                if d > first:
                    second = first     # the old largest becomes second
                    first = d
                elif first > d > second:
                    second = d

        return second
        