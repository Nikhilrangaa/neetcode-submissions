class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums) + 1)]
        map = {}
        res = []
        for n in nums:
            if n in map:
                map[n] += 1
            else:
                map[n] = 1
        
        for key, value in map.items():
            freq[value].append(key)
        
        for i in range(len(nums), -1, -1):
            for n in freq[i]:
                res.append(n)
        
            if len(res) == k:
                return res
            



            


            
        





        

        
        