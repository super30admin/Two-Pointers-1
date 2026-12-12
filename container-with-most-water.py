class Solution:
    def maxArea(self, height: List[int]) -> int:
        
        n=len(height)
        low=0
        high=n-1
        area=0
        while low<high:
            h=0
            width=high-low
            if height[low]<height[high]:
                h=height[low]
                low+=1
            else:
                h=height[high]
                high-=1
            area=max(area,h*width)
        return area
