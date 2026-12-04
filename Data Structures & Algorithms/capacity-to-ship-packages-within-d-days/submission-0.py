class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        # minimum capacity will be the highest weight in the array

        # left ptr - max weight in array
        # right ptr - sum of all nums in array
        # capacity = mid of left & right ptr
        # chceck if capccity can hold 
        # try to minimize capacity, so decrement r ptr to m - 1
    
        l , r = max(weights), sum(weights)
        res = r

        def canship(cap):
            ships, curcap = 1, cap
            for w in weights:
                # if current capacity cannot hold the ship increment the capacity
                if curcap - w < 0:
                    ships +=1
                    # reset capacity
                    curcap = cap
                curcap -= w
            return ships <= days

        while l<=r:
            cap = (l+r)//2

            if canship(cap):
                res = min(cap, res)
                # now try and find an even smaller capacity
                r = cap -1
            # find a higher value
            else:
                l = cap+1
        return res