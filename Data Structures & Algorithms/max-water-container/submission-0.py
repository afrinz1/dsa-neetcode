class Solution:
    def maxArea(self, heights: List[int]) -> int:

        n = len(heights)
        r = n-1
        l = 0
        max_area = 0

        while l<r:
            w = r-l
            h = min(heights[l],heights[r])
            area = w*h
            max_area = max(max_area,area)

            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1

        return max_area