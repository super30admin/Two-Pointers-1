// Time Complexity : O(N)
// Space Complexity : O(1)
// Did this code successfully run on Leetcode : yes
// Any problem you faced while coding this : no
//Approach: length of the smallest Math.Min(height(right), height(left)) * (length of right - left)
class Solution {
    public int maxArea(int[] height) {
        int left = 0;
        int right = height.length - 1;
        int result = 0;
        while(left < right){
            int area = 0;
            area = Math.min(height[left], height[right])*(right-left);
            result = Math.max(result, area);
            if(height[left] < height[right]){
                left++;
            }else{
                right--;
            }
        }
        return result;
    }
}