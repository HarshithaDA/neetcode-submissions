class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        
        l,r = 0, len(nums)-1

        while l<=r:
            mid = l + (r-l)//2

            if target == nums[mid]:
                return True
            
            # we are mid in left sorted portion if mid is >= left
            if nums[l] < nums[mid]:

                # check if target is within that range l->mid
                if nums[l] <= target and target < nums[mid]:
                    # search left of mid pointer to check the left side
                    r = mid -1
                else:
                    # search in right portion
                    l = mid+1


            # we are in right side of array
            elif nums[l] > nums[mid]:
                # check if target is within that range mid -> r
                if target > nums[mid] and target <= nums[r]:
                    # search right of mid pointer
                    l = mid +1
                else:
                    r = mid-1

            # we cant determine which side we are in
            # start decrementing array window from left
            else:
                l += 1 

        return False



