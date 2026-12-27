class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort()
        l,r = 0,len(people)-1
        count = 0
        while l<=r:
            if l==r and people[l]<=limit:
                count+=1
                break
            if people[l]+people[r] > limit:
                count+=1
                r-=1
                continue
            elif people[l]+people[r] <= limit:
                count+=1
                l+=1
                r-=1
        return count