class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return nums
        mid = len(nums) // 2

        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])

        l , r = 0, 0
        result = []

        while l <= len(left) - 1 and r <= len(right) - 1:
            if left[l] < right[r]:
                result.append(left[l])
                l += 1
            elif left[l] > right[r]:
                result.append(right[r])
                r += 1
            else:
                result.append(left[l])
                result.append(right[r])
                r += 1
                l += 1
        result.extend(left[l:])
        result.extend(right[r:])
        return result 

        """
        [1] 0 0
        [1,2] 1 0
        [1,2,3] 1 1
        [1,2,3,4] 1 2

        """




    

        

        
        



        