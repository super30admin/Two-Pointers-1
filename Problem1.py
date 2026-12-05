# Time Complexity : O(n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Use three pointer to track the three values.
#          2. Start mid and left pointers from 0th index and keep the right pointer at the last index.
#          3. Swap mid with left when a 0 is found and with right when a 2 is found and do nothing when a 1 is found.

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # r = w = b = 0

        # for num in nums:
        #     if num == 0:
        #         r += 1
        #     elif num == 1:
        #         w += 1
        #     else:
        #         b += 1
        
        # nums[0:r] = [0] * r
        # nums[r: r+w] = [1] * w
        # nums[r +w:] = [2] * b

        left = mid = 0
        right = len(nums) - 1

        while mid <= right:
            if nums[mid] == 0:
                nums[left], nums[mid] = nums[mid], nums[left]
                left += 1
                mid += 1
            elif nums[mid] == 2:
                nums[mid], nums[right] = nums[right], nums[mid]
                right -= 1
            else:
                mid += 1