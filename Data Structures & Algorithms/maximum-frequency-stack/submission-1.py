class FreqStack:

    def __init__(self):
        self.count = {}
        self.maxcount = 0
        self.groups = {}
        
    def push(self, val: int) -> None:
        # add value to hashmap and get the value
        # if is not present in hashmap already, sets value to default and adds one 
        valcount = 1+ self.count.get(val, 0)
        self.count[val] = valcount
        if valcount > self.maxcount:
            # update max count
            self.maxcount = valcount
            # add new list to stack
            self.groups[valcount] = []

        self.groups[valcount].append(val)

    def pop(self) -> int:
        res = self.groups[self.maxcount].pop()
        self.count[res] -= 1
        # if on popping the count, made the most frequent stack empty - then maxcount should also be decremented by 1 - if empty list then decrement
        if not self.groups[self.maxcount]:
            self.maxcount -= 1

        return res


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()

# 2 hash maps
# 1) count of most frequent value hashmap
# 2) map count -> value group