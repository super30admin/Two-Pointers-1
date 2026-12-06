# Time Complexity : O(n)  #nums
# Space Complexity : o(1) #3 variables
# Did this code successfully run on Leetcode :Yes 

#Intution
#three pointers l, m, h and start from mid
#if mid==0, swap with l, mid==1 mid+=1,else swap mid with h


class Solution:
    def sortColors(self, nums: list[int]) -> None:
        n=len(nums)
        low=0
        high=n-1
        mid=0
        while(mid<=high):
            if(nums[mid]==0):
                nums[mid],nums[low]=nums[low],nums[mid]
                low+=1
                mid+=1
            elif nums[mid]==1:
                mid+=1
            else:   #nums[mid]==2
                nums[mid],nums[high]=nums[high],nums[mid]
                high-=1


# Time Complexity : O(n)  #nums
# Space Complexity : o(1) #3 variables
# Did this code successfully run on Leetcode :Yes 

#Intution (Counting Sort)
#since we know elems are[0,1,2] intiate count array since  indexes -> 0,1,2 can represent freq
#for each [0,1,2] we update nums[index] with remaining count in count[]
#Intution (Counting Sort)
#since we know elems are[0,1,2] intiate count array since  indexes -> 0,1,2 can represent freq
#for each [0,1,2] we update nums[index] with remaining count in count[]

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        n=len(nums)
        count=[0]*3     #intiate the count array since we can use indexes for checking values 0, 1, 2. 
        for num in nums:        #Iterate through the original `nums` and fill the count array. 
            count[num]+=1
        index=0
        for i in range(3):
            while count[i]:
                nums[index]=i
                count[i]-=1
                index+=1


