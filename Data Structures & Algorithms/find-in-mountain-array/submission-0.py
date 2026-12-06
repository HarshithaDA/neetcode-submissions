class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        length = mountainArr.length()

        # find peak
        # we know peak if def not at edges
        l, r = 1, length -2

        while l<=r:
            m = (l+r)//2

            left, mid, right = mountainArr.get(m-1), mountainArr.get(m), mountainArr.get(m+1)
            # are all in increasing order
            # if we are (mid) in left sorted portion
            if left < mid < right:
                # we need to search in rhs for peak

                l = m+1

            # are all in decreasing order
             # if we are (mid) in right sorted portion
            elif left > mid > right:
                # we  need to search in lhs for peak
                r = m-1

            else:
                # we are at peak
                break
            
        peak = m

        # search left portion for the target
        l, r = 0, peak
        while l<=r:
            m = (l+r)//2

            midval = mountainArr.get(m)
            if midval < target:
                # search to right
                l = m+1
            elif midval > target:
                # search to left
                r = m-1
            else:
                # found target
                return m


        # search right portion for the target
        l, r = peak, length-1
        while l<=r:
            m = (l+r)//2

            midval = mountainArr.get(m)
            if midval < target:
                # search to left
                r=m-1
            elif midval > target:
                # search to right
                l=m+1
            else:
                # found target
                return m


        return -1
