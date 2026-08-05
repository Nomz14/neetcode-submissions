import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int):
        l, r = 1, max(piles)   # ✅ no need for nums list
        res = r                # ✅ initialize result to the upper bound

        while l <= r:          # ✅ use <= so you don’t miss l==r case
            mid = (l + r) // 2
            bsum = 0

            for i in piles:
                bsum += math.ceil(i / mid)   # ✅ ceil for correct hours

            if bsum <= h:     # ✅ valid speed, try smaller
                res = mid
                r = mid - 1
            else:             # too slow, increase speed
                l = mid + 1

        return res
