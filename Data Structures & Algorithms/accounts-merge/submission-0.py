class UnionFind:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.rank = [1] * n

    # finding a root of a node
    def find(self, x):
        while x != self.par[x]:
            # path compression
            self.par[x] = self.par[self.par[x]]
            x = self.par[x]
        return x

    def union(self, x1, x2):
        p1, p2 = self.find(x1), self.find(x2)
        if p1 == p2:
            return False
            # set of fewer nodes is going ot be child of set with more nodes -> ranking
        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
            self.rank[p1] += self.rank[p2]
        else:
            self.par[p1] = p2
            self.rank[p2] += self.rank[p1]
        return True

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        # iterate through all emails, take each email map it to the account inedx
        # if email is already exists in the ahspmap, the email belongs to multiple accoutns - in this case, we union both the account indexes 
        # we have disjoing sets - union find ()finding leader of a disjoint set - we need unique identifier - find operation gives that index - every email now maps to a single account so we can aggregate everything
        # run dfs on each compoenent 

        # pass in lenght of accounts since we need number of accounts (nodes) to be passed into this class UnionFind
        uf = UnionFind(len(accounts))

        # map every email to the account: email -> account index
        emailToAcc = {}

        # use enumerate to get index and account
        for i, a in enumerate(accounts):
            # go thru every email in account - first value ia going to be the name so we skip that
            for e in a[1:]:
                # if email already exists in hashmap, email belongs to multiple accoutns - so merge the 2 indices
                if e in emailToAcc:
                    uf.union(i, emailToAcc[e])


                # if email doesnt already exist in hashmap, add it 
                else:
                    emailToAcc[e] = i

        # with dijions sets we want ot create the accounts
        # merge multiple 
        # take index of account -> list of emails
        emailGroup = defaultdict(list) 

        # single leader after merging 
        # iterate through the hashmap
        for e,i in emailToAcc.items():
            # single account as the leader
            leader = uf.find(i)
            # for every account we want all the emails that belong to it    
            emailGroup[leader].append(e)

        # output
        res = []
        for i, emails in emailGroup.items():
            name = accounts[i][0]
            # append both name array plus email group of index i - array concatenation
            res.append([name] + sorted(emailGroup[i]))

        return res




