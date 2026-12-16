class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = [] # list of combinations we create

        def backtrack(start, comb):
            # if len of combination equal to k -> stop 
            if len(comb) == k:
                # append copy of the current combination to list
                res.append(comb.copy())
                return

            # we can start at any value from start till n
            for i in range(start, n+1):
                # add i to current combination and 
                comb.append(i)
                # recursively run backtrack till we have k values
                backtrack(i+1, comb)

                # we want to choose next start value, so remove i and choose next i+1
                comb.pop()
                
            # starting comb is empty list 
        backtrack(1, [])
        return res
