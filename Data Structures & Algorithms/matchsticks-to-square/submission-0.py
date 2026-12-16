class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        
        # sum up values of matchstick - total 
        # with total divide by 4 to get len of side of square
        # if division is a decimal and not integer -> return false

        # based on divided target value, we can add values from list and if it exceeds target length of side, we can backtrack and choose next decision

        length = sum(matchsticks) // 4

        # array of len 4 - sides len are initially 0
        sides = [0] * 4

        # if division is a decimal and not integer -> return false
        if sum(matchsticks) / 4 != length:
            return False

        # sort from largest to smallest
        # if first matchstick is too large, we cant build so sort it to check
        matchsticks.sort(reverse=True)

        def dfsbacktrack(i):
            if i == len(matchsticks):
                return True

            for j in range(4):
                # iterate to check all 4 sides -> j
                # check if adding current match with a side exceedds length or not - if not, add it to the side and backtrack and move to next matchstick, if it exceeds the length, we skip it
                if sides[j] + matchsticks[i] <= length:
                    sides[j] += matchsticks[i]
                    # recursice portion -> move to next matchstick
                    # if return value is true, we can construct a square - if returns false we are going to continue with backtracking since our decision is wrong, we can backtrack (reverse the decision) and move on -> so decrement the matchstick value with the side
                    if dfsbacktrack(i+1):
                        return True
                    sides[j] -= matchsticks[i]
            # if none return true, we return false
            return False

        return dfsbacktrack(0)

                    
