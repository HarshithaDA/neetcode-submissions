class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        # sum of all numbers in nums and divide by k to get sum in each subset array
        # for each number, either we include it or we dont include it -> 2 cases - each case  check if we are exceeding the target or not, if it equals the target, we take that case and append it
        # keep a array boolean values to keep track of which numbers we have already used
        target = sum(nums)/k
        used = [False]* len(nums)

        def dfsbacktrack(i, k, subsetsum):
            # we dont have to do any more subsets we are done
            if k == 0:
                return True

            # when subset sum equals target, we are done with current subset, so call backtrack again, we have k-1 more subsets to build, i will be 0 since we are at beginning of nums array (since we are buidign a new subset), subset is set to 0 since its empty currently - this is what we are going to build
            if subsetsum == target:
                return dfsbacktrack(0, k-1, 0)

            for j in range(i, len(nums)):
                # if value is already used yet & it exceed target value when we add it,then skip it 
                if used[j] or subsetsum + nums[j] > target:
                    continue

                # else we are going to use this value so call backtrack function recursively 
                # set used to true 
                used[j] = True
                if dfsbacktrack(j+1, k, subsetsum+nums[j]):
                    return True

                used[j] = False
            return False
        return dfsbacktrack(0,k,0)





