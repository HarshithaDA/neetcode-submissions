class Solution:
    def decodeString(self, s: str) -> str:
        # add characters till we reach ] bracket, add to stack
        # when we reach a ] bracket, it applies to most recent [ in stack - pop till you reach [
        # get number before [ -> digit 0 to 9 and multiple digit & with characters

        stack = []

        for i in range(len(s)):
            # if not closing bracket, add char to stack
            if s[i] != "]":
                stack.append(s[i])
            else:
                substr = ""
                # keep popping till we get a open bracket
                while stack[-1] != "[":
                    substr = stack.pop() + substr
                # pop open bracket also
                stack.pop()

                # get integer
                k=""
                while stack and stack[-1].isdigit():
                    k = stack.pop() + k

                stack.append(int(k) * substr)
            
        return "".join(stack)
