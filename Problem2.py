# Time Complexity : O(n^2)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Use 3 pointers, fix one and scan the elements to the right of the current i index using left and right pointer.
#          2. When a threeSum is 0 append the elements, move left forward if sum is less than 0 and right backwards if the sum is greater than 0.
#          3. After finding a triplet, skip the duplicates for the left and right pointers.

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        res = []

        for i in range(n):
            if (i > 0 and nums[i] == nums[i - 1]):
                continue
            left, right = i + 1, n - 1
            if nums[i] > 0:
                break
            while left < right:
                threeSum = nums[i] + nums[left] + nums[right]
                if threeSum == 0:
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left-1]:
                        left += 1
                    while left < right and nums[right] == nums[right+1]:
                        right -= 1
                    
                elif threeSum < 0:
                    left += 1
                else:
                    right -= 1
        return res