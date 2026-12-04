# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:

        l,r = 1, n # range is 1 through n

        while l<=r:
            m = (l+r)//2
            res = guess(m)
            # guess is lower
            if res > 0:
                l=m+1
            # guess is higher
            elif res<0:
                r = m -1
            else:
                return m



