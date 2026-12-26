class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:

        l = max(weights) # every package must fit on ship
        r = sum(weights) # ship everything in 1 day
        res = r

        while l <= r:
            k = (l + r) // 2   # check max. capacity value

            d = 1
            load = 0

            for weight in weights:
                if load + weight > k:
                    d += 1
                    load = 0
                    
                load += weight
            
            if d <= days:
                res = min(res, k)
                r = k - 1
            else:
                l = k + 1
        
        return res