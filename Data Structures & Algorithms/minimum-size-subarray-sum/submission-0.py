class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # valid window is equal to or greater than target
        # once you find a valid window, increment left pointer by 1 and decrement total by that number
        # when total is less than target, we shift right pointer by 1

        l, total = 0, 0
        reslen = float("inf")

        for r in range(len(nums)):
            total = nums[r] + total
            while total >= target:
                # valid window
                # result is size of window, we are minimizing it 
                reslen = min(r-l+1, reslen)
                total-=nums[l]
                l+=1


        return 0 if reslen == float("inf") else reslen
