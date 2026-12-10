class ListNode:

    def __init__(self, val, prev = None, next = None):
        self.val = val
        self.prev = prev
        self.next = next


class LinkedList:
    def __init__(self):
        self.left = ListNode(0)
        self.right = ListNode(0,self.left)
        self.left.next = self.right
        self.map = {}

    def length(self):
        return len(self.map)

    def pushRight(self, val):
        node = ListNode(val, self.right.prev, self.right)
        self.map[val] = node
        self.right.prev = node
        node.prev.next = node

    def pop(self, val):
        if val in self.map:
            node = self.map[val]
            next, prev = node.next, node.prev
            next.prev = prev
            prev.next = next
            self.map.pop(val, None)

    def popleft(self):
        res = self.left.next.val
        self.pop(self.left.next.val)
        return res

    def update(self, val):
        self.pop(val)
        self.pushRight(val)

class LFUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.lfucount = 0
        self.valMap = {} # Map key-> value
        self.countMap = collections.defaultdict(int) # Map key -> count
        # Map count of every key and map key to linkedlist
        self.listMap = collections.defaultdict(LinkedList)

    def counter(self,key):
        curcount = self.countMap[key]
        self.countMap[key] += 1
        # remove to the previous linkedlist it was added to and add it to the next list
        self.listMap[curcount].pop(key)
        self.listMap[curcount+1].pushRight(key)

        # least frequently used count has to be updated
        if curcount == self.lfucount and self.listMap[curcount].length() == 0:
            # update count
            self.lfucount += 1


    def get(self, key: int) -> int:
        if key not in self.valMap: 
            return -1
        self.counter(key)
        return self.valMap[key]

    def put(self, key: int, value: int) -> None:
        if self.cap == 0:
            return

        # if key is already added, no need to increment counter and if capacity is full
        if key not in self.valMap and len(self.valMap) == self.cap:
            res = self.listMap[self.lfucount].popleft()
            self.valMap.pop(res)
            self.countMap.pop(res)
        self.valMap[key] = value
        self.counter(key)
        self.lfucount = min(self.lfucount, self.countMap[key])
        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)