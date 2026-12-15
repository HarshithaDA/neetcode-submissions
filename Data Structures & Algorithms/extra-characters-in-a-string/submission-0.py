class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        # hashset
        words = set(dictionary)
        dp = {len(s):0}

        def dfs(i):
            # adding a cache
            if i in dp:
                return dp[i]

                # skip current character
                # resut is total chars we have to skip
            res = 1 + dfs(i+1)

                # get every prefix starting at i - see if anyof those form a word in our disctionary
            for j in range(i, len(s)):
                    # is this word in our hashmap
                    if s[i:j+1] in words:
                        res = min(res, dfs(j+1))
            dp[i] = res
            return res

        return dfs(0)



