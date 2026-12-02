class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        # if target value doesnt exist, use the closest value to the target value for the binary search - tiebreaker is smaller value

        # left pointer - start
        # rightpointer - full len - k
        # mid pointer m - between l and r 
        # widown = m to k+m
        # is m closer or r closer?
        # r-x find difference, x-m find difference - whichever is smaller,  that value is closer
        # if r is closer, shift window to right, left to m+1 and again find mid pointer and repeat process


        l, r = 0, len(arr)-k

        while l<r:
            m = (l+r)//2
            if x - arr[m] > arr[m+k] - x:
                l = m +1
            else:
                r = m
        return arr[l:l+k]


