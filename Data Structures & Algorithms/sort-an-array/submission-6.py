class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return nums
        
        middle = len(nums) // 2
        l = nums[:middle]
        r = nums[middle:]

        sorted_l = self.sortArray(l)
        sorted_r = self.sortArray(r)

        i, j = 0, 0
        result = []

        while i < len(sorted_l) and j < len(sorted_r):
            if sorted_l[i] == sorted_r[j]:
                result.append(sorted_l[i])
                result.append(sorted_r[j])
                i += 1
                j += 1
            elif sorted_l[i] < sorted_r[j]:
                result.append(sorted_l[i])
                i += 1
            elif sorted_l[i] > sorted_r[j]:
                result.append(sorted_r[j])
                j += 1

        
        result.extend(sorted_l[i:])
        result.extend(sorted_r[j:])
        
        return result

        




        #l = [10,9,1 ,1] so now its [1,1,9,10]
        #r = [1,2,3,1] so now its [1,1,2,3]








        