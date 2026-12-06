class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights)-1
        curArea = 0
        maxArea = float('-inf')
        while l<r:
            curArea = (r-l) * min(heights[l], heights[r])
            maxArea = max(curArea, maxArea)
            if heights[l] > heights[r]:
                r-=1
            else:
                l+=1
        return maxArea