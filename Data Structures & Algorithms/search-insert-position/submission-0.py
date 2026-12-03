class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l,r = 0, len(nums)-1

        # binary search
        while l<=r:
            m = (l+r)//2
            # is m == target
            if nums[m] == target:
                return m

            if target > nums[m]:
                l=m+1
            else:
                r=m-1
# return left pointer if we never find the target 
        return l 