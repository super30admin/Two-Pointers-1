class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        j=0
        for i in range(len(nums)):
            if nums[i]==0:
                nums[j],nums[i]=nums[i],nums[j]
                j+=1
        
        for i in range(j,len(nums)):
            if nums[i]==1:
                nums[j],nums[i]=nums[i],nums[j]
                j+=1
