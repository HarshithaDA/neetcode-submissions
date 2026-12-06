class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r=0,len(nums)-1

        while l<=r:
            mid = (l+r)//2
            # if middle value is target, simply return its index
            if target == nums[mid]:
                return mid
            
            # if mid value is >= left value, we are in left sorted portion
            # left sorted portion
            if nums[mid]>=nums[l]:
                # if target greater than mid value, we have to search to the right
                if target>nums[mid]:
                    l=mid+1
                    # if target is less than middle and also less than left most value in nums, search right portion
                elif target<nums[l]:
                    l=mid+1
                    # if target is less than middle and greater than left most value in nums, search left portion
                else:
                    r=mid-1
            # we are in the right sorted portion
            else:
                if target<nums[mid]:
                    # go left
                    r=mid-1
                elif target>nums[r]:
                    # go left
                    r=mid-1
                else:
                    # search right
                    l=mid+1

        return -1
