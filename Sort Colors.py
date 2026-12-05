#Problem 1
#Sorting in-place
#T: O(n)
#S: O(1)


class Solution:
    def sortColors(self, nums: list[int]) -> None:
        count = [0] * 3
        for num in nums:
            count[num] += 1

        index = 0
        for i in range(3):
            while count[i]:
                count[i] -= 1
                nums[index] = i
                index += 1