"""
You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container.

Time Complexity: O(n)
Space Complexity: O(1)

We are trying to maximize here, so we choose pointer at index 0 and index n - 1, so that we can maximize the width.
"""

class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        i = 0
        j = n - 1
        maximum = 0
        while i <= j:
            if height[i] <= height[j]:
                maximum = max(maximum, height[i] * (j - i))
                i += 1
            else:
                maximum = max(maximum, height[j] * (j - i))
                j -= 1
        return maximum



