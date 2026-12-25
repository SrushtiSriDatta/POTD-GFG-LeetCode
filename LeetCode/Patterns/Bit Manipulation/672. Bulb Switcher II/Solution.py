class Solution(object):
    def flipLights(self, n, presses):
        """
        :type n: int
        :type presses: int
        :rtype: int
        """
        n = min(n, 6)                      # the pattern repeats every 6 bulbs
        seen = set()
        for mask in range(16):             # which buttons are pressed an odd number of times
            cnt = bin(mask).count('1')
            # need cnt <= presses and same parity (extra presses cancel in pairs)
            if cnt > presses or (presses - cnt) % 2:
                continue
            state = []
            for j in range(1, n + 1):
                on = 1
                if mask & 1: on ^= 1                       # button 1: all
                if mask & 2 and j % 2 == 0: on ^= 1        # button 2: even
                if mask & 4 and j % 2 == 1: on ^= 1        # button 3: odd
                if mask & 8 and j % 3 == 1: on ^= 1        # button 4: 3k+1
                state.append(on)
            seen.add(tuple(state))
        return len(seen)     