class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums) + 1)]
        number_map = {}
        result = []

        for i in range(len(nums)):
            if nums[i] in number_map:
                number_map[nums[i]] += 1
            else:
                number_map[nums[i]] = 1
        
        for key, value in number_map.items():
            freq[value].append(key)
        
        for i in range(len(nums), -1, -1):
            for num in freq[i]:
                result.append(num)
                if len(result) == k:
                    return result

            


        