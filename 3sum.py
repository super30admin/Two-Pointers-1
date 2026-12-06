class Solution:
    def threeSum(self, nums):
        # I first sort the array so it is easier to find numbers that add up to zero.
        # Then I fix one number and use two pointers to find the other two numbers.
        # I skip duplicate values so the result does not contain repeated triplets.

        nums.sort()
        result = []

        for i in range(len(nums) - 2):

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif total < 0:
                    left += 1

                else:
                    right -= 1

        return result


# Time Complexity: O(n^2) - Sorting takes O(n log n), followed by two-pointer searches.
# Space Complexity: O(1) auxiliary space, excluding the output array (sorting space depends on the implementation).