"""
Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets.

Time Complexity : O(n^2)
Space Complexity: O(n)
"""

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = []
        nums.sort()
        n = len(nums)

        def twoSum(nums, i, res):
            j = i + 1
            hashset = set()
            target = -nums[i]
            while j < len(nums):
                diff = target - nums[j]
                if diff in hashset:
                    res.append([nums[i], nums[j], diff])
                    while j + 1 < len(nums) and nums[j] == nums[j+1]:
                        j += 1
                hashset.add(nums[j])
                j += 1
        for i in range(n):
            if nums[i] > 0:
                break
            if i == 0 or nums[i-1] != nums[i]:
                twoSum(nums, i, res)
        return res