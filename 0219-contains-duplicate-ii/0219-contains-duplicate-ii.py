class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        mp = {}
        i,j = 0,0
        while i<=j and j<len(nums):
            if j-i>k:
                del mp[nums[i]]
                i+=1
            if nums[j] in mp:
                return True
            mp[nums[j]] = j
            j+=1
        return False
