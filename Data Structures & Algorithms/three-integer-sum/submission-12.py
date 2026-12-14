class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []


        for i in range(len(nums)- 2):
            r, l = i + 1, len(nums) - 1
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            while r < l:
                if nums[i] + nums[r] + nums[l] == 0:
                    result.append([nums[i], nums[r], nums[l]])
                    r += 1
                    l -= 1
                    while r < l and nums[r] == nums[r - 1]:   
                        r+= 1
                elif nums[i] + nums[r] + nums[l] > 0:
                    l -= 1
                elif nums[i] + nums[r] + nums[l] < 0:
                    r += 1
        
        return result


                






        