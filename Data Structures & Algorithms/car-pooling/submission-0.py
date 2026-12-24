class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:

        # sort based on ending/destination position  
        trips.sort(key=lambda t:t[1])

        # minheap -> stores (end_position, numberPassengers)
        minheap=[]
        curpass=0

        # iterate through sorted list of trips
        for t in trips:
            npass,start,end=t
            # compare top of heap with min end value that will finish first - start is current position that we are at - then that means trip has been completed
            while minheap and minheap[0][0]<=start:
            # reduce passengers since trip completed, we have dropped them
                curpass-=minheap[0][1]
                # pop from minheap
                heapq.heappop(minheap)
            
            # we have to add the current passengers to toal and check if its exceeding the total given capacity
            curpass += npass
            if curpass>capacity:
                return False
                # we  push end value not start, cuz thats when we know if trip has been completed or not
            heapq.heappush(minheap, [end, curpass])

        return True









