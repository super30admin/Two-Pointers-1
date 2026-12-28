// Time Complexity : O(n), where n is the number of lines in height
// Space Complexity : O(1)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// I start with one pointer at each end, because that gives me the widest container to begin with.
// The water I can hold is the shorter of the two lines multiplied by the distance between them.
// I calculate that area at every step and keep the biggest one in max.
// Then I move the pointer at the shorter line, since the shorter line is what limits my water.
// Moving the taller one could never help, because the width shrinks and the height can't go above the shorter line.
// I stop when the two pointers meet and return max.
class Solution {
    public int maxArea(int[] height) {
        int left=0;
        int right=height.length-1;
        int max=0;
        while(left<right){
            int val=Math.min(height[left],height[right])*(right-left);
            max=Math.max(max,val);
            if(height[left]<height[right]){
                left++;
            }
            else{
                right--;
            }

        }
        return max;
    }
}
