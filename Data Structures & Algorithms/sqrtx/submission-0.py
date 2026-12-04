class Solution:
    def mySqrt(self, x: int) -> int:
        
        l,r = 0, x

        res = 0

        while l<=r:
            # u can use l+r//2 -> but this may overflow
            # so just use l+(r-l)//2
            # l + halfway distance bwteen r-l
            m = l+ ((r-l)//2)

            if m**2 > x:
                # decrease search space - search left side
                r = m - 1
            elif m**2 < x:
                # increase search space - search right side
                l = m +1
                # greater mid value less than x the rounded one
                res = m
            else:
                return m
        return res