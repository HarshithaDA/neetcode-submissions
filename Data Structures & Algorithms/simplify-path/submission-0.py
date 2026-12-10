class Solution:
    def simplifyPath(self, path: str) -> str:
        # if its .. -> we go back one directory, so pop current value from stack & the .. from stack (so pop from stack twice)
        # if its . -> ignore it, stay where we are
        # dont add multiple consecutive /
        # no need to add last / if there is one

        stack = []
        # stores most recent file or directory
        cur = ""

        for c in path + "/":
            if c == "/":
                # if current file is .., we pop if stack is not empty
                if cur == "..":
                    if stack: stack.pop()

                # if not empty and not ., add current file to our stack
                elif cur != "" and cur != ".":
                    stack.append(cur)
                # reset current file after adding/removing from stack
                cur = ""


            else:
                # any other char other than /
                # just add it to current file we are looking at
                cur += c

            # stack now looks like this: stack = ["abc", "gfg"]
            # so join it with /
            # and start the path with a /
        return "/" + "/".join(stack)
        


