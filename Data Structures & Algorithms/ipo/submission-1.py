class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        # we can take profits if the corresponding index of capital from list is less than or equal to the cureent capital we have
        # two heaps - max (profits) and min (capital)

        maxprofit = [] # only projects we can afford
        # minimize the heap based on capital (first value)
        mincapital = [(c,p) for c,p in zip(capital, profits)] # in future we may able to afford them

        heapq.heapify(mincapital)

        for i in range(k):
            # maxprofit initially empty, everytime we pop from it, we may have to pop from capital heap and push to profits heap 
            # pop from the heap if current capital is more than heap value
            while mincapital and mincapital[0][0] <= w:
                c,p = heapq.heappop(mincapital)
                # this profit is now availbale, so we can push to maxprofit
                # becuz its a maxheap, we have to multiple values by -1
                heapq.heappush(maxprofit, -1 *p)

                # of maxheap is ever empty, we break from it
            if not maxprofit:
                    break
            # everytime we want to pop from the maxheap and take it and add it to the current capital - multiple by -1 since its maxheap
            w += -1 * heapq.heappop(maxprofit)

        return w
