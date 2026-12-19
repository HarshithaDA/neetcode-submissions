class Solution:
    def reorganizeString(self, s: str) -> str:
        # put a hold on the previous element we just used so we dont have same adjacent elements
        # maxheap for the element that is most frequent

        # python has minheap onyl, simulate maxheap by, using a minheap and have negative counts, pop the minunnum (that would be the most frequent) so instead of decrementing count we increment it

        count = Counter(s) # count each character , hashmap
        maxheap = [[-count, char] for char, count in count.items()]
        # turn list to a heap
        heapq.heapify(maxheap)

        # previous variable to store the prev char we used
        prev = None
        res = ""

        # while heap is not emtpy and prev is not null
        while maxheap or prev:
            if prev and not maxheap:
                return ""
            # eahc time we want the most frequent character except the previous character
            count, char = heapq.heappop(maxheap)
            # add char to result
            res += char
            # we used the char so increment its count by 1
            count += 1

            # if prev was already set and we overwrote it, then we need that prev value and add it to the heap, only when prev is not null
            if prev:
                heapq.heappush(maxheap, prev)
                prev = None

            # if count is not 0, then set prev to what we poped
            if count != 0:
                prev = [count, char]

        return res