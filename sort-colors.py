"""
You are given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the colors in the order red, white, and blue.

We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

You must solve this problem without using the library's sort function.

Time Complexity : O(n)

Space COmplexity : O(1)
"""

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def swap(nums, mid, temp):
            t = nums[mid]
            nums[mid] = nums[temp]
            nums[temp] = t

        low = 0
        mid = 0
        high = len(nums) - 1
        while (mid <= high):
            if nums[mid] == 2:
                swap(nums, mid, high)
                high -= 1
            elif nums[mid] == 0:
                swap(nums, mid, low)
                low += 1
                mid += 1
            else:
                mid += 1