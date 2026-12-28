// Time Complexity : O(n), where n is the number of elements in nums
// Space Complexity : O(1), since my count array always has size 3
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// My array only has 0s, 1s and 2s, so instead of comparing them I just count how many of each I have.
// I use a small array of size 3, where arr[i] keeps the count of the number i.
// Then I write the numbers back into nums in order: all the 0s first, then the 1s, then the 2s.
// I use cout to remember the next position I need to fill, and this sorts nums in place.
class Solution {
    public void sortColors(int[] nums) {
        int[] arr=new int[3];
        for(int i:nums){
            arr[i]=arr[i]+1;

        }
        int counter=0;
        int cout=0;
        while(counter<3){
            int val=arr[counter];
            while(val>0){
                nums[cout]=counter;
                val--;
                cout++;
            }
            counter++;
        }
        
    }
}
