class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        # sort input array so we can avoid duplicates in our solution
        # keep incrementing till we have a new value - sort it to detect the duplicate values
        # res for list of all quads
        # quad for the current quad we are in

        nums.sort()

        res, quad = [], []

        def ksum(k, startindex, target):
            if k != 2:
                # loop is till len(nums)-k+1 cuz we atleast need k-1 values after k 
                for i in range(startindex, len(nums)- k +1):
                    # avoiding duplicates by checking with previous value
                    if i>startindex and (nums[i] == nums[i-1]):
                        continue
                    # append to current quad
                    quad.append(nums[i])
                    # we found one value, so now we are looking for k-1 value
                    ksum(k-1, i+1, target-nums[i])
                    # pop the last value we added
                    quad.pop()
                return

            # base case k = 2 (two sum)
            l,r = startindex, len(nums)-1
            while l<r:
                # if current sum is less than target, increment ptr
                if nums[l] + nums[r] < target:
                    l+=1
                # if current sum is more than target, decrement ptr
                elif nums[l] + nums[r] > target:
                    r-=1
                # we found exact sum we are looking fo
                else:
                    # add to the result of quads
                    # quad has first 2 values, we are adding 2 other values
                    res.append(quad + [nums[l], nums[r]])
                    l+=1
                    # if left ptr didnt change, we keep incrementing - cuz we dont want duplicates
                    while l<r and  nums[l] == nums[l-1]:
                        l+=1
        ksum(4,0,target)
        return res

                    


                    