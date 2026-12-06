class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        
        def cansplit(largest):
            subarray =0 
            cursum = 0
            # keep adding
            for n in nums:
                cursum+=n
                # if at anypoint reached largest, put it in a new subarray - goes in its own group
                if cursum > largest:
                    subarray += 1
                    # we dont want to add n to cur sum, we want n to start in a separate subarray
                    cursum = n
                
                # is number of subarray <= n?
            return subarray + 1 <= k

        # minimum result that could be pssible is max(nums) -> take as left boundary
        # maximum result that could be pssible is sum(nums) -> take as right boundary
        # possible larget sum among subarrays -> solution range bwn l & r
        # find mid based on l & r

        # largest sum of all the subgroups happens to be less than equal to mid
        # if yes, we found new minimum
        # how to find this, greedy algo
        # keep adding one by one to find total sum and keep checking with mid

        # then update mid with result
        # update right pointer: mid -1 

        l,r = max(nums), sum(nums)
        res = r
        while l<=r:
            mid = l+ (r-l)//2

            if cansplit(mid):
                # can use the result
                res = mid
                # look for smaller values
                r = mid-1
            else:
                # cannot use this as result so dont update result
                l = mid + 1

        return res
