class Solution:
    def sortColors(self, nums: List[int]) -> None:
        hashmap = {0:0, 1:0, 2:0}
        for n in nums:
            hashmap[n] += 1
        
        i = 0

        for key, values in hashmap.items():
            for _ in range(values):
                nums[i] = key
                i += 1
        
        