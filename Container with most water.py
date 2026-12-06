# Time Complexity : O(n)  #nums
# Space Complexity : o(1) 
# Did this code successfully run on Leetcode :Yes 

#Intution
#Maintain two pointers at the start and the end. 
#We'll calculate the area covered based upon that. Whichever is minimum, the left pointer or right pointer, 
#we will move the minimum pointer towards the other pointer to search for a better height/area



class Solution:
    def maxArea(self, height: list[int]) -> int:
        n=len(height)
        i=0
        j=n-1
        res=0

        while(i<j):
            res=max(res,min(height[j],height[i])*(j-i))

            if height[j]>height[i]:
                i+=1
            else :
                j-=1

        return res