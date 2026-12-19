class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        # start with most common character and continue till we have 3 char same
        # keep track of 2 prev characters
        
        # python has minheap onyl, simulate maxheap by, using a minheap and have negative counts, pop the minunnum (that would be the most frequent) so instead of decrementing count we increment it

        res = ""
        maxheap = []

        for count, char in [(-a, "a"), (-b, "b"), (-c, "c")]:
        # if count is 0, we dont want ot add it to our heap, like if we have 0 a's we dont need a in the heap
            if count != 0:
                # add to heap count and char value
                heapq.heappush(maxheap, (count, char))

            
        while maxheap:
            # pop one by one from heap
            count, char = heapq.heappop(maxheap)
            # check if we have 2 chars or more and if prev 2 chars are same 
            if len(res) > 1 and res[-1] == res[-2] == char:
                # pop the second most freq character if maxheap if there
                if not maxheap:
                    break
                count2, char2 = heapq.heappop(maxheap)
                res += char2
                count2 += 1

                # if we have occurences of the char, we push it
                if count2:
                    heapq.heappush(maxheap, (count2, char2))

            else:
                res += char
                count +=1

            if count:
                heapq.heappush(maxheap, (count, char))

        return res
