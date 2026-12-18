class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        # solution 1 - backtracking
        # # break the sentence s up into wordds we are given in worddict

        # wordDict = set(wordDict)
        # def backtrack(i):
        #     # once we reach end of string, we update result
        #     if i == len(s):
        #         # we take those words and have a space between all of them
        #         # join current word with space as delimiter
        #         res.append(" ".join(cur))
        #         return
        #     # try to form every substring starting from index i
        #     for j in range(i, len(s)):
        #         # this is the word
        #         w = s[i:j+1]
        #         # check if this word is in wordDict, if it is, we want to backtrack
        #         if w in wordDict :
        #             cur.append(w)
        #             # word ended in j so we have to next start from j+1
        #             backtrack(j+1)
        #             # after backtracking, go ahead and pop the current word
        #             cur.pop()

        # # current words we are forming so far
        # cur = []
        # res = []
        # backtrack(0)
        # return res


        # solution 2 - memoization caching - subproblem is to get the sentences starting at index i -> trying to solve this subproblem

        wordDict = set(wordDict)
        def backtrack(i):
            if i == len(s):
                return [""]

            res = []

            for j in range(i, len(s)):
                w = s[i:j+1]
                
                if w not in wordDict:
                    continue

                strings = backtrack(j+1)

                # if strings is empty list, we are not able to fill in the reminder of the string, continue to next iteration 
                if not strings:
                    continue
                # has some real words
                for substring in strings:
                    # right now sentence is just the current word
                    sentence = w
                    # if the substring is not empty, that the sentence and appedn to it a space and the substring
                    if substring:
                        sentence += " " + substring

                    res.append(sentence)
            return res
        return backtrack(0)
