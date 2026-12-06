class Solution:
    def sortColors(self, nums):
        # I use three pointers to keep track of where 0s, 1s, and 2s should go.
        # I move 0s to the beginning and 2s to the end while checking each number.
        # Once all elements are checked, the array will be sorted without using extra space.

        low = 0
        mid = 0
        high = len(nums) - 1

        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1

            elif nums[mid] == 1:
                mid += 1

            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1


# Time Complexity: O(n) - Each element is checked once.
# Space Complexity: O(1) - Sorting is done in place.