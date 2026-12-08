class ListNode:
    def __init__(self, val, next, prev):
        self.val, self.next, self.prev = val, next, prev

class MyCircularQueue:

    def __init__(self, k: int):
        # k is max capacity of queue
        self.space = k # space is current space we have in queue
        # create our first node - our left node
        self.left = ListNode(0, None, None)
        # initially left and right nodes are oging to be pointing to eachother
        self.right = ListNode(0, None, self.left)        
        self.left.next = self.right

    def enQueue(self, value: int) -> bool:
        # adding value to queue can be done only if there is space
        if self.isFull(): return False
        # add the new node to right side of qeueu
        cur = ListNode(value, self.right, self.right.prev)

        # update pointers
        # node to left of cur
        self.right.prev.next = cur

        # node to right of cur
        self.right.prev = cur

        # update space of ququ
        self.space -=1
        return True


    def deQueue(self) -> bool:
        if self.isEmpty(): return False
        # remove the node from left side - point to node after it
        self.left.next = self.left.next.next
        self.left.next.prev = self.left

        self.space +=1
        return True
        
        

    def Front(self) -> int:
        # if its empty we return -1
        if self.isEmpty(): return -1
        # else we return next node from the elft ndoe
        return self.left.next.val
        

    def Rear(self) -> int:
        # if its empty we return -1
        if self.isEmpty(): return -1
    # else we return prev node from right ndoe
        return self.right.prev.val

        

    def isEmpty(self) -> bool:
        # if only left and right dummy nodes are there then its empty
        return self.left.next == self.right

    def isFull(self) -> bool:
        # no more space left, then full
        return self.space == 0
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()