class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashmap = {}
        x = len(nums)

        for n in nums:
            if n not in hashmap:
                hashmap[n] = 1
            else:
                hashmap[n] += 1
        
        for key, value in hashmap.items():
            if value > (x / 2):
                return int(key)