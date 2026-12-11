class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        total = sum(piles)
        l, r = (total + h - 1) // h, max(piles) # tighter lower bounds for l
        res = r
        while l <= r:
            mid = (l + r) // 2
            if self.can_finish(piles, mid, h):
                res = mid
                r = mid - 1
            else:
                l = mid +1 
        return res

    def can_finish(self, piles, rate, h):
        time_finished = 0
        for pile in piles:
            time_finished += math.ceil(pile / rate)
        return time_finished <= h
