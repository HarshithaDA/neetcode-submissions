class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:

        # before sorting, add the index to the task to preserve the ordering
        for i,t in enumerate(tasks):
            t.append(i)

       # task -> enqueue time, processing time
        # sort by first value the enqueue time - cuz we need to use shortest processing time
        tasks.sort(key = lambda t: t[0])

        res = []
        minheap = []
        i= 0 # current task we have added to queue
        time = tasks[0][0] # current time that it is right now - set to first task time in sorted order so smallest queue time

        while minheap or i<len(tasks):
            # while there are tasks left not added to minheap, add those tasks
            # if crurrent time is greater than or equal to the queue time, then we can add it to minheap
            while i< len(tasks) and time >= tasks[i][0]:
                heapq.heappush(minheap, [tasks[i][1], tasks[i][2]])
                # move to next task
                i+=1

            # heap is empty, no tasks left to do, cpu sitting idel
            # 
            if not minheap:
                time = tasks[i][0]


            else:
                # if minheap is not empty, pop from minheap the smallest processing time task
                # update time and result
                proctime, index = heapq.heappop(minheap)
                time += proctime
                res.append(index)

        return res                








