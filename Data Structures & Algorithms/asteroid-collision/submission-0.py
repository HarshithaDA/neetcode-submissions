class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        # iterate through array
        # if first value is negative - wont colloid with anything, add to array
        # compare abs value of new value and top of stack 
        # if larger, we pop value from stack and keep checking with top value of stack
        # collision happens when most recent one is -ve and top of stack is +ve
        # if sum of values is -ve -> larger astroid wins -ve one
        # if sum of values is 0 ->  both asteroids are destroyed
        # if sum is +ve -> larger astroid wins

        stack = []

        for a in asteroids:
            # a is current asteroid
            # as long as stack is not empty
            # current astroid is moving in left & asteroid in top of stack is positive moving to right -> we are going to have a collision
            while stack and stack[-1] > 0 and a < 0:
                diff = a+ stack[-1]
                if diff < 0:
                    # current asteroid a wins , so pop top of stack
                    stack.pop()
                elif diff > 0:
                    # top of stack wins, a is destroyed
                    # if we set a to 0, loop stops, doesnt get added to stack
                    a = 0 
                else:
                    # both are destroyed
                    a = 0
                    stack.pop()

            if a:
                # only if a is +ve or -ve we append to stack
                stack.append(a)

        return stack