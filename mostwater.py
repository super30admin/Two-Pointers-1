class Solution:
    def maxArea(self, height):
        # I start with two pointers at the beginning and end of the array.
        # I calculate the water between them and keep track of the maximum area.
        # I move the pointer with the smaller height because moving the taller one cannot give a better area.

        left = 0
        right = len(height) - 1
        max_area = 0

        while left < right:
            width = right - left
            current_area = min(height[left], height[right]) * width

            max_area = max(max_area, current_area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area


# Time Complexity: O(n) - Both pointers move through the array at most once.
# Space Complexity: O(1) - Only a few variables are used.