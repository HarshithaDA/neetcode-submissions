class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        # n! = total permutations (contains duplicates)
        # use hashmap -> (num, count) -> with this make decision tree
        # as we use values from hashmap, reduce the count and update

        res = []
        perm = []
        # initialze every count for number to 0 in hashmap
        count = {n:0 for n in nums}
        # map every number to its count - fill hashmap
        for n in nums:
            count[n] += 1


        def dfsbacktrack():
            # base case - len of perm is equal to lenght of nums
            # perm is done, no more values to add, so append a copy of perm to res
            if len(perm) == len(nums):
                res.append(perm.copy())
                return

            # iterate through every key in hashmap - unique
            for n in count:
                if count[n] > 0:
                    # append value to current permutation
                    perm.append(n)
                    # since we have used value, decrement count in hashmap
                    count[n] -= 1

                    dfsbacktrack()
                    count[n] += 1
                    perm.pop()

        dfsbacktrack()
        return res