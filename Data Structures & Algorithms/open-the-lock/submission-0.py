class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:       
        # bfs algorithm
        # if starting point is a deadend, we cannot continue
        if "0000" in deadends:
            return -1

        
        # define function to get all children for a lock
        def children(lock):
            res = []
            # 4 diigts so for loop runs 4 times
            for i in range(4):
                # each digit is a char so convert to int
                # add 1 to it and mod it by 10 so its range is bwn 0-9 and then convert it to string in the end
                digit = str((int(lock[i]) + 1) % 10)
                # insert it into lock - at index and append to the result
                res.append(lock[:i] + digit + lock[i+1:])
                # subtract 1 from it and mod it by 10 so its range is bwn 0-9 and then convert it to string in the end
                digit = str((int(lock[i]) - 1 + 10) % 10)
                # insert it into lock - at index and append to the result
                res.append(lock[:i] + digit + lock[i+1:])

            return res

        q = deque()

        # every value in q is [lock, count number of moves it takes to reach result = turns made so far]
        q.append(["0000", 0])

 # visit hashset to keep track of what we have already visited
 # add deadends to the visit, we dont want to visit them
        visit = set(deadends)

        while q:
            # pop from left - get current state of lock and turns it took to get here, if it has reached target, return turns
            lock, turns = q.popleft()
            if lock == target:
                return turns

            # get all children of this lock - iterate thru all the childs and for each, append to the queue with turns+1 (child is turns +1), add to visit if child is not yet been visited
            for child in children(lock):
                if child not in visit:
                    visit.add(child)
                    q.append([child, turns+1])

        return -1


        