class StockSpanner:

    def __init__(self):
        self.stack = [] # pair: (price, span)

    def next(self, price: int) -> int:
        span = 1
        # if the stack is non empty and if price of top of stack is less than current price, add to current span the span of stack
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack[-1][1]
            # pop from stack
            self.stack.pop()
        # update stack with new span value
        self.stack.append((price, span))
        return span



# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)


# 2 stacks - price & span
# price - before adding to stack, compare with prev value in stack see if its lesss than or equal to - if not add to price and set span to 1 - if yes, pop the value from stack and increase span by 1 then look and next prev value and compare and keep doing it and incrementing span