class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        # B Is course, A is prereq for course 
        # takee A before B
        # B -> A  edges [a, b]

       # dict: map every course -> to a hashset of indirect prereqs
        prereqMap = {}

        # create adjacency list - every course is mappend to a list of prereqs
        adj = defaultdict(list)
        for prereq, crs in prerequisites:
            adj[crs].append(prereq)

        # run dfs on current course
        def dfs(crs):
            # if course not in prereqMap,
                # set a empty hashset first for the course
                # loop through the prereqs and run dfs on the prereq -> returns hashset 

            if crs not in prereqMap:
                prereqMap[crs] = set()
                
                for prereq in adj[crs]:
                # we want to add the result of the dfs to the hashset - so use unione of hashsets |
                    prereqMap[crs] |= dfs(prereq)
                # also add the current course as well
                prereqMap[crs].add(crs)
            return prereqMap[crs]

        # go thru every course and run dfs on it -> populates the prereqMap
        for crs in range(numCourses):
            dfs(crs)

        # go thru every query (u,v) -> we want to know is u a prereq of v - check in prereqMap - push true or false to the result 
        res = []
        for u,v in queries:
            res.append(u in prereqMap[v])
        return res
