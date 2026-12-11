class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        nums_map = {}
        for i in range(len(nums)):
            nums_map[nums[i]] = i
        
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in nums_map and i != nums_map[complement]:
                return [i , nums_map[complement]]

        