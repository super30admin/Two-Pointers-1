#Problem 2
# Sort the array so we can use two pointers efficiently.
# For each number, fix it and look for two other numbers using low and high pointers.
# Skip duplicates to avoid repeating the same triplet in the result.

#T: O(n^2)
#S: O(1)


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []

        for i, a in enumerate(nums):
            if i > 0 and a == nums[i-1]:
                continue

            if nums[i] > 0:
                break

            l, r = i+1, len(nums)-1
            while l < r:
                sum = a + nums[l] + nums[r]
                if sum == 0:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1

                elif sum < 0:
                    l += 1

                else:
                    r -= 1

        return res