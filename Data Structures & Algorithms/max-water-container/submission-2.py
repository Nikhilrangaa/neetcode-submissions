class Solution:
    def maxArea(self, heights: List[int]) -> int:
        total = 0
        l, r = 0, len(heights) - 1

        while l < r:
            total = max(total, (r - l) * min(heights[l], heights[r]))
            if heights[l] < heights[r]:
                l = l + 1
                total = max(total, (r - l) * min(heights[l], heights[r]))
            elif heights[r] < heights[l]:
                r = r - 1
                total = max(total, (r - l) * min(heights[l], heights[r]))
            else:
                l = l + 1
                total = max(total, (r - l) * min(heights[l], heights[r]))
        
        return total

        

        