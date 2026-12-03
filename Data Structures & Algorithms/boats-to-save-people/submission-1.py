class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        # for every person we want to pair that person with another so that they in total are close to the limit
        # start with heavier people first
         # we need heaviest & least heaviest - so sort the array & 2 pointer approach

         people.sort()

         boats = 0
         l,r = 0, len(people) - 1

         while l<=r:
            # wt remaining in curr boat after u took the heavy person
            remain = limit - people[r]

            r-=1
            boats+=1
            # if there is a person left & it can accomodate one more least heavy person
            if l<=r and remain >= people[l]:
                l+=1

         return boats

         