class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        # does a person like this exist?
        # incoming edges = n-1
        # outgoing edges = 0 (judge trusts no one)

        # traverse all the edges to check
        # 2 hashmaps - incoming, outgoing
        # after adding edges to hashmap, iterate and check te 2 conditions
        # if multiple people satify both the conditions, then we cant have a town jusdege there can be only one person satifying both, in this case return false 

        # build both hashmaps
        incoming = defaultdict(int)
        outgoing = defaultdict(int)

        # for each source and destination nodes, increment the edge count
        for src, dst in trust:
            outgoing[src] = outgoing[src] + 1
            incoming[dst] = incoming[dst] + 1

        # iterate
        for i in range(1, n+1):
            # if satifies both conditions, return the index
            if outgoing[i] == 0 and incoming[i] == n-1:
                return i

        return -1