# Time Complexity : O(n)  #nums
# Space Complexity : o(1) 
# Did this code successfully run on Leetcode :Yes 

#Intution-O(n^2)
        #1.sort
        #1. one for. loop to iterate till last
        #two pointers at start and end while l<r and when triplet founbd append else increment/decrement l/r respecatively
        #skip duplicates by checking (i-1)th elem

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        
        n=len(nums)
        res=[]
        nums.sort()     #easy to skip duplicates. 


        for i in range(n-2):        #(n-2)-To form triplets, we need three elements. 
            l,r=i+1,n-1
            target=-(nums[i])
            if i>0 and nums[i-1]==nums[i]:      #Skip duplicates. 
                continue
            while(l<r):
                sum=nums[l]+nums[r]
                if(sum==target):
                    res.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                    while(l<r) and nums[l]==nums[l-1]:
                        l+=1
                    while(l<r) and nums[r]==nums[r+1]:
                        r-=1

                elif sum<target:
                    l+=1
                else:
                    r-=1

        return res
