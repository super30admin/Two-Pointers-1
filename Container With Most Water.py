#Problem 3

#Start with two pointers at both ends and keep checking the area between them.
#Keep track of the maximum area found during this process.
#Move the pointer if the height is shorter than other.

#T: O(n)
#S: O(1)

class Solution:
    def maxArea(self, height: list[int]) -> int:
        area = 0
        maxArea = 0
        l, r = 0, len(height)-1

        while l < r:
            area = min(height[l], height[r]) * (r-l)
            maxArea = max(maxArea, area)

            if height[l] < height[r]:
                l += 1

            else:
                r -= 1

        return maxArea