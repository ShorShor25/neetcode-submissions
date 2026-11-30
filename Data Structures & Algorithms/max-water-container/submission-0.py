class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        water = 0
        max_height = 0
        while l < r:
            print(max_height)
            if heights[l] < heights[r]:
                max_height = heights[l]
                water = max(water, max_height * (r-l))
                l += 1
            elif heights[r] <= heights[l]:
                max_height = heights[r]
                water = max(water, max_height * (r-l))
                r -= 1
        return water
        