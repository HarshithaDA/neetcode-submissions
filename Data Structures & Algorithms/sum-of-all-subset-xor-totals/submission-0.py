class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:

        def dfs(i, total):

            if i == len(nums):
                return total

            return (
            # returns total of all subsets incl. nums[i] 
            dfs(i+1, total^ nums[i]) +
            # returns total of all subsets not incl. nums[i] 
            dfs(i+1, total)
            )


        return dfs(0,0)